# First-failure fluctuation and prime-winner laws under polynomial Fourier decay

**Phase 96 E (E1–E3) · Paper proof.** Let $\mu$ be any Borel probability measure on the circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, possibly purely singular, satisfying polynomial Fourier decay

~~~math
|\widehat{\mu}(h)| = \left|\int_{\mathbb{T}} e^{-2\pi i h x}\,d\mu(x)\right| \le C |h|^{-\sigma}
\qquad (h \in \mathbb{Z}\setminus\{0\})
~~~

for some constants $C < \infty$ and $\sigma > 0$. Fix a discrepancy tolerance $0 < \epsilon < 1$. Across all six first-failure tests of [GF-690](../../phase95/Fluctuations/README.md) — positive excess on a fixed rational interval $J = [u,v)$ with $0 < p = v - u < 1 - \epsilon$, star discrepancy, and extreme discrepancy, each in both instantaneous ($n = N$) and persistent ($\exists n \ge N$) form — the natural-order first failing base $F$ and failing-base count $Z_N(z)$ through $\lfloor z/a_N\rfloor$ transfer **at the exact independent-uniform single-trial scale $a_N$ for every $\sigma > 0$**, integrating the shared zeroth-observation predictor $W(t)$ against the true sampling law $\mu$:

~~~math
\begin{aligned}
\lim_{N\to\infty}\int_{\mathbb{T}} g(x)\,\mathbf{1}_{\{a_N F(x) > z\}}\,d\mu(x)
&= \int_{\mathbb{T}} g(t)\exp\bigl(-z W(t)\bigr)\,d\mu(t), \\
\lim_{N\to\infty}\int_{\mathbb{T}} g(x)\,\mathbf{1}_{\{Z_N(z)(x) = \ell\}}\,d\mu(x)
&= \int_{\mathbb{T}} g(t)\exp\bigl(-z W(t)\bigr)\frac{(z W(t))^\ell}{\ell!}\,d\mu(t),
\end{aligned}
~~~

for every $z > 0$, integer $\ell \ge 0$, and every bounded Borel test function $g : \mathbb{T} \to \mathbb{R}$ whose discontinuity set has $\mu$-measure zero ($\mu(\mathrm{Disc}(g)) = 0$). Uniform $O_{\Pr_\mu}(1)$ log-rank windows hold across all predetermined injective base orders, and in unrestricted natural order the winner satisfies fixed-modulus equidistribution $\Pr_\mu(F \equiv d \bmod m) \to 1/m$ and prime-winner probability $\Pr_\mu(F \text{ prime}) = \Theta(1/N)$, with universal asymptotic equivalent $1/(NL)$ under the classical prime number theorem (**External input**) regardless of $\mu$ or $\int W\,d\mu$. Both `GF-665` singular curved Cantor measures ($\sigma = 1/36$) are covered unconditionally. By contrast, across the slower universal $\exp(-A\sqrt{\log H})$ Fourier class ($\mathcal{U}_{\sqrt{\log}}$), prefactor transfer fails to close due to a polynomial-bandwidth barrier at top time $N$ and a non-exponential small-base tail at base two; along the stretched-exponential scale $\sup_{|h|\ge H}|\widehat{\mu}(h)| \le \exp(-c(\log H)^\beta)$ ($c > 0$), top-time main-shell bandwidth closes for $\beta > 1/2$, whereas the uniform small-base residue split and union below an exponential base cutoff require $\beta > 1$ (with $\beta = 1$ the polynomial case $\sigma = c$ proved here by tuning the residue step and base cutoff, leaving the sub-polynomial gap $1/2 < \beta < 1$ open).

[Setup & E1](#1-definitions-scales-and-the-e1-limit-theorem) · [Predictor & controls](#2-pointwise-predictor-convergence-and-four-measure-controls) · [Small bases & tails](#3-uniform-small-base-decay-and-persistent-truncation) · [Single-shift transfer](#4-sharp-rare-event-transfer-for-arbitrarily-small-decay-exponents) · [Near-relations & shell moments](#5-generic-tuples-vandermonde-near-relation-deletion-and-factorial-moments) · [Arbitrary orders](#6-arbitrary-predetermined-injective-orders) · [Prime & residue marks](#7-marked-fourth-central-moment-and-prime-winners) · [Barriers & E0 audit](#8-universal-class-barriers-rejected-shortcuts-and-e0-audit) · [E3 & editorial split](#9-e3-program-length-dependency-and-editorial-split-recommendation) · [Finite certificate](#10-exact-zero-float-certificate-and-replay)

> **Evidence and scope boundaries.** Sections 1–9 are **Paper proofs**. The prime-winner asymptotics $1/(NL)$ and $1/(\varphi(m)NL)$ use the classical Prime Number Theorem and Prime Number Theorem in Arithmetic Progressions for fixed modulus as **External inputs**; the $\Theta(1/N)$ order and $1/m$ residue limit are elementary. Section 10 is a separate **Finite certificate** checking exact rational/integer instances only; finite computations establish no asymptotic limit or Fourier-decay hypothesis. Cross-model review is not independent human peer review. No benchmark status or named-constant normality claim is altered.

---

## 1. Definitions, scales, and the E1 limit theorem

Identify $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $[0,1)$ using terminating radix expansions at rational endpoints. Sample $x \sim \mu$ once. At integer base $b \ge 2$ and sample index $i \ge 0$, write $y_i = \{b^i x\} \in [0,1)$, so the zeroth observation $y_0 = \{x\}$ is **shared across every base** while the entire multi-base array is deterministic once $x$ is drawn. For a half-open circular arc $A \subset \mathbb{T}$ of length $|A|$ and integer horizon $n \ge 1$, put $E_n(A; x, b) = n^{-1}\sum_{i=0}^{n-1}\mathbf{1}_A(y_i) - |A|$. Fix $0 < \epsilon < 1$ and consider the six tests of [GF-690 §1](../../phase95/Fluctuations/README.md):

1. **Fixed positive excess** on a prescribed half-open arc $J = [u,v)$ with rational endpoints, length $p = v - u > 0$, and $q = p + \epsilon < 1$ (if $q \ge 1$, strict failure is impossible and all ranks are $+\infty$).
2. **Star discrepancy** $D_n^\star(x; b) = \sup_{0 \le v \le 1} |E_n([0,v); x, b)|$, equivalently the supremum of positive excess over initial arcs $[0,v)$ and terminal arcs $[v,1)$.
3. **Extreme discrepancy** $D_n(x; b) = \sup_{0 \le u \le v \le 1} |E_n([u,v); x, b)|$, equivalently the supremum of positive excess over all half-open circular arcs by complementation.

Failure is **strict** (`> \epsilon`); equality passes. **Instantaneous** failure tests $n = N$; **persistent** failure tests whether **some** $n \ge N$ fails at that same base $b$ and tolerance $\epsilon$. Given an infinite predetermined injective base list $\mathcal{L} = (b_1, b_2, \dots)$ with $b_m \in \mathbb{Z}_{\ge 2}$, let $R = \min\{m \ge 1 : b_m \text{ fails}\}$ ($\min \varnothing = \infty$) be the first failing rank and $F = b_R$ the winning base. In natural order $b_m = m + 1$, $F = R + 1$.

Use natural logarithms, $D(z\Vert p) = z\log(z/p) + (1-z)\log((1-z)/(1-p))$, $\Phi(p) = D(p+\epsilon\Vert p)$, its unique interior minimizer $p_* \in (0, 1-\epsilon)$, and $I(\epsilon) = \Phi(p_*)$. For any half-open arc $A$ of length $v \in (0, 1-\epsilon)$, define the bounded positive step function

~~~math
f_A(t) = \frac{v + \epsilon}{v}\,\mathbf{1}_A(t) + \frac{1 - v - \epsilon}{1 - v}\,\mathbf{1}_{A^c}(t).
~~~

Let $a_N$ be the exact failure probability of the chosen test (instantaneous or persistent) on an i.i.d. uniform sequence $(U_0, U_1, \dots)$ on $\mathbb{T}$, and let $r_N(t)$ be the conditional probability on $(t, U_1, U_2, \dots)$ with time zero fixed at $t \in [0,1)$ and all positive times i.i.d. uniform. For $N \ge 2$, also write $a_{N,\mathrm{pos}}$ for the exact failure probability of the auxiliary **post-zero** comparison test with time zero omitted — applying the same strict discrepancy threshold ($> \epsilon$) to the positive-time empirical excess $(n-1)^{-1}\sum_{i=1}^{n-1}\mathbf{1}_A(U_i) - |A|$ on $(U_1, U_2, \dots)$ alone ($n = N$ instantaneously, or some $n \ge N$ persistently, so $a_{N,\mathrm{pos}} = a_{N-1}$). Thus $\int_0^1 r_N(t)\,dt = a_N$, and none of $a_N$, $r_N(t)$, or $a_{N,\mathrm{pos}}$ depends on $\mu$. Set $h_N = e^{NL} N^{-\alpha}$, where the rate $L$, power $\alpha$, and limiting predictor $W(t)$ for both time conventions are:

| Test family | Rate $L$ | Power $\alpha$ | Center $h_N$ | Limiting predictor $W(t)$ |
| --- | --- | ---: | --- | --- |
| Fixed positive on $J$ ($|J| = p$) | $\Phi(p)$ | $-1/2$ | $e^{N\Phi(p)} N^{1/2}$ | $f_J(t)$ |
| Star discrepancy | $I(\epsilon)$ | $0$ | $e^{NI(\epsilon)}$ | $\tfrac{1}{2}\bigl(f_{[0,p_*)}(t) + f_{[1-p_*,1)}(t)\bigr)$ |
| Extreme discrepancy | $I(\epsilon)$ | $1$ | $e^{NI(\epsilon)} N^{-1}$ | $1$ |

By [GF-678 §4](../../phase94/FirstFailure/README.md) and [GF-690 §1](../../phase95/Fluctuations/README.md), $a_N \asymp h_N^{-1}$ and there exist constants $0 < c \le C_1 < \infty$ (depending only on the test and $\epsilon$) such that $c a_N \le r_N(t) \le C_1 a_N$ uniformly for all $t \in [0,1)$ and all feasible $N$, while persistent failure beyond $N + s$ costs $O(a_N e^{-Ls/2})$ uniformly in $t$.

**Theorem 1 (E1–E2: Distributional transfer under polynomial Fourier decay).** *Assume $|\widehat{\mu}(h)| \le C |h|^{-\sigma}$ for all $h \ne 0$, with fixed $C < \infty$ and $\sigma > 0$. Let $\mathcal{G}_\mu$ denote the class of all bounded Borel functions $g : \mathbb{T} \to \mathbb{R}$ continuous $\mu$-almost everywhere ($\mu(\mathrm{Disc}(g)) = 0$). Then for each of the six tests:*

1. **Natural-order mixed-Poisson and void laws.** *For every $z > 0$, integer $\ell \ge 0$, and $g \in \mathcal{G}_\mu$, writing $Z_N(z) = \sum_{2 \le b \le \lfloor z/a_N\rfloor} X_b$ for the natural-order failure count,*
   ~~~math
   \lim_{N\to\infty}\mathbb{E}_\mu\bigl[g(x)\,\mathbf{1}_{\{Z_N(z) = \ell\}}\bigr]
   = \int_{\mathbb{T}} g(t) e^{-z W(t)}\frac{(z W(t))^\ell}{\ell!}\,d\mu(t),
   \qquad
   \lim_{N\to\infty}\mathbb{E}_\mu\bigl[g(x)\,\mathbf{1}_{\{a_N F > z\}}\bigr]
   = \int_{\mathbb{T}} g(t) e^{-z W(t)}\,d\mu(t).
   ~~~
   *The rank version ($a_N R > z$ and hit count through rank $\lfloor z/a_N\rfloor$) holds identically for the increasing list of primes, any fixed infinite arithmetic progression, and the increasing list of $d$-th powers $(m+1)^d$ ($d \ge 1$ fixed).*
2. **Prefactor-level single-base cost.** *For any fixed $B > 0$ and $\gamma > 0$, uniformly over all $b \ge e^{\gamma N}$, the length-$N$ (or truncated persistent) orbit indicator $X_b$ satisfies $\mathbb{E}_\mu[X_b] = \int_{\mathbb{T}} r_N(t)\,d\mu(t) + O(N^{-B} a_N) = a_N\bigl(\int_{\mathbb{T}} W(t)\,d\mu(t) + o(1)\bigr)$. For the auxiliary post-zero orbit indicator $X_{b,\mathrm{pos}}$ ($N \ge 2$) that omits $y_0 = \{x\}$ and tests $(n-1)^{-1}\sum_{i=1}^{n-1}\mathbf{1}_A(y_i) - |A| > \epsilon$ on the positive-time coordinates $(y_i)_{i \ge 1}$ alone (at $n = N$ or across the truncated persistent window), $\mathbb{E}_\mu[X_{b,\mathrm{pos}}] = a_{N,\mathrm{pos}}(1 + O(N^{-B}))$ independently of $\mu$; once the shared zeroth sample $y_0 = \{x\}$ is retained in the actual test $X_b$, the prefactor equals $a_N(1 + o(1))$ whenever $\int W\,d\mu = 1$ (in particular for **every** $\mu$ in extreme discrepancy, where $W \equiv 1$), and shifts by the exact positive constant $\int W\,d\mu \in [c, C_1]$ otherwise.*
3. **Fixed-interval lattice defects and mixture degeneracy.** *For the instantaneous fixed-interval test, let $k_N = \lfloor Nq\rfloor + 1$, $d_N = k_N - Nq = 1 - \{Nq\} \in (0,1]$, $\tau = \log\frac{q(1-p)}{p(1-q)}$, and $C(d) = \frac{e^{-\tau d}}{(1 - e^{-\tau})\sqrt{2\pi q(1-q)}}$, so $h_N a_N = C(d_N) + o(1)$. Put $\beta = \mu(J) \in [0,1]$, $w_1 = q/p > 1$, and $w_0 = (1-q)/(1-p) < 1$. Along any subsequence with $d_N \to d \in [0,1]$,*
   ~~~math
   \lim \Pr_\mu(F > z h_N) = \beta e^{-z C(d) w_1} + (1 - \beta) e^{-z C(d) w_0}.
   ~~~
   *When $0 < \beta < 1$, this is a nondegenerate two-component exponential mixture (initial curvature minus squared initial slope equal to $C(d)^2 \beta(1-\beta)(w_1 - w_0)^2 > 0$, excluding any single exponential or single reflected Gumbel law on $\log F - \log h_N$). When $\beta = 0$ or $\beta = 1$, the zero-mass cell vanishes and the limit collapses to a **single** exponential ($e^{-z C(d) w_0}$ or $e^{-z C(d) w_1}$), hence a single reflected Gumbel law on the log scale. For rational $q$ in the persistent fixed test, along each fixed residue class of $N$ modulo the denominator of $q$, the same dichotomy holds with $C(d_N)$ replaced by the positive Bernoulli-walk series $C_{\mathrm{pers}}(d_N)$ of [GF-690 eq. (10)](../../phase95/Fluctuations/README.md).*
4. **Arbitrary predetermined injective orders.** *Uniformly over all infinite predetermined injective orders $\mathcal{L}_N$ (allowed to vary deterministically with $N$), $\log R = NL - \alpha\log N + O_{\Pr_\mu}(1)$, with explicit tail bounds $\Pr_\mu(R \le h_N/t) \le C' t^{-1} + e^{-c_0 N}$ and $\Pr_\mu(R > t h_N) \le C' t^{-1} + C' N^{-5}$ for $1 \le t \le N^A$. For each prescribed sequence of orders and each $\zeta > 0$, $|\log R - (NL - \alpha\log N)| \le (1 + \zeta)\log N$ eventually $\mu$-almost surely.*
5. **Residue equidistribution and prime winners.** *In unrestricted natural order, for every fixed integer modulus $m \ge 1$ and residue $d$, $\Pr_\mu(F \equiv d \bmod m) \to 1/m$, and $\Pr_\mu(F \text{ prime}) = \Theta(1/N)$. Assuming $\pi(X) \sim X/\log X$ (**External input**), $\Pr_\mu(F \text{ prime}) \sim \frac{1}{NL}$. Assuming $\pi(X; m, d) \sim \frac{X}{\varphi(m)\log X}$ for fixed $m$ and $\gcd(d,m) = 1$ (**External input**), $\Pr_\mu(F \text{ prime and } F \equiv d \bmod m) \sim \frac{1}{\varphi(m)NL}$, while nonreduced classes have $\Pr_\mu(F \text{ prime and } F \equiv d \bmod m) = e^{-\Omega(N)}$.*

---

## 2. Pointwise predictor convergence and four measure controls

### Hölder arc modulus, atomlessness, and upgrading the test-function class

Fix $0 < \theta < \min(1, \sigma)$. For any $t \in \mathbb{T}$ and radius $0 < w \le 1/4$, choose integer $M = \lfloor 1/(4w)\rfloor \ge 1$. For $|u| \le w$, $|\pi M u| \le \pi/4$, so the Fejér kernel $F_{M-1}(u) = M^{-1}\left|\sum_{m=0}^{M-1} e^{2\pi i m u}\right|^2 = \frac{\sin^2(\pi M u)}{M \sin^2(\pi u)}$ satisfies $F_{M-1}(u) \ge \frac{(2 M u)^2}{M (\pi u)^2} = \frac{4}{\pi^2} M$. Translating to $t$ and integrating against $\mu$ gives

~~~math
\frac{4}{\pi^2} M \,\mu\bigl(B(t, w)\bigr)
\le \int_{\mathbb{T}} F_{M-1}(x - t)\,d\mu(x)
= \sum_{|h| < M}\left(1 - \frac{|h|}{M}\right) e^{-2\pi i h t}\widehat{\mu}(h)
\le 1 + 2C\sum_{h=1}^{M-1} h^{-\theta}
\ll_{\sigma, \theta, C} M^{1 - \theta},
~~~

whence uniformly over all $t \in \mathbb{T}$ and $0 < w < 1/2$,

~~~math
\mu\bigl(B(t, w)\bigr) \ll_{\mu, \theta} w^\theta. \tag{1}
~~~

In particular $\mu(\{t\}) = 0$ for every $t \in \mathbb{T}$: $\mu$ is atomless. Consequently every function $g \in C(\mathbb{T})$, every function of bounded variation $g \in BV(\mathbb{T})$ (at most countably many discontinuities), and every finite linear combination of half-open arc indicators belongs to $\mathcal{G}_\mu$.

Once Theorem 1(1) is proved for every half-open arc indicator $g = \mathbf{1}_{[u,v)}$, it extends immediately to all $g \in \mathcal{G}_\mu$ by a Riemann–Darboux squeeze. Indeed, let $T_N(x) \in [0,1]$ denote $\mathbf{1}_{\{a_N F(x) > z\}}$ or $\mathbf{1}_{\{Z_N(z)(x) = \ell\}}$, and $T_\infty(t) \in [0,1]$ the corresponding limit integrand $e^{-z W(t)}$ or $e^{-z W(t)}(z W(t))^\ell / \ell!$. Partition $[0,1)$ into $M$ dyadic or uniform arcs $I_r = [(r-1)/M, r/M)$ and put $g_M^-(t) = \sum_{r=1}^M (\inf_{I_r} g)\mathbf{1}_{I_r}(t)$ and $g_M^+(t) = \sum_{r=1}^M (\sup_{I_r} g)\mathbf{1}_{I_r}(t)$. Because $T_N \ge 0$,

~~~math
\int_{\mathbb{T}} g_M^-(x) T_N(x)\,d\mu(x)
\le \int_{\mathbb{T}} g(x) T_N(x)\,d\mu(x)
\le \int_{\mathbb{T}} g_M^+(x) T_N(x)\,d\mu(x).
~~~

By the finite-arc case, as $N \to \infty$ the outer integrals converge to $\int g_M^- T_\infty\,d\mu$ and $\int g_M^+ T_\infty\,d\mu$. Along $M = 2^m$, $g_{2^m}^+(t) - g_{2^m}^-(t) \to 0$ at every $t \notin \mathrm{Disc}(g)$ that is not a dyadic rational; since both $\mathrm{Disc}(g)$ and the countable set of dyadic rationals have $\mu$-measure zero, dominated convergence yields $\int (g_{2^m}^+ - g_{2^m}^-) T_\infty\,d\mu \to 0$, squeezing $\lim_N \int g T_N\,d\mu = \int g T_\infty\,d\mu$.

### Upgrading $r_N / a_N \to W$ from $L^1(\mathrm{Leb})$ to $L^s(\mu)$

Under a singular law $\mu$, convergence $r_N / a_N \to W$ in $L^1(\mathrm{Leb})$ ([GF-690 §5](../../phase95/Fluctuations/README.md)) does not by itself imply convergence in $L^s(\mu)$, because an $L^1(\mathrm{Leb})$ error could concentrate on a Lebesgue-null Cantor support. We verify **pointwise convergence off at most three jump points**, which together with uniform boundedness $0 \le r_N(t)/a_N \le C_1$ and atomlessness of $\mu$ yields $r_N / a_N \to W$ in $L^s(\mu)$ for every $1 \le s < \infty$:

- **Extreme discrepancy (both time conventions):** Simultaneous circle rotation $(t, U_1, U_2, \dots) \mapsto (\{t+\Delta\}, \{U_1+\Delta\}, \{U_2+\Delta\}, \dots)$ preserves the product uniform law of $(U_1, U_2, \dots)$ and preserves circular-arc excesses identically at every length $n \ge N$. Thus $r_N(t)$ is independent of $t$, so $r_N(t)/a_N = 1 = W(t)$ **identically for all $t \in [0,1)$ and all $N$**.
- **Fixed positive excess on $J = [u,v)$ (both time conventions):** At every length $n \ge N$, membership of the sequence $(t, U_1, U_2, \dots)$ in $J$ depends on $t$ **only through the binary indicator $\mathbf{1}_J(t) \in \{0,1\}$**. Hence $r_N(t) = r_{N,1}\mathbf{1}_J(t) + r_{N,0}\mathbf{1}_{J^c}(t)$ is exactly constant on $J$ and on $J^c$. Since $|J| = p > 0$ and $|J^c| = 1 - p > 0$, $L^1(\mathrm{Leb})$ convergence $r_N/a_N \to f_J$ forces $r_{N,1}/a_N \to w_1 = (p+\epsilon)/p$ and $r_{N,0}/a_N \to w_0 = (1-p-\epsilon)/(1-p)$, giving **uniform convergence on all of $[0,1)$**, including at $u$ and $v$.
- **Star discrepancy (both time conventions):** Truncate persistence at $M_N = N + \lceil C_2 \log N\rceil$ with $C_2 \to \infty$ slowly (say $M_N = N + \lceil (\log N)^2\rceil$); by the uniform tail $O(a_N e^{-I(M_N - N)/2})$, the truncated conditional probability $\tilde{r}_N(t)$ satisfies $|\tilde{r}_N(t) - r_N(t)| = o(a_N)$ **uniformly in $t \in [0,1)$**. Decompose the truncated event into initial-arc failure $E_N^+$ and terminal-arc failure $E_N^-$, so $\tilde{r}_N(t) = r_N^+(t) + r_N^-(t) - r_N^{\pm\pm}(t)$.
  1. *Monotonicity:* Coupling $(U_1, \dots, U_{M_N-1})$ identically, decreasing $t$ can only increase $\mathbf{1}_{[0,v)}(t)$ for every initial arc $[0,v)$, so $t \mapsto r_N^+(t)$ is **monotone nonincreasing** on $[0,1)$. Symmetrically, increasing $t$ can only increase $\mathbf{1}_{[v,1)}(t)$, so $t \mapsto r_N^-(t)$ is **monotone nondecreasing** on $[0,1)$.
  2. *Squeeze on continuity intervals:* By [GF-690 §5](../../phase95/Fluctuations/README.md), $\int_a^b (r_N^+(t)/a_N)\,dt \to \frac{1}{2}\int_a^b f_{[0,p_*)}(t)\,dt$ and $\int_a^b (r_N^-(t)/a_N)\,dt \to \frac{1}{2}\int_a^b f_{[1-p_*,1)}(t)\,dt$ for every subinterval $[a,b] \subset [0,1)$. Because the limit $\frac{1}{2} f_{[0,p_*)}$ is constant on $(0, p_*)$ and on $(p_*, 1)$, short left and right interval averages squeeze the monotone ratios $r_N^+(t)/a_N \to \frac{1}{2} f_{[0,p_*)}(t)$ uniformly on compact subsets of $(0,1)\setminus\{p_*\}$, and $r_N^-(t)/a_N \to \frac{1}{2} f_{[1-p_*,1)}(t)$ uniformly on compact subsets of $(0,1)\setminus\{1-p_*\}$.
  3. *Uniform prescribed-point overlap bound:* Set $J_0 = [0, \min(p_*, 1-p_*))$, which has strictly positive length $|J_0| > 0$ for every $\epsilon \in (0,1)$ because $0 < p_* < 1 - \epsilon < 1$ (even when $p_* = 1/2$). On $J_0$, $f_{[0,p_*)} \equiv (p_* + \epsilon)/p_* > 1 > (1 - p_* - \epsilon)/(1 - p_*) \equiv f_{[1-p_*,1)}$, so $\int_{J_0} f_{[0,p_*)}(u)\,du - \int_{J_0} f_{[1-p_*,1)}(u)\,du =: 3\Delta > 0$. Fix **any** $t \in [0,1)$ and let $\hat{\nu}_{N-1} = (N-1)^{-1}\sum_{i=1}^{N-1}\delta_{U_i}$ be the empirical measure of the first $N-1$ free uniform points. On $E_N^+ \cap E_N^-$, either $E_N^+$ occurs with $|\hat{\nu}_{N-1}(J_0) - \int_{J_0} f_{[0,p_*)}| \ge \Delta$ or $E_N^-$ occurs with $|\hat{\nu}_{N-1}(J_0) - \int_{J_0} f_{[1-p_*,1)}| \ge \Delta$. Rounding a witnessing length-$n$ initial arc ($N \le n \le M_N$) outward to $v_g = \lceil n v\rceil/n$, the $n-1$ free points must place $m \ge \lfloor n(v_g + \epsilon - 1/n)\rfloor$ hits in $[0, v_g)$ regardless of $t$. Outside a small fixed neighborhood $|v_g - p_*| < \delta_1$ and count band $m/n < v_g + \epsilon + \delta_2$, Chernoff's bound gives a strict entropy gap $O(e^{-n(I(\epsilon)+\eta_1)})$ uniformly in $t$; inside that central band, conditioning on the exact count $m$ (probability $O(n^{-1/2} e^{-nI(\epsilon)})$) leaves $m$ independent uniform points in $[0,v_g)$ and $n-1-m$ in $[v_g,1)$, so Hoeffding's inequality bounds a $\Delta/2$ deviation of $\hat{\nu}_{n-1}(J_0)$ (and hence a $\Delta$ deviation of $\hat{\nu}_{N-1}(J_0)$, since $M_N - N = o(N)$) by $2e^{-c_\Delta n}$. Summing over $O(n^2)$ grid lengths and counts and $M_N - N + 1$ horizons yields $\sup_{t \in [0,1)} r_N^{\pm\pm}(t) \le N^{O(1)} e^{-N(I(\epsilon)+\eta_0)} = o(a_N)$.

Hence $r_N(t)/a_N \to W(t)$ pointwise on $[0,1)\setminus\{0, p_*, 1-p_*\}$. Since $\mu(\{0, p_*, 1-p_*\}) = 0$ by (1) and $0 \le r_N/a_N \le C_1$, dominated convergence proves $\|r_N/a_N - W\|_{L^s(\mu)} \to 0$ for every $1 \le s < \infty$.

### Four explicit measure controls (separating absolutely continuous from singular laws)

Before treating singular measures, record the **absolutely continuous consistency check**: if $d\mu(x) = \rho(x)\,dx$ with $\rho \in L^1(\mathrm{Leb})$ ($\rho \ge 0$, $\int_0^1 \rho = 1$), then for any $g \in L^\infty(\mathbb{T})$ one has $g\rho \in L^1(\mathrm{Leb})$. Approximating $g\rho$ in $L^1(\mathrm{Leb})$ within $\varepsilon$ by a finite step function $\sum_r c_r \mathbf{1}_{I_r}$ and applying the Lebesgue theorem of [GF-690 §5](../../phase95/Fluctuations/README.md) to each $\mathbf{1}_{I_r}$ immediately yields Theorem 1(1) without any Fourier-decay transfer at all. **This elementary $L^1(\mathrm{Leb})$ weighting says nothing about singular measures**, where $\mu \perp \mathrm{Leb}$. The four explicit controls below (certified on finite exact counterparts in §10) contrast the absolutely continuous and singular regimes at $p = 1/4, \epsilon = 1/2$ ($w_1 = 3, w_0 = 1/3$):

| Control measure $\mu$ on $\mathbb{T}$ | Regularity & decay exponent $\sigma$ | Mass $\beta = \mu([0,1/4))$ | Fixed-$[0,1/4)$ void limit $\mathbb{E}_\mu[\mathbf{1}_{\{a_N F > z\}}]$ | Mean intensity $\int W\,d\mu$ | Extreme void limit & prime winner |
| --- | --- | --- | --- | --- | --- |
| **1. Lebesgue** $dx$ | Smooth, $\widehat{\mu}(h) = 0$ ($h \ne 0$) | $\tfrac{1}{4}$ | $\tfrac{1}{4}e^{-3z} + \tfrac{3}{4}e^{-z/3}$ (2-component) | $1$ | $e^{-z}$ and $\sim \tfrac{1}{NL}$ |
| **2. Periodic $C^2(\mathbb{T})$ spline** $(\tfrac{1}{2} + 15x^2(1-x)^2)\,dx$ | Abs. continuous, $\sigma = 3$ | $\tfrac{181}{1024}$ | $\tfrac{181}{1024}e^{-3z} + \tfrac{843}{1024}e^{-z/3}$ (2-component) | $\tfrac{309}{384} = \tfrac{103}{128} \ne 1$ | $e^{-z}$ and $\sim \tfrac{1}{NL}$ |
| **3. `GF-665` Cantor curve 1** $X_1 = \sqrt{1+Y}-1$ | **Purely singular**, $\sigma = \tfrac{1}{36}$ ($A_1 = 32{,}814$) | $\tfrac{1}{2}$ | $\tfrac{1}{2}e^{-3z} + \tfrac{1}{2}e^{-z/3}$ (2-component) | $\tfrac{5}{3} \ne 1$ | $e^{-z}$ and $\sim \tfrac{1}{NL}$ |
| **4. `GF-665` Cantor curve 2** $X_2 = \{1/(1+Y)\}$ | **Purely singular**, $\sigma = \tfrac{1}{36}$ ($A_2 = 87{,}792$) | $0$ | $e^{-z/3}$ (**single** exponential!) | $\tfrac{1}{3} \ne 1$ | $e^{-z}$ and $\sim \tfrac{1}{NL}$ |

Here $Y = \sum_{j=1}^\infty 2 B_j 3^{-j}$ ($B_j$ i.i.d. fair bits) has the middle-thirds Cantor law $\nu_C$. By [GF-665](../../phase93/Images/Decay.md), $H(y) = \sqrt{1+y}$ has $|H''(y)| = \frac{1}{4(1+y)^{3/2}} \in [\frac{1}{8\sqrt{2}}, \frac{1}{4}]$ on $[0,1]$, giving $|\widehat{\mu_1}(h)| \le 32{,}814\,|h|^{-1/36}$, while $G(y) = \frac{1}{1+y}$ has $G''(y) = \frac{2}{(1+y)^3} \in [\frac{1}{4}, 2]$, giving $|\widehat{\mu_2}(h)| \le 87{,}792\,|h|^{-1/36}$ (integer characters are invariant modulo $1$). Moreover:

- Under $\mu_1$, $\sqrt{1+Y} - 1 < 1/4 \iff Y < 9/16$. Because $1/3 < 9/16 < 2/3$ falls strictly inside the central middle-third gap of the Cantor set, $Y < 9/16 \iff B_1 = 0$, so $\mu_1([0,1/4)) = 1/2$ exactly and $\int f_{[0,1/4)}\,d\mu_1 = \frac{1}{2}\cdot 3 + \frac{1}{2}\cdot\frac{1}{3} = \frac{5}{3} \ne 1$. Conversely, since $\mathrm{supp}(\mu_1) \subset [0, \sqrt{2}-1] \subset [0, 1/2)$, testing $J_{\mathrm{hi}} = [1/2, 3/4)$ ($\epsilon = 1/2$) gives $\mu_1(J_{\mathrm{hi}}) = 0$ (collapse to the single exponential $e^{-z/3}$), whereas testing $J_{\mathrm{half}} = [0, 1/2)$ ($\epsilon = 1/4$) gives $\mu_1(J_{\mathrm{half}}) = 1$ (collapse to the single exponential $e^{-3z/2}$).
- Under $\mu_2$, $\nu_C(\{0\}) = 0$ and $1/(1+y) \in [1/2, 1)$ for all $y \in (0,1]$, so $\mu_2([0,1/4)) = 0$ (collapse to the single exponential $e^{-z/3}$), $\mu_2([1/2, 3/4)) = \Pr(Y > 1/3) = 1/2$ (nondegenerate two-component mixture), and $\mu_2([1/2, 1)) = 1$ (at $\epsilon = 1/4$, collapse to the single exponential $e^{-3z/2}$).

---

## 3. Uniform small-base decay and persistent truncation

To achieve $o(1/N)$ accuracy for the prime-winner theorem, qualitative eventual passage of fixed bases ([GF-674 Lower Lemma 1](../../phase94/Fourier/Lower/README.md)) is far too slow. Under polynomial Fourier decay we establish a **uniform exponential bound valid down to $b = 2$**.

**Lemma 2 (Uniform small-base and long-horizon bounds).** *Under $|\widehat{\mu}(h)| \le C|h|^{-\sigma}$ ($\sigma > 0$), for each of the six tests there exist constants $c_0 > 0$ and $\gamma \in (0, \min(c_0, L)/2)$ such that:*

1. *Uniformly for **every** integer base $b \ge 2$ and length $n \ge 1$, the instantaneous failure probability is $O(e^{-c_0 n})$. Summing over $n \ge N$ and $2 \le b < e^{\gamma N}$ bounds the persistent small-base union by $\Pr_\mu(\exists b < e^{\gamma N} : X_b^{\mathrm{pers}} = 1) = O(e^{-\gamma N})$.*
2. *For every $b \ge e^{\gamma N}$, the persistent tail beyond $3N$ satisfies $\sum_{n > 3N}\Pr_\mu(\text{fail at } n) = O(e^{-3NL/2})$, and for every fixed $B > 0$ there exists $C_B > 0$ such that truncating persistence to $N \le n \le N + s_N$ with $s_N = \lceil C_B \log N\rceil$ omits probability at most $O(N^{-B} h_N^{-1})$ per base $b \ge e^{\gamma N}$.*

**Proof.** Fix $0 < \rho < L$. By [GF-674 Lower §§3–4](../../phase94/Fourier/Lower/README.md), outward rounding onto a fixed grid (leaving $J$ unrounded in the fixed test), a slightly reduced excess $0 < d < \epsilon$ with entropy rate still exceeding $\rho$, and Fejér-convolved exponential tilts produce a finite family of positive trigonometric polynomials $Q_A$ of common degree $K_0 \ge 1$, mean $\widehat{Q_A}(0) < e^{-\rho}$, and absolute Fourier coefficient sum $\sum_{|h|\le K_0} |\widehat{Q_A}(h)| \le C_0$, such that $Q_A \ge \exp(t(\mathbf{1}_A - |A| - d)) > 0$. Fix $\delta > 0$ small enough that dropping $s = \lfloor \delta n\rfloor$ initial observations from a length-$n$ failure leaves excess strictly above $d$ on the retained $n - s$ indices.

Now choose a fixed integer modulus $D_0 \ge 1$ satisfying **both**

~~~math
2^{D_0} > K_0
\qquad\text{and}\qquad
\frac{\log C_0}{D_0} < \frac{1}{2}\,\sigma\delta\log 2.
~~~

Partition $\{s, s+1, \dots, n-1\}$ into its $D_0$ residue classes modulo $D_0$. On a witness, at least one residue class $Q_r$ (of size $\ell = \frac{1-\delta}{D_0}n + O(1)$) has sample excess strictly above $d$, so $\prod_{i \in Q_r} Q_A(b^i x) > 1$. In the expansion of this product, any nonzero tuple $(h_i)_{i \in Q_r} \in [-K_0, K_0]^{Q_r}$ has a lowest occupied index $i_0 \ge s$, and every higher index in $Q_r$ has the form $i_0 + m D_0$ ($m \ge 1$). Hence the combined frequency $\xi = \sum_{i \in Q_r} h_i b^i$ satisfies

~~~math
\frac{\xi}{b^{i_0}} \equiv h_{i_0} \pmod{b^{D_0}}.
~~~

Because $0 < |h_{i_0}| \le K_0 < 2^{D_0} \le b^{D_0}$ for **every** $b \ge 2$, $\xi / b^{i_0}$ is a nonzero integer and $|\xi| \ge b^{i_0} \ge b^s \ge 2^s$. (Violating $2^{D_0} > K_0$, e.g. $b = 2, K_0 = 2, D_0 = 1$, creates spurious zero frequencies such as $2\cdot 2^1 - 1\cdot 2^2 = 0$; §10 negative control 7 verifies this boundary.) Integrating against $\mu$ bounds the class probability by

~~~math
e^{-\rho\ell} + C C_0^\ell b^{-\sigma s}
\le \exp\!\left(-\frac{\rho(1-\delta)}{D_0}n + O(1)\right)
  + C \exp\!\left(-\frac{1}{2}\sigma\delta(\log 2)n + O(1)\right),
~~~

proving claim (1) with any $0 < c_0 < \min\bigl(\frac{\rho(1-\delta)}{D_0}, \frac{1}{2}\sigma\delta\log 2\bigr)$ after a finite union over the $D_0$ residue classes and finitely many grid arcs. Note that $c_0 < \sigma\log 2$ is consistent with the dyadic-mixture lower bound $\mu_\sigma\{D_N^\star(x;2) > \epsilon\} \ge 2^{-\sigma(N+k-1)} = e^{-(\sigma\log 2)N - O(1)}$ of [GF-674 Lower §2](../../phase94/Fourier/Lower/README.md).

For $b \ge e^{\gamma N}$ and $n > 3N$, choose fresh fixed-grid majorants with $(1-\delta)\rho > L/2$ and $D_0 = 1$ (since $b > K_0$ eventually): the Fourier error is $C C_0^n b^{-\sigma\lfloor\delta n\rfloor} \le C\exp(n\log C_0 - \sigma\gamma N\delta n/2)$, negligible beside $e^{-\rho(1-\delta)n} \le e^{-nL/2}$, whose sum over $n > 3N$ is $O(e^{-3NL/2})$. Finally, for $N \le n \le 3N$ and $b \ge e^{\gamma N} = e^{(\gamma/3)(3N)}$, the single-row ($k=1, j=0$) instantaneous estimate of §4 at horizon $n$ (with lower base exponent $\gamma/3$) gives $\Pr_\mu(\text{fail at } n) = a_n\bigl(\int W_n\,d\mu + o(1)\bigr) + O(n^{-B-2} a_n) = O(n^\alpha e^{-nL})$. Summing $O(n^\alpha e^{-nL})$ over $n > N + s_N$ yields $O(h_N^{-1} e^{-L s_N/2}) = O(N^{-B} h_N^{-1})$ for $C_B > 2B/L$. Crucially, we truncate persistence to $[N, N + s_N]$ **before** forming $k$-th moments, restoring the omitted tail afterward via a single union bound over the window of bases rather than raising an omitted error to power $k$. ∎

---

## 4. Sharp rare-event transfer for arbitrarily small decay exponents

Throughout §§4–7 let $X_b$ denote either the instantaneous failure indicator at $N$ or the truncated persistent indicator over $N \le n \le M_N := N + s_N - 1 < 2N$, and write $a, r(t)$ for the corresponding independent-model probability and zeroth-point conditional probability ($c a_N \le r(t) \le C_1 a_N$, $a \asymp a_N$).

Fix integers $k \ge 1$, $j \ge 0$, real $B > 0$, and lower base exponent $\gamma > 0$. Fix $0 < \theta < \min(1, \sigma)$ as in (1), choose an integer shift exponent $D_1 > 2$ with $D_1\theta > B + 12$, and set

~~~math
w = N^{-D_1}, \qquad M = \lceil N^{D_1 + 2}\rceil, \qquad K = N(M - 1) = N^{O_{B,\theta}(1)}.
~~~

Let $\psi$ be the probability density on $\mathbb{T}$ proportional to $\left|M^{-1}\sum_{m=0}^{M-1} e^{2\pi i m u}\right|^{2N}$. Because $\psi \ge 0$ and $\int_{\mathbb{T}} \psi(u)\,du = 1$, $\psi$ is a trigonometric polynomial of degree $K$ with $\widehat{\psi}(0) = 1$ and $|\widehat{\psi}(h)| \le 1$ for all $h$. On $|u| \le 1/(6M)$ the real part of the inner average exceeds $1/2$, so the normalizing integral exceeds $2^{-2N}/(3M)$; on $w \le |u| \le 1/2$, $|\sin(\pi u)| \ge 2w$ bounds the unnormalized integrand by $(2Mw)^{-2N}$, whence a single shift $S \sim \psi$ satisfies $\Pr(|S| > w) \le 3M(Mw)^{-2N} \le 3M N^{-4N} = e^{-\Omega(N\log N)}$.

Fix a near-relation exponent $0 < \xi < \gamma/2$ (further restricted below $\min(L, \eta)$ in §§5–6). Call an ordered $k$-tuple of bases $(b_1, \dots, b_k)$ with $b_\ell \ge e^{\gamma N}$ **$\xi$-exceptional** if there exist integer coefficients $h_0, h_{\ell,i} \in [-K, K]$ ($1 \le \ell \le k$, $1 \le i \le M_N$), with **at least one positive-time coefficient $h_{\ell,i} \ne 0$** and highest occupied positive time index $d = \max\{i \ge 1 : \exists \ell,\, h_{\ell,i} \ne 0\}$, such that

~~~math
\left|h_0 + \sum_{\ell=1}^k \sum_{i=1}^d h_{\ell,i} b_\ell^i\right| < e^{\xi N d}. \tag{2}
~~~

Otherwise call $(b_1, \dots, b_k)$ **$\xi$-good**. Note that for $k = 1$, **every** base $b_1 \ge e^{\gamma N}$ is $\xi$-good for all large $N$: if $d \ge 1$ is the highest occupied index ($|h_{1,d}| \ge 1$), geometric summation gives $|h_0 + \sum_{i=1}^d h_{1,i} b_1^i| \ge b_1^d - K\frac{b_1^d - b_1}{b_1 - 1} - K \ge \frac{1}{2} b_1^d \ge \frac{1}{2} e^{\gamma N d} > e^{\xi N d}$.

**Proposition 3 (Single-shift rare-event comparison on good tuples).** *Uniformly over all $\xi$-good tuples $(b_1, \dots, b_k)$ with $b_\ell \ge e^{\gamma N}$ (with **no** upper bound on $b_\ell$) and every half-open arc $I \subset \mathbb{T}$ (including $I = \mathbb{T}$, so $g = \mathbf{1}_I$),*

~~~math
\mathbb{E}_\mu\!\left[g(x)\,r(x)^j \prod_{\ell=1}^k X_{b_\ell}(x)\right]
= \int_{\mathbb{T}} g(t)\,r(t)^{k+j}\,d\mu(t) + O_{k,j,B,\mu}\bigl(N^{-B} a_N^{k+j}\bigr). \tag{3}
~~~

**Proof (including the small-$\sigma$, $d = 1$ resolution).** Draw $x \sim \mu$, independent shifts $S_0 \sim \psi$ and $(S_{\ell,i})_{1\le\ell\le k, 1\le i\le M_N}$ i.i.d. $\sim \psi$, and $j$ auxiliary post-zero uniform rows $(U_{m,i})_{1\le m\le j, 1\le i\le M_N}$ i.i.d. $\mathrm{Unif}(\mathbb{T})$. Define the **single** shifted common point $\tilde{Y}_0 = \{x + S_0\}$ and shifted positive-time points $\tilde{Y}_{\ell,i} = \{b_\ell^i x + S_{\ell,i}\}$. Because $A_m := \mathbf{1}_{\mathrm{Fail}}(x, U_{m,1}, \dots, U_{m,M_N})$ are conditionally independent given $x$ with conditional mean $r(x)$, $\mathbb{E}[g(x)\prod_{\ell=1}^k X_{b_\ell}(x)\prod_{m=1}^j A_m] = \mathbb{E}_\mu[g(x) r(x)^j \prod_{\ell=1}^k X_{b_\ell}(x)]$.

1. *Joint Lebesgue density of the shifted array (even for singular $\mu$).* Conditional on $x$, $(\tilde{Y}_0, (\tilde{Y}_{\ell,i}))$ are independent translates of smooth densities $\psi$ on $\mathbb{T}$, so unconditionally $(\tilde{Y}_0, (\tilde{Y}_{\ell,i}), (U_{m,i}))$ is absolutely continuous with respect to **$(1 + (k+j)M_N)$-dimensional Lebesgue measure** with smooth trigonometric-polynomial density
   ~~~math
   f(t_0, (t_{\ell,i}), (u_{m,i}))
   = \sum_{|h_0|\le K}\sum_{|h_{\ell,i}|\le K}
     \widehat{\psi}(h_0)\!\left(\prod_{\ell,i}\widehat{\psi}(h_{\ell,i})\right)
     \widehat{\mu}\!\left(h_0 + \sum_{\ell,i} h_{\ell,i} b_\ell^i\right)
     e^{2\pi i(h_0 t_0 + \sum_{\ell,i} h_{\ell,i} t_{\ell,i})}
   = (\mu * \psi)(t_0) + \mathcal{R}(t_0, (t_{\ell,i})),
   ~~~
   where $(\mu * \psi)(t_0)$ sums all **pure zeroth-coordinate rows** ($h_{\ell,i} = 0$ for all $\ell, i \ge 1$, using $\widehat{\psi}(0) = 1$), and $\mathcal{R}$ sums all vectors with at least one $h_{\ell,i} \ne 0$.

2. *Last-occupied-time grouping and why small $\sigma > 0$ (e.g. $\sigma = 1/36$) requires no time cut.* Group the terms of $\mathcal{R}$ by their highest occupied positive time $d \in \{1, \dots, M_N\}$. Every index $i > d$ has $h_{\ell,i} = 0$, leaving at most $(2K+1)^{kd + 1}$ vectors at level $d$. Since $(b_1, \dots, b_k)$ is $\xi$-good, $|\widehat{\mu}(h_0 + \sum_{\ell,i} h_{\ell,i} b_\ell^i)| \le C e^{-\sigma\xi N d}$ at level $d$. Because $(kd + 1)\log(2K+1) = O_{k,B,\theta}(d\log N) = o(\sigma\xi N d)$ as $N \to \infty$ **for every $d \ge 1$ (including $d = 1$)** and every fixed $\sigma, \xi > 0$, we have for all large $N$
   ~~~math
   \|\mathcal{R}\|_{L^\infty(\mathbb{T}^{1+kM_N})}
   \le C \sum_{d=1}^{M_N} (2K+1)^{kd+1} e^{-\sigma\xi N d}
   \le 2C e^{-\frac{1}{2}\sigma\xi N} =: e^{-c_1 N}
   \qquad (c_1 = \tfrac{1}{2}\sigma\xi > 0). \tag{4}
   ~~~
   *Crucial rare-event volume step:* At small $\sigma$ (such as $\sigma = 1/36$, where $c_1 < \sigma L / 2 \ll kL$), $e^{-c_1 N}$ is **much larger** than $a_N^{k+j} \asymp e^{-(k+j)LN}$, so a global total-variation bound $\|\mathcal{R}\|_{L^1} \le \|\mathcal{R}\|_{L^\infty} \le e^{-c_1 N}$ would fail completely (§10 negative control 3). Instead, define the radius-$w$ upper and lower indicator envelopes $\mathcal{U}_w, \mathcal{L}_w : \mathbb{T}^{1+M_N} \to \{0,1\}$ and $g_w^\pm : \mathbb{T} \to \{0,1\}$ (recording whether some or every move of each coordinate within circular distance $w$ satisfies the event). Outside the bad-shift event $\mathcal{B}_{\mathrm{shift}} = \{\max(|S_0|, \max_{\ell,i}|S_{\ell,i}|) > w\}$ (whose probability is $O_k(N)e^{-\Omega(N\log N)} \ll N^{-B} a_N^{k+j}$), we have $g_w^-(\tilde{Y}_0)\prod_\ell \mathcal{L}_w(\tilde{Y}_0, \tilde{Y}_{\ell,\bullet})\prod_m \mathcal{L}_w(\tilde{Y}_0, U_{m,\bullet}) \le g(x)\prod_\ell X_{b_\ell}(x)\prod_m A_m \le g_w^+(\tilde{Y}_0)\prod_\ell \mathcal{U}_w(\tilde{Y}_0, \tilde{Y}_{\ell,\bullet})\prod_m \mathcal{U}_w(\tilde{Y}_0, U_{m,\bullet})$. By [GF-678 §4](../../phase94/FirstFailure/README.md), for **every** fixed $t_0 \in \mathbb{T}$ the $M_N$-dimensional Lebesgue volume of $\{y_\bullet : \mathcal{U}_w(t_0, y_\bullet) = 1\}$ is bounded by $C_* a_N$ (arcs enlarged by $2w = o(1/N)$ and one count of slack). By Fubini's theorem, the $(1+(k+j)M_N)$-dimensional **Lebesgue volume** of the product upper support $\mathcal{E}^+$ is at most $\int_0^1 (C_* a_N)^{k+j}\,dt_0 = (C_* a_N)^{k+j}$. Integrating $\mathcal{R}$ against Lebesgue measure over $\mathcal{E}^+$ (and $\mathcal{E}^-$) therefore costs at most
   ~~~math
   \|\mathcal{R}\|_{L^\infty} \cdot \mathrm{Leb}(\mathcal{E}^+)
   \le e^{-c_1 N} (C_* a_N)^{k+j} \ll N^{-B} a_N^{k+j}
   ~~~
   for **every** $\sigma > 0$, with no restriction on $\sigma$ and no discarded early samples.

3. *Coupling $(\mu * \psi)(t_0)$ back to $t_0 \sim \mu$ and singular boundary control.* Under the main-term density $(\mu * \psi)(t_0)\cdot 1$, represent $\tilde{Y}_0 = \{t_0 + S_0\}$ with $t_0 \sim \mu$ and $S_0 \sim \psi$ independent of i.i.d. uniform post-zero rows $V_{1,\bullet}, \dots, V_{k+j,\bullet}$. Whenever $|S_0| \le w$, radius-$w$ envelopes around $\{t_0 + S_0\}$ are bracketed by radius-$2w$ envelopes $g_{2w}^{\pm}(t_0)$ and $\mathcal{U}_{2w}(t_0, V_{r,\bullet}), \mathcal{L}_{2w}(t_0, V_{r,\bullet})$ around the unshifted model $(t_0, V_{r,\bullet})$. Write $u_{2w}(t_0) = \mathbb{E}_V[\mathcal{U}_{2w}(t_0, V_\bullet)]$ and $v_{2w}(t_0) = \mathbb{E}_V[\mathcal{L}_{2w}(t_0, V_\bullet)]$, so $0 \le v_{2w}(t_0) \le r(t_0) \le u_{2w}(t_0) \le C_* a_N$. Conditional independence of $V_{1,\bullet}, \dots, V_{k+j,\bullet}$ given $t_0$ telescopes the main-term bracket gap to
   ~~~math
   (C_* a_N)^{k+j}\int_{\mathbb{T}}\bigl(g_{2w}^+(t_0) - g_{2w}^-(t_0)\bigr)\,d\mu(t_0)
   + (k+j)(C_* a_N)^{k+j-1}\int_{\mathbb{T}}\bigl(u_{2w}(t_0) - v_{2w}(t_0)\bigr)\,d\mu(t_0).
   ~~~
   For $g = \mathbf{1}_I$, $g_{2w}^+ - g_{2w}^-$ is supported within distance $2w$ of the two endpoints of $I$, costing $O(w^\theta) = O(N^{-D_1\theta}) \ll N^{-B}$ by (1). For $\int (u_{2w} - v_{2w})\,d\mu$ at any horizon $n \in [N, M_N]$:
   - *Fixed arc $J = [u_J, v_J)$ or circle-cut wrap in star:* Ambiguity requires $\mathcal{U}_{2w} = 1$ together with some coordinate within $2w$ of $\{u_J, v_J\}$ (or $\{0\}$). If label zero ($t_0 \sim \mu$) lies in that $2w$-neighborhood, conditional on $t_0$ the remaining $n-1$ uniforms cost $O(n^\alpha e^{-nL})$ uniformly in $t_0$, and integrating $t_0$ over the $2w$-balls costs $O(w^\theta)$ by (1). If a free post-zero coordinate $V_i$ ($i \ge 1$) lies in that $2w$-neighborhood (Lebesgue probability $\le 8w$), the remaining $n-2$ uniforms cost $O(n^\alpha e^{-nL})$ uniformly in $(t_0, V_i)$, totaling $O(nw\cdot n^\alpha e^{-nL})$.
   - *Interior order-statistic band in star and extreme:* Away from wraps across $0$, moving every sample by $\le 2w$ moves each sorted coordinate by $\le 2w$, so star ambiguity forces $|D_n^\star - \epsilon| \le 2w$. Since $V_1, \dots, V_{n-1}$ have no ties almost surely, some labeled endpoint $y_i$ ($0 \le i < n$), rank $u \in \{1,\dots,n\}$, and orientation satisfies $|u/n - y_i - \epsilon| \le 2w$ (initial) or $|y_i - (u-1)/n - \epsilon| \le 2w$ (terminal). If $i = 0$, $t_0$ is confined to a deterministic interval of width $4w$ (costing $\mu$-mass $O(w^\theta)$ by (1)) while the $n-1$ free uniforms supply at least $u - 1$ hits in $[0,t_0]$ (or $n-u$ in $[t_0,1)$), costing $O(e^{-nI(\epsilon)})$ by Chernoff and local Lipschitz continuity of $I$. If $i \ge 1$, $V_i$ falls in an interval of width $4w$ (Lebesgue probability $4w$) and the remaining $n-2$ uniforms supply at least $u - 2$ hits, costing $O(w e^{-nI(\epsilon)})$ per $(i, u)$. For extreme discrepancy on $\mathbb{T}$, circular moves of $\le 2w$ change directed arc spans by $\le 4w$, so ambiguity requires two **distinct** sample labels $a \ne b$ and count $u \ge 2$ with directed length $\ell = (y_b - y_a)\bmod 1$ satisfying $|u/n - \ell - \epsilon| \le 4w$; because $a \ne b$, **at least one endpoint is a free uniform $V_m$ ($m \ge 1$)**, so conditioning on $t_0$ and the other endpoint makes $\ell$ exactly uniform on $[0,1)$ (probability $\le 8w$, paying $O(w)$ rather than $w^\theta$), and the remaining $n-3$ uniforms cost $O(e^{-nI(\epsilon)})$.

   Summing over $O(n^3)$ choices and $n \in [N, M_N]$ yields $\int (u_{2w} - v_{2w})\,d\mu \ll (N w^\theta + N^2 w) a_N \ll N^{-B} a_N$, proving (3). (Omitting $\tilde{Y}_0$ and $h_0$ at $k = 1, j = 0$ likewise gives $\mathbb{E}_\mu[X_{b,\mathrm{pos}}] = a_{N,\mathrm{pos}}(1 + O(N^{-B}))$ for Theorem 1(2).) ∎

*Exact finite-cell orbit mean.* Note also that for the instantaneous fixed test on $J = [u_J, v_J)$ with common endpoint denominator $D_2$, setting $m_b = D_2 b^{N-1}$ partitions $[0,1)$ into half-open cells $I_{b,\ell} = [\ell/m_b, (\ell+1)/m_b)$ on each of which $X_b(x) = X_b(\ell/m_b)$ is **identically constant**, so $\mathbb{E}_\mu[Z_H] = \sum_{b=2}^H \sum_{\ell : X_b(\ell/m_b) = 1} \mu(I_{b,\ell})$ holds exactly without assuming equal cell masses or digit independence under $\mu$ (verified on the $14{,}400$-cell continuum partition in §10).

---

## 5. Generic tuples, Vandermonde near-relation deletion, and factorial moments

Consider any search set $\mathcal{B} \subset [H N^{-A}, H N^A]$ of cardinality $M_0 \le e^{NL} N^{O(1)}$, with fixed $A > 0$, $\log H \asymp N$, and $B_0 := H N^{-A} \ge e^{\gamma N}$.

**Lemma 4 (Counting $\xi$-exceptional tuples on a polynomial shell).** *For fixed $k \ge 1$, the number of $\xi$-exceptional ordered **distinct** $k$-tuples $(b_1, \dots, b_k) \in \mathcal{B}^k$ is at most*

~~~math
M_0^{k-1} N^{O_k(1)}\bigl(1 + e^{\xi N}\bigr). \tag{5}
~~~

*Remark on Dispatch §E2's $P^\eta$ threshold and repeated base positions.* On $[H N^{-A}, H N^A]$, when $d \asymp N$ satisfies $(2d - 1)A\log N > \log H$, the largest occupied power $P = \max\{b_\ell^i : h_{\ell,i} \ne 0\} = b_a^{i_a}$ need not occur at the highest occupied time index $d$ (since $(H N^A)^{d-1}$ can exceed $(H N^{-A})^d$), **but** because some row $l_*$ is occupied at time $d$, we always have $B_0^d \le b_{l_*}^d \le P \le (B_0 N^{2A})^d$, whence $\log P = d\log H\,(1 + O(\frac{\log N}{N}))$. Thus requiring frequency $\ge P^\eta$ on $\log H \sim LN$ is asymptotically equivalent to (2) with $\xi = \eta L$, and replacing $e^{\xi N}$ by $H^\eta$ in (5) gives $H^{k-1+\eta} N^{O(1)}$ when $M_0 \le H N^{O(1)}$. Regarding **repeated base positions** ($b_\ell = b_{\ell'}$ for some $\ell \ne \ell'$): in $\mathcal{B}^k$ there are at most $\binom{k}{2} M_0^{k-1}$ non-distinct tuples in total, all of which are exceptional (since equal rows cancel identically), so the raw count bound (5) still holds on all of $\mathcal{B}^k$. **However**, on a tuple with only $m \le k-1$ distinct bases, $X_b^2 = X_b$ collapses $\prod_{\ell=1}^k X_{b_\ell}$ to an $m$-fold product of expectation $\Theta(a_N^m)$; at $m = k-1$ and $M_0 \asymp a_N^{-1}$, $\binom{k}{2} M_0^{k-1} \Theta(a_N^{k-1}) = \Theta(1)$ produces the nonvanishing Stirling diagonal terms in $Z^k = \sum_{m=1}^k S(k,m)(Z)_m$ (§10 Module 5 & negative control 6). One must therefore always expand raw powers into **distinct-tuple falling factorials $(Z)_m$** before bounding exceptional expectations!

**Proof of Lemma 4.** Separate $d = 1$ from $d \ge 2$ in (2):

- *First powers ($d = 1$):* Only $h_0, h_{1,1}, \dots, h_{k,1} \in [-K, K]$ are occupied, giving at most $(2K+1)^{k+1} = N^{O_k(1)}$ nonzero coefficient vectors. For each vector pick $a$ with $h_{a,1} \ne 0$ and freeze the $k-1$ bases $(b_\ell)_{\ell \ne a}$ in $\mathcal{B}$ ($M_0^{k-1}$ choices). Inequality (2) confines the integer $h_{a,1} b_a$ to an interval of length $2e^{\xi N}$, permitting at most $1 + 2e^{\xi N}/|h_{a,1}| \le 1 + 2e^{\xi N}$ choices of $b_a$.
- *Higher times ($d \ge 2$):* Let $P = \max\{b_\ell^i : h_{\ell,i} \ne 0\} = b_a^{i_a}$ be a largest occupied power (breaking ties arbitrarily), and record the leader index $a$, each row's highest occupied exponent $i_\ell \in [0, M_N]$ ($i_\ell = 0$ if row $\ell$ is empty), and each nonempty row's top coefficient $h_{\ell, i_\ell} \in [-K, K]\setminus\{0\}$. There are $O_k((2N)^k (2K)^k) = N^{O_k(1)}$ such top patterns, with **no enumeration of lower coefficients**. Since some row has top exponent $d \ge 2$ and $\xi < \gamma/2$, $P \ge B_0^d$ implies $P / B_0 \ge B_0^{d-1} \ge B_0^{d/2} \ge e^{(\gamma/2)Nd} > e^{\xi N d}$. In every nonempty row $\ell$ (including $\ell = a$), lower positive terms sum in modulus to at most $K\frac{b_\ell^{i_\ell} - b_\ell}{b_\ell - 1} \le \frac{2K}{B_0} P$, while $|h_0| \le K \le K\frac{P}{B_0}$. Freezing $(b_\ell)_{\ell \ne a} \in \mathcal{B}^{k-1}$ fixes $S := -\sum_{\ell \ne a} h_{\ell, i_\ell} b_\ell^{i_\ell}$, and the triangle inequality gives
  ~~~math
  \bigl|h_{a, i_a} b_a^{i_a} - S\bigr| < e^{\xi N d} + K + \frac{2kK}{B_0} P \le \frac{(2k+2)K}{B_0} P = \theta_N b_a^{i_a},
  \qquad \theta_N := \frac{(2k+2)K}{B_0}.
  ~~~
  For large $N$, $\theta_N < 1/3$, forcing $S$ to match the sign of $h_{a, i_a}$ and confining $b_a$ to an interval $[u, u((1+\theta_N)/(1-\theta_N))^{1/i_a}] \subset [B_0, B_0 N^{2A}]$ of relative width $\le 4\theta_N / i_a$, hence of **polynomial absolute width** $\le B_0 N^{2A} \cdot \frac{4(2k+2)K}{i_a B_0} = \frac{4(2k+2)K N^{2A}}{i_a} = N^{O_k(1)}$. Summing over $(b_\ell)_{\ell \ne a}$ and top patterns contributes $M_0^{k-1} N^{O_k(1)}$, proving (5). ∎

**Lemma 5 (Near-relation Vandermonde deletion and coarse uniform bound).** *Uniformly for **every** distinct $k$-tuple $(b_1, \dots, b_k) \in [H N^{-A}, H N^A]^k$ (including $\xi$-exceptional tuples),*

~~~math
\mathbb{E}_\mu\!\left[\prod_{\ell=1}^k X_{b_\ell}\right] \le \exp\bigl(-kNL + o(N)\bigr). \tag{6}
~~~

**Proof.** Fix $0 < \rho < L$ arbitrarily close to $L$ and choose fixed-grid positive trigonometric majorants $Q_A$ of **fixed** degree $K_0 \ge 1$, mean $< e^{-\rho}$, and $L^1$-coefficient sum $\le C_0$ as in §3, leaving positive excess slack after rounding. Discard early times $0 \le i < s := \lceil\sqrt{N}\rceil$ in every row, and set the near-relation cutoff

~~~math
T = e^{\gamma N s / 2} = \exp\bigl(\tfrac{1}{2}\gamma N\lceil\sqrt{N}\rceil\bigr).
~~~

We construct a deleted set $\mathcal{D} \subset \{1,\dots,k\} \times \{s, \dots, M_N\}$ of size $|\mathcal{D}| = o(N)$ such that every nonzero combination $\sum_{(\ell,j) \notin \mathcal{D}} h_{\ell,j} b_\ell^j$ with $|h_{\ell,j}| \le K_0$ has modulus $\ge T$.

Consider any nonzero coefficient array $(h_{\ell,j})_{1\le\ell\le k, s\le j\le M_N}$ in $[-K_0, K_0]$ satisfying $|\sum_{\ell,j} h_{\ell,j} b_\ell^j| < T$. Let $P = \max\{b_\ell^j : h_{\ell,j} \ne 0\} = b_a^i$ be a largest occupied power (with $i \ge s$ and $|h_{a,i}| \ge 1$), and set $D_3 = k^2 + 2$. Retain only powers in the window $[P H^{-D_3}, P]$:

1. *First remaining power and discarded tail:* Because $i \ge s$ and $b_a \ge B_0 \ge e^{\gamma N}$, the leader satisfies $P \ge e^{\gamma N s}$, so $T / P \le e^{-\gamma N s/2} = e^{-\frac{1}{2}\gamma N\lceil\sqrt{N}\rceil} \le H^{-D_3}$ for all large $N$ (since $\log H \asymp N \ll N^{3/2}$). All powers below $P H^{-D_3}$ sum in modulus to at most $2kN K_0 P H^{-D_3}$.
2. *Nonidentical shell offsets and window width:* In any row $\ell$ active in $[P H^{-D_3}, P]$, its largest kept exponent $i + d_\ell$ satisfies $(i + d_\ell)(\log H - A\log N) \le i(\log H + A\log N)$ and $(i + d_\ell)(\log H + A\log N) \ge i(\log H - A\log N) - D_3\log H$, whence $|d_\ell| = O(1 + \log N)$. Moreover, within row $\ell$ the kept exponents span at most $\frac{D_3\log H}{\log H - A\log N} < 2D_3$ steps for large $N$.
3. *Signed leading terms and determinant losses:* Record the pattern $\pi = \bigl(a, S, (d_\ell)_{\ell \in S}, (h_{\ell, i+d_\ell-u})_{\ell \in S, 0\le u\le 2D_3}\bigr)$, where $S \ni a$ is the set of $m \le k$ rows active in $[P H^{-D_3}, P]$ and coefficients outside the kept set are zero-padded. There are at most $O_{k,K_0}((\log N)^{k-1})$ patterns. Dividing the near-relation by $P = b_a^i$ yields
   ~~~math
   \left|\sum_{\ell \in S} c_\ell z_\ell^i\right| \le (2kN K_0 + 1) H^{-D_3},
   \qquad z_\ell = \frac{b_\ell}{b_a} \in [N^{-2A}, N^{2A}],
   \qquad c_\ell = b_\ell^{d_\ell}\sum_{u=0}^{2D_3} h_{\ell, i+d_\ell-u} b_\ell^{-u}.
   ~~~
   Crucially, for the leader row $\ell = a$ we have $d_a = 0$ and $|h_{a,i}| \ge 1$, so $|c_a| \ge 1 - \frac{K_0}{b_a - 1} \ge \frac{1}{2}$ for large $N$ regardless of how large $|c_\ell|$ ($\ell \ne a$) may be! Partition $[s, M_N]$ into $O(\sqrt{N})$ blocks of length $\lceil\sqrt{N}\rceil$. If pattern $\pi$ occurs at $m$ distinct leader indices $i_1 < \dots < i_m$ in one block, put $n_r = i_r - i_1 \in [0, \lceil\sqrt{N}\rceil]$ and unknowns $x_\ell = c_\ell z_\ell^{i_1}$ (note $z_a = 1 \implies x_a = c_a$). Each entry of the $m \times m$ matrix $M = (z_\ell^{n_r})$ is at most $N^{2A\lceil\sqrt{N}\rceil} = e^{o(N)}$, so its $(m-1)\times(m-1)$ cofactors are $e^{o(N)}$. By the generalized Vandermonde lower bound ([GF-690 eq. (6)](../../phase95/Fluctuations/README.md)) with node floor $\delta = N^{-2A}$ and pairwise spacing $|z_\ell - z_{\ell'}| = |b_\ell - b_{\ell'}|/b_a \ge (H N^A)^{-1}$,
   ~~~math
   |\det M| \ge c_m N^{-2Am\lceil\sqrt{N}\rceil}\prod_{\substack{\ell < \ell' \\ \ell,\ell' \in S}} |z_\ell - z_{\ell'}|
   \ge e^{-o(N)} H^{-m(m-1)/2}.
   ~~~
   Cramer's rule for $x_a = c_a$ (which does **not** involve $c_\ell$ for $\ell \ne a$) forces $|c_a| \le e^{o(N)} H^{-D_3 + m(m-1)/2} \le e^{o(N)} H^{-2} = o(1)$, contradicting $|c_a| \ge 1/2$.

Thus each pattern and block admits at most $m - 1 < k$ leader positions $i$; placing all such pairs $(a, i)$ into $\mathcal{D}$ deletes $|\mathcal{D}| = O_{k,K_0}(\sqrt{N}(\log N)^{k-1}) = o(N)$ positions. Any near-relation on the remaining positions extends by zeros on $\mathcal{D}$ to an array whose leader $(a, i) \notin \mathcal{D}$ would have been deleted — impossible. Absorbing the $k s + |\mathcal{D}| = o(N)$ omitted samples into the rounding slack, the product of retained majorants exceeds $1$ on joint failure and integrates under $\mu$ to at most $e^{-k\rho N + o(N)} + C C_0^{2kN} T^{-\sigma}$. Because $T^{-\sigma} = \exp(-\frac{1}{2}\sigma\gamma N\lceil\sqrt{N}\rceil)$ beats $C_0^{2kN}$ superexponentially for **every** $\sigma > 0$, summing over the finite grid and $(1 + s_N)^k = (\log N)^{O_k(1)}$ persistent horizons and sending $\rho \uparrow L$ establishes (6). ∎

*Proof of Theorem 1(1)–(3).* Fix $0 < \xi < \min(\gamma/2, L)$. On any subset of distinct $k$-tuples in $\mathcal{B} \subset [H N^{-A}, H N^A]$ with $M_0 \le e^{NL} N^{O(1)}$ and $\log H \asymp N$, Lemma 4 and Lemma 5 bound the summed absolute error of replacing $\mathbb{E}_\mu[g(x) r(x)^j \prod_{\ell=1}^k X_{b_\ell}]$ by $\int g r^{k+j}\,d\mu$ on $\xi$-exceptional tuples, divided by $a_N^j$, by $M_0^{k-1} N^{O(1)}(1 + e^{\xi N})\bigl(e^{-kNL + o(N)} + a_N^k\bigr) \le e^{-(L - \xi)N + o(N)}$, while Proposition 3 bounds the sum over $\xi$-good tuples (divided by $a_N^j$) by $M_0^k a_N^k O(N^{-B}) = N^{O(1) - B}$, smaller than any prescribed $N^{-P_0}$ by taking $B$ large.

Discard the first $\lfloor h_N / N^4\rfloor$ ranks (hit probability $O(N^{-4}) + O(e^{-\gamma N})$ by Lemma 2 and Proposition 3 at $k = 1$) and truncate persistence at $N + s_N$. Through rank $\lfloor z/a_N\rfloor$, the remaining $M_0 = z/a_N + O(h_N/N^4 + 1)$ bases lie in $[H N^{-4}, H N^4]$ with $H = h_N$ for natural order, progressions, and primes (by Chebyshev's bounds $p_m \asymp m\log m$), and $H = h_N^d$ for $d$-th powers. For the truncated retained count $Z$, every fixed falling factorial satisfies

~~~math
\mathbb{E}_\mu\bigl[g(x)(Z)_k\bigr]
= (M_0)_k \int_{\mathbb{T}} g(t) r(t)^k\,d\mu(t) + o(1)
\longrightarrow z^k \int_{\mathbb{T}} g(t) W(t)^k\,d\mu(t)
~~~

by $\|(r/a_N) - W\|_{L^k(\mu)} \to 0$ (§2). Alternating Bonferroni inequalities for $\{Z = \ell\}$ at arbitrary even/odd truncation orders $K'$ bound $\mathbb{E}_\mu[g(x)\mathbf{1}_{\{Z = \ell\}}]$ on either side (for $g = \mathbf{1}_I \ge 0$) by $\sum_{k=0}^{K'} \frac{(-1)^k}{\ell! k!}\mathbb{E}_\mu[g(x)(Z)_{\ell+k}]$, whose $N \to \infty$ limit converges absolutely as $K' \to \infty$ since $0 \le W \le C_1$ is bounded. Restoring the omitted ranks and persistent tail changes the event $\{Z_N(z) = \ell\}$ (and $\{a_N F > z\}$) with probability $o(1)$, upgrading to all $g \in \mathcal{G}_\mu$ by §2 and yielding Theorem 1(1)–(3). ∎

---

## 6. Arbitrary predetermined injective orders

For Theorem 1(4) no upper ceiling on base magnitude holds (e.g. $b_m = 2^m$ or $b_m = 2^{2^m}$), so Lemma 5's single-shell Vandermonde determinant does not apply. Instead, Proposition 3 already holds without any upper base cap, and we combine an unbounded-scale oriented partner count with a two-row strict exponential gain.

**Lemma 6 (Unbounded-scale near-pair count and strict pair gain).** *Let $\mathcal{B}_0$ be any finite set of $M_0$ distinct integers $b \ge e^{\gamma N}$, and work at instantaneous horizon $N$.*

1. *The number of $\xi$-exceptional ordered distinct pairs $(b,c) \in \mathcal{B}_0^2$ satisfying (2) is at most $2 M_0 N^{O(1)}(1 + e^{\xi N})$.*
2. *There exists $\eta > 0$ (depending only on the test and $\epsilon$, **independent of $\xi$**) such that uniformly for **every** distinct pair $b > c \ge e^{\gamma N}$, $\mathbb{E}_\mu[X_b X_c] = O(e^{-(L+\eta)N})$.*

**Proof.** *Claim (1):* Orient $b > c \ge e^{\gamma N}$. Because a single row $\ge e^{\gamma N}$ is never $\xi$-exceptional, any near-relation (2) occupies both rows at positive times with top indices $1 \le i, j < N$, top magnitudes $1 \le u, v \le K$, and highest index $d = \max(i,j)$.
- If $d = 1$ ($i = j = 1$), opposite top signs give $|vc - ub| < K + e^{\xi N}$; at **fixed larger base $b$** and fixed $u, v \in [1, K]$, at most $1 + 2K + 2e^{\xi N}$ integers $c < b$ qualify, totaling $\le M_0 K^2(1 + 2K + 2e^{\xi N})$ pairs.
- If $d = \max(i,j) \ge 2$, then $\max(b^i, c^j) \ge c^{\max(i,j)} = c^d$ (since $b > c$), whence $\max(b^i, c^j)/c \ge c^{d-1} \ge c^{d/2} \ge e^{(\gamma/2)Nd} > e^{\xi N d}$. Lower positive terms sum to at most $\frac{K}{c-1}(b^i + c^j)$ and $|h_0| \le K \le \frac{K}{c}\max(b^i, c^j)$, so opposite top signs hold and $X = ub^i, Y = vc^j$ satisfy $|X - Y| \le \theta'(X + Y)$ with $\theta' = \frac{3K}{c-1} < 1/3$. Writing $z = (ub^i/v)^{1/j}$, $R = \max(X,Y)/\min(X,Y) \le 1 + 4\theta'$, and $D = \max(z,c)/\min(z,c)$ ($D^j = R$), Bernoulli's inequality $D^j - 1 \ge j(D - 1)$ ([GF-684 §4 eq. (7)](../../phase95/Index/README.md)) gives
  ~~~math
  j|z - c| = j\min(z,c)(D - 1) \le c(R - 1) \le 4\theta' c = \frac{12Kc}{c - 1} \le 24K.
  ~~~
  Thus at fixed $(b, i, j, u, v)$ at most $1 + \lfloor 48K/j\rfloor$ smaller partners $c < b$ exist — **purely polynomial** $M_0 N^2 K^2(1 + 48K)$, with no $e^{\xi N}$ loss at $d \ge 2$!

*Claim (2):* For any arc length $v \in [0,1]$, put $f_v(t) = t(v+\epsilon) - \log(1 - v + v e^t)$. Concavity ($f_v(0) = 0$) gives $f_v(t/2) \ge \frac{1}{2} f_v(t)$, with strict concavity at the interior optimizer where $\sup_{t>0} f_v(t) \ge L$ (and $\sup_t f_v(t) > L$ away from $p_*$, including infeasible lengths). Compactness yields finitely many tilts, a slightly reduced displacement, a fixed fine rounding grid, and positive polynomial majorants of common fixed degree $K_0$ and coefficient sum $\le C_0$ for both full tilt $t(v)$ and half tilt $t(v)/2$ such that $\frac{3}{10} f_v(t(v)) + \frac{2}{5} f_v(t(v)/2) > \frac{L}{2} + 2\eta_0$ uniformly across all grid arcs. Drop early indices $0 \le i < s = \lceil\sqrt{N}\rceil$, set $T = e^{\gamma N s/2}$, and match $(i, j) \in \{s, \dots, N-1\}^2$ whenever $|i\log b - j\log c| \le D_4 := \log(4K_0 + 4)$. Because $\log c \ge \gamma N > 2D_4$, this is a bipartite matching. Fix any pair of witnessing grid arcs $(A_1, v_1, t_1)$ for row $b$ and $(A_2, v_2, t_2)$ for row $c$ (allowing $A_1 \ne A_2$ and $t_1 \ne t_2$):

- *At most $\frac{3}{5}N$ matched pairs ($\lambda = M_{\mathrm{match}}/N \le 3/5$):* Form $\mathrm{Prod}_1$ using full tilt $(A_1, t_1)$ on row $b$'s matched indices, $1$ on row $c$'s matched indices, and half tilts $(A_1, t_1/2), (A_2, t_2/2)$ on all unmatched retained indices of both rows; form $\mathrm{Prod}_2$ symmetrically with full tilt $(A_2, t_2)$ on row $c$'s matched indices. Pointwise on joint failure, $\sqrt{\mathrm{Prod}_1\cdot\mathrm{Prod}_2}$ exceeds $1$. Within either product, every pair of active powers has log gap $> D_4$, so any nonzero combination with largest active power $P_* \ge c^s = e^{\gamma N s}$ has modulus $\ge \bigl(1 - \frac{K_0}{4K_0+3}\bigr)P_* > \frac{3}{4} e^{\gamma N s} > T$. Hence $\mathbb{E}_\mu[\mathrm{Prod}_r]$ equals its product of constant terms up to $C C_0^{2N} T^{-\sigma} = e^{-\Omega(N^{3/2})}$, and Cauchy–Schwarz gives total decay rate per $N$ (up to small rounding slack and $o(1)$)
  ~~~math
  \left[\frac{\lambda}{2} f_{v_1}(t_1) + (1 - \lambda) f_{v_1}(t_1/2)\right]
  + \left[\frac{\lambda}{2} f_{v_2}(t_2) + (1 - \lambda) f_{v_2}(t_2/2)\right]
  \ge 2\left(\frac{L}{2} + \eta_0\right) = L + 2\eta_0,
  ~~~
  since each bracket is nonincreasing in $\lambda$ and minimized at $\lambda = 3/5$.
- *More than $\frac{3}{5}N$ matched pairs:* Pigeonhole forces two consecutive row-$c$ indices $j, j+1$ to match row-$b$ indices $i, i'$, whence $|(i' - i)\log b - \log c| \le 2D_4$; since $\log b > \log c \ge \gamma N > 2D_4$, necessarily $i' - i = 1$ and $0 < \log(b/c) \le 2D_4$. Now take fresh full-tilt majorants of rate $\rho \in (L/2, L)$ and fixed degree $K_1$. Any nonzero combination on $\{s, \dots, N-1\}$ of modulus $< T$ occupies both rows with top indices $i, j$ and top magnitudes $u, v \in [1, K_1]$ satisfying $|(i - j)\log b + j\log(b/c) + \log(u/v)| \le \frac{12 K_1}{c - 1}$. Because $j\log(b/c) \le 2D_4 N$ and $\log b \ge \gamma N$, only $O(1)$ differences $i - j$ occur, and at fixed $(i - j, u, v)$ the spacing $\log(b/c) \ge \log(1 + 1/c) \ge \frac{1}{2c}$ permits only $O(K_1)$ indices $j$. Deleting those $O(1)$ leader indices $i$ from row $b$ eliminates all sums $< T$ and yields $\mathbb{E}_\mu[\mathrm{Prod}] \le e^{-2\rho N + o(N)} + C C_1^{2N} T^{-\sigma} = O(e^{-(L+\eta)N})$ after unioning over finitely many grid arc pairs. ∎

*Proof of Theorem 1(4).* Choose $0 < \xi < \min(\gamma/2, L, \eta)$ in (2). For any $M_0$ instantaneous indicators $Z = \sum_{b \in \mathcal{B}_0} X_b$ with $b \ge e^{\gamma N}$, expanding $\mathbb{E}_\mu[(Z - M_0 r(x))^2]$ using Proposition 3 (with $k=2, j=0$ on good pairs and $k=1, j=1$ on the cross term $-2M_0\mathbb{E}_\mu[Z r(x)]$, choosing $B = 6$) and Lemma 6 on $\xi$-exceptional pairs ($2M_0 N^{O(1)}(1+e^{\xi N})(e^{-(L+\eta)N} + a_N^2) = o(M_0 a_N N^{-5})$) yields

~~~math
\mathbb{E}_\mu\bigl[(Z - M_0 r(x))^2\bigr] \ll M_0 a_N + N^{-5}(M_0 a_N)^2.
~~~

Among the first $\lfloor t h_N\rfloor$ entries ($1 \le t \le N^A$) of any injective list, at most $e^{\gamma N}$ bases lie below $e^{\gamma N}$, leaving $M_0 \asymp t h_N$. Because $r(x) \ge c a_N$, $Z = 0$ forces $|Z - M_0 r(x)| \ge c M_0 a_N$, so $\Pr_\mu(R_{\mathrm{pers}} > t h_N) \le \Pr_\mu(R_{\mathrm{inst}} > t h_N) \le \Pr_\mu(Z = 0) \ll t^{-1} + N^{-5}$. Conversely, among the first $\lfloor h_N/t\rfloor$ entries, bases $< e^{\gamma N}$ cost $O(e^{-\gamma N})$ persistently by Lemma 2(1) and the remaining $\le h_N/t$ bases each cost $O(a_N) = O(h_N^{-1})$ persistently by Lemma 2(2) and Proposition 3 ($k=1$), giving $\Pr_\mu(R_{\mathrm{pers}} \le h_N/t) \ll t^{-1} + e^{-\gamma N}$. Setting $t = N^{1+\zeta}$ and applying Borel–Cantelli gives the almost-sure window. ∎

---

## 7. Marked fourth central moment and prime winners

We reconstruct the marked fourth-moment proof completely for both Lebesgue measure ([GF-690 §7](../../phase95/Fluctuations/README.md)) and polynomial Fourier decay, making explicit why a fourth central moment is required and why the exceptional-tuple denominator stays bounded away from zero.

**Proof of Theorem 1(5).** Write $h = h_N$. Restrict natural-order candidates to the window $\mathcal{W} = [\lceil h/N^4\rceil, \lfloor N^2 h\rfloor]$ and truncate persistence at $N + s_N$ with $B$ large so the omitted persistent tail across $\mathcal{W}$ has union bound $O(N^{-4})$. Earlier failures ($b < h/N^4$) have probability $O(N^{-4}) + O(e^{-\gamma N})$ by Lemma 2 and Proposition 3 ($k=1$); no failure through $N^2 h$ has probability $O(N^{-2})$ by Theorem 1(4) at $t = N^2$. For $b \in \mathcal{W}$, let $\mathcal{W}_b = \{c \in \mathcal{W} : c < b\}$, $m_b = |\mathcal{W}_b| = b - \lceil h/N^4\rceil$, and $Z_b = \sum_{c \in \mathcal{W}_b} X_c$. Notice **every** integer $c \in \mathcal{W}_b$ (marked or unmarked) enters $Z_b$: for a mark set $\mathcal{M} \subset \mathbb{Z}_{\ge 2}$, the marked winner probability in $\mathcal{W}$ is $\sum_{b \in \mathcal{M}\cap\mathcal{W}} \mathbb{E}_\mu[X_b \mathbf{1}_{\{Z_b = 0\}}]$.

1. *Central window $b \le T_0 h$ ($T_0 \ge 2$ fixed):* For each fixed inclusion-exclusion order $k \ge 0$, every distinct $(k+1)$-tuple $(b, c_1, \dots, c_k)$ with $b \in \mathcal{M}\cap[\lceil h/N^4\rceil, T_0 h]$ and $c_u \in \mathcal{W}_b$ lies in the single shell $[h N^{-4}, h N^2]$, so §5's summed absolute error gives
   ~~~math
   \sum_{\substack{b \in \mathcal{M}\cap\mathcal{W} \\ b \le T_0 h}} \frac{\mathbb{E}_\mu[X_b (Z_b)_k]}{k!}
   = \sum_{\substack{b \in \mathcal{M}\cap\mathcal{W} \\ b \le T_0 h}} \binom{m_b}{k}\int_{\mathbb{T}} r(t)^{k+1}\,d\mu(t) + O(N^{-P_0})
   ~~~
   for any fixed $P_0 > 0$. The model order-$k$ term is at most $C_1 a_N \cdot \#(\mathcal{M}\cap[2, T_0 h]) \cdot \frac{(C_1 T_0)^k}{k!}$, where $\#(\mathcal{M}\cap[2, T_0 h])$ is $O_{T_0}(h/N)$ for primes (by Chebyshev) and $O_{T_0}(h)$ for a residue class. Sending $N \to \infty$ first and then $k \to \infty$ in even/odd Bonferroni bounds replaces the central-window sum by $\sum_{b \in \mathcal{M}\cap\mathcal{W}, b\le T_0 h}\int r(t)(1 - r(t))^{m_b}\,d\mu(t)$ up to $o(1/N)$ for primes and $o(1)$ for residues, and $(1 - r)^{m_b} = e^{-b r}(1 + O_{T_0}(N^{-4} + 1/h))$ since $m_b = b + O(h/N^4 + 1)$ and $r \asymp 1/h$.

2. *Late tail $T_0 h < b \le N^2 h$ via the marked fourth central moment:* (A second central moment $\mathbb{E}_\mu[X_b(Z_b - m_b r(x))^2]/(m_b a_N)^2 \ll a_N/(b a_N)$ would cost $O(1/N)$ on **every** dyadic block $[sh, 2sh)$, diverging as $O(\frac{\log N}{N})$ across $s \le N^2$!) Because $r(x) \ge c a_N$, on $\{Z_b = 0\}$ we have $(Z_b - m_b r(x))^4 \ge (c m_b a_N)^4$, so
   ~~~math
   \sum_{\substack{b \in \mathcal{M}\cap\mathcal{W} \\ T_0 h < b \le N^2 h}} \mathbb{E}_\mu\bigl[X_b \mathbf{1}_{\{Z_b = 0\}}\bigr]
   \le c^{-4} \sum_{\substack{b \in \mathcal{M}\cap\mathcal{W} \\ T_0 h < b \le N^2 h}} \frac{\mathbb{E}_\mu\bigl[X_b (Z_b - m_b r(x))^4\bigr]}{(m_b a_N)^4}. \tag{7}
   ~~~
   Expand $(Z_b - m_b r(x))^4 = \sum_{j=0}^4 \binom{4}{j}(-1)^j m_b^j r(x)^j Z_b^{4-j}$ and substitute the exact Stirling falling-factorial decomposition $Z_b^q = \sum_{p=0}^q S(q,p)(Z_b)_p$ ($0 \le q \le 4$; e.g. $Z_b^4 = (Z_b)_4 + 6(Z_b)_3 + 7(Z_b)_2 + (Z_b)_1$, removing all repeated-base diagonals). Since $b > c$ for all $c \in \mathcal{W}_b$, $X_b(Z_b)_p$ sums over **distinct** $(p+1)$-tuples $(b, c_1, \dots, c_p) \in [h N^{-4}, h N^2]^{p+1}$ ($1 \le p + 1 \le 5$ actual rows, $0 \le j \le 4$ auxiliary rows), each weighted by $O(1) m_b^j / (m_b a_N)^4 = O(1) / (m_b^{4-j} a_N^4)$.
   - *Why exceptional tuples do not blow up:* On $b > T_0 h$ ($T_0 \ge 2$), **$m_b \ge h \asymp a_N^{-1}$**, so $m_b a_N \ge c_0 > 0$ is bounded away from zero! Hence the weight has modulus $\frac{O(1)}{(m_b a_N)^{4-j} a_N^j} \le C' a_N^{-j}$ (not $a_N^{-4}$). Multiplying all $\le (N^2 h)^p N^{O(1)}(1 + e^{\xi N}) = a_N^{-p} e^{\xi N + o(N)}$ $\xi$-exceptional distinct $(p+1)$-tuples in $[h N^{-4}, h N^2]$ by weight $C' a_N^{-j}$ and by $C_1^j a_N^j(e^{-(p+1)NL + o(N)} + a_N^{p+1})$ (Lemma 5) yields $O(e^{-(L-\xi)N + o(N)}) \ll N^{-4}$.
   - *Good tuples and conditional binomial fourth moment:* On good tuples, Proposition 3 gives per-tuple error $O(N^{-B} a_N^{p+1+j})$; summing over $m_b^p$ tuples at fixed $b$ multiplies by $\frac{m_b^p}{m_b^{4-j} a_N^4} N^{-B} a_N^{p+1+j} = N^{-B} a_N (m_b a_N)^{p+j-4} \le O(N^{-B} a_N)$ (since $p + j \le 4$ and $m_b a_N \ge c_0$), which summed over $b \le N^2 h$ is $O(N^{2-B}) \le O(N^{-4})$ for $B \ge 6$. After replacement by the conditional independent model given $t \sim \mu$, $X_b$ has conditional mean $r(t)$ independently of $U \sim \mathrm{Bin}(m_b, r(t))$ (mean $u = m_b r(t) \asymp b a_N \ge c' T_0$). Because $\mathbb{E}[(U - u)^4] = u(1-r)(1-3r(1-r)) + 3m_b(m_b-1)r^2(1-r)^2 \le u + 3u^2$, the model summand at $b$ is $\le \frac{r(t)(u + 3u^2)}{(m_b a_N)^4} \ll \frac{a_N}{(b a_N)^2}$.

   On each dyadic block $[sh, 2sh)$ ($s = 2^r T_0$), $\sum_{b \in \mathcal{M}\cap[sh,2sh)} \frac{a_N}{(b a_N)^2}$ is $O(\frac{1}{Ns})$ for primes (by Chebyshev) and $O(\frac{1}{s})$ for residues, summing geometrically over $r \ge 0$ to $O(\frac{1}{NT_0})$ and $O(\frac{1}{T_0})$. Sending $T_0 \to \infty$ gives
   ~~~math
   \Pr_\mu(F \in \mathcal{M})
   = \sum_{\substack{b \ge 2 \\ b \in \mathcal{M}}} \int_{\mathbb{T}} r(t) e^{-b r(t)}\,d\mu(t)
   + \begin{cases}
   o(1/N) & (\mathcal{M} \text{ primes or primes in a fixed class}), \\
   o(1) & (\mathcal{M} \text{ a fixed residue class } d \bmod m).
   \end{cases} \tag{8}
   ~~~

3. *Evaluating (8) and natural-order specificity:* For $\mathcal{M} = \{b \equiv d \bmod m\}$, the geometric series has step $m$ and $r(t) = O(1/h) \to 0$ uniformly, giving $\frac{r(t) e^{-b_0 r(t)}}{1 - e^{-m r(t)}} \to \frac{1}{m}$ uniformly in $t$. For $\mathcal{M} = \mathbb{P}$, Chebyshev's two-sided count $\pi(X) \asymp X/\log X$ on $[h, 2h]$ and $c/h \le r(t) \le C_1/h$ give $\Pr_\mu(F \in \mathbb{P}) = \Theta(1/N)$ elementarily. Assuming $\pi(X) \sim X/\log X$ (**External input**), the scaled prime measures $\frac{\log h}{h}\sum_{p \in \mathbb{P}} \delta_{p/h}$ converge vaguely on intervals of $(0,\infty)$ to Lebesgue measure $ds$; since $u(t) := h r(t) \in [c, C_1]$ makes $s \mapsto u(t)e^{-u(t)s}$ uniformly Lipschitz on compact subsets of $(0,\infty)$ with $\int_0^\infty u(t)e^{-u(t)s}\,ds = 1$ **identically for every $t$**, step approximation on $[\delta, T_0]$ plus Chebyshev $O(\delta)$ below $\delta h$ and exponential tail $O(1/T_0)$ above $T_0 h$ yields $(\log h)\Pr_\mu(F \in \mathbb{P}) \to \int_{\mathbb{T}} 1\,d\mu(t) = 1$, hence $\Pr_\mu(F \in \mathbb{P}) \sim \frac{1}{\log h} \sim \frac{1}{NL}$ universally! Replacing $\pi(X)$ by $\pi(X; m, d) \sim \frac{X}{\varphi(m)\log X}$ (**External input** for $\gcd(d,m) = 1$) gives $\frac{1}{\varphi(m)NL}$, while $\gcd(d,m) > 1$ admits only prime divisors of $m$, costing $e^{-\Omega(N)}$ by Lemma 2(1).

   *Natural order vs. arbitrary orders:* Unlike the $O_{\Pr_\mu}(1)$ log-rank window of §6, the $\Theta(1/N)$ prime-winner law is **not** invariant under arbitrary predetermined permutations: placing all primes $\le N h$ in the first $\pi(N h) \asymp h/L$ trials or after $\lfloor N^2 h\rfloor$ composite trials in $[h, 2N^2 h]$ drives $\Pr_\mu(b_R \in \mathbb{P})$ to $\Theta(1)$ or $O(N^{-2})$ respectively. Likewise, a prime-restricted search (§5) tests **no** composites and always terminates at a prime around rank $h_N$ (base $\asymp NL h_N$), whereas the unrestricted natural-order formula (8) requires every earlier composite and prime to pass. ∎

---

## 8. Universal-class barriers, rejected shortcuts, and E0 audit

### Why prefactor transfer fails in the universal $\exp(-A\sqrt{\log H})$ class

Every polynomial Fourier-decay law belongs to the universal subexponential class $\mathcal{U}_{\sqrt{\log}}$ defined by $\forall A > 0,\ \exists H_A : \sup_{|h|\ge H}|\widehat{\mu}(h)| \le \exp(-A\sqrt{\log H})$ for $H \ge H_A$, where the leading exponential rate $(\log R)/N \to I(\epsilon)$ holds ([GF-674](../../phase94/Fourier/Lower/README.md), [GF-684](../../phase95/Index/README.md)). At the fluctuation / prefactor scale of Theorem 1, **two distinct barriers** separate polynomial decay from $\mathcal{U}_{\sqrt{\log}}$:

1. **Main-shell polynomial-bandwidth barrier (top time $d = N$).** Write $T(H) = \sup_{|h|\ge H}|\widehat{\mu}(h)|$. In [GF-674 Upper](../../phase94/Fourier/Upper/README.md), leading-rate upper bounds could use a **fixed-degree** taper ($K = O(1)$) and discard a positive fraction $s = \lfloor\delta N\rfloor$ of samples, giving $(2K+1)^N = e^{O_K(N)}$ rows that $e^{-A\sqrt{\delta\lambda}N}$ beat by choosing $A$ large after $K$. At the prefactor scale $a_N(1 + o(1))$, discarding $\delta N$ samples alters the exponential rate from $L$ to $(1-\delta)L$, and any shift kernel of dispersion $w \ge c/N$ smears the lattice threshold $k_N = \lfloor Nq\rfloor + 1$ across adjacent integers and alters $C(d_N)$ by $\Theta(1)$. Preserving $a_N(1 + o(1))$ requires $w = o(1/N)$, hence kernel degree $K = \Omega(1/w) = \omega(N)$ and $(2K+1)^N = \exp(\Omega(N\log N))$ coefficient rows at $d = N$. At top time $d = N$, the largest occupied power satisfies $P \asymp H^N = e^{LN^2(1+o(1))}$, so for fixed $\eta \in (0,1]$ one has $\log(P^\eta) = \eta L N^2(1+o(1)) \asymp N^2$ and $\sqrt{\log(P^\eta)} = \sqrt{\eta L}\,N(1+o(1)) \asymp N$. Under the class hypothesis of $\mathcal{U}_{\sqrt{\log}}$, each **fixed** $A > 0$ supplies only $T(P^\eta) \le \exp\bigl(-A\sqrt{\log(P^\eta)}\bigr) = \exp(-A\,\Theta(N))$, so no fixed $A$ beats $(2K+1)^N = \exp(\Omega(N\log N))$ rows once $\log(2K+1) > A\sqrt{\eta L}$ (certified at $K \ge N$ in §10 Module 4). For an individual slower $\mathcal{U}_{\sqrt{\log}}$ envelope $T(H) = \exp\bigl(-c\sqrt{\log H}\log\log\log H\bigr)$ ($c > 0$, $\log\log H > e$; realized for $c = 1/2$ by replacing $\log(m+2)$ with $\log\log(m+16)$ in item 2's dyadic mixture), $\log\log(P^\eta) = 2\log N + O(1)$ and $\log\log\log(P^\eta) = \log\log N + O(1)$ yield $T(P^\eta) = \exp\bigl(-\Theta(N\log\log N)\bigr)$, which is strictly overwhelmed by $\exp(\Omega(N\log N))$. Even for the faster $\mathcal{U}_{\sqrt{\log}}$ envelope $T(H) = \exp\bigl(-c\sqrt{\log H}\log\log H\bigr)$ ($c > 0$; satisfied for $c = 1/2$ by $\mu_*$ below), direct substitution gives $\sqrt{\log(P^\eta)}\log\log(P^\eta) = 2\sqrt{\eta L}\,N\log N(1+o(1))$ and hence $T(P^\eta) = \exp\bigl(-2c\sqrt{\eta L}\,N\log N(1+o(1))\bigr) = \exp\bigl(-\Theta(N\log N)\bigr)$ — matching the $N\log N$ scale of $(2K+1)^N = \exp\bigl((D_1 + 3)N\log N + O(N)\bigr)$ at $k = 1$, so the comparison is constant-against-constant rather than an automatic win (and still loses whenever $D_1 + 3 > 2c\sqrt{\eta L}$).
2. **Small-base barrier at $b = 2$ (explicit $\mathcal{U}_{\sqrt{\log}}$ witness refuting Lemma 2(1)).** Let $U_m = \mathrm{Unif}([0, 2^{-m}))$, $S_0 = 1$, $S_m = \exp\bigl(-\sqrt{m}\log(m+2)\bigr)$ for $m \ge 1$, and $\mu_* = \sum_{m=1}^\infty (S_{m-1} - S_m) U_m$. Because $S_m$ decreases strictly to $0$, $\mu_*$ is an absolutely continuous circle probability. For $2^j \le |h| < 2^{j+1}$ ($j \ge 2$), splitting at $m_0 = \lfloor j/2\rfloor$ gives $|\widehat{\mu_*}(h)| \le \sum_{m\le m_0} (S_{m-1}-S_m)\frac{2^m}{\pi|h|} + S_{m_0} \le 2^{1-j/2} + \exp\bigl(-\sqrt{\lfloor j/2\rfloor}\log(\lfloor j/2\rfloor + 2)\bigr)$, which falls below $\exp(-A\sqrt{\log H})$ eventually for **every** $A > 0$; thus $\mu_* \in \mathcal{U}_{\sqrt{\log}}$. Yet choosing integer $k_0 \ge 1$ with $2^{-k_0} < \min(1-\epsilon, p)$ (when $J = [0,p)$), every $x \in [0, 2^{-(N-1+k_0)})$ keeps $\{2^i x\} = 2^i x \in [0, 2^{-k_0})$ for all $0 \le i < N$, forcing base $b = 2$ to fail ($F = 2$) with probability
   ~~~math
   \Pr_{\mu_*}(F = 2) \ge \sum_{m \ge N - 1 + k_0} (S_{m-1} - S_m) = S_{N - 2 + k_0}
   = \exp\bigl(-\sqrt{N - 2 + k_0}\,\log(N + k_0)\bigr) \gg e^{-c N}
   ~~~
   for every $c > 0$, directly refuting the uniform exponential small-base decay of Lemma 2(1).

*Separated stretched-exponential thresholds ($T(H) \le \exp(-c(\log H)^\beta)$: main-shell bandwidth $\beta > 1/2$ vs. small-base union $\beta > 1$).* Along the stretched-exponential family $T(H) \le \exp(-c(\log H)^\beta)$ ($c > 0$), the two proof steps break at **different** exponents, and $\beta > 1/2$ alone does **not** suffice for Theorem 1:
- **Main-shell bandwidth threshold ($\beta > 1/2$):** On $b_\ell \ge e^{\gamma N}$, level-$d$ good-tuple decay $T(e^{\xi N d}) \le \exp(-c(\xi N d)^\beta)$ beats $(2K+1)^{kd+1} = \exp(O(d\log N))$ uniformly over $1 \le d \le M_N$ whenever $\beta > 1/2$ (for $\beta \le 1$ the binding level is $d \asymp N$, where $(\log P)^\beta \asymp N^{2\beta} \gg N\log N$; at $\beta = 1/2$ this comparison breaks down).
- **Small-base residue and union threshold ($\beta > 1$, with $\beta = 1$ polynomial):** For $\beta < 1$, $T(H)$ is **sub-polynomial** (slower than every $H^{-\sigma}$, not super-polynomial). In Lemma 2's residue split at fixed modulus $D_0$, the Fourier remainder is $C_0^\ell T(2^s)$ with $\ell \asymp n/D_0$ and $s \asymp \delta n$; whenever $\beta < 1$, $(\log 2^s)^\beta \asymp n^\beta = o(n/D_0)$ fails to beat the coefficient sum $C_0^\ell = e^{\Theta(n/D_0)}$. Furthermore, even a hypothetical stretched-exponential single-base bound $e^{-\Omega(N^\beta)}$ summed over the $e^{\gamma N}$ bases $2 \le b < e^{\gamma N}$ yields $e^{\gamma N - \Omega(N^\beta)}$, which fails to tend to $0$ for all $\beta < 1$ (and at $\beta = 1$ requires $\gamma$ strictly below the linear decay rate $c_0$). Consequently: (i) for **super-polynomial $\beta > 1$**, $n^\beta \gg n$ beats both $C_0^\ell$ and $e^{\gamma N}$ for every $\gamma > 0$ (and $\exp(-c(\log H)^\beta) \le C_\sigma H^{-\sigma}$ already implies polynomial decay for every $\sigma > 0$, so Theorem 1 applies); (ii) **$\beta = 1$** is the polynomial case $H^{-c}$ ($\sigma = c > 0$) already proved in Theorem 1 by tuning $D_0$ so $\frac{\log C_0}{D_0} < \frac{1}{2}c\delta\log 2$ and choosing $0 < \gamma < \min(c_0, L)/2$; (iii) in the **sub-polynomial gap $1/2 < \beta < 1$**, main-shell bandwidth on $b \ge e^{\gamma N}$ closes while the small-base union on $2 \le b < e^{\gamma N}$ (and the $o(1/N)$ prime-winner error) remains **open**; and (iv) for **$\beta \le 1/2$**, both main-shell bandwidth at $d = N$ and exponential decay at $b = 2$ fail.

### Audit of `E0-blind.md` and rejected proof attempts

| Candidate route or `E0` step | Outcome under adversarial stress-test | Failure mechanism or required tightening |
| --- | --- | --- |
| **Global TV bound** $\|\mathcal{R}\|_{L^1} \le e^{-\sigma\xi N}$ without rare-event volume $O(a_N^k)$ | **REJECTED** | At $\sigma = 1/36$, $\xi < L$, and $d = 1$, $e^{-\sigma\xi N} \gg e^{-kLN} \asymp a_N^k$; fails to beat even $k = 1$ (§10 negative control 3). |
| **Dropping initial segment** $0 \le i < s_N \to \infty$ in the sharp estimate (3) | **REJECTED** | Boosts frequencies to $b^{s_N}$ but destroys the shared zeroth point $y_0 = \{x\}$ (forcing $W \equiv 1$!) and shifts $k_N - Nq$, corrupting $C(d_N)$ and the Poisson mean. |
| **Shifting $y_0$ independently per row** in $\prod_{\ell=1}^k X_{b_\ell}$ | **REJECTED** | Replaces $\int r(t)^k\,d\mu(t)$ by $(\int r(t)\,d\mu(t))^k$, losing the shared-observation mixture variance (§10 negative control 1). |
| **Treating raw powers $Z^k$ like $(Z)_k$** by charging $b_\ell = b_{\ell'}$ to exceptional error | **REJECTED** | Repeated bases collapse via $X_b^2 = X_b$ to $(k-1)$ distinct rows of mass $\Theta(a_N^{k-1})$; $\binom{k}{2} M_0^{k-1} a_N^{k-1} = \Theta(1)$ does not vanish (§10 negative control 6). |
| **Second central moment** $\mathbb{E}_\mu[X_b(Z_b - m_b r)^2]/(m_b a_N)^2$ for late primes | **REJECTED** | Gives $O(a_N / (b a_N))$ per base, hence $O(1/N)$ per dyadic block $[sh, 2sh)$, diverging as $\frac{\log N}{N} \gg \frac{1}{N}$ over $T_0 h \le b \le N^2 h$. |
| **`E0-blind.md` core architecture** (single-shift rare-event volume + last-occupied-time grouping + near-relation Vandermonde + strict pair gain) | **SURVIVED ($\forall \sigma > 0$), WITH 5 TIGHTENINGS** | All main theorems of [E0-blind.md](../../../reviews/phase96/E0-blind.md) hold for all $\sigma > 0$. Five compressed or omitted items were tightened here: (1) $\mathcal{G}_\mu$ test-function upgrade via Darboux squeeze; (2) the four explicit E1 controls including both `GF-665` $\sigma = 1/36$ Cantor laws and $\mu \ll \mathrm{Leb}$ separation; (3) largest power $P = b_a^{i_a}$ vs. highest time $d$ on wide shells, repeated-base Stirling collapse, unequal arc tilts $(A_1,t_1) \ne (A_2,t_2)$ in §6, and $m_b a_N \ge c_0 > 0$ preventing $a_N^{-(4-j)}$ exceptional blowup in (7); (4) the two $\mathcal{U}_{\sqrt{\log}}$ barriers and separated $\beta > 1/2$ vs. $\beta > 1$ stretched-exponential thresholds above; (5) `E3` (`A2` dependency + editorial split). |

---

## 9. E3: Program-length dependency and editorial split recommendation

### What Package A's fluctuation theorem (`A2`) actually requires

Let $U(p, N)$ be the plain optimal partial description machine of the Phase 96 Common Contract (equipped with a fixed linear-time literal copy prefix of constant length $c_{\mathrm{lit}}$), and $C_x(N, \epsilon) = \min\{|p| : U(p, N) \text{ halts with a failing base } b \ge 2\}$.

**Proposition 7 (Minimal `A2` fluctuation interface, valid under Lebesgue and all $\sigma > 0$ polynomial Fourier-decay laws).** *For each of the six tests (center $h_N = e^{NL} N^{-\alpha}$) and any $\mu$ satisfying $|\widehat{\mu}(h)| \le C|h|^{-\sigma}$ ($\sigma > 0$),*

~~~math
\Pr_\mu\bigl(C_x(N, \epsilon) \le \log_2 h_N - u\bigr) \le C' 2^{-u} + O(e^{-\gamma N})
\quad (u > 0 \text{ uniform}),
\qquad
C_x(N, \epsilon) = \log_2 h_N + O_{\Pr_\mu}(1),
~~~

*and for every $\zeta > 0$, $|C_x(N, \epsilon) - \log_2 h_N| \le (1 + \zeta)\log_2 N$ eventually $\mu$-almost surely. This proof uses **only** (i) the small-base exponential union bound ($b < e^{\gamma N}$), (ii) the uniform single-base bound $\Pr_\mu(X_b = 1) \le C_2 / h_N$ for all $b \ge e^{\gamma N}$ ($k = 1$), and (iii) the natural-order upper-tail void bound $\Pr_\mu(F > t h_N) \le C_3 t^{-1} + C_3 N^{-5}$ ($k = 2$). It uses **zero** $k \ge 3$ factorial moments, **zero** Vandermonde near-relation deletions, **zero** mixed-Poisson or reflected-Gumbel limit laws, and **zero** marked fourth-moment or prime-winner estimates.*

**Proof.** For $m = \lfloor \log_2 h_N - u\rfloor$, the set $\mathcal{O}_{N,m} = \{b \in \mathbb{Z}_{\ge 2} : \exists p \in \{0,1\}^{\le m},\ U(p,N)\downarrow b\}$ is a **predetermined** finite set (independent of $x$, requiring no halting oracle in the metric union bound) of cardinality $|\mathcal{O}_{N,m}| \le 2^{m+1} - 1 < 2^{1-u} h_N$. Splitting $\mathcal{O}_{N,m}$ at $e^{\gamma N}$ gives $\Pr_\mu(C_x(N,\epsilon) \le \log_2 h_N - u) \le \Pr_\mu(\exists b < e^{\gamma N} : X_b = 1) + \sum_{b \in \mathcal{O}_{N,m}, b \ge e^{\gamma N}} \Pr_\mu(X_b = 1) \le O(e^{-\gamma N}) + 2^{1-u} h_N \cdot (C_2/h_N) = 2C_2\cdot 2^{-u} + O(e^{-\gamma N})$ uniformly in $u > 0$. Conversely, when $F < \infty$ the literal copy code outputs $F$ in at most $c_{\mathrm{lit}} + \lfloor\log_2 F\rfloor + 1$ bits, so $\Pr_\mu(C_x(N,\epsilon) > \log_2 h_N + u + c_{\mathrm{lit}} + 1) \le \Pr_\mu(F > 2^u h_N) \le C_3 2^{-u} + C_3 N^{-5}$. Setting $u = (1 + \zeta)\log_2 N$ makes both $2^{-u} = N^{-(1+\zeta)}$ and $N^{-5}$ summable over $N \ge 1$, giving the almost-sure window by Borel–Cantelli. (Note also that changing the plain universal machine $U$ shifts $C_x$ by machine-dependent $O(1)$ bits, so tightness $O_{\Pr_\mu}(1)$ — not a centered Gumbel distribution — is the intrinsic machine-invariant fluctuation statement for $C_x$.) ∎

### Concrete editorial recommendation: **SPLIT** into *OrderCost* and *Fluctuations 1.0*

We recommend **separating** the first-failure distribution, prime-winner, and change-of-measure theory ([GF-678 §§4–7](../../phase94/FirstFailure/README.md), [GF-690](../../phase95/Fluctuations/README.md), and Phase 96 Package E) into a standalone, self-contained **Fluctuations 1.0** manuscript, cleanly divided from **OrderCost**:

1. **Mathematical completeness of *Fluctuations 1.0*:** Because Theorem 1 succeeded unconditionally for **all** $\sigma > 0$ (including singular curved Cantor measures at $\sigma = 1/36$) and §8 isolated the exact $\mathcal{U}_{\sqrt{\log}}$ barriers, the distribution theory is no longer a Lebesgue-only coda to trial-index rates. It forms a self-contained analytic probability and harmonic-analysis article with a clear narrative arc: exact single-trial scales and lattice defects $\to$ shared zeroth-observation mixed-Poisson/Gumbel limit laws and singular support collapse $\to$ Vandermonde near-relation deletion and single-shift polynomial-decay transfer $\to$ arbitrary-order $O_{\Pr_\mu}(1)$ rank tightness $\to$ marked fourth-moment $1/(NL)$ universal prime-winner asymptotics $\to$ $\exp(-A\sqrt{\log H})$ prefactor barriers.
2. **Minimal, zero-duplication interface with *OrderCost*:** Proposition 7 proves that *OrderCost*'s fluctuation-scale description-cost result (`A2`) needs **none** of the $k \ge 3$, mixed-Poisson, Vandermonde, singular-transfer, or prime-winner machinery. *OrderCost* needs only the elementary $k \le 2$ Lebesgue (or cited $\sigma > 0$) single-base + dyadic-shell void bound (`GF-678` §§4–7 level, $\sim 2$ pages if kept self-contained in *OrderCost* for Lebesgue, or cited cleanly for $\sigma > 0$).
3. **Readership and page-budget discipline:** *OrderCost* (already 19 pages in Phase 95 before incorporating Phase 96 `A`–`C` plain/clocked description complexity $C_x, C_x^t$, binary polynomial-time search, classical-source enclosures, and `H`'s Lean-verified slot/repair formalization) targets algorithmic randomness, computability, and effective metric number theory. Keeping `GF-690` + Package E inside *OrderCost* would push *OrderCost* past 35–40 pages while burying two distinct lead theorems addressed to different referee communities.
4. **Clean non-overlapping claim ledger:**
   - ***OrderCost* owns:** Order-free leading index rate $I(\epsilon)$ on $\mathcal{U}_{\sqrt{\log}}$ (`GF-684`); computable permutations, polynomial cap $I(\epsilon)/d$, and uniformly total array witnesses (`GF-685`, `GF-686`); plain and time-bounded description costs $C_x(N,\epsilon), C_x^t(N,\epsilon)$, including `A2` tightness $C_x = \log_2 h_N + O_{\Pr}(1)$, binary polynomial-time search & classical-source tests (`A`–`C`), and Lean 4 slot/scheduler verification (`H`).
   - ***Fluctuations 1.0* owns:** Exact single-trial asymptotics, lattice defect $C(d_N)$, and persistent random-walk constant (`GF-678` §4, `GF-690` §2); Vandermonde near-relation deletion (`GF-690` §3, `E` §5); single-shift rare-event transfer for all $\sigma > 0$ polynomial Fourier-decay laws and `GF-665` curved Cantor controls (`E` §§1–5); mixed-Poisson and reflected-Gumbel survival laws (`GF-690` §5, `E` §§1–2); arbitrary-order $O_{\Pr_\mu}(1)$ log-rank tightness (`GF-690` §6, `E` §6); marked fourth-moment $1/m$ residue and $\Theta(1/N)$, $1/(NL)$, $1/(\varphi(m)NL)$ prime-winner theorems (`GF-690` §7, `E` §7); and the $\mathcal{U}_{\sqrt{\log}}$ prefactor/small-base barriers (`E` §8).

---

## 10. Exact zero-float certificate and replay

### Dependencies, closest prior result, and first unresolved implication

| Input / reference | Evidence level | Exact role in Package E |
| --- | --- | --- |
| [GF-690, Fluctuations §§1–7](../../phase95/Fluctuations/README.md) | Paper proof | Closest prior result (Lebesgue-only mixed-Poisson/Gumbel laws, zero-relation Vandermonde deletion, arbitrary-order windows, and $1/(NL)$ prime winner). Generalized here to all $|\widehat{\mu}(h)| \le C|h|^{-\sigma}$ ($\sigma > 0$). |
| [GF-678, FirstFailure §§2, 4–5](../../phase94/FirstFailure/README.md) | Paper proof | Elementary Chebyshev prime bounds, independent single-trial scales $a_N \asymp h_N^{-1}$ and $c a_N \le r_N(t) \le C_1 a_N$, and order-statistic discrepancy formulas. |
| [GF-674, Fourier Lower §§3–4](../../phase94/Fourier/Lower/README.md) & [Upper §§2–5](../../phase94/Fourier/Upper/README.md) | Paper proof | Outward grid rounding, positive Fejér-exponential trigonometric majorants, and dyadic small-base lower witness. |
| [GF-684, Index §§1, 4](../../phase95/Index/README.md) | Paper proof | Local Lipschitz continuity of $I(\epsilon)$ and algebraic Bernoulli smaller-partner root-free inequality. |
| [GF-665, Images / Decay](../../phase93/Images/Decay.md) | Paper proof | Explicit $\sigma = 1/36$ Fourier decay constants ($A_1 = 32{,}814$, $A_2 = 87{,}792$) for the singular curved Cantor laws $X_1 = \sqrt{1+Y}-1$ and $X_2 = \{1/(1+Y)\}$. |
| Classical PNT & PNT in APs (fixed modulus $m$) | **External input** | Used **only** to upgrade $\Pr_\mu(F \text{ prime}) = \Theta(1/N)$ to $\sim \frac{1}{NL}$ and $\Pr_\mu(F \text{ prime},\, F \equiv d \bmod m)$ ($\gcd(d,m) = 1$) to $\sim \frac{1}{\varphi(m)NL}$. |
| [verify.py](verify.py) & [expected.txt](expected.txt) | **Finite certificate** | Pure integer/`Fraction` verification of finite continuum-cell laws, Cantor support masses, search & tie controls, $\sigma = 1/36$ parameter inequalities, near-relations, Vandermonde bounds, and 7 corruption rejections. |

*First unresolved implications:* (1) Determining whether full prefactor transfer (or a uniform $o(1/N)$ small-base union on $2 \le b < e^{\gamma N}$) holds anywhere in the **sub-polynomial** stretched-exponential gap $T(H) \le \exp(-c(\log H)^\beta)$ with $1/2 < \beta < 1$ — where top-time main-shell bandwidth on $b \ge e^{\gamma N}$ still closes ($\beta > 1/2$, giving $(\log P)^\beta \asymp N^{2\beta} \gg N\log N$), whereas Lemma 2's small-base residue split and $2 \le b < e^{\gamma N}$ union break down below polynomial decay ($\beta = 1$, $H^{-c}$, proved here with tuned $D_0$ and $\gamma < c_0/2$; an untuned $e^{\gamma N - \Omega(N^\beta)}$ union requires super-polynomial $\beta > 1$) — as well as whether faster $\mathcal{U}_{\sqrt{\log}}$ envelopes near $\beta = 1/2$ (where $T(H) = \exp(-c\sqrt{\log H}\log\log H)$ already hits the constant-vs-constant $T(P^\eta) = \exp(-\Theta(N\log N))$ bandwidth scale and $\mu_*$ refutes exponential base-$2$ decay) admit a non-polynomial-degree substitute for (3) on restricted main shells $b \ge e^{\gamma N}$; (2) full void limit laws (beyond $O_{\Pr_\mu}(1)$ tightness) for multi-scale orders such as $b_m = 2^m$, where $k \ge 3$ commensurable power tuples share macroscopic orbit fractions; and (3) whether unrestricted natural-order prime winners occur for infinitely many $N$ $\mu$-almost surely (the marginal probability $\sim 1/(NL)$ diverges in sum over $N$, while horizons $N$ and $N+1$ are strongly dependent).

### Zero-float verification suite and isolated replay

**Finite certificate.** [verify.py](verify.py) uses only exact Python standard-library integers and `fractions.Fraction` (`0` `float` literals or calls, `0` `complex` literals or calls, `0` `assert` statements — every check raises `ValueError` via `require`), certifying six modules against [expected.txt](expected.txt):

1. **Continuum $14{,}400$-cell distributions & `GF-665` Cantor controls:** Certifies $\mu_1([0,1/4)) = 1/2$ ($\mathbb{E}_{\mu_1}[W] = 5/3$), $\mu_1([1/2,3/4)) = 0$ ($\mathbb{E}_{\mu_1}[W] = 1/3$), and $\mathrm{supp}(\mu_1) \subset [0,1/2)$ across all $256$ level-$8$ Cantor cylinders by pure rational squaring; evaluates $256$ true middle-thirds Cantor rational images $G(y_w) = 1/(1+y_w)$ ($y_w \in C_\infty\setminus\{0\}$) confirming $\mu_2^C([0,1/4)) = 0$, $\mu_2^C([1/2,3/4)) = 1/2$, $\mu_2^C([1/2,1)) = 1$; and computes exact continuum laws over $b \in \{2,3,4,5,6\}$ ($N = 3, \epsilon = 1/4$) on $14{,}400$ cells for Lebesgue, the periodic $C^2(\mathbb{T})$ spline $\frac{1}{2} + 15x^2(1-x)^2$ ($\mu(J) = 181/1024$), and shifted midpoint grids, cross-checking per-base submesh sums $m_b = 4b^2$, non-multiple digit overlap $\Pr_{\mathrm{Leb}}(X_2) = 3/16 \ne 5/32 = a_3 = \Pr_{\mathrm{Leb}}(X_4)$, and shared-$y_0$ positive correlation $\Pr_{\mathrm{Leb}}(X_3 = X_5 = 1) = 41/450 > 133/3600 = \Pr_{\mathrm{Leb}}(X_3)\Pr_{\mathrm{Leb}}(X_5)$.
2. **Instantaneous vs. bounded-persistent exact searches & boundary ties:** Cross-checks sorted order-statistic margins against exhaustive directed-span counts across $72$ `(source, order, test)` triples ($N = 6$ vs. $6 \le n \le 8$, four base orders, finding $6$ strict persistent rank reductions), the equality ties at $x = 1/2$ ($N = 2$) and $x = 1/8$ ($N = 4$), and the boundary jump across $x = 1/4$.
3. **Predictor ratios, persistent Markov DP, and scan monotonicity:** Verifies $4$-periodic lattice-defect convergence of $(r_{N,1}/a_N, r_{N,0}/a_N) \to (3, 1/3)$ through $N = 64$, exact rational Markov-chain DP for persistent fixed-interval ratios ($N = 16, M = 8$), the mixture curvature vanishes-iff-$\beta \in \{0,1\}$ identity, and exact monotonicity of $r_N^+(t)$ (nonincreasing), $r_N^-(t)$ (nondecreasing), and constancy of $r_N^{\mathrm{ext}}(t) = 125/162$ across all $18$ cyclic shifts on a uniform post-zero mesh.
4. **$\sigma = 1/36$ parameter inequalities & $\mathcal{U}_{\sqrt{\log}}$ bandwidth barrier:** Certifies $A_H = 32{,}814$ ($K = 16{,}380$) and $A_G = 87{,}792$ ($K = 43{,}680$), the §3 small-base residue step $D_0 = 4{,}609$ at $\sigma = 1/36$, the shift exponent $D_1 = 1{,}153$ ($B = 4, \theta = 1/72$), the $d = 1$ comparison $\sigma\xi = 1/144 < L$ (global TV fails while degree cost $< 60{,}100 < 116{,}508 = \frac{1}{2}\sigma\xi N_0$ at $N_0 = 2^{25}$), and the fixed-$A$ $\mathcal{U}_{\sqrt{\log}}$ row-count comparison $\log(2N+1) > A\sqrt{L}$ ($A = 4, L \le 1, N = 256$) via rational log series bounds.
5. **Near-relation scans, generalized Vandermonde bounds, and fourth-moment identities:** Cross-checks direct product enumeration against top-time sorted binary searches for $k = 2$ (including exact mixed-power cancellation $7^2 + 7 - 56 = 0$, $22/64$ near pairs) and $k = 3$ ($18/24$ distinct near triples vs. $40/40$ repeated-base triples), mixed-scale oriented smaller-partner widths ($\max j(c_{\max} - c_{\min}) = 18 \le 96$), exact `Fraction` Gaussian-elimination determinants for $m = 3, 4$ nonconsecutive exponents against the generalized Vandermonde floor, Stirling's $Z^4$ identity, and $\mathbb{E}[(U - u)^4] \le u + 3u^2$.
6. **Deliberate corruption rejections ($7/7$ live + `--check` transcript byte check):** Confirms `ValueError` rejection on independent double-shifted $y_0$, claimed two-component curvature at $\mu(J) = 0$, global TV without the $a_N^k$ rare-event volume factor at $\sigma = 1/36$, weakened tie inequality `>=`, reversed larger-partner bound ($81 > 10$ partners at $c = 10, j = 5$), omitted Stirling diagonals in $Z^4$, and violated $2^{D_0} > K_0$ at $b = 2, K_0 = 2, D_0 = 1$.

Copy only `verify.py` (and `expected.txt` for `--check`) into an isolated empty scratch directory and run both standard and `-O` optimized modes:

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

Each positive run must exit `0` with empty `stderr` and `stdout` byte-identical to `expected.txt` (`3,952` LF bytes, `45` lines, `0` CR bytes, SHA-256 `1aa4daba107b2dabc2d6b1ae261a013366c94b06a479b8f43141b055bcd3e4a5`), while any mutated transcript byte under `--check` must exit nonzero with empty `stdout` and `transcript mismatch` on `stderr`.
