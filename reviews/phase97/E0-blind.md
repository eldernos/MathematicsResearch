# E0 blind audit and reconstruction · stretched-exponential Fourier decay ($1/2 < \beta < 1$)

**Paper proof and independent blind audit.** Reconstructed independently from Phase 96 verification receipt `3b7889feed0bd25e56f1c399d6e5b43615994bb8` (verified as starting `HEAD`), using only the Phase 96 and earlier repository record — primarily [GF-700](../../notes/phase96/Fluctuations/README.md), [GF-690](../../notes/phase95/Fluctuations/README.md), [GF-684](../../notes/phase95/Index/README.md), [GF-678](../../notes/phase94/FirstFailure/README.md), [GF-674 Lower](../../notes/phase94/Fourier/Lower/README.md) and [Upper](../../notes/phase94/Fourier/Upper/README.md), and [GF-665](../../notes/phase93/Images/Decay.md) — together with primary harmonic analysis and metric discrepancy theory.

> **Evidence and review-status disclaimer.** This document is an independent blind **Paper proof** and technical audit. It is **not** Lean-verified, **not** cross-model reviewed, and **not** independently human peer-reviewed (cross-model review is not independent human peer review). The classical Prime Number Theorem and Prime Number Theorem in Arithmetic Progressions for fixed modulus are isolated strictly as **External inputs** for asymptotic prime-winner equivalents (`1/(NL)` and `1/(\varphi(m)NL)`); all $\Theta(1/N)$, $1/m$, mixed-Poisson, reflected-Gumbel, arbitrary-order window, and barrier statements are elementary paper deductions. No finite computation is used to infer any asymptotic limit or Fourier-decay hypothesis, and no benchmark status or named-constant normality claim is altered.

---

## Headline verdicts

1. **Small-base union ($2 \le b < e^{\gamma N}$, and full subcritical cone $2 \le b \le \lfloor e^{\lambda N}\rfloor$ for any $0 < \lambda < L$):**
   - **Universal $\mathcal{U}_{\sqrt{\log}}$ class ($\forall A > 0\ \exists H_A \ge 1\ \forall H \ge H_A,\ T(H) \le \exp(-A\sqrt{\log H})$): SUFFICES FOR $O_B(N^{-B})$.** Combining [GF-700 §3](../../notes/phase96/Fluctuations/README.md)'s time-residue split modulo $D_0(b)$ ($D_0(b) = \lfloor\log_2 K_0\rfloor + 1$ for $2 \le b \le K_0$ so $b^{D_0(b)} > K_0$ eliminates spurious zero frequencies down to $b = 2$, and $D_0(b) = 1$ for $b > K_0$) with [GF-674 Lower §6](../../notes/phase94/Fourier/Lower/README.md)'s variable-length progression blocks $m_0 = \lceil T_0(\log b + \log n)\rceil$ ($\rho T_0 = B + 3$) proves an **arbitrary inverse-polynomial persistent union bound**
     ~~~math
     \Pr_\mu\Bigl(\exists\, n \ge N,\ \exists\, 2 \le b \le \lfloor e^{\lambda n}\rfloor : \text{base } b \text{ fails at length } n\Bigr) = O_{B,\epsilon,\lambda,\mu}\bigl(N^{-B}\bigr)
     ~~~
     for every fixed $B > 0$ and every $0 < \lambda < L$ (with $\lambda$ independent of $B$). By contrast, a *single* fixed constant $T(H) \le C\exp(-c\sqrt{\log H})$ yields $O_B(N^{-B})$ only up to a $B$-dependent shrinking cutoff $\gamma_B \asymp c^2 / B^2 \to 0$.
   - **Stretched-exponential class $T(H) \le C\exp(-c(\log H)^\beta)$ for $1/2 < \beta < 1$ ($c > 0$ fixed): UPGRADES TO SHARP $O(\exp(-c_* N^\beta))$.** Optimizing the progression block length to $m_0(b,n) = \lceil \kappa_0(s\log b)^\beta\rceil$ and exploiting strict concavity of $u \mapsto c_1 n^\beta u^\beta - 2u$ on $[\log 2, \lambda n]$ (whose upper endpoint $c_1\lambda^\beta n^{2\beta} - 2\lambda n \gg n^\beta$ is positive precisely because $2\beta > 1 \iff \beta > 1/2$) upgrades the persistent union over $n \ge N$ and $2 \le b \le \lfloor e^{\lambda n}\rfloor$ to $O\bigl(\exp(-c_* N^\beta)\bigr)$ ($c_* > 0$). [GF-700 §8](../../notes/phase96/Fluctuations/README.md)'s diagnosis that the small-base union requires $\beta \ge 1$ was an artifact of testing only a single full residue block of length $\ell \asymp n / D_0$ and multiplying the base-$2$ tail by $e^{\gamma N}$.

2. **Full transfer of `GF-700` fluctuation, arbitrary-order, and marked laws across $1/2 < \beta < 1$:**
   - **TRANSFERS UNCONDITIONALLY AFTER REPAIRING FOUR GENUINE PROOF OBSTACLES AND THREE SMALL-BASE REMAINDER FLOORS.** Across every Borel probability $\mu$ on $\mathbb{T}$ (including purely singular measures outside all polynomial Fourier-decay classes) satisfying $T(H) \le C\exp(-c(\log H)^\beta)$ for **any fixed $1/2 < \beta < 1$ and $c > 0$**, all six tests satisfy: (i) natural-order mixed-Poisson and void limits integrated against $\mathcal{G}_\mu$ (and rank limits for primes, fixed progressions, and fixed $d$-th powers), (ii) prefactor-level single-base costs $a_N(\int W\,d\mu + o(1))$ with $O(N^{-B} a_N)$ error, (iii) fixed-interval lattice-defect survival mixtures and singular zero-mass collapse, (iv) uniform arbitrary-order $O_{\Pr_\mu}(1)$ log-rank tightness and eventual $(1+\zeta)\log N$ almost-sure windows, (v) unrestricted natural-order $1/m$ residue equidistribution and $\Theta(1/N)$ / $1/(NL)$ / $1/(\varphi(m)NL)$ prime-winner laws, and (vi) `A2` plain-description-cost tightness $C_x(N,\epsilon) = \log_2 h_N + O_{\Pr_\mu}(1)$.
   - **Three literal $e^{-\Omega(N)}$ floors in `GF-700` fail for $1/2 < \beta < 1$ and must become $O(\exp(-c_* N^\beta))$:** (a) the uniform-$t$ early-rank floor $+ e^{-c_0 N}$ in Theorem 1(4) (on the polynomial range $1 \le t \le N^A$, $\exp(-c_* N^\beta) \ll t^{-1}$ already absorbs into $O(t^{-1})$), (b) the uniform-$u$ early description-cost floor $+ O(e^{-\gamma N})$ in Proposition 7, and (c) the nonreduced prime-residue winner bound $\Pr_\mu(F \text{ prime and } F \equiv d \bmod m) = e^{-\Omega(N)}$ for $\gcd(d,m) > 1$ in Theorem 1(5), which is refuted at $d = 2, m = 4$ ($F = 2$) with probability $\ge \exp(-c_0(N - 3 + k_0)^\beta)$ on an explicit purely singular measure $\mu_{\beta,\mathrm{sing}}$.

3. **Fine-scale / arc-mass / top-time bandwidth audit and sub-$\beta$ logarithmic envelopes near $\beta = 1/2$:**
   - Polynomial ball decay $\mu(B(t,w)) \ll w^\theta$ ([GF-700 eq. (1)](../../notes/phase96/Fluctuations/README.md)) **fails** for $\beta < 1$; Fejér estimation yields only $\omega_\mu(w) := \sup_{t\in\mathbb{T}}\mu(B(t,w)) \ll \exp(-(1-o(1))\Psi(\log(1/w)))$ under $T(H) \le C\exp(-\Psi(\log H))$, and translating $\mu_{\beta,\mathrm{sing}}$ to a jump discontinuity of $g(t)W(t)$ proves that any even shift kernel of dispersion $w_0$ on $y_0 = \{x\}$ incurs an **unavoidable main-term bias** $\ge c' a_N \exp(-c_0(\log_2(1/w_0))^\beta)$. Thus **polynomial shift width $w_0 = N^{-D_1}$ fails to reach $O(N^{-B})$ or $o(1/N)$ for every $\beta < 1$**.
   - **Isotropic vs. anisotropic shift bandwidth near $\beta = 1/2$ ($\Psi(u) = c u^{1/2}(\log u)^\kappa$):**
     - An **isotropic** single-bandwidth shift ($w_0 = w_1 = w_N$, directly adapting `GF-700` §4 with quasi-polynomial $w_N$) closes all $1/2 < \beta < 1$, but near $\beta = 1/2$ forces $\log K_N \ge \Psi^{-1}((B+2)\log N) \asymp (\log N)^2 / (\log\log N)^{2\kappa}$, inflating top-time ($d \asymp N$) row entropy to $\Theta\bigl(N(\log N)^2 / (\log\log N)^{2\kappa}\bigr)$ against $\Psi(\xi N^2) \asymp N(\log N)^\kappa$; isotropic shifting therefore requires **$\kappa \ge 2$** and fails for $0 < \kappa < 2$ (correcting `GF-700` §8's uncoupled $\kappa = 1$ polynomial-degree plug-in).
     - An **anisotropic two-bandwidth shift** — applying quasi-polynomial resolution $w_0$ (degree $K_0$) **only** to the single shared zeroth sample $y_0 = \{x\}$ while keeping polynomial resolution $w_1 = N^{-B-4}$ (degree $K_1 \asymp N^{B+7}$) on all positive-time samples $(y_i)_{i \ge 1}$ — reduces the level-$d$ row count from $(2K_0+1)^{kd+1}$ to $(2K_0+1)(2K_1+1)^{kd}$, eliminating $N\log K_0$ completely! By an invariant-zeroth-rank order-statistic decomposition for star discrepancy, the anisotropic envelope error remains $O((N\omega_\mu(2w_0) + N^2 w_1)a_N^{k+j})$, pushing full transfer all the way down to **every $\kappa > 1$** and to the universal class **$\mathcal{U}_{\sqrt{\log}\cdot\log\log}$** ($\forall A > 0\ \exists H_A : T(H) \le \exp(-A\sqrt{\log H}\log\log H)$, with $O_B(N^{-B})$ small-base floor), while hitting the intrinsic positive-time top-bandwidth barrier $(2K_1+1)^{kN} = \exp(\Theta(k N\log N))$ at $\kappa = 1$.

---

## 1. Precise quantifiers and a non-vacuous purely singular witness in $1/2 < \beta < 1$

### 1.1 Setup and equivalence of stretched-exponential quantifiers

Keep all radix, discrepancy, and independent-comparison conventions of [GF-700 §1](../../notes/phase96/Fluctuations/README.md): $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ identified with $[0,1)$ using terminating radix expansions at rational endpoints, $y_i = \{b^i x\}$ ($b \in \mathbb{Z}_{\ge 2}$, $i \ge 0$, shared zeroth sample $y_0 = \{x\}$), strict failure threshold $> \epsilon$ ($0 < \epsilon < 1$), instantaneous ($n = N$) and persistent ($\exists\, n \ge N$) versions of fixed positive excess on rational $J = [u,v)$ ($0 < p = v - u < 1 - \epsilon$), star discrepancy $D_n^\star$, and extreme discrepancy $D_n$, independent uniform comparison probabilities $a_N \asymp h_N^{-1}$ ($h_N = e^{NL} N^{-\alpha}$) and conditional zeroth-point probabilities $r_N(t) \in [c a_N, C_1 a_N]$, limiting bounded positive predictors $W(t)$, and test-function class $\mathcal{G}_\mu = \{g : \mathbb{T} \to \mathbb{R} \text{ bounded Borel} : \mu(\mathrm{Disc}(g)) = 0\}$.

For a Borel probability measure $\mu$ on $\mathbb{T}$ and real $H \ge 1$, set

~~~math
\widehat{\mu}(h) = \int_{\mathbb{T}} e^{-2\pi i h x}\,d\mu(x) \quad (h \in \mathbb{Z}),
\qquad
T(H) = \sup_{|h| \ge H} |\widehat{\mu}(h)|.
~~~

We audit the stretched-exponential hypothesis with exponent $\beta \in (1/2, 1)$:

~~~math
\exists\, C < \infty,\ \exists\, c > 0,\ \forall H \ge 1,\qquad
T(H) \le C \exp\bigl(-c(\log H)^\beta\bigr), \tag{1}
~~~

which is **quantifier-equivalent** (preserving the exact constants $\beta$ and $c$) to the eventual tail form $\exists\, H_0 \ge 1\ \forall H \ge H_0,\ T(H) \le \exp(-c(\log H)^\beta)$, because $T(H) \le 1$ for all $1 \le H < H_0$ allows setting $C = \exp(c(\log H_0)^\beta) \ge 1$. Alongside (1), we track two nested universal classes near $\beta = 1/2$:

~~~math
\begin{aligned}
\mathcal{U}_{\sqrt{\log}} &:= \Bigl\{\mu : \forall A > 0\ \exists H_A \ge 1\ \forall H \ge H_A,\ T(H) \le \exp\bigl(-A\sqrt{\log H}\bigr)\Bigr\}, \\
\mathcal{U}_{\sqrt{\log}\cdot\log\log} &:= \Bigl\{\mu : \forall A > 0\ \exists H_A \ge 3\ \forall H \ge H_A,\ T(H) \le \exp\bigl(-A\sqrt{\log H}\,\log\log H\bigr)\Bigr\}.
\end{aligned} \tag{2}
~~~

Every $\mu$ satisfying (1) with $\beta > 1/2$ (and every $\mu$ satisfying $T(H) \le C\exp(-c\sqrt{\log H}(\log\log H)^\kappa)$ with $\kappa > 1, c > 0$) belongs to $\mathcal{U}_{\sqrt{\log}\cdot\log\log} \subset \mathcal{U}_{\sqrt{\log}}$.

### 1.2 Purely singular sub-polynomial witness $\mu_{\beta,\mathrm{sing}}$

Before proving transfer, we verify that the **purely singular** sector of (1) excluding all polynomial Fourier decay is non-empty and realizes every sharp small-base and arc-mass phenomenon audited below. (An absolutely continuous witness such as $\mu_\beta = \sum_{m\ge 1}(S_{m-1}-S_m)\mathrm{Unif}([0,2^{-m}))$ would leave open whether singular transfer is vacuous, since $d\mu = \rho\,dx$ with $\rho \in L^1(\mathrm{Leb})$ already inherits Theorem 1(1),(3),(4) from [GF-690](../../notes/phase95/Fluctuations/README.md) by $L^1(\mathrm{Leb})$ step approximation — though note that even for $\mu \ll \mathrm{Leb}$, $L^1(\mathrm{Leb})$ approximation alone does **not** transfer the $1/(NL)$ prime-winner law because $(\log h_N)\mathbf{1}_{\{F \in \mathbb{P}\}}$ has growing $L^\infty$-norm $\Theta(N)$.)

**Proposition 1 (Purely singular stretched-exponential witness outside all polynomial classes).** *Fix any $0 < \beta < 1$ and $c_0 > 0$. Let $\mu_1$ be the law of $X_1 = \sqrt{1 + Y} - 1 \in [0, \sqrt{2}-1]$ under the fair middle-thirds Cantor law $Y = \sum_{j=1}^\infty 2 B_j 3^{-j}$, so by [GF-665](../../notes/phase93/Images/Decay.md) $\mu_1 \perp \mathrm{Leb}$ and $|\int_0^1 e^{-2\pi i \xi x}\,d\mu_1(x)| \le A_1 |\xi|^{-1/36}$ for **every real $|\xi| \ge 1$** ($A_1 = 32{,}814$). For each integer $m \ge 1$, let $\nu_m$ be the pushforward of $\mu_1$ under $x \mapsto 2^{-m} x$ on $[0, 1)$, set $S_0 = 1$ and $S_m = \exp(-c_0 m^\beta)$ ($m \ge 1$), and define*

~~~math
\mu_{\beta,\mathrm{sing}} := \sum_{m=1}^\infty (S_{m-1} - S_m)\,\nu_m. \tag{3}
~~~

*Then:*

1. **Pure singularity:** *$\mu_{\beta,\mathrm{sing}}$ is a Borel probability on $\mathbb{T}$ supported on $E = \{0\} \cup \bigcup_{m=1}^\infty 2^{-m}\mathrm{supp}(\mu_1)$, which has Lebesgue measure $0$ and Hausdorff dimension $\frac{\log 2}{\log 3}$; hence $\mu_{\beta,\mathrm{sing}} \perp \mathrm{Leb}$.*
2. **Two-sided stretched-exponential Fourier behavior (no polynomial decay):** *For every $0 < c < c_0(\log 2)^{-\beta}$ there exists $C < \infty$ such that $T_{\mu_{\beta,\mathrm{sing}}}(H) \le C\exp(-c(\log H)^\beta)$ for all $H \ge 1$, while along $h = 2^k$ ($k \to \infty$),*
   ~~~math
   \mathrm{Re}\,\widehat{\mu_{\beta,\mathrm{sing}}}(2^k) \ge \frac{1}{3}\exp\bigl(-c_0(k + 1)^\beta\bigr),
   ~~~
   *so $\sup_{h \ne 0} |h|^\sigma |\widehat{\mu_{\beta,\mathrm{sing}}}(h)| = +\infty$ for **every** $\sigma > 0$.*
3. **Sharp non-Hölder arc mass, base-$2$ winner floor, and mixture regimes:** *Because $\mathrm{supp}(\nu_m) \subset [0, 2^{-m}(\sqrt{2}-1)] \subset [0, 2^{-(m+1)})$, we have $\mu_{\beta,\mathrm{sing}}([0, 2^{-(m+1)})) \ge S_{m-1} = \exp(-c_0(m-1)^\beta)$ for all $m \ge 1$. At horizon $N$ and tolerance $\epsilon \in (0,1)$, choosing integer $k_0 \ge 1$ with $2^{-k_0} < \min(1-\epsilon, p)$ (when $J = [0,p)$), every $x \in [0, 2^{-(N-1+k_0)})$ forces base $2$ to fail ($F = 2$), giving*
   ~~~math
   \Pr_{\mu_{\beta,\mathrm{sing}}}\bigl(F = 2\bigr)
   = \Pr_{\mu_{\beta,\mathrm{sing}}}\bigl(F \text{ prime and } F \equiv 2 \bmod 4,\ F = 2\bigr)
   \ge \exp\bigl(-c_0(N - 3 + k_0)^\beta\bigr). \tag{4}
   ~~~
   *Moreover, $\mu_{\beta,\mathrm{sing}}([0, 1/4)) = 1$ (single-exponential collapse on $J = [0, 1/4)$), whereas $\mu_{\beta,\mathrm{sing}}([0, 1/8)) = \frac{1 + e^{-c_0}}{2} \in (1/2, 1)$ (nondegenerate two-component mixture on $J' = [0, 1/8)$).*

**Proof.** Claim (1) follows from countable additivity of Lebesgue measure and $\sum_{m=1}^\infty (S_{m-1}-S_m) = 1$. For the upper bound in (2), take $2^j \le |h| < 2^{j+1}$ with $j$ large and split $\widehat{\mu_{\beta,\mathrm{sing}}}(h) = \sum_{m=1}^\infty (S_{m-1}-S_m)\widehat{\mu_1}_{\mathbb{R}}(2^{-m} h)$ at $m_0 = j - \lceil \frac{36 c_0}{\log 2} j^\beta\rceil \ge 1$ (since $\beta < 1$). For $1 \le m \le m_0$, $|2^{-m} h| \ge 2^{j - m_0} \ge 1$, so [GF-665](../../notes/phase93/Images/Decay.md) bounds $|\widehat{\mu_1}_{\mathbb{R}}(2^{-m} h)| \le A_1 2^{-(j - m_0)/36} \le A_1 \exp(-c_0 j^\beta)$; for $m > m_0$, $|\widehat{\mu_1}_{\mathbb{R}}| \le 1$ contributes $\le S_{m_0} = \exp(-c_0(j - O(j^\beta))^\beta) = \exp(-c_0 j^\beta(1 - o(1)))$. For the lower bound at $h = 2^k$, every $m \ge k + 2$ satisfies $0 \le 2^{k-m} x \le 2^{-2}(\sqrt{2}-1) < 1/8$ on $\mathrm{supp}(\mu_1)$, so $\mathrm{Re}\,\widehat{\mu_1}_{\mathbb{R}}(2^{k-m}) \ge \cos(\pi/4) > 1/2$, contributing $> \frac{1}{2} S_{k+1}$. Fix $C_1 \in \mathbb{Z}_{\ge 1}$; on $k - C_1 < m \le k + 1$, $(k+1)^\beta - (k - C_1)^\beta = O(k^{\beta - 1}) \to 0$ gives $S_{k-C_1} - S_{k+1} = O(k^{\beta-1})S_{k+1}$. On $\lfloor k/2\rfloor \le m \le k - C_1$, write $r = k - m \in [C_1, \lceil k/2\rceil]$; concavity of $u^\beta$ gives $(k+1)^\beta - (k-r-1)^\beta \le 2^{1-\beta}\beta k^{\beta-1}(r+2) \le \frac{\log 2}{72 c_0}(r+2)$ for large $k$, so $(S_{m-1}-S_m)A_1 2^{-r/36} \le O(k^{\beta-1})S_{k+1} 2^{(r+2)/72} A_1 2^{-r/36}$, summing over $r \ge C_1$ to $O(k^{\beta-1})S_{k+1}$. Finally, $1 \le m < \lfloor k/2\rfloor$ contributes $\le A_1 2^{-k/72} = o(S_{k+1})$, yielding $\mathrm{Re}\,\widehat{\mu_{\beta,\mathrm{sing}}}(2^k) \ge (\frac{1}{2} - o(1))S_{k+1}$. In (3), $[0, 2^{-(N-1+k_0)}) \supset \mathrm{supp}(\nu_m)$ for all $m \ge N - 2 + k_0$, giving mass $\ge S_{N-3+k_0}$; $\mathrm{supp}(\nu_1) \subset [0, \frac{\sqrt{2}-1}{2}] \subset [0, 1/4)$ gives $\mu_{\beta,\mathrm{sing}}([0,1/4)) = 1$; and $\nu_1([0,1/8)) = \mu_1([0,1/4)) = \Pr(Y < 9/16) = 1/2$ while $\nu_m([0,1/8)) = 1$ for $m \ge 2$ gives $\frac{1-S_1}{2} + S_1 = \frac{1 + e^{-c_0}}{2}$. ∎

---

## 2. Exact audit of the small-base union and ultra-long persistent tails

### 2.1 Two distinct breakdowns in `GF-700` Lemma 2 when $\beta < 1$

Auditing [GF-700 §3 (Lemma 2) and §8](../../notes/phase96/Fluctuations/README.md) reveals **two** places where `GF-700`'s single-block majorant estimates break for $\beta < 1$:

1. **Small-base residue block (`GF-700` Lemma 2(1) & §8):** `GF-700` split $\{s, \dots, n-1\}$ into $D_0$ full residue classes of length $\ell \asymp n / D_0$, obtaining $e^{-\rho\ell} + C C_0^\ell T(b^s)$. At $b = 2$ and $\beta < 1$, $T(2^s) \le C\exp(-c(\delta n\log 2)^\beta)$ is sub-exponential in $n$ and **never** beats $C_0^\ell = e^{\Theta(n/D_0)}$ for any fixed $D_0$. In §8, `GF-700` further noted that $e^{\gamma N} \cdot e^{-\Omega(N^\beta)}$ diverges for $\beta < 1$ and left $1/2 < \beta < 1$ open — overlooking both (a) partitioning each mod-$D_0$ residue class into **shorter progression sub-blocks** and (b) tracking the **base growth** in $T(b^s) \le C\exp(-c(s\log b)^\beta)$ across $2 \le b \le e^{\lambda n}$.
2. **Ultra-long persistent horizons $n > 3N$ on large bases $b \ge e^{\gamma N}$ (`GF-700` Lemma 2(2)):** Even on $b \ge e^{\gamma N}$ (for example $b = \lceil e^{\gamma N}\rceil$ or $b \asymp h_N$), persistence requires summing $\Pr_\mu(\text{fail at } (b,n))$ over **all** integers $n > 3N$ up to $n = \infty$. `GF-700` Lemma 2(2) used a **single** full block of length $n - \lfloor\delta n\rfloor$, bounding the Fourier remainder by $C C_0^n T(b^{\lfloor\delta n\rfloor})$. Under (1) with $\beta < 1$, at fixed $N$ and fixed $b \asymp e^{\gamma N}$ one has $-\log T(b^{\lfloor\delta n\rfloor}) \asymp N^\beta n^\beta$, which grows **sublinearly** in $n$ as $n \to \infty$; hence for $n \gg N^{\frac{\beta}{1-\beta}}$, $n\log C_0 - c' N^\beta n^\beta \to +\infty$ and `GF-700`'s single-block persistent tail bound **diverges to $+\infty$**!

Both failures are resolved simultaneously by combining time-residue progressions modulo $D_0(b)$ with variable-length block splitting.

### 2.2 Variable-block progression lemma and sharp small-base / long-horizon bounds

Fix one of the six tests at tolerance $\epsilon \in (0,1)$ with entropy rate $L > 0$, and fix any $0 < \lambda < L$. As in [GF-674 Lower §3](../../notes/phase94/Fourier/Lower/README.md), choose $0 < d < \epsilon$ and $\lambda < \rho < L_d$ ($L_d = D(p+d\Vert p)$ for fixed $J$ of length $p$, or $I(d)$ for star/extreme), $0 < \delta < \epsilon - d$ with $a_0 := (1 - \delta)\rho - \lambda > 0$, and a finite arc family $\mathcal{A}$ ($|\mathcal{A}| = 1$ with $\mathcal{A} = \{J\}$ in the fixed test, or $|\mathcal{A}| \le g^2$ grid arcs with $2/g < \epsilon - \delta - d$ in star/extreme) together with positive trigonometric polynomials $Q_A$ ($A \in \mathcal{A}$) of common degree bound $K_0 \ge 1$, mean $\widehat{Q_A}(0) < e^{-\rho}$, and absolute Fourier coefficient sum $\sum_{|h|\le K_0}|\widehat{Q_A}(h)| \le C_0$ ($C_0 \ge 1$) such that $Q_A \ge \exp(t_A(\mathbf{1}_A - |A| - d)) > 0$. Define the base-adapted progression step

~~~math
D_0(b) := \begin{cases}
\lfloor\log_2 K_0\rfloor + 1 & \text{if } 2 \le b \le K_0, \\
1 & \text{if } b > K_0,
\end{cases}
\qquad\text{so } b^{D_0(b)} > K_0 \text{ for every integer } b \ge 2. \tag{5}
~~~

**Lemma 2' (Progression block bound valid down to $b = 2$).** *Let $n \ge 1$, $s = \lfloor\delta n\rfloor$, $b \ge 2$, and let $L_{\mathrm{blk}} = \{r_0 + j D_0(b) : 0 \le j < m\} \subset \{s, s+1, \dots, n-1\}$ be an arithmetic progression of step $D_0(b)$ and length $m \ge 1$. For every $A \in \mathcal{A}$,*

~~~math
\mu\left\{\sum_{i \in L_{\mathrm{blk}}} \mathbf{1}_A(y_i) > m(|A| + d)\right\}
\le e^{-\rho m} + C_0^m T(b^s). \tag{6}
~~~

**Proof.** On the event, $\prod_{i \in L_{\mathrm{blk}}} Q_A(b^i x) > 1$ and $Q_A > 0$ on $\mathbb{T}$. Expanding $\prod_{i \in L_{\mathrm{blk}}} Q_A(b^i x)$ over rows $h = (h_i)_{i \in L_{\mathrm{blk}}} \in [-K_0, K_0]^{L_{\mathrm{blk}}}$, the zero row contributes $\widehat{Q_A}(0)^m < e^{-\rho m}$. Any nonzero row has a least occupied index $i_0 \ge r_0 \ge s$, and every higher index in $L_{\mathrm{blk}}$ satisfies $D_0(b) \mid (i - i_0)$, so $\xi(h) := \sum_{i \in L_{\mathrm{blk}}} h_i b^i$ satisfies $\xi(h) / b^{i_0} \equiv h_{i_0} \pmod{b^{D_0(b)}}$. Since $0 < |h_{i_0}| \le K_0 < b^{D_0(b)}$, $\xi(h) / b^{i_0}$ is a nonzero integer, forcing $|\xi(h)| \ge b^{i_0} \ge b^s$ and bounding the nonzero rows by $C_0^m T(b^s)$. ∎

**Proposition 2A (Universal $\mathcal{U}_{\sqrt{\log}}$ inverse-polynomial small-base and cone union).** *Assume $\mu \in \mathcal{U}_{\sqrt{\log}}$.*

1. *For **every** $0 < \lambda < L$ and **every** fixed $B > 0$ (with $\lambda$ independent of $B$),*
   ~~~math
   \Pr_\mu\Bigl(\exists\, n \ge N,\ \exists\, 2 \le b \le \lfloor e^{\lambda n}\rfloor : \text{base } b \text{ fails at length } n\Bigr)
   = O_{B,\epsilon,\lambda,\mu}\bigl(N^{-B}\bigr). \tag{7}
   ~~~
2. *If one assumes only a **single** fixed constant $T(H) \le C\exp(-c\sqrt{\log H})$ ($c > 0$ fixed, rather than $\forall A > 0$), then for each fixed $B > 0$ the bound $O_B(N^{-B})$ holds only below a $B$-dependent base cutoff $2 \le b \le \lfloor e^{\gamma_B n}\rfloor$ with $0 < \gamma_B < \frac{\delta c^2}{8(2(T_0+1)\log C_0 + B + 3)^2} \asymp c^2 / B^2 \to 0$ as $B \to \infty$.*
3. *Under $\mu \in \mathcal{U}_{\sqrt{\log}}$, for every fixed $\gamma > 0$ and every $b \ge e^{\gamma N}$, the ultra-long persistent tail satisfies $\sum_{n > 3N} \Pr_\mu(\text{base } b \text{ fails at length } n) = O(e^{-3NL/2})$ uniformly in $b \ge e^{\gamma N}$.*

**Proof.** *Claim (1):* Set $P = B + 3$ and $T_0 = P / \rho$. At horizon $n \ge 2/\delta$ (so $s = \lfloor\delta n\rfloor \ge \delta n / 2$), put $u = \log b + \log n > 1$ and $m_0 = \lceil T_0 u\rceil$. Partition $R_n = \{s, \dots, n-1\}$ (size $M = n - s \ge (1-\delta)n$) into its $D = D_0(b)$ residue classes $Q_0, \dots, Q_{D-1}$ modulo $D$, of sizes $M_0, \dots, M_{D-1}$. Failure at $(b,n)$ forces excess $> d$ on some $A \in \mathcal{A}$ over $R_n$, hence over at least one $Q_r$. Because $2 \le b \le K_0$ has $m_0 \le \lceil T_0(\log K_0 + \log n)\rceil = O_B(\log n)$ while $M_r \ge \frac{(1-\delta)n}{\lfloor\log_2 K_0\rfloor + 1} - 1 = \Theta(n)$, there exists $N_1$ such that for all $n \ge N_1$, every $2 \le b \le K_0$ satisfies $M_r > m_0$. Whenever $M_r > m_0$, write $M_r = \ell m_0 + \tilde{r}$ ($\ell \ge 1$, $0 \le \tilde{r} < m_0$) and split $Q_r$ into $\ell - 1$ progression blocks of length $m_0$ and one final progression block of length $m_0 + \tilde{r} \in [m_0, 2m_0)$ (at most $\sum_{r=0}^{D-1}\lfloor M_r/m_0\rfloor \le n$ blocks across all classes). Whenever $M_r \le m_0$ (possible only for $b > K_0$, where $D = 1$ and $M_0 = M \le m_0 < 2m_0$), keep $R_n$ as one block of length $M \ge (1-\delta)n$. Uniformly for $2 \le b \le e^{\lambda n}$ and $n \ge 2/\delta$, $\frac{u}{\sqrt{s\log b}} = \sqrt{\frac{\log b}{s}} + \frac{\log n}{\sqrt{s\log b}} \le \sqrt{\frac{2}{\delta}}\bigl(\sqrt{\lambda} + \frac{1}{\sqrt{\log 2}}\bigr) =: L_0$. Choosing $A = L_0(2(T_0 + 1)\log C_0 + P)$ in $\mathcal{U}_{\sqrt{\log}}$ and $N_2 \ge N_1$ with $2^{\lfloor\delta N_2\rfloor} \ge H_A$, Lemma 2' gives $C_0^m T(b^s) \le (bn)^{-P}$ on every block, $e^{-\rho m} \le (bn)^{-P}$ on split blocks, and $e^{-\rho M} \le e^{-\rho(1-\delta)n}$ on the single block ($M \le m_0$). Summing over $2 \le b \le \lfloor e^{\lambda n}\rfloor$ and $n \ge N \ge N_2$ yields

~~~math
|\mathcal{A}| \sum_{n=N}^\infty \left(e^{-a_0 n} + 2n \sum_{b=2}^\infty (bn)^{-(B+3)}\right)
= O_{B,\epsilon,\lambda,\mu}\bigl(N^{-(B+1)}\bigr).
~~~

*Claim (2):* With a single constant $c$, replacing $\lambda$ by $\gamma_B$ gives $\limsup_{n\to\infty}\sup_{2\le b\le e^{\gamma_B n}}\frac{u}{\sqrt{s\log b}} \le \sqrt{2\gamma_B/\delta}$, which lies strictly below $\frac{c}{2(T_0+1)\log C_0 + P}$ when $\gamma_B$ satisfies the stated bound.

*Claim (3):* Choose fresh majorants with $(1-\delta)\rho > 2L/3$. For any $b \ge e^{\gamma N}$ and $n > 3N$ ($b > K_0 \implies D_0(b) = 1$), split horizons along the cone $\log b \le L n$:
- On $n > 3N$ with $\log b > L n$: one full block has $\sqrt{s\log b} \ge \sqrt{\delta L/2}\,n$, so choosing $A_1 > \sqrt{2/(\delta L)}(\log C_0 + L)$ in $\mathcal{U}_{\sqrt{\log}}$ bounds the probability by $|\mathcal{A}|(e^{-2nL/3} + e^{-nL}) \ll e^{-2nL/3}$.
- On $n > 3N$ with $e^{\gamma N} \le b \le e^{L n}$: apply the variable-block decomposition of Claim (1) with $\lambda$ replaced by $L$ in the $u/\sqrt{s\log b}$ ratio (note we do **not** sum over $e^{Ln}$ bases here — $b \ge e^{\gamma N}$ is a **single** base!) and exponent $P_1 := \lceil 2L/\gamma\rceil + 3$; one block ($M \le m_0$) costs $\le |\mathcal{A}|(e^{-2nL/3} + (bn)^{-P_1})$ and split blocks ($M > m_0$) cost $\le 2|\mathcal{A}| n(bn)^{-P_1}$. Since $b^{-P_1} \le e^{-\gamma P_1 N} \le e^{-2NL}$, summing $e^{-2nL/3} + n e^{-2NL} n^{-P_1}$ over all $n > 3N$ gives $O(e^{-3NL/2})$ uniformly in $b \ge e^{\gamma N}$. ∎

**Proposition 2B (Sharp stretched-exponential small-base union and long-horizon tail for $1/2 < \beta < 1$).** *Assume (1) holds with $1/2 < \beta < 1$ and $c > 0$.*

1. *For **every** $0 < \lambda < L$, there exists $c_* = c_*(\beta, c, \epsilon, \lambda) > 0$ such that*
   ~~~math
   \Pr_\mu\Bigl(\exists\, n \ge N,\ \exists\, 2 \le b \le \lfloor e^{\lambda n}\rfloor : \text{base } b \text{ fails at length } n\Bigr)
   \ll_{\mu,\epsilon,\lambda} \exp\bigl(-c_* N^\beta\bigr), \tag{8}
   ~~~
   *matching the base-$2$ exponent $\beta$ of the purely singular witness $\mu_{\beta,\mathrm{sing}}$ in (4).*
2. *For every $\gamma > 0$ and every $b \ge e^{\gamma N}$, $\sum_{n > 3N} \Pr_\mu(\text{base } b \text{ fails at length } n) \ll e^{-3NL/2} + N^{2-\beta}\exp(-c_6 N^{2\beta}) = O(e^{-3NL/2})$.*

**Proof.** Keep $d, \rho, \delta, \mathcal{A}, K_0, C_0, D_0(b)$ from (5) ($a_0 = (1-\delta)\rho - \lambda > 0$). Set $\kappa_0 := \frac{c}{2(\rho + 2\log C_0 + 1)} > 0$ and, for $n \ge 2/\delta$ ($s = \lfloor\delta n\rfloor \ge \delta n/2$) and $b \ge 2$, define the stretched-exponential progression block size

~~~math
m_0(b, n) := \left\lceil \kappa_0 (s\log b)^\beta \right\rceil \ge 1.
~~~

For $2 \le b \le K_0$, $m_0(b,n) = O(n^\beta) = o(n)$ ($\beta < 1$), so for all large $n$ every residue class modulo $D_0(b)$ satisfies $M_r > m_0(b,n)$. Partitioning each residue class into progression blocks of length $m \in [m_0(b,n), 2m_0(b,n))$ when $M_r > m_0(b,n)$ (and keeping one block of length $M \ge (1-\delta)n$ when $b > K_0$ and $M \le m_0(b,n)$), Lemma 2' gives $2 m_0 \log C_0 \le \frac{c}{2}(s\log b)^\beta + 2\log C_0$, whence $C_0^m T(b^s) \le C C_0^2 \exp(-\frac{c}{2}(s\log b)^\beta)$ in both cases, while $e^{-\rho m} \le \exp(-\rho\kappa_0(s\log b)^\beta)$ on split blocks and $e^{-\rho M} \le e^{-\rho(1-\delta)n}$ on the single block. Putting $c_1 := \min(\rho\kappa_0, c/2)(\delta/2)^\beta > 0$, we obtain for every $2 \le b \le \lfloor e^{\lambda n}\rfloor$:

~~~math
\Pr_\mu\bigl(\text{fail at } (b, n)\bigr)
\le |\mathcal{A}|\Bigl(\mathbf{1}_{\{M \le m_0\}} e^{-\rho(1-\delta)n} + (1 + C C_0^2) n \exp\bigl(-c_1 n^\beta(\log b)^\beta\bigr)\Bigr).
~~~

Summing $\mathbf{1}_{\{M \le m_0\}} e^{-\rho(1-\delta)n}$ over $b \le e^{\lambda n}$ costs $\le e^{-a_0 n}$. For the second sum, write $\exp(-c_1 n^\beta(\log b)^\beta) = b^{-2} \exp(-F_n(\log b))$ with $F_n(u) := c_1 n^\beta u^\beta - 2u$ on $u \in [\log 2, \lambda n]$. Because $0 < \beta < 1$, $F_n''(u) = -c_1\beta(1-\beta)n^\beta u^{\beta-2} < 0$, so $F_n$ is **strictly concave** and minimized at an endpoint:

~~~math
F_n(\log 2) = c_1(\log 2)^\beta n^\beta - 2\log 2,
\qquad
F_n(\lambda n) = c_1\lambda^\beta n^{2\beta} - 2\lambda n.
~~~

Because **$\beta > 1/2 \iff 2\beta > 1 > \beta$**, for all large $n$ the right endpoint dominates ($n^{2\beta} \gg n \gg n^\beta$) and $\min_{[\log 2, \lambda n]} F_n = F_n(\log 2) \ge \frac{1}{2} c_1(\log 2)^\beta n^\beta$. Summing $b^{-2}$ over $b \ge 2$ and then summing $e^{-a_0 n} + n\exp(-\frac{1}{2}c_1(\log 2)^\beta n^\beta)$ over $n \ge N$ establishes (8) for any $0 < c_* < \frac{1}{2}c_1(\log 2)^\beta$. Claim (2) follows identically from the single-base bound at $b \ge e^{\gamma N}$ (with fresh majorants satisfying $(1-\delta)\rho > L/2$), since $\sum_{n > 3N}\bigl(e^{-nL/2} + n\exp(-c_1(\gamma N)^\beta n^\beta)\bigr) \ll e^{-3NL/2} + N^{2-\beta}\exp(-c_1 \gamma^\beta 3^\beta N^{2\beta}) = O(e^{-3NL/2})$ for $2\beta > 1$. ∎

---

## 3. Fine-scale arc-mass modulus, top-time bandwidth, and anisotropic single-shift transfer

### 3.1 Fejér non-Hölder arc-mass modulus and preservation of `GF-700` §2

Let $\omega_\mu(w) := \sup_{t \in \mathbb{T}} \mu(B(t, w))$ for $0 < w \le 1/4$, where $B(t, w) = \{x \in \mathbb{T} : d_{\mathbb{T}}(x, t) \le w\}$. Putting $M = \lfloor 1/(4w)\rfloor \ge 1$, the translated Fejér kernel $F_{M-1}(x - t) \ge \frac{4}{\pi^2} M \mathbf{1}_{B(t,w)}(x)$ gives, for **any** integer split $1 \le M_1 \le M$:

~~~math
\frac{4}{\pi^2} M\,\mu\bigl(B(t, w)\bigr)
\le \sum_{|h| < M}\left(1 - \frac{|h|}{M}\right) e^{-2\pi i h t}\widehat{\mu}(h)
\le (2M_1 - 1) + 2(M - M_1) T(M_1)
\implies \omega_\mu(w) \le \frac{\pi^2}{2}\left(\frac{M_1}{M} + T(M_1)\right). \tag{9}
~~~

Choosing $M_1 = \lfloor M^{1/2}\rfloor$ shows $\lim_{w \downarrow 0} \omega_\mu(w) = 0$ whenever $T(H) \to 0$. Hence **every** Rajchman measure — in particular every $\mu \in \mathcal{U}_{\sqrt{\log}}$ and every $\mu$ satisfying (1) — is **atomless** ($\mu(\{t\}) = 0$ for all $t \in \mathbb{T}$). Inspecting [GF-700 §2](../../notes/phase96/Fluctuations/README.md), neither the Riemann–Darboux squeeze from arc indicators $g = \mathbf{1}_{[u,v)}$ to all $g \in \mathcal{G}_\mu$ nor the dominated-convergence upgrade of $r_N / a_N \to W$ from pointwise convergence on $[0,1)\setminus\{0, p_*, 1-p_*\}$ to $L^s(\mu)$ ($1 \le s < \infty$) uses polynomial ball decay $w^\theta$: both require **only atomlessness** ($\mu(\text{dyadic rationals}) = 0$ and $\mu(\{0, p_*, 1-p_*\}) = 0$).

However, under sub-polynomial decay $T(H) \le C\exp(-\Psi(\log H))$ ($\beta < 1$), taking $M_1 = \lfloor M^{1/2}\rfloor$ in (9) yields only the **non-Hölder** arc-mass bound

~~~math
\omega_\mu(w) \le \frac{\pi^2}{2}\Bigl(\lfloor 1/(4w)\rfloor^{-1/2} + C\exp\bigl(-\Psi(\log\lfloor\lfloor 1/(4w)\rfloor^{1/2}\rfloor)\bigr)\Bigr), \tag{10}
~~~

which decays as $\exp\bigl(-c'(\log(1/w))^\beta\bigr)$ under (1) and is **sharp up to constants in the exponent** on the purely singular measure $\mu_{\beta,\mathrm{sing}}$ of Proposition 1(3).

### 3.2 Physical jump-smoothing bias: why polynomial shift width on $y_0$ genuinely fails for $\beta < 1$

Suppose one retains [GF-700 §4](../../notes/phase96/Fluctuations/README.md)'s **polynomial** shift width $w_0 = N^{-D_1}$ ($D_1$ fixed) on the shared zeroth point $\tilde{Y}_0 = \{x + S_0\}$ ($S_0 \sim \psi^{(0)}$, where $\psi^{(0)}(-u) = \psi^{(0)}(u)$ is an even density concentrating mass $\ge 1 - o(1)$ on $[-w_0, w_0]$ and $\ge 1/4$ on $[w_0/100, w_0]$ — or simply $\int_0^{1/2} \psi^{(0)}(u)\,du = 1/2$ by evenness). At $k = 1, j = 0$, the main-term density $(\mu * \psi^{(0)})(t_0)\cdot 1$ evaluates to $\int_{\mathbb{T}} g(t_0) r_N(t_0)\,d(\mu * \psi^{(0)})(t_0) = \int_{\mathbb{T}} ((g r_N) * \psi^{(0)})(x)\,d\mu(x)$. Whenever $g(t) W(t)$ has a jump discontinuity of nonzero height $\Delta_* \ne 0$ at $t_* \in \mathbb{T}$, translating $\mu_{\beta,\mathrm{sing}}$ by $t_*$ ($\tilde{\mu}(E) := \mu_{\beta,\mathrm{sing}}(E - t_*)$, which preserves $|\widehat{\tilde{\mu}}(h)| = |\widehat{\mu_{\beta,\mathrm{sing}}}(h)|$ identically!) places singular mass $\ge \exp(-c_0(\log_2(1/w_0) + O(1))^\beta)$ in $[t_*, t_* + c_1 w_0)$, of which the symmetric shift $S_0$ sends a bounded positive fraction across $t_*$ to the opposite side of the jump. This creates a **genuine main-term bias**

~~~math
\left|\int_{\mathbb{T}} g r_N\,d(\tilde{\mu} * \psi^{(0)}) - \int_{\mathbb{T}} g r_N\,d\tilde{\mu}\right|
\ge c' |\Delta_*| a_N \exp\Bigl(-c_0\bigl(\log_2(1/w_0) + O(1)\bigr)^\beta\Bigr).
~~~

Every one of the following has a strict jump $\Delta_* \ne 0$:
- **Any localized arc indicator** $g = \mathbf{1}_I$ ($I \subsetneq \mathbb{T}$ nonempty), at both endpoints of $I$;
- **Fixed positive excess** on $J = [u_J, v_J)$ even at $g \equiv 1$, where $W = f_J$ jumps by $w_1 - w_0 = \frac{\epsilon}{p(1-p)} > 0$ at $u_J$ and $v_J$;
- **Star discrepancy** even at $g \equiv 1$: for $0 < \epsilon < 1/2$, $\Phi'(1/2) = \log\frac{1+2\epsilon}{1-2\epsilon} - 4\epsilon = 2\sum_{m=1}^\infty \frac{(2\epsilon)^{2m+1}}{2m+1} > 0$ (while for $\epsilon \ge 1/2$, $p_* < 1 - \epsilon \le 1/2$), so **$0 < p_* < 1/2 < 1 - p_* < 1$ holds strictly for every $\epsilon \in (0,1)$**, and $W_{\mathrm{star}} = \frac{1}{2}(f_{[0,p_*)} + f_{[1-p_*,1)})$ has two strict jumps of height $\frac{\epsilon}{2 p_*(1-p_*)} > 0$ at $t_* = p_*$ and $t_* = 1 - p_*$ (whereas $W_{\mathrm{star}}(0^+) = W_{\mathrm{star}}(1^-)$ is continuous across $0$).

At any polynomial width $w_0 = N^{-D_1}$ and $\beta < 1$, $\exp(-c_0(D_1\log_2 N)^\beta) \gg N^{-B}$ for **every** $B > 0$ (in particular $\gg 1/N$), destroying Proposition 3's $O(N^{-B} a_N^{k+j})$ error, Theorem 1(4)'s summable $O(N^{-5})$ Borel–Cantelli bound, and Theorem 1(5)'s $o(1/N)$ prime-winner accuracy (as well as the $N^2 h_N$ fourth-moment sum, which multiplies per-base good-tuple relative error by $N^2$). By Bernstein's inequality for any probability density $\psi^{(0)} \ge 0$ of degree $K_0$ with $\int_{|u|\le w_0}\psi^{(0)} \ge 1/2$, one has $\frac{1}{4w_0} \le \|\psi^{(0)}\|_{L^\infty} \le 2K_0 + 1$, so **quasi-polynomial zeroth-point bandwidth $\log K_0 \ge \log(1/w_0) - O(1) \ge \Psi^{-1}((B + O(1))\log N)$ is unconditional**.

*(The sole exception where $g W$ is jump-free is **Extreme discrepancy** ($W \equiv 1$) with $g \equiv 1$ — or $g \in C^1(\mathbb{T})$ — and the auxiliary post-zero indicator $X_{b,\mathrm{pos}}$, where directed circular arc spans between two distinct labels always contain at least one free Lebesgue-uniform endpoint and pay $O(N^2 w a_N)$ pointwise uniformly in $t_0 \in \mathbb{T}$, with zero $\omega_\mu$ penalty.)*

### 3.3 Isotropic vs. anisotropic single-shift transfer (closing $1/2 < \beta < 1$ and $\mathcal{U}_{\sqrt{\log}\cdot\log\log}$)

Write $X_b$ for either the instantaneous failure indicator at $N$ or the persistent indicator truncated to $N \le n \le M_N := N + s_N - 1 < 2N$ ($s_N = \lceil C_B \log N\rceil$), with independent comparison quantities $a, r(t) \asymp a_N$.

1. **Isotropic quasi-polynomial shift (`GF-700` §4 directly adapted with $w_0 = w_1 = w_N$):**
   Under (1) with $1/2 < \beta < 1$, setting $\kappa_B := \bigl(\frac{3(B+2)}{c}\bigr)^{1/\beta}$, $w_N := \exp\bigl(-\kappa_B(\log N)^{1/\beta}\bigr)$, $M := \lceil N^2 / w_N\rceil$, and $K_N := N(M-1)$ in `GF-700` §4's single kernel $\psi \propto |M^{-1}\sum_{m<M} e^{2\pi i m u}|^{2N}$ gives $\omega_\mu(2w_N) \ll N^{-(B+2)}$ by (10) (since $\log M_1 = \frac{1}{2}\kappa_B(\log N)^{1/\beta} - O(1) \ge 3^{-1/\beta}\kappa_B(\log N)^{1/\beta}$ as $3^{1/\beta} > 3 > 2$), bad-shift probability $\le O_k(N) 3M N^{-4N} = e^{-\Omega(N\log N)}$ (since $1/\beta < 2 \implies (\log N)^{1/\beta} = o(N\log N)$), and $\log(2K_N + 1) \le 2\kappa_B(\log N)^{1/\beta}$. On a $\xi$-good tuple, across all levels $1 \le d \le M_N < 2N$,
   ~~~math
   \frac{(kd + 1)\log(2K_N + 1)}{c(\xi N d)^\beta}
   \le \frac{2(k+1)\kappa_B}{c\xi^\beta}\cdot\frac{d^{1-\beta}(\log N)^{1/\beta}}{N^\beta}
   \ll_{k,B,\mu,\xi} \frac{(\log N)^{1/\beta}}{N^{2\beta - 1}} \longrightarrow 0
   \qquad (\beta > 1/2),
   ~~~
   giving $\|\mathcal{R}\|_{L^\infty} \le 2C\exp(-\frac{1}{2}c\xi^\beta N^\beta)$ and closing $1/2 < \beta < 1$. **However**, near $\beta = 1/2$ along $\Psi(u) = c u^{1/2}(\log u)^\kappa$, isotropic shifting forces $\log K_N \asymp (\log N)^2 / (\log\log N)^{2\kappa}$ and multiplies it by $kd \asymp kN$ at top time $d \asymp N$, requiring $N(\log N)^\kappa \gg N(\log N)^2 / (\log\log N)^{2\kappa}$, i.e. **$\kappa \ge 2$** (failing for $0 < \kappa < 2$, and exposing why `GF-700` §8's uncoupled $\log K \asymp \log N$ substitution at $\kappa = 1$ was incomplete).

2. **Anisotropic two-bandwidth shift (sharp upgrade removing $N\cdot\log K_0$):**
   Instead, assign **separate** shift kernels to the single shared zeroth point $y_0 = \{x\}$ and the $k M_N$ positive-time points $(y_{\ell,i})_{i \ge 1}$:
   - *Positive-time kernel $\psi^{(1)}$ (polynomial bandwidth):* Set $w_1 := N^{-B-4}$, $M_1 := \lceil N^{B+6}\rceil$, $K_1 := N(M_1 - 1) \le N^{B+7}$ ($\log(2K_1 + 1) \le (B+8)\log N$ for large $N$), and $\psi^{(1)}(u) \propto |M_1^{-1}\sum_{m<M_1} e^{2\pi i m u}|^{2N}$, so $\Pr(|S_{\ell,i}| > w_1) \le 3 M_1 N^{-4N}$.
   - *Zeroth-point kernel $\psi^{(0)}$ (quasi-polynomial bandwidth):* Set
     ~~~math
     w_0 := \begin{cases}
     \exp\bigl(-\kappa_B(\log N)^{1/\beta}\bigr) & \text{under (1) with } 1/2 < \beta < 1,\ \kappa_B = \bigl(\frac{3(B+2)}{c}\bigr)^{1/\beta}, \\
     \exp\bigl(-(\log N)^2\bigr) & \text{under } \mu \in \mathcal{U}_{\sqrt{\log}\cdot\log\log},
     \end{cases} \tag{11}
     ~~~
     with $M_0 := \lceil N^2 / w_0\rceil$, $K_0 := N(M_0 - 1)$ ($\log(2K_0 + 1) = \log(1/w_0) + O(\log N) = O((\log N)^2) = o(N)$), and $\psi^{(0)}(u) \propto |M_0^{-1}\sum_{m<M_0} e^{2\pi i m u}|^{2N}$. By (10) (choosing $A_0 = 2(B+3)$ in $\mathcal{U}_{\sqrt{\log}}$ for the second branch), $\omega_\mu(2w_0) \ll N^{-(B+2)}$ and $w_0 \le w_1$ for all large $N$, while $\Pr(|S_0| > w_0) \le 3 M_0 N^{-4N} = e^{-\Omega(N\log N)}$.

   Fix $0 < \xi < \gamma/2$. Call $(b_1, \dots, b_k)$ ($b_\ell \ge e^{\gamma N}$) **$(\xi, K_0, K_1)$-exceptional** if there exist integers $|h_0| \le K_0$ and $|h_{\ell,i}| \le K_1$ ($1 \le \ell \le k$, $1 \le i \le M_N$), with highest occupied positive time $d = \max\{i \ge 1 : \exists \ell,\, h_{\ell,i} \ne 0\} \ge 1$, such that

   ~~~math
   \left|h_0 + \sum_{\ell=1}^k \sum_{i=1}^d h_{\ell,i} b_\ell^i\right| < e^{\xi N d}; \tag{12}
   ~~~

   otherwise call $(b_1, \dots, b_k)$ **$(\xi, K_0, K_1)$-good**. Because $K_0 = e^{o(N)}$ and $K_1 = N^{O(1)}$, for $k = 1$ **every** $b_1 \ge e^{\gamma N}$ is good for all large $N$: $|h_0 + \sum_{i=1}^d h_{1,i} b_1^i| \ge b_1^d - K_1\frac{b_1^d - b_1}{b_1 - 1} - K_0 \ge \frac{1}{2} e^{\gamma N d} > e^{\xi N d}$.

**Proposition 3' (Anisotropic single-shift rare-event transfer).** *Assume either (1) with $1/2 < \beta < 1$ and $c > 0$, or $\mu \in \mathcal{U}_{\sqrt{\log}\cdot\log\log}$. Uniformly over all $(\xi, K_0, K_1)$-good tuples $(b_1, \dots, b_k)$ with $b_\ell \ge e^{\gamma N}$ (with no upper bound on $b_\ell$) and every half-open arc $I \subset \mathbb{T}$ ($g = \mathbf{1}_I$),*

~~~math
\mathbb{E}_\mu\!\left[g(x)\,r(x)^j \prod_{\ell=1}^k X_{b_\ell}(x)\right]
= \int_{\mathbb{T}} g(t)\,r(t)^{k+j}\,d\mu(t) + O_{k,j,B,\mu}\bigl(N^{-B} a_N^{k+j}\bigr). \tag{13}
~~~

**Proof.** Draw $x \sim \mu$, $S_0 \sim \psi^{(0)}$, $(S_{\ell,i}) \stackrel{\text{i.i.d.}}{\sim} \psi^{(1)}$, and $j$ auxiliary post-zero uniform rows $(U_{m,i}) \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathbb{T})$. Set $\tilde{Y}_0 = \{x + S_0\}$ and $\tilde{Y}_{\ell,i} = \{b_\ell^i x + S_{\ell,i}\}$. The joint Lebesgue density of $(\tilde{Y}_0, (\tilde{Y}_{\ell,i}), (U_{m,i}))$ equals $(\mu * \psi^{(0)})(t_0) + \mathcal{R}(t_0, (t_{\ell,i}))$, where at each last-occupied positive time $d \in \{1, \dots, M_N\}$ there are only **$(2K_0 + 1)(2K_1 + 1)^{kd}$** coefficient vectors:

~~~math
\|\mathcal{R}\|_{L^\infty(\mathbb{T}^{1+kM_N})}
\le \sum_{d=1}^{M_N} (2K_0 + 1)(2K_1 + 1)^{kd}\,T\bigl(e^{\xi N d}\bigr)
\le \begin{cases}
2C\exp\bigl(-\tfrac{1}{2}c\xi^\beta N^\beta\bigr) & \text{under (1) } (1/2 < \beta < 1), \\
2N\exp\bigl(-\sqrt{N}\log N\bigr) & \text{under } \mu \in \mathcal{U}_{\sqrt{\log}\cdot\log\log},
\end{cases} \tag{14}
~~~

where the second branch uses $(\log N)^2 + k(B+8)d\log N \le (\log N)^2 + k(B+8)\sqrt{2}\sqrt{Nd}\log N$ across $1 \le d < 2N$ and chooses $A = \frac{2k(B+8)\sqrt{2} + 4}{\sqrt{\xi}}$ in $\mathcal{U}_{\sqrt{\log}\cdot\log\log}$.

*Indispensability of rare-event Lebesgue volume for all $c > 0$ when $\beta < 1$:* Notice that in (14), $\|\mathcal{R}\|_{L^\infty}$ is **sub-exponential** in $N$ for **every** $c > 0$ and $\beta < 1$, so unlike the polynomial case ($\beta = 1$, where global TV failed only at small $\sigma$), $\|\mathcal{R}\|_{L^\infty}$ is **always** vastly larger than $a_N^{k+j} \asymp e^{-(k+j)LN}$! Define the anisotropic box $\mathcal{N}_{w_0, w_1}(y_0, y_\bullet) := \{(y'_0, y'_\bullet) : d_{\mathbb{T}}(y'_0, y_0) \le w_0,\ d_{\mathbb{T}}(y'_i, y_i) \le w_1\ \forall i \ge 1\}$ and its upper/lower failure envelopes $\mathcal{U}_{w_0, w_1}, \mathcal{L}_{w_0, w_1}$ and $g_{w_0}^\pm$. Because $w_0 \le w_1 = o(1/N)$, $\mathcal{U}_{w_0, w_1}(t_0, y_\bullet) \le \mathcal{U}_{w_1, w_1}(t_0, y_\bullet)$ has $M_N$-dimensional Lebesgue volume $\le C_* a_N$ for every $t_0 \in \mathbb{T}$, so the product upper support $\mathcal{E}^+$ has Lebesgue volume $\le (C_* a_N)^{k+j}$, and $\|\mathcal{R}\|_{L^\infty}\cdot\mathrm{Leb}(\mathcal{E}^+) \ll N^{-B} a_N^{k+j}$.

*Anisotropic singular boundary and invariant-zeroth-rank star control:* Under $(\mu * \psi^{(0)})(t_0)\cdot 1$, couple $\tilde{Y}_0 = \{t_0 + S_0\}$ ($t_0 \sim \mu$, $S_0 \sim \psi^{(0)}$) independently of i.i.d. uniform post-zero rows $V_{1,\bullet}, \dots, V_{k+j,\bullet}$ (unshifted!). Whenever $|S_0| \le w_0$, $\mathcal{N}_{w_0, w_1}(\{t_0 + S_0\}, V_{r,\bullet}) \subset \mathcal{N}_{2w_0, w_1}(t_0, V_{r,\bullet})$. Write $u_{2w_0, w_1}(t_0) = \mathbb{E}_V[\mathcal{U}_{2w_0, w_1}(t_0, V_\bullet)]$ and $v_{2w_0, w_1}(t_0) = \mathbb{E}_V[\mathcal{L}_{2w_0, w_1}(t_0, V_\bullet)]$. Here $\int (g_{2w_0}^+ - g_{2w_0}^-)\,d\mu \le 2\omega_\mu(2w_0) \ll N^{-(B+2)}$. For $\int (u_{2w_0, w_1} - v_{2w_0, w_1})\,d\mu$ across $n \in [N, M_N]$:
- *Fixed arc $J = [u_J, v_J)$:* Ambiguity requires $\mathcal{U}_{2w_1, 2w_1} = 1$ together with either $d_{\mathbb{T}}(t_0, \{u_J, v_J\}) \le 2w_0$ (costing $O((\log N)\omega_\mu(2w_0) a_N)$) or $d_{\mathbb{T}}(V_i, \{u_J, v_J\}) \le w_1$ for some $i \ge 1$ (Lebesgue probability $\le 4w_1$ per $i$, costing $O(N(\log N) w_1 a_N)$).
- *Extreme discrepancy:* $\mathcal{U}_{2w_0, w_1} - \mathcal{L}_{2w_0, w_1} \le \mathcal{U}_{2w_1, 2w_1} - \mathcal{L}_{2w_1, 2w_1}$, which costs $O(N^2 w_1 a_N)$ pointwise uniformly in $t_0 \in \mathbb{T}$.
- *Star discrepancy:* Decompose $\{\mathcal{U}_{2w_0, w_1} = 1,\ \mathcal{L}_{2w_0, w_1} = 0\}$ at horizon $n$ into:
  1. $d_{\mathbb{T}}(t_0, 0) \le 2w_0$ with $\mathcal{U}_{2w_1, 2w_1} = 1$: costs $O((\log N)\omega_\mu(2w_0) a_N)$;
  2. $\exists\, i \in \{1, \dots, n-1\}$ with $d_{\mathbb{T}}(V_i, 0) \le w_1$ or $d_{\mathbb{T}}(V_i, t_0) \le 2w_0 + w_1 \le 3w_1$, together with $\mathcal{U}_{2w_1, 2w_1} = 1$: for **every fixed $t_0$**, $V_i$ has Lebesgue probability $\le 8w_1$ and the remaining $n - 2$ uniforms cost $O(e^{-nI(\epsilon)})$, summing over $i$ and $n$ to $O(N(\log N) w_1 a_N)$;
  3. Neither (1) nor (2) holds: then throughout $\mathcal{N}_{2w_0, w_1}(t_0, V_\bullet)$, no coordinate wraps across $0$ and **no post-zero coordinate $y'_i$ crosses $y'_0$** ($V_i < t_0 \implies y'_i \le V_i + w_1 < t_0 - 2w_0 \le y'_0$, and symmetrically for $V_i > t_0$). Hence the sorted rank $r_0 = 1 + \sum_{i=1}^{n-1}\mathbf{1}_{\{V_i < t_0\}} \in \{1, \dots, n\}$ of $y'_0$ is **invariant** across $\mathcal{N}_{2w_0, w_1}(t_0, V_\bullet)$, while $L^\infty$-contraction of sorting applied separately to $\{i \ge 1 : V_i < t_0\}$ and $\{i \ge 1 : V_i > t_0\}$ moves every sorted rank $z_r(y'_\bullet)$ ($r \ne r_0$) by at most **$w_1$**. Writing $D_n^\star(y') = \max\bigl(M_0(y'_0), M_{\mathrm{pos}}(y'_\bullet)\bigr)$ with $M_0(y'_0) = \max(\frac{r_0}{n} - y'_0, y'_0 - \frac{r_0-1}{n})$ ($|M_0(y'_0) - M_0(t_0)| \le 2w_0$) and $M_{\mathrm{pos}}(y'_\bullet) = \max_{r \ne r_0}\max(\frac{r}{n} - z_r(y'_\bullet), z_r(y'_\bullet) - \frac{r-1}{n})$ ($|M_{\mathrm{pos}}(y'_\bullet) - M_{\mathrm{pos}}(V_\bullet)| \le w_1$), crossing $\epsilon$ requires either $|M_0(t_0) - \epsilon| \le 2w_0$ ($2n$ deterministic $t_0$-intervals of width **$4w_0$** times $O(e^{-nI(\epsilon)})$ on the $n-1$ free uniforms, totaling $O(N\omega_\mu(2w_0) a_N)$) or $|M_{\mathrm{pos}}(V_\bullet) - \epsilon| \le w_1$ (a post-zero label $V_i$ in a width-$2w_1$ interval of Lebesgue probability $2w_1$ times $O(e^{-nI(\epsilon)})$ on the remaining $n-2$ uniforms, totaling $O(N^2 w_1 a_N)$).

Telescoping conditional on $t_0$ yields total main-term error $\ll_{k,j} (\omega_\mu(2w_0) + N\omega_\mu(2w_0) + N^2 w_1) a_N^{k+j} \ll N^{-(B+1)} a_N^{k+j}$, proving (13). ∎

---

## 4. Exceptional-tuple counts, the $\beta \le 2/3$ Vandermonde cutoff bug, and full transfer

### 4.1 Auditing exceptional-tuple counts (`GF-700` Lemmas 4 & 6(1)) under quasi-polynomial $K_0$

In (12), $\log K_0 = O((\log N)^2) = o(N)$ implies $K_0 \le e^{\xi N}$ for all large $N$, while $K_1 \le N^{B+7}$ is **polynomial**:
- **Single-shell $k$-tuples (`Lemma 4'` on $\mathcal{B} \subset [H N^{-A}, H N^A]$, $|\mathcal{B}| = M_0$, $B_0 = H N^{-A} \ge e^{\gamma N}$):** At $d = 1$, for each of the $(2K_1 + 1)^k = N^{O_k(1)}$ nonzero vectors $(h_{1,1}, \dots, h_{k,1})$, existence of $|h_0| \le K_0$ satisfying (12) implies $|\sum_{\ell=1}^k h_{\ell,1} b_\ell| < K_0 + e^{\xi N} \le 2e^{\xi N}$, allowing at most $1 + 4e^{\xi N}$ values of $b_a$ at fixed $(b_\ell)_{\ell \ne a}$. At $d \ge 2$, $|h_0| \le K_0 \le e^{\xi N} < e^{\xi N d} < \frac{P}{B_0}$ ($\xi < \gamma/2$, $P \ge B_0^d$), while lower positive terms are bounded by $\frac{2k K_1}{B_0} P$, giving the **purely polynomial** bound $M_0^{k-1} N^{O_k(1)}$ at $d \ge 2$ and total count $\le M_0^{k-1} N^{O_k(1)}(1 + e^{\xi N})$. *(Even under the isotropic choice $K_1 = K_0 = \exp(O((\log N)^{1/\beta}))$ for $1/2 < \beta < 1$, $\theta_N = \frac{(2k+2)K_0}{B_0} = e^{-\gamma N + o(N)} < 1/3$ still holds and the count $M_0^{k-1} K_0^{O_k(1)} N^{O_k(1)}(1 + e^{\xi N}) = M_0^{k-1} e^{\xi N + o(N)}$ is still absorbed by the exponential margin below.)*
- **Unbounded-scale distinct pairs (`Lemma 6(1)'` on $\mathcal{B}_0 \subset [e^{\gamma N}, \infty)$, $|\mathcal{B}_0| = M_0$):** Orienting $b > c \ge e^{\gamma N}$, at $d = 1$ there are $\le K_1^2$ pairs $(u,v) \in [1, K_1]^2$ and $|vc - ub| < K_0 + e^{\xi N} \le 2e^{\xi N}$ allows $\le 1 + 4e^{\xi N}$ smaller partners $c < b$ per $(b, u, v)$; at $d = \max(i,j) \ge 2$, $|h_0| \le K_0 < e^{\xi N d} < \max(b^i, c^j)/c$ and Bernoulli's root-free bound $j|z - c| \le 24 K_1$ gives $\le M_0 N^2 K_1^2(1 + 48 K_1) = M_0 N^{O(1)}$ pairs, totaling $\le 2 M_0 N^{O(1)}(1 + e^{\xi N})$.

### 4.2 The hidden $\frac{1}{2} < \beta \le \frac{2}{3}$ failure in `GF-700` Lemmas 5 & 6(2), and decoupling $s_1$ from $B_{\mathrm{blk}}$

**Objection (breakdown of `GF-700` Lemmas 5 & 6(2) for $1/2 < \beta \le 2/3$).** In [GF-700 §§5–6](../../notes/phase96/Fluctuations/README.md), both Lemma 5 (Vandermonde near-relation deletion on $[H N^{-A}, H N^A]^k$) and Lemma 6(2) (unbounded-scale strict pair gain on $b > c \ge e^{\gamma N}$) discarded early indices $0 \le i < s := \lceil\sqrt{N}\rceil$ and set the near-relation cutoff to $T = e^{\gamma N s / 2} = \exp\bigl(\frac{1}{2}\gamma N\lceil\sqrt{N}\rceil\bigr)$, so $\log T \asymp N^{3/2}$. At the final integration step, the fixed-degree majorant product requires $C_0^{2kN} T_{\mathrm{Four}}(T) \to 0$. Under stretched-exponential decay (1),

~~~math
C_0^{2kN} \exp\bigl(-c(\log T)^\beta\bigr)
= \exp\Bigl(2k(\log C_0)N - \Theta\bigl(N^{\frac{3}{2}\beta}\bigr)\Bigr),
~~~

which **diverges exponentially whenever $\frac{3}{2}\beta < 1$, i.e. across $\frac{1}{2} < \beta < \frac{2}{3}$** (and fails for large $k \log C_0$ at $\beta = 2/3$)!

**Resolution (`Lemmas 5' & 6(2)'`: decoupling the early-time cut $s_1$ from the Vandermonde block length $B_{\mathrm{blk}}$).** Observe that `GF-700` conflated two independent parameters into one symbol $s$:
1. Keep the **Vandermonde matrix block length** $B_{\mathrm{blk}} := \lceil\sqrt{N}\rceil$ unchanged in Lemma 5! Partitioning $[s_1, M_N]$ into $O(\sqrt{N})$ consecutive blocks of length $B_{\mathrm{blk}} = \lceil\sqrt{N}\rceil$ keeps every shifted exponent $n_r \in [0, B_{\mathrm{blk}}]$, preserving the cofactor upper bound $N^{2A B_{\mathrm{blk}}} = e^{o(N)}$, the generalized Vandermonde lower bound $|\det M| \ge c_m N^{-2A m B_{\mathrm{blk}}} H^{-m(m-1)/2} = e^{-o(N)} H^{-m(m-1)/2}$, and the deleted-set cardinality $|\mathcal{D}| = O_{k,K_0}\bigl((N / B_{\mathrm{blk}})(\log N)^{k-1}\bigr) = O_{k,K_0}\bigl(\sqrt{N}(\log N)^{k-1}\bigr) = o(N)$.
2. Separately set the **early-time cut** in both Lemma 5 and Lemma 6(2) to
   ~~~math
   s_1 := \left\lfloor \frac{N}{\log\log N} \right\rfloor = o(N)
   \qquad (N \ge 16),
   \qquad
   T := \exp\Bigl(\tfrac{1}{2}\gamma N s_1\Bigr) = \exp\!\left(\Theta\!\left(\frac{N^2}{\log\log N}\right)\right). \tag{15}
   ~~~
   Because $k s_1 + |\mathcal{D}| = o(N)$, all omitted early and deleted positions are still absorbed by the fixed rounding slack! Every retained leader $P = b_a^i$ ($i \ge s_1$) satisfies $P \ge e^{\gamma N s_1}$, so $T / P \le \exp(-\frac{1}{2}\gamma N s_1) \ll H^{-D_3}$ ($D_3 = k^2 + 2$, $\log H \asymp N$) in Lemma 5 and $T < \frac{3}{4} c^{s_1}$ in Lemma 6(2). Finally:
   - Under (1) for **every $\beta > 1/2$**, $(\log T)^\beta \asymp \frac{N^{2\beta}}{(\log\log N)^\beta} \gg N$ (since $2\beta > 1$), so $C_0^{2kN} T(T) = \exp\bigl(O(N) - \Omega(N^{2\beta}/(\log\log N)^\beta)\bigr) \to 0$ super-exponentially!
   - Under **$\mu \in \mathcal{U}_{\sqrt{\log}\cdot\log\log}$** (and in particular at $\beta = 1/2$ for every $\kappa > 1$, or even $\kappa > 1/2$), $\sqrt{\log T}\,\log\log T \asymp \frac{N\log N}{\sqrt{\log\log N}} \gg N$, so $C_0^{2kN} T(T) \to 0$ super-exponentially there as well!

Thus $\mathbb{E}_\mu[\prod_{\ell=1}^k X_{b_\ell}] \le e^{-kNL + o(N)}$ on $[H N^{-A}, H N^A]^k$ and $\mathbb{E}_\mu[X_b X_c] = O(e^{-(L+\eta)N})$ on $b > c \ge e^{\gamma N}$ hold unconditionally across **all** $1/2 < \beta < 1$ and throughout $\mathcal{U}_{\sqrt{\log}\cdot\log\log}$.

### 4.3 Complete transfer theorem (`Theorem 1'` and `Proposition 7'`)

**Theorem 1' (Distributional, arbitrary-order, and marked-winner transfer for $1/2 < \beta < 1$ and $\mathcal{U}_{\sqrt{\log}\cdot\log\log}$).** *Let $\mu$ be any Borel probability measure on $\mathbb{T}$ satisfying (1) with $1/2 < \beta < 1$ and $c > 0$ (or, more generally, $\mu \in \mathcal{U}_{\sqrt{\log}\cdot\log\log}$). Write $\mathcal{E}_{\mathrm{sb}}(N) := \exp(-c_* N^\beta)$ under (1) (with $c_* > 0$ from Proposition 2B at $\lambda = L/2$), and $\mathcal{E}_{\mathrm{sb}}(N) := O_B(N^{-B})$ (for arbitrary $B > 0$, from Proposition 2A) under $\mu \in \mathcal{U}_{\sqrt{\log}\cdot\log\log}$. Then for all six tests of [GF-700 §1](../../notes/phase96/Fluctuations/README.md):*

1. **Natural-order mixed-Poisson and void laws (`GF-700` Theorem 1(1),(3)):** *Hold **verbatim** for every $z > 0$, integer $\ell \ge 0$, and $g \in \mathcal{G}_\mu$ (including rank versions for primes, fixed infinite progressions, and fixed $d$-th powers, as well as the fixed-interval lattice-defect survival mixtures and $\mu(J) \in \{0,1\}$ single-exponential collapse).*
2. **Prefactor-level single-base cost (`GF-700` Theorem 1(2)):** *Holds **verbatim** for every fixed $B > 0$ and $\gamma > 0$, uniformly over all $b \ge e^{\gamma N}$: $\mathbb{E}_\mu[X_b] = \int_{\mathbb{T}} r_N(t)\,d\mu(t) + O(N^{-B} a_N)$ and $\mathbb{E}_\mu[X_{b,\mathrm{pos}}] = a_{N,\mathrm{pos}}(1 + O(N^{-B}))$.*
3. **Arbitrary predetermined injective orders (`GF-700` Theorem 1(4)):** *Uniformly over all predetermined injective orders $\mathcal{L}_N$, $\log R = NL - \alpha\log N + O_{\Pr_\mu}(1)$, with $\Pr_\mu(R > t h_N) \le C' t^{-1} + C' N^{-5}$ for $1 \le t \le N^A$ and*
   ~~~math
   \Pr_\mu\bigl(R \le h_N / t\bigr) \le C' t^{-1} + C'\mathcal{E}_{\mathrm{sb}}(N)
   \qquad (\text{uniformly for all } t \ge 1;\ \le 2C' t^{-1} \text{ on } 1 \le t \le N^A),
   ~~~
   *and $|\log R - (NL - \alpha\log N)| \le (1 + \zeta)\log N$ eventually $\mu$-almost surely for each fixed $\zeta > 0$.*
4. **Residue equidistribution and prime winners (`GF-700` Theorem 1(5)):** *In unrestricted natural order, $\Pr_\mu(F \equiv d \bmod m) \to 1/m$ for every fixed $m \ge 1$ and residue $d$, and $\Pr_\mu(F \text{ prime}) = \Theta(1/N)$. Assuming $\pi(X) \sim X/\log X$ (**External input**), $\Pr_\mu(F \text{ prime}) \sim \frac{1}{NL}$; assuming $\pi(X; m, d) \sim \frac{X}{\varphi(m)\log X}$ for fixed $m$ and $\gcd(d,m) = 1$ (**External input**), $\Pr_\mu(F \text{ prime and } F \equiv d \bmod m) \sim \frac{1}{\varphi(m)NL}$; while for $\gcd(d,m) > 1$,*
   ~~~math
   \Pr_\mu\bigl(F \text{ prime and } F \equiv d \bmod m\bigr) = O_m\bigl(\mathcal{E}_{\mathrm{sb}}(N)\bigr) = o(1/N)
   ~~~
   *(replacing `GF-700`'s $e^{-\Omega(N)}$, which is false at $d = 2, m = 4$ under $\mu_{\beta,\mathrm{sing}}$ by (4)).*
5. **Minimal `A2` description-cost tightness (`GF-700` Proposition 7):** *$\Pr_\mu(C_x(N,\epsilon) \le \log_2 h_N - u) \le C' 2^{-u} + C'\mathcal{E}_{\mathrm{sb}}(N)$ uniformly for $u > 0$, $C_x(N,\epsilon) = \log_2 h_N + O_{\Pr_\mu}(1)$, and $|C_x(N,\epsilon) - \log_2 h_N| \le (1 + \zeta)\log_2 N$ eventually $\mu$-almost surely.*

**Verification of closure across §§5–7 of `GF-700`.** Choose $0 < \gamma < L/2$ and $0 < \xi < \min(\gamma/2, L, \eta)$.
- *Persistent truncation (`Lemma 2(2)` intermediate window $N + s_N < n \le 3N$):* For $b \ge e^{\gamma N} \ge e^{(\gamma/3)n}$ ($N \le n \le 3N$), Proposition 3' at $k = 1, j = 0, g \equiv 1$ gives $\Pr_\mu(\text{fail at } (b,n)) = \int r_n\,d\mu + O(n^{-B-2} a_n) = O(n^\alpha e^{-nL})$, summing over $N + s_N < n \le 3N$ to $O(N^{-B} h_N^{-1})$ for $C_B > 2B/L$; beyond $3N$, Propositions 2A(3) & 2B(2) give $O(e^{-3NL/2})$ per base $b \ge e^{\gamma N}$ (including for $d$-th powers $b_m = (m+1)^d \asymp h_N^d$, where $M_0 \asymp h_N$ ranks times $O(e^{-3NL/2})$ is $O(e^{-NL/2 + O(\log N)})$!).
- *Early ranks and small bases:* Through rank $\lfloor h_N / N^4\rfloor$ (or $\lfloor h_N / t\rfloor$), bases $< e^{\gamma N}$ cost $\mathcal{E}_{\mathrm{sb}}(N)$ persistently by Propositions 2A(1) & 2B(1), while the $\le h_N / t$ bases $\ge e^{\gamma N}$ each cost $O(a_N) = O(h_N^{-1})$, giving $O(t^{-1}) + O(\mathcal{E}_{\mathrm{sb}}(N))$.
- *Factorial moments and marked fourth central moment:* On $\mathcal{B} \subset [H N^{-A}, H N^A]$ ($M_0 \le e^{NL} N^{O(1)}$), $(\xi, K_0, K_1)$-exceptional $k$-tuples contribute $\le M_0^{k-1} N^{O_k(1)}(1 + e^{\xi N})(e^{-kNL + o(N)} + C_1^k a_N^k) \le e^{-(L-\xi)N + o(N)}$ after dividing by $a_N^j$, and good tuples contribute $\le M_0^k a_N^k O(N^{-B}) = N^{O(1)-B}$ by Proposition 3'. In Theorem 1'(4)'s late window $T_0 h_N < b \le N^2 h_N$ ($T_0 \ge 2$), expanding $(Z_b - m_b r(x))^4$ via $Z_b^q = \sum_{p=0}^q S(q,p)(Z_b)_p$ ($0 \le q \le 4$) keeps $m_b \ge h_N \asymp a_N^{-1}$ ($m_b a_N \ge c_0 > 0$), so taking $B = 6$ in Proposition 3' bounds good-tuple errors summed over $b \le N^2 h_N$ by $O(N^{-4}) = o(1/N)$ and exceptional tuples by $O(e^{-(L-\xi)N + o(N)}) \ll N^{-4}$, yielding formula (8) of `GF-700` §7 and completing every part. For $\gcd(d,m) > 1$, only prime divisors $p \mid \gcd(d,m)$ with $p \equiv d \bmod m$ can win, finitely many fixed bases $\le m$, whose union is bounded by $\mathcal{E}_{\mathrm{sb}}(N) = o(1/N)$ (taking $B = 2$ in $\mathcal{U}_{\sqrt{\log}\cdot\log\log}$). ∎

---

## 5. Summary audit matrix, objections, and missing steps before comparison

### 5.1 Complete Fourier-decay threshold matrix

| Fourier-decay hypothesis on $T(H) = \sup_{\|h\|\ge H}\|\widehat{\mu}(h)\|$ | Small-base union ($2 \le b \le e^{\lambda N}$, $\lambda < L$) | Fine-scale zeroth-point arc error $\omega_\mu(2w_0)$ | Top-time ($d \asymp N$) main-shell bandwidth (isotropic vs. anisotropic) | Full `GF-700` transfer status |
| --- | --- | --- | --- | --- |
| **Super-polynomial** $\exp(-c(\log H)^\beta)$, $\beta > 1$ | $O(e^{-c_0 N})$ (implies all $H^{-\sigma}$) | $O(w_0^\theta)$ ($\forall \theta < 1$) | Closes with polynomial $K = N^{O(1)}$ | **Proved** (already covered by `GF-700` $\forall \sigma > 0$) |
| **Polynomial** $C H^{-\sigma}$, $\sigma > 0$ ($\beta = 1$, $c = \sigma$) | $O(e^{-c_0 N})$ (tuned single residue block $D_0$, $\gamma < c_0/2$) | $O(w_0^\theta)$ ($0 < \theta < \min(1,\sigma)$) | Closes with polynomial $K = N^{O(1)}$ | **Proved in `GF-700`** |
| **Stretched-exponential** $C\exp(-c(\log H)^\beta)$, **$1/2 < \beta < 1$** ($c > 0$) | **Sharp $O(\exp(-c_* N^\beta))$** via variable-block progressions $m_0 \asymp (s\log b)^\beta$ | Non-Hölder $\exp(-c'(\log(1/w_0))^\beta)$; forces $\log(1/w_0) \asymp (\log N)^{1/\beta}$ | **Both close:** isotropic gives $\frac{(\log N)^{1/\beta}}{N^{2\beta-1}} \to 0$; anisotropic gives $\frac{\log N}{N^{2\beta-1}} \to 0$ | **Proved here** (`Theorem 1'`, small-base floors $O(\exp(-c_* N^\beta))$) |
| **Near $\beta = 1/2$, $\kappa \ge 2$:** $C\exp(-c\sqrt{\log H}(\log\log H)^\kappa)$ | $O_B(N^{-B})\ \forall B > 0$ (and $\exp(-c_*\sqrt{N}(\log N)^\kappa)$) | Forces $\log(1/w_0) \asymp \frac{(\log N)^2}{(\log\log N)^{2\kappa}}$ | **Both close:** isotropic $\frac{N(\log N)^2}{(\log\log N)^{2\kappa}} \ll N(\log N)^\kappa$ holds at $\kappa \ge 2$ | **Proved here** (both isotropic and anisotropic) |
| **Near $\beta = 1/2$, $1 < \kappa < 2$** (or universal **$\mathcal{U}_{\sqrt{\log}\cdot\log\log}$**) | $O_B(N^{-B})\ \forall B > 0$ via $m_0 = \lceil T_0\log(bn)\rceil$ | Forces $\log(1/w_0) \le (\log N)^2$ | **Isotropic FAILS** ($N\log K_0 \gg N(\log N)^\kappa$); **Anisotropic CLOSES** ($\log K_0 + kN\log K_1 \ll \Psi(\xi N^2)$) | **Proved here via anisotropic shift** (`Theorem 1'`, floor $O_B(N^{-B})$) |
| **Critical $\beta = 1/2, \kappa = 1$ (fixed $c > 0$):** $C\exp(-c\sqrt{\log H}\log\log H)$ | $O_B(N^{-B})\ \forall B > 0$ ($\in \mathcal{U}_{\sqrt{\log}}$) | Anisotropic $w_0 = \exp(-(\log N)^2)$ gives $O(N^{-B-2})$ | Isotropic fails $\forall c > 0$; anisotropic hits **constant-vs-constant** $2c\sqrt{\xi} > k(B+8)$ | Low-$k$ ($k \le 2$, e.g. `A2`/tightness) closes for large $c$; Bonferroni $k \to \infty$ **breaks** at fixed $c$ |
| **Universal $\mathcal{U}_{\sqrt{\log}}$** (e.g. $\kappa \in (0,1)$, or $\forall A\ \exists H_A: e^{-A\sqrt{\log H}}$) | **$O_B(N^{-B})\ \forall B > 0$** (`Proposition 2A(1)`) | Anisotropic $w_0 = \exp(-(\log N)^2)$ gives $O(N^{-B-2})$ | **Top-time barrier at $d = N$:** $(2K_1+1)^N = e^{\Omega(N\log N)}$ overwhelms $T(e^{\xi N^2})$ even at $k = 1$ | **Small-base union $O_B(N^{-B})$ proved; main-shell prefactor open/blocked** |
| **Single-constant $\beta = 1/2$:** $C\exp(-c\sqrt{\log H})$ ($c > 0$ fixed) | $O_B(N^{-B})$ only on shrinking $\gamma_B \asymp c^2/B^2 \to 0$ | Requires $\log(1/w_0) \asymp (B/c)^2(\log N)^2$ | Fails at $d = N$ ($e^{O(N)}$ vs $e^{\Omega(N\log N)}$) | **Blocked on both main shell and fixed-$\gamma$ small-base handover** |

### 5.2 Key objections to `GF-700` when testing $1/2 < \beta < 1$

1. **Objection 1 (Loss of Hölder ball decay and failure of polynomial shift width $w = N^{-D_1}$):** `GF-700` eq. (1) ($\mu(B(t,w)) \ll w^\theta$) fails for $\beta < 1$. On translates of $\mu_{\beta,\mathrm{sing}}$, any polynomial shift width $w = N^{-D_1}$ incurs $\ge c' a_N \exp(-c_0(D_1\log_2 N)^\beta) \gg N^{-B} a_N$ jump-smoothing bias across $\partial I$ ($g = \mathbf{1}_I$), $\partial J$ (fixed test), or $\{p_*, 1-p_*\}$ (star discrepancy), breaking $O(N^{-B} a_N^{k+j})$ transfer, Borel–Cantelli rank summability, and $o(1/N)$ prime-winner control unless $w_0$ is made quasi-polynomially small.
2. **Objection 2 (Mandatory rare-event volume factor for *every* $c > 0$ when $\beta < 1$):** Under $1/2 < \beta < 1$, $\|\mathcal{R}\|_{L^\infty} \le 2C\exp(-\frac{1}{2}c\xi^\beta N^\beta)$ is sub-exponential in $N$ for **all** $c > 0$, so global $L^1$/TV bounds never beat $a_N^{k+j} \asymp e^{-(k+j)LN}$; intersecting with the rare-event Lebesgue support $\mathrm{Leb}(\mathcal{E}^+) \le (C_* a_N)^{k+j}$ is essential across the entire regime, not merely at small exponents.
3. **Objection 3 (Hidden $\frac{1}{2} < \beta \le \frac{2}{3}$ blow-up in `GF-700` Lemmas 5 & 6(2)):** Setting both the early-time cut and the Vandermonde block length to $s = \lceil\sqrt{N}\rceil$ gave $\log T = \frac{1}{2}\gamma N\lceil\sqrt{N}\rceil \asymp N^{3/2}$, where $(\log T)^\beta \asymp N^{\frac{3}{2}\beta}$ fails to beat $C_0^{2kN} = e^{\Theta(N)}$ on $1/2 < \beta \le 2/3$. Decoupling $s_1 = \lfloor N/\log\log N\rfloor = o(N)$ from $B_{\mathrm{blk}} = \lceil\sqrt{N}\rceil$ restores $(\log T)^\beta \gg N$ across all $\beta > 1/2$ and $\mathcal{U}_{\sqrt{\log}\cdot\log\log}$.
4. **Objection 4 (Ultra-long persistent tail blow-up for $n \gg N^{\frac{\beta}{1-\beta}}$ in `GF-700` Lemma 2(2)):** Even at $b \ge e^{\gamma N}$, `GF-700`'s single-block persistent bound $C C_0^n T(b^{\lfloor\delta n\rfloor}) = \exp(n\log C_0 - c' N^\beta n^\beta)$ diverges as $n \to \infty$ for every $\beta < 1$; variable-block splitting when $n - s > m_0(b,n)$ restores $O(e^{-3NL/2})$.
5. **Objection 5 (`GF-700` §8's over-strong $\beta > 1$ small-base claim vs. three false $e^{-\Omega(N)}$ small-base floors):** Variable-block progressions modulo $D_0(b)$ close the small-base union down to $\mathcal{U}_{\sqrt{\log}}$ at $O_B(N^{-B})$ and $1/2 < \beta < 1$ at $O(\exp(-c_* N^\beta))$, overturning `GF-700` §8's $\beta > 1$ barrier; conversely, `GF-700`'s literal $e^{-\Omega(N)}$ floors in uniform-$t$ early ranks, uniform-$u$ `A2` early costs, and $\gcd(d,m) > 1$ prime winners fail at $b = 2$ ($d = 2, m = 4$) under $\mu_{\beta,\mathrm{sing}}$ and must read $O(\exp(-c_* N^\beta))$.
6. **Objection 6 (`GF-700` §8's uncoupled $\beta = 1/2, \kappa = 1$ bandwidth calculation):** Plugging polynomial $\log K \asymp \log N$ into $T(H) = \exp(-c\sqrt{\log H}\log\log H)$ is invalid for isotropic shifts (whose coupled arc-mass threshold is $\kappa \ge 2$) and becomes valid across all six tests **only** after introducing the anisotropic two-bandwidth shift $(w_0, K_0; w_1, K_1)$ and the invariant-zeroth-rank star decomposition of Proposition 3', where fixed-$c$ Bonferroni transfer still breaks as $k \to \infty$ at $\kappa = 1$ while closing for all $\kappa > 1$ ($\mathcal{U}_{\sqrt{\log}\cdot\log\log}$).

### 5.3 Missing steps before Phase 97 package comparison and open mathematical frontiers

- **Steps required to promote this blind paper derivation into a full repository result package (not executed in this read-only/single-file audit):**
  1. Build a standalone zero-float Python finite certificate (`verify.py` + `expected.txt`, `0` `float`/`complex`/`assert`) checking: (a) exact rational inequalities for $\mu_{\beta,\mathrm{sing}}$ Fourier splitting, $[0, 1/4)$ vs. $[0, 1/8)$ Cantor cylinder masses, and base-$2$ ($2 \equiv 2 \bmod 4$) floor bounds; (b) `Lemma 2'` zero-frequency exclusion modulo $b^{D_0(b)}$ at $2 \le b \le K_0$ alongside variable-block progression partitions (`Propositions 2A & 2B`) and concavity endpoint comparisons of $F_n(u)$; (c) anisotropic order-statistic perturbation bounds $|M_0(y'_0) - M_0(t_0)| \le 2w_0$ and $|M_{\mathrm{pos}}(y'_\bullet) - M_{\mathrm{pos}}(V_\bullet)| \le w_1$ on tie-free configurations when $|V_i - t_0| > 2w_0 + w_1$; (d) failure of $N^{3\beta/2}$ vs. $N$ at $\beta = 3/5 \le 2/3$ and restoration under $s_1 = \lfloor N/\log\log N\rfloor$; and (e) deliberate corruption rejections for all six objections above.
  2. Integrate registry, phase manifest, portal/site, and Hail verification steps if and when a Phase 97 package adopts `Theorem 1'`.
- **Genuinely open mathematical frontiers beyond `Theorem 1'`:**
  1. *Main-shell prefactor transfer inside $\mathcal{U}_{\sqrt{\log}} \setminus \mathcal{U}_{\sqrt{\log}\cdot\log\log}$ (e.g. $\Psi(u) = c u^{1/2}(\log u)^\kappa$ with $0 < \kappa \le 1$, or general $\mu \in \mathcal{U}_{\sqrt{\log}}$):* Proposition 2A(1) already closes the small-base and subcritical-cone union at $O_B(N^{-B})$ throughout $\mathcal{U}_{\sqrt{\log}}$, and Proposition 3' already eliminates the zeroth-point arc-mass penalty via anisotropic shifting, isolating the **sole** remaining obstruction at positive-time top-horizon ($d = N$) polynomial bandwidth $(2K_1 + 1)^{kN} = \exp(\Theta(k N\log N))$ vs. $T(e^{\xi N^2})$. Determining whether an actual measure $\mu \in \mathcal{U}_{\sqrt{\log}}$ violates $\Pr_\mu(a_N F > z) \to \int e^{-z W}\,d\mu$ (a true counterexample to prefactor transfer on the main shell, beyond the proof-method bandwidth barrier), or whether a non-Fourier/multiscale coupling bypasses degree $\Omega(N)$ at top time $d = N$, remains **Open**.
  2. *Full distributional limits for multi-scale exponential base orders* (such as $b_m = 2^m$, beyond `Theorem 1'(3)`'s $O_{\Pr_\mu}(1)$ rank tightness) and *almost-sure infinitude of unrestricted natural-order prime winners across $N \ge 1$* remain **Open**, exactly as in `GF-700` §10.
