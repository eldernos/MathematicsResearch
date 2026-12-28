# Phase 94 · Package C3: Artin Positive-Interpolation Experiment and Methodological Route Closure

**Wave 3 (Pass 2) repair base:** commit `d3d2f10354689cf4fc1e7fbe72276951b50819d6` (originally drafted on `954b0438fb6298dbc4b98f697540549ffdd8061d`, `research/phase-94-fourier-and-structure`).  
**Companion files:** [README.md](README.md) (C1–C2 scale-survival criterion and diagnostic matrix), [verify.py](verify.py), [expected.txt](expected.txt), [.gitattributes](.gitattributes).

## Executive Verdict

- **C3 Verdict: `ROUTE_CLOSED` (methodological closure; `Paper proof` + `Finite certificate`; external preprint audited as `External input`).** No bridge from Artin positive interpolation to initialized radix orbits was obtained in this experiment, and we close this experimental route cleanly without claiming a universal theorem that excludes every conceivable transfer identity.
- **Direct source verification:** We inspected OpenAI's December 25, 2026 release directly on GitHub (`https://github.com/openai/math/blob/main/history.md#december-25-2026`) at pinned commit **`0364b3e06d1c3b91010358658966a9ae79491f15`** (accessed `2026-12-27`), reading the LaTeX source `preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex` verbatim. This preprint is treated strictly as an **unrefereed `External input`** (not independent human peer review, not locally kernel-verified). Our local circle-duality and discrete Hermite LP results (Theorems C3.1–C3.2) are completely self-contained and require none of the preprint's proofs.
- **Four structural obstacles encountered in this experiment:**
  1. **Zero-frequency freedom makes circle positivity vacuous (`Theorem C3.1`):** On $\mathbb{T}$, for fixed spectral support $\mathrm{supp}(\hat{P}) \subseteq \mathcal{F}\cup\{0\}$, the minimum zero-frequency mass $c_0^{\mathrm{fixed}}(h)$ of a nonnegative trigonometric polynomial matching fixed nonzero moments $\hat{h}_k$ ($k \in \mathcal{F}$) equals $-\min_{\theta\in\mathbb{T}} h(\theta)$ identically (achieved by exact Fejér–Riesz duality, even against a single deterministic periodic orbit such as $\{1/3, 2/3\}$), while allowing unrestricted higher harmonics lowers $\hat{P}_0$ to the Carathéodory–Toeplitz infimum $c_0^{\mathrm{ext}}(h)$ (strictly unattained by polynomials for nonzero $h$, approached at $o(1)$ extra mass by Fejér smoothing plus finite error correction) only by introducing nonzero higher-frequency tails. Leaving $\hat{P}_0$ free (as in OpenAI's Eq. `\eqref{jets}`, where $\zeta(1/2) \ne 0$ hides $\gamma = 0$) makes $\int P\, d\mu_N \ge 0$ tautologically true for every orbit. To extract an upper bound $\mu_N(I) \le \int P\, d\mu_N \le |I| + \varepsilon$ from a nonnegative majorant $P \ge \mathbf{1}_I$, separate budgets keeping $\hat{P}_0$ close to $|I|$ and bounding $\sum_{k \in \mathcal{F}} \hat{P}_k \widehat{\mu_N}(-k)$ from above **suffice** (for instance via individual Weyl bounds on $|\widehat{\mu_N}(k)|$); however, without an explicit restriction forbidding signed cancellation, $\int P\, d\mu_N \le |I| + \varepsilon$ does **not** force $\hat{P}_0$ to stay close to $|I|$, since on $\{1/3, 2/3\}$ with $I = [0, 1/6)$ the majorant $P_A(\theta) = A(\cos(2\pi\theta) + 1/2)^2 \ge \mathbf{1}_I$ ($A \ge 1$) has arbitrarily large zero mass $\hat{P}_0 = 3A/4$ completely cancelled by its signed nonzero-frequency sum $-3A/4$.
  2. **Unbounded support for nonzero Artin-zero annihilators (`Example ex:bump`):** For arbitrary jet data, compact nonnegative support is not automatically excluded (trivially, taking $h = P \ge 0$ compactly supported matches its own jets identically with compact support). However, for the non-trivial bump test $h = -\varphi$ ($\varphi \ge 0$ compactly supported and nonzero), $\varphi + P \ge 0$ is a **nonzero** function whose transform vanishes to the required multiplicities at all nontrivial zeta zeros; Jensen's formula against the $\gg r\log r$ zero count then forces $P$ to have unbounded support, so truncating to a finite orbit horizon breaks exact zero cancellation.
  3. **Support-shift conditioning growth (`Theorem C3.2`):** In OpenAI's continuous `Theorem padding`, Eq. `\eqref{estimate}` provides an **upper bound** growing as $e^{a|T| + H/\delta}$ (which does not by itself prove a necessary exponential lower bound). In our exact eight-site discrete Hermite model matching $h = -\delta_0$ with multiplicity $m = 2$ at $\Gamma = \{\pm \pi/2, \pi\}$ on $\{T, \dots, T + 7\}$ ($T = 4k$), strong LP duality proves exact linear minimum-mass growth **$\widehat{P_k^*}(0) = 4T + 15$** (and $\widehat{P}(0) \ge T/L$ on any window $[T, T + L]$). For any rescaled test $\tilde{P} = \lambda P$ (scaling all matched jets by $\lambda$) with uniform sample error at most $\varepsilon$, the total evaluation error is bounded by $|\lambda|\varepsilon \sum_n |P(n)|$, hence **$|\lambda|\varepsilon(4T + 15)$** for the eight-site optimizer.
  4. **Prefix-factored matching vs chord-bounded circle-character separation (`Theorem C3.3`):** For every finite horizon $M \ge 1$, two explicit computable deterministic histories $x^{(+)}, x^{(-)}$ inside Phase 89 `GF-633` share the same first $M$ binary digits and the same uniform all-quality exclusion while having opposite asymptotic limits ($D_N(x^{(+)};2) \to 0$ vs $D_N(x^{(-)};2) \to 1$). They match **identically** on every observable that factors through the shared $M$-bit prefix — using the largest depth actually read: all depth-$d$ word counts $c_T(w)$ and $E_T(d)$ with $T + d - 1 \le M$, all pair-divergence counts $N_T(d_1, d_2)$ with $T + d_2 - 1 \le M$ (so a depth-$d$ split $N_T(d, d+1), \rho_T(d, d+1), \eta_T(d)$ needs $T + d \le M$), weighted prefix bits ($T \le M$), and Artin-zero jets whose input functions depend only on the $M$-bit prefix. For actual circle characters $\frac{1}{T}\sum_{n=0}^{T-1} e(k 2^n x)$, the zero character ($k = 0$) always agrees identically, while exact matching cannot be guaranteed for arbitrary lists of $(T, k)$ (any list containing $(T, k) = (1, 1)$ separates distinct histories because $e(x)$ is injective on $(0, 1)$); instead, every $(T, k)$ satisfies the chord bound $2\pi|k|(2^T - 1)2^{-M}/T$, which vanishes exponentially in $M$ for any fixed $(T, k)$.
- **No retired searches relaunched:** In accordance with `docs/phase94-dispatch.md`, no retired Pell, logarithm-determinant, reciprocal-prime, Stoneham, $4/11$, $\pi/e$, or prime-pool Fourier searches are reopened.

---

## 1. Direct Audit of OpenAI's December 25, 2026 Artin Positive-Interpolation Theorem

### 1.1 Provenance Record (`External input`, unrefereed)

- **Repository URL:** `https://github.com/openai/math/blob/main/history.md#december-25-2026`
- **Pinned commit SHA:** `0364b3e06d1c3b91010358658966a9ae79491f15` (`main`, accessed `2026-12-27`)
- **Primary manuscript inspected:** `preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex` (`131,875` bytes, accompanying `README.md` and `paper.pdf`)
- **Evidence status:** `External input` (AI-authored preprint in an external repository; not peer-reviewed; no local Lean replay claimed here; none of our Theorems C3.1–C3.3 depend on the correctness of the preprint's proofs).

### 1.2 Exact Statements Extracted from `build/main.tex`

For a finite Galois extension $K/\mathbb{Q}$ with group $G$, uniform probability measure $dg$, and unitary models of $\rho \in \widehat{G}$, the preprint defines (`Definition def:matrix`) the Fourier matrix of $h : \mathbb{R} \times G \to \mathbb{R}$ by

~~~math
F_\rho(s; h) = \int_{\mathbb{R} \times G} e^{(s - 1/2)x}\, h(x, g)\, \rho(g)^{-1}\, dx\, dg,
~~~

and states three core positive-interpolation results:

1. **`Theorem halfline` (Positive interpolation on a half-line):** *Fix a closed half-line $I \subset \mathbb{R}$ and $B > 0$. For every real $h \in C_c^\infty(\mathbb{R} \times G)$ there is a nonnegative $P \in C^\infty(\mathbb{R} \times G)$ supported in $I \times G$ with $\partial_x^j P(x, g) = O_j(e^{-B|x|})$ for every $j \ge 0$ such that, for each $\rho \in \widehat{G}$ and every zero $s_\gamma$ of the completed Artin $L$-function $\Lambda_{\mathbb{Q}}(s, \rho)$ of order $m$,*
   ~~~math
   F_\rho^{(l)}(s_\gamma; P) = F_\rho^{(l)}(s_\gamma; h) \qquad (0 \le l < m).
   ~~~
2. **`Theorem padding` (Positive Hermite interpolation with free zero-node jets) & `Lemma lem:majorant`:** *For $0 < a < B$, symmetric discrete frequency set $\Gamma \subset \mathbb{R}$ with multiplicities $m_\gamma = m_{-\gamma}$ obeying $\sum_{\gamma \in \Gamma \cap [u, u+1]} m_\gamma \le D \log(2 + |u|)$, and a closed set $E \subset \mathbb{R}$ with room at $T$ (every length $L \ge 1$ fits in $[u - L/2, u + L/2] \subset E$ with $|u - T| \le C L$), every smooth real $f$ of exponential decay $a$ on $\mathbb{R} \times J$ admits a nonnegative smooth $P$ of decay $B$ supported on $E \times J$ such that for $\gamma \in \Gamma$, $0 \le l < m_\gamma$, and $h \in J$,*
   ~~~math
   \partial_z^l(\widehat{P} - \widehat{f})(i\gamma, h) = \begin{cases} 0 & \gamma \ne 0, \\ c_l & \gamma = 0, \end{cases}
   ~~~
   *where $c_l \in \mathbb{R}$ are **independent of $h \in J$ but otherwise free**, and the constructed interpolant satisfies the **upper bound** $\|(P(T + \cdot, \cdot))\|_{B, j} \le C_j e^{a|T|} \|f\|_{a, j+k}$ with $C_j$ bounded on scale $e^{H/\delta}$ in the minimum nonzero node modulus $\delta = \inf_{\gamma \in \Gamma \setminus \{0\}} |\gamma|$ (via the random-sign positive majorant $q_b$ of `Lemma lem:majorant`, whose transform vanishes to order $m_\gamma$ at every nonzero $i\gamma$ while having strictly positive integral $\widehat{q_b}(0) > 0$). Note that this estimate is an upper bound on the constructed interpolant and does not by itself assert a necessary exponential lower bound.*
3. **`Corollary artinjets` & `Example ex:bump`:** *At $\gamma = 0$, the free jet $c_l$ contributes $c_l$ times projection onto $G$-invariants, which vanishes for nontrivial $\rho$ and is invisible for $\rho = \mathbf{1}$ because $\zeta(1/2) \ne 0$. Note that for arbitrary jet data, compact nonnegative support is not excluded (e.g. choosing $h = P \in C_c^\infty(I \times G)$ with $P \ge 0$ trivially matches its own jets with compact support). However, applying the theorem to $h = -\varphi$ for a nonzero nonnegative bump $\varphi \in C_c^\infty$ yields a **nonzero** nonnegative function $\varphi + P$ whose transform vanishes to the required multiplicities at all nontrivial zeta zeros; by Jensen's formula against the $\gg r \log r$ Riemann–von Mangoldt zero count, $\varphi + P$ — and hence $P$ — **must have unbounded support**.*

---

## 2. Concrete Finite Matching Problems and Exact Primal–Dual Theorems

We test nonnegative interpolation in two concrete, completely self-contained finite settings (independent of the external preprint): (A) trigonometric polynomials on the circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ directly probing radix orbits $\{b^n x\}$, and (B) discrete half-line Hermite-Fourier matching on $\mathbb{Z}$ directly mirroring the structure of `Theorem padding` and `Lemma lem:majorant`.

### 2.1 Circle Matching: Exact Fejér–Riesz Duality and Vacuity of Free Zero-Frequency Mass

Let $\mathcal{F} \subset \mathbb{Z} \setminus \{0\}$ be a finite symmetric frequency set ($\mathcal{F} = -\mathcal{F}$, $\max_{k \in \mathcal{F}} |k| = K$), and let $h(\theta) = \sum_{k \in \mathcal{F}} \hat{h}_k e(k\theta)$ be any real trigonometric polynomial with $\hat{h}_0 = 0$. Consider the finite matching problem:

> Find a nonnegative trigonometric polynomial $P(\theta) = \sum_{|k| \le M} \hat{P}_k e(k\theta) \ge 0$ ($\forall \theta \in \mathbb{T}$, $M \ge K$) satisfying $\hat{P}_k = \hat{h}_k$ for all $k \in \mathcal{F}$, minimizing the zero-frequency mass $\hat{P}_0$.

#### Theorem C3.1 (Exact Circle Duality, Carathéodory–Toeplitz Infimum, and Degree-$K$ Matching Indeterminacy)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 4a–4b).

1. **Exact primal–dual minimum zero-frequency mass (fixed spectral support vs unrestricted higher harmonics):**
   - *Fixed spectral support ($\mathrm{supp}(\hat{P}) \subseteq \mathcal{F} \cup \{0\}$):*
     ~~~math
     c_0^{\mathrm{fixed}}(h) := \inf\bigl\{\hat{P}_0 : P(\theta) \ge 0\;\forall\theta\in\mathbb{T},\; \mathrm{supp}(\hat{P}) \subseteq \mathcal{F}\cup\{0\},\; \hat{P}_k = \hat{h}_k\;\forall k \in \mathcal{F}\bigr\}
     = \sup_{\mu \in \mathcal{P}(\mathbb{T})} \left(-\int_{\mathbb{T}} h\, d\mu\right)
     = -\min_{\theta \in \mathbb{T}} h(\theta),
     ~~~
     attained uniquely by $P^*(\theta) = h(\theta) - \min_{\mathbb{T}} h$ (which admits an exact Fejér–Riesz factorization $P^*(\theta) = |Q(e(\theta))|^2$).
   - *Unrestricted higher harmonics ($\mathrm{supp}(\hat{P}) \subseteq \mathbb{Z}$ free outside $\mathcal{F} \cup \{0\}$):* For $\mathcal{F} = \{\pm 1, \dots, \pm K\}$, the infimum $c_0^{\mathrm{ext}}(h)$ over nonnegative trigonometric polynomials matching $\hat{P}_k = \hat{h}_k$ **exactly** for all $1 \le |k| \le K$ equals the smallest $c_0$ making the $(K+1) \times (K+1)$ Hermitian Toeplitz matrix $T_K(c_0, \hat{h})_{r, s} = \hat{h}_{r - s}$ ($\hat{h}_0 := c_0$) positive semidefinite. Whenever $h \not\equiv 0$, $c_0^{\mathrm{ext}}(h)$ is a **strict infimum** never attained by any trigonometric polynomial $P \ge 0$ (since a nonzero nonnegative polynomial vanishes at only finitely many points and thus defines a strictly positive definite Toeplitz form, whereas $T_K(c_0^{\mathrm{ext}}(h), \hat{h})$ is singular; for $h \equiv 0$, $P \equiv 0$ trivially attains $0$). For our degree-$2$ witness below, $c_0^{\mathrm{ext}}(h) = (\sqrt{33} - 1)/8 \approx 0.5931 < 3/4 = c_0^{\mathrm{fixed}}(h)$, at the price of introducing nonzero higher harmonics $\hat{P}_k$ ($|k| > K$).
2. **Vacuity of free $\hat{P}_0$ for deterministic orbits:** Let $\mu_N = \frac{1}{N}\sum_{n=0}^{N-1} \delta_{\theta_n}$ be the empirical measure of **any** deterministic orbit $\theta_n = \{b^n x\}$.
   - If $\mathrm{supp}(\hat{P}) \subseteq \mathcal{F} \cup \{0\}$, the positive dual inequality $0 \le \int_{\mathbb{T}} P\, d\mu_N = \hat{P}_0 + \sum_{k \in \mathcal{F}} \hat{h}_k \widehat{\mu_N}(-k)$ is simply $\frac{1}{N}\sum_{n=0}^{N-1} h(\theta_n) \ge -\hat{P}_0$. Since $\hat{P}_0 \ge c_0^{\mathrm{fixed}}(h) = -\min_{\mathbb{T}} h$, this inequality holds **identically for every orbit in $\mathbb{T}$** (including constant orbits) and extracts **zero** information about $\mu_N$.
   - If higher harmonics $k \notin \mathcal{F} \cup \{0\}$ are nonzero, $\int P\, d\mu_N \ge 0$ introduces the uncontrolled tail $\sum_{k \notin \mathcal{F} \cup \{0\}} \hat{P}_k \widehat{\mu_N}(-k)$.
   - Conversely, in the standard majorant route $\mu_N(I) \le \int P\, d\mu_N = \hat{P}_0 + \sum_{k \in \mathcal{F}} \hat{P}_k \widehat{\mu_N}(-k)$ ($P \ge \mathbf{1}_I$), **separate budgets** keeping $\hat{P}_0 \le |I| + \varepsilon_1$ (Vaaler / Beurling–Selberg) and bounding $\sum_{k \in \mathcal{F}} \hat{P}_k \widehat{\mu_N}(-k) \le \varepsilon_2$ (for which individual absolute Fourier bounds on $|\widehat{\mu_N}(k)|$, $1 \le |k| \le K$, or a signed aggregate upper bound suffice) **suffice** to deduce $\mu_N(I) \le |I| + \varepsilon_1 + \varepsilon_2$. However, **without an explicit restriction forbidding signed cancellation** (for instance, requiring separate budgets, or requiring the upper bound uniformly over measures with vanishing or nonnegative nonzero-frequency sum), an upper bound $\int P\, d\mu_N \le |I| + \varepsilon$ on a single orbit does **not** require $\hat{P}_0$ to be separately close to $|I|$: on the doubling orbit $\mu_{1/3} = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ with $I = [0, 1/6)$ and $P_A(\theta) = A(\cos(2\pi\theta) + \frac{1}{2})^2$ ($A \ge 1$), one has $(\cos(2\pi\theta) + \frac{1}{2})^2 > 1$ on $I$ (so $P_A \ge \mathbf{1}_I$ is a valid nonnegative majorant), yet $P_A(1/3) = P_A(2/3) = 0$ gives $\int P_A\, d\mu_{1/3} = 0 \le |I| + \varepsilon$ even though $\widehat{P_A}(0) = \frac{3A}{4}$ is arbitrarily large, absorbed completely by the signed nonzero-frequency contribution $-\frac{3A}{4}$ (verified at $A = 10$ in [verify.py](verify.py) Check 4a).
3. **Explicit rational Fejér–Riesz witness (zero duality gap on a doubling orbit):** For $h(\theta) = \cos(2\pi\theta) + \frac{1}{2}\cos(4\pi\theta)$ ($\hat{h}_{\pm 1} = 1/2$, $\hat{h}_{\pm 2} = 1/4$), writing $u = \cos(2\pi\theta)$ gives $h(\theta) = (u + 1/2)^2 - 3/4 \ge -3/4$, so $c_0^{\mathrm{fixed}}(h) = 3/4$, with exact rational Fejér–Riesz certificate
   ~~~math
   P^*(\theta) = \frac{3}{4} + \cos(2\pi\theta) + \frac{1}{2}\cos(4\pi\theta) = \left|\frac{1 + e(\theta) + e(2\theta)}{2}\right|^2 \ge 0,
   ~~~
   and exact dual witness $\mu_{1/3} = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ (the stationary binary doubling orbit of $x = 1/3$), satisfying $P^*(1/3) = P^*(2/3) = 0$ and $-\int h\, d\mu_{1/3} = 3/4 = c_0^{\mathrm{fixed}}(h)$.
4. **Degree-$K$ matching indeterminacy:** For every $K \ge 1$, the $(K+1)$-point uniform grid $\mu^{(A)} = \frac{1}{K+1}\sum_{j=0}^{K}\delta_{j/(K+1)}$ and any finer $Q$-point uniform grid $\mu^{(B)}$ ($Q > K+1$) satisfy $\widehat{\mu^{(A)}}(k) = \widehat{\mu^{(B)}}(k) = 0$ for all $1 \le |k| \le K$ — hence yield **identical** evaluations $\int P\, d\mu^{(A)} = \int P\, d\mu^{(B)} = \hat{P}_0$ on every degree-$\le K$ nonnegative trigonometric test — while their extreme discrepancies are $D(\mu^{(A)}) = \frac{1}{K+1}$ vs $D(\mu^{(B)}) = \frac{1}{Q}$ (computed directly from half-open endpoint limits at $K = 2, Q = 12$ in Check 4b: $1/3$ vs $1/12$).

*Proof of (1).* When $\mathrm{supp}(\hat{P}) \subseteq \mathcal{F} \cup \{0\}$, $P(\theta) = \hat{P}_0 + h(\theta) \ge 0$ for all $\theta \in \mathbb{T}$ iff $\hat{P}_0 \ge -\min_{\mathbb{T}} h = \sup_{\mu \in \mathcal{P}(\mathbb{T})}(-\int h\, d\mu)$, and Fejér–Riesz factors any nonnegative trigonometric polynomial of degree $K$ as $|Q(e(\theta))|^2$.

When higher harmonics $|k| > K$ are unrestricted, any nonnegative trigonometric polynomial $P \ge 0$ with $\hat{P}_k = \hat{h}_k$ ($1 \le |k| \le K$) satisfies $\sum_{0 \le r, s \le K} \bar{a}_r a_s \hat{P}_{r - s} = \int_{\mathbb{T}} |\sum_{r=0}^K a_r e(r\theta)|^2 P(\theta)\, d\theta \ge 0$, so $T_K(\hat{P}_0, \hat{h}) \succeq 0$ — and if $h \not\equiv 0$ then $P \not\equiv 0$ vanishes at finitely many points, forcing strict positive definiteness $T_K(\hat{P}_0, \hat{h}) \succ 0$ and hence $\hat{P}_0 > c_0^{\mathrm{ext}}(h)$. Conversely, by Carathéodory–Toeplitz / Riesz–Herglotz, $T_K(c_0, \hat{h}) \succeq 0$ gives a nonnegative Borel measure $\nu$ on $\mathbb{T}$ with $\hat{\nu}_0 = c_0$ and $\hat{\nu}_k = \hat{h}_k$ for $1 \le |k| \le K$. Convolving $\nu$ with the Fejér kernel $F_M$ ($M \ge K$) yields a nonnegative trigonometric polynomial $Q_M = F_M * \nu \ge 0$ with approximate moments $\widehat{Q_M}(k) = (1 - \frac{|k|}{M+1})\hat{h}_k$ ($1 \le |k| \le K$) and $\widehat{Q_M}(0) = c_0$. Adding back the finite Fourier error polynomial $R_M(\theta) := \sum_{1 \le |k| \le K} \frac{|k|}{M+1} \hat{h}_k e(k\theta)$ together with its sup norm $\|R_M\|_\infty$ produces
~~~math
P_M(\theta) := Q_M(\theta) + R_M(\theta) + \|R_M\|_\infty \ge 0,
~~~
which matches the constraints **exactly** ($\widehat{P_M}(k) = \hat{h}_k$ for all $1 \le |k| \le K$) with zero-frequency mass $\widehat{P_M}(0) = c_0 + \|R_M\|_\infty \le c_0 + \frac{1}{M+1}\sum_{1 \le |k| \le K} |k||\hat{h}_k| = c_0 + o(1)$ as $M \to \infty$ (verified in [verify.py](verify.py) Check 4a). For $\hat{h}_{\pm 1} = 1/2, \hat{h}_{\pm 2} = 1/4$, $\det T_2(c_0, \hat{h}) = \frac{1}{16}(4c_0 - 1)(4c_0^2 + c_0 - 2)$, whose largest root is $c_0^{\mathrm{ext}}(h) = (\sqrt{33} - 1)/8 < 3/4$. $\square$

### 2.2 Discrete Half-Line Positive Hermite Interpolation: Exact Eight-Site Linear Growth

To test the discrete structure of `Theorem padding` and `Lemma lem:majorant` directly in an exact finite setting, consider $\mathbb{Z}$ with Fourier transform $\widehat{f}(\omega) = \sum_{n \in \mathbb{Z}} f(n) e^{i\omega n}$ and symmetric nonzero frequency set $\Gamma = \{\pm \pi/2, \pi\} \subset \mathbb{R}/2\pi\mathbb{Z}$ (where $e^{i\omega n} \in \{\pm 1, \pm i\}$ are exact Gaussian integers):

- **Negative compact input:** $h = -\delta_0$, so $\widehat{h}(\omega) = -1$ and $\widehat{h}'(\omega) = 0$ at every $\omega \in \Gamma$, while $\widehat{h}(0) = -1 < 0$. *(By contrast, for a compactly supported nonnegative input $h = P_0 \ge 0$ already supported on $\{T, \dots, T+7\}$, $P = P_0$ trivially matches all jets with zero blowup.)*
- **Exact discrete positive annihilator (discrete `Lemma lem:majorant`):** Put
  ~~~math
  q^{(m)} := \left(\frac{\delta_0 + \delta_2}{2}\right)^{*m} * \left(\frac{\delta_0 + \delta_1}{2}\right)^{*m}.
  ~~~
  Then $q^{(m)} \ge 0$ is supported on $\{0, 1, \dots, 3m\}$, has total mass $\widehat{q^{(m)}}(0) = 1 > 0$, and satisfies $\partial_\omega^l \widehat{q^{(m)}}(\omega) = 0$ for all $\omega \in \{\pm \pi/2, \pi\}$ and $0 \le l < m$.
- **Shifted eight-site half-line matching problem ($m = 2$, support $\{T, T+1, \dots, T+7\}$ with $T = 4k$, $k \ge 1$):** Find $P : \{T, \dots, T+7\} \to \mathbb{R}_{\ge 0}$ matching both value and first derivative of $h = -\delta_0$ at $\Gamma$:
  ~~~math
  \widehat{P}(\omega) = -1 \quad\text{and}\quad \partial_\omega \widehat{P}(\omega) = 0 \qquad (\omega \in \{\pm \pi/2, \pi\}),
  ~~~
  minimizing the zero-frequency mass $\widehat{P}(0) = \sum_{j=0}^7 P(T + j)$.

#### Theorem C3.2 (Exact Strong Duality on Eight Sites, Rescaled Error Bound, and Finite-Width Lower Bound)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 4c–4d).

1. **Multiplicity $m = 1$ (values only on $\{T, \dots, T+3\}$, $T = 4k$):** The unique minimum-mass nonnegative interpolant is $P = (0, 1, 1, 1)$ with $\widehat{P}(0) = 3$ (a $+4$ jump above $\widehat{h}(0) = -1$); adding any $c \cdot q^{(1)}$ ($c > 0$) preserves all nonzero values while raising $\widehat{P}(0)$ arbitrarily.
2. **Multiplicity $m = 2$ on the specified eight sites $\{4k, \dots, 4k + 7\}$ ($T = 4k \ge 4$):** The **unique** minimum-mass nonnegative Hermite interpolant on $\{T, \dots, T + 7\}$ is the exact integer vector
   ~~~math
   P_k^* = \bigl(0,\; 2k + 2,\; 3k + 3,\; 4k + 4,\; 4k + 3,\; 2k + 2,\; k + 1,\; 0\bigr) \quad\text{on } \{4k, \dots, 4k + 7\},
   ~~~
   with exact zero-frequency mass **$\widehat{P_k^*}(0) = 16k + 15 = 4T + 15$**, certified globally optimal on $\{T, \dots, T+7\}$ by the exact dual polynomial
   ~~~math
   D_T(n) := (-7 - 2T + 2n)(-1)^n + (-8 - 2T + 2n)\cos\frac{\pi n}{2} + (-6 - 2T + 2n)\sin\frac{\pi n}{2},
   ~~~
   which satisfies $D_T(T + j) = 1 - 16\cdot\mathbf{1}_{j \in \{0, 7\}} \le 1$ for every $0 \le j \le 7$, yielding $\widehat{P}(0) = 4T + 15 + 16 P(T) + 16 P(T + 7) \ge 4T + 15$ for **every** feasible $P \ge 0$ supported on $\{T, \dots, T + 7\}$.
3. **Rescaled test error bound and scaled jets:** For any real test $P$ rescaled by a nonzero scalar $\lambda \in \mathbb{R}$ ($\tilde{P} = \lambda P$), all matched jets rescale linearly by $\lambda$ ($\partial_\omega^l \widehat{\tilde{P}}(\omega) = \lambda\,\partial_\omega^l \widehat{h}(\omega)$ for $\omega \in \Gamma$, $0 \le l < m$). Under a uniform sample perturbation $|\delta_n| \le \varepsilon$ across all sites $n$, the induced evaluation error satisfies
   ~~~math
   \left|\sum_n \tilde{P}(n)\,\delta_n\right| \le |\lambda|\,\varepsilon \sum_n |P(n)|,
   ~~~
   which for the nonnegative eight-site optimizer $P_k^*$ equals **$|\lambda|\,\varepsilon\,(4T + 15)$** (at $\lambda = 1$ the error bound grows linearly as $\varepsilon(4T + 15)$; at unit-mass normalization $\lambda = 1/(4T+15)$ the error bound stays $\varepsilon$ while the matched jets shrink by $1/(4T+15)$).
4. **General finite-width lower bound:** For any compact window $[T, T + L] \subset [T, \infty)$ ($T \ge 1$) and any nonnegative $P \ge 0$ supported on $[T, T + L]$ matching $\widehat{P}(\pi) = -1$ and $\partial_\omega\widehat{P}(\pi) = 0$,
   ~~~math
   \sum_{n=T}^{T+L} (n - T)(-1)^n P(n) = T \quad\Longrightarrow\quad \widehat{P}(0) \ge \frac{T}{L}.
   ~~~

*Proof.*
(4) From $\sum_{n=T}^{T+L}(-1)^n P(n) = -1$ and $\sum_{n=T}^{T+L} n(-1)^n P(n) = 0$, subtracting $T$ times the first from the second yields $\sum_{n=T}^{T+L} (n - T)(-1)^n P(n) = T$. Since $0 \le n - T \le L$ and $P(n) \ge 0$, $T \le L \sum_{n=T}^{T+L} P(n) = L\,\widehat{P}(0)$.
(3) Immediate by the triangle inequality and $P_k^* \ge 0$ with $\sum_n P_k^*(n) = 4T + 15$.
(2) Write $p_j = P(T + j)$ ($T = 4k$). Direct evaluation of $D_T(4k + j)$ gives: for $j = 0, 2, 4, 6$, $D_T(4k + j) = (-7 + 2j) + (-1)^{j/2}(-8 + 2j) = (-15, 1, 1, 1)$; for $j = 1, 3, 5, 7$, $D_T(4k + j) = -(-7 + 2j) + (-1)^{(j-1)/2}(-6 + 2j) = (1, 1, 1, -15)$. Multiplying $1 - D_T(4k + j) = 16(\mathbf{1}_{j=0} + \mathbf{1}_{j=7})$ by $p_j$ and summing over $j = 0, \dots, 7$ uses the six feasibility equations to collapse $\sum_{j=0}^7 D_T(4k + j) p_j = (-7 - 2T)(-1) + (-8 - 2T)(-1) = 4T + 15$, proving $\widehat{P}(0) = 4T + 15 + 16 p_0 + 16 p_7 \ge 4T + 15$ with equality iff $p_0 = p_7 = 0$. Setting $p_0 = p_7 = 0$ solves the six linear equations uniquely to $P_k^*$ (verified for $k \in \{1, 2, 5, 10, 25\}$, together with rescaled jets and trivial compact nonnegative $h = P_0$, in [verify.py](verify.py) Check 4d). Adding $q^{(2)}$ shifted to $T$ leaves all six Hermite jets invariant while shifting $\widehat{P}(0)$ by $+1$ freely. $\square$

### 2.3 Prefix-Factored Matching and Chord-Bounded Circle-Character Separation

#### Theorem C3.3 (Identical Prefix-Factored Observations, Chord-Bounded Characters, and Opposite Asymptotic Limits)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 4e).

Fix any finite horizon $M \ge 1$. Then there exist **two explicit computable admissible deterministic histories** $x^{(+)}, x^{(-)} \in (0, 1)$ (supplied for each $M$ by Phase 89 `GF-633`, [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)) such that:

1. **Exact agreement on all prefix-factored observations (using the largest depth actually read):** $x^{(+)}$ and $x^{(-)}$ share the **exact same** first $M$ binary digits (so $|x^{(+)} - x^{(-)}| \le 2^{-M}$) and both satisfy the **exact same** uniform all-quality Diophantine exclusion $\|D 2^v x\| \le 2^{-v/d} \implies \log v \le 2^{27} d^2 \log^2(2d)$ ($d \ge 2, D \ge 1, v \ge 1024 d(1 + \log_2 D)$). Consequently, $x^{(+)}$ and $x^{(-)}$ agree with **zero error** on every functional that factors through the shared $M$-bit prefix $(b_1, \dots, b_M)$: all depth-$d$ word counts $c_T(w)$ and collision energies $E_T(d)$ with $T + d - 1 \le M$; all pair-divergence counts $N_T(d_1, d_2)$ ($d_1 < d_2$) with $T + d_2 - 1 \le M$; in particular, all depth-$d$ splits $N_T(d, d+1), \rho_T(d, d+1), \eta_T(d)$ (which read depth-$d+1$ words) whenever **$T + d \le M$** (note that $T + d - 1 \le M$ is insufficient for a depth-$d$ split: `000` and `001` share their first $M = 2$ bits yet have different depth-$1$ splits at $T = 2$, $N_2(1, 2) = 0$ vs $2$); all weighted prefix-bit sums $\sum_{n=1}^T b_n w_n$ ($T \le M$); and all Artin-zero Fourier-matrix jets $F_\rho^{(l)}(s_\gamma; h_M[x])$ whose test input $h_M[x]$ depends only on the first $M$ binary digits of $x$.
2. **Sharp chord bound (and non-equality for arbitrary lists) for actual circle characters:** For actual empirical circle characters $\frac{1}{T}\sum_{n=0}^{T-1} e(k 2^n x)$ ($T \ge 1$, $k \in \mathbb{Z}$), the zero character ($k = 0$) always agrees identically ($= 1$), whereas exact matching cannot be guaranteed for arbitrary finite lists of $(T, k)$ on distinct histories in $(0, 1)$: any list containing $(T, k) = (1, 1)$ separates $x^{(+)} \ne x^{(-)}$ because $x \mapsto e(x) = e^{2\pi i x}$ is injective on $(0, 1)$. Instead, by the chord bound $|e(u) - e(v)| = 2|\sin(\pi(u - v))| \le 2\pi |u - v|$, every $(T, k)$ satisfies
   ~~~math
   \left|\frac{1}{T}\sum_{n=0}^{T-1} e\bigl(k 2^n x^{(+)}\bigr) - \frac{1}{T}\sum_{n=0}^{T-1} e\bigl(k 2^n x^{(-)}\bigr)\right|
   \le \frac{1}{T}\sum_{n=0}^{T-1} 2\pi |k|\, 2^n \bigl|x^{(+)} - x^{(-)}\bigr|
   \le \frac{2\pi |k|\,(2^T - 1)\, 2^{-M}}{T}.
   ~~~
   In particular, for any finite list of $(T, k)$ and any positive tolerance $\varepsilon > 0$, choosing $M$ large enough makes all character discrepancies strictly less than $\varepsilon$ simultaneously (while remaining strictly positive at $T = k = 1$).
3. **Opposite asymptotic limits:** $x^{(+)}$ is **base-$2$ normal** ($D_N(x^{(+)}; 2) \to 0$, $\eta_T(d) \to 0$ for all $d$), whereas $x^{(-)}$ has **zero density of `1`s**, **zero transition density** ($V_{\mathrm{chg}}(N) \asymp G(N) = o(N)$), and **$D_N(x^{(-)}; 2) \to 1$**.

*Proof.* Take $x^{(+)}$ to be the computable base-$2$ normal de Bruijn-background member of Phase 89 `GF-633`, and take $x^{(-)}$ to match $x^{(+)}$ through the entire shell containing bit $M$ and switch to the zero background thereafter ([Backgrounds.md](../../phase89/Sparse/Backgrounds.md)). Since every prefix-factored functional depends only on $(b_1, \dots, b_M)$, (1) holds with zero error; (2) follows directly from $|x^{(+)} - x^{(-)}| \le 2^{-M}$ and $\sum_{n=0}^{T-1} 2^n = 2^T - 1$; and (3) is `GF-633`. (Check 4e of [verify.py](verify.py) certifies an exact 32-bit de Bruijn match with identical word histograms for $T + d - 1 \le 32$, identical polynomial-weighted prefix bit moments, strictly positive $T = k = 1$ character difference strictly inside the chord bound $2\pi\cdot 2^{-32}$, and opposite late transition counts $256$ vs $24$ at $T = 512$.) $\square$

---

## 3. Honest Evaluation and Clean Methodological Route Closure

We summarize the obstacles encountered when attempting to use Artin positive interpolation on initialized radix orbits $\{b^n x\}$:

| Feature of Artin Positive Interpolation (Dec 25, `0364b3e0`) | Effect in This Experiment on Initialized Radix Orbits $\{b^n x\}$ | Experimental Verdict |
| --- | --- | --- |
| **Free zero-frequency jet $c_l$ (`Eq. \eqref{jets}`, $\zeta(1/2) \ne 0$)** | On $\mathbb{T}$, $\hat{P}_0$ is the main Lebesgue term; letting $\hat{P}_0$ float freely makes $\int P\, d\mu_N \ge 0$ tautological for every orbit (Thm C3.1(2)). In the standard separate-budget majorant route $P \ge \mathbf{1}_I$ (or whenever signed cancellation is excluded), keeping $\hat{P}_0$ close to $\lvert I\rvert$ and bounding $\sum_{k \in \mathcal{F}} \hat{P}_k \widehat{\mu_N}(-k)$ suffice, whereas on a single orbit without that restriction signed cancellation can absorb arbitrarily large $\hat{P}_0$ ($P_A = A(\cos 2\pi\theta + 1/2)^2$ on $\{1/3, 2/3\}$). | **Structural mismatch** (vacuous if $\hat{P}_0$ is free; no new Fourier or cancellation control supplied) |
| **Unbounded support for nonzero annihilators (`Example ex:bump`)** | While $h = P \ge 0$ compactly supported trivially retains compact support, the nonzero bump annihilator $\varphi + P$ must have unbounded support by Jensen's formula against $\gg r\log r$ Artin zeros, so finite-horizon truncation breaks exact zero cancellation. | **Structural mismatch** (finite horizon vs unbounded annihilator support) |
| **Harmonic basis: Artin zeros $s_\gamma = \frac{1}{2} + i\gamma$ on $\mathbb{R} \times G$** | Constrains Mellin/additive-log transforms $\int e^{i\gamma x} x^l P(x)\, dx$, not double-exponential circle characters $\sum_{n=0}^{N-1} e(h b^n x)$. | **No bridge obtained** (distinct harmonic basis) |
| **Support-shift conditioning (`Eq. \eqref{estimate}`, Thm C3.2)** | Continuous theorem supplies an $e^{a\lvert T\rvert + H/\delta}$ upper bound (not a proved exponential lower bound); the eight-site discrete Hermite LP proves exact linear minimum mass $4T + 15$, giving rescaled sample-error bound $\lvert\lambda\rvert\varepsilon(4T+15)$. | **Linear-to-exponential conditioning loss** |
| **Prefix-factored & tolerance-bounded observations (Thm C3.3)** | Every prefix-factored observation (depth-$d$ counts with $T + d - 1 \le M$; depth-$d$ splits with $T + d \le M$) matches identically on `GF-633` pairs $x^{(+)}$ ($D_N \to 0$) and $x^{(-)}$ ($D_N \to 1$), while actual characters ($k = 0$ identical; arbitrary lists containing $(1,1)$ separated) agree within $2\pi\lvert k\rvert(2^T-1)2^{-M}/T$. | **No asymptotic separation** from finite-prefix or finite-precision data |

**Methodological closure record (`ROUTE_CLOSED`):** No bridge from Artin positive interpolation on $\mathbb{R} \times G$ to ordinary-time bounds on $\{b^n x\}$ for an unmodified initialized constant $x$ (such as $\ln 2$ or $\pi$) was obtained in this experiment. Within the majorant approach tested here, a nontrivial bound on $\{b^n x\}$ would be achieved by supplying a bridge connecting the Mellin/Artin spectral data to the radix orbit of $x$ together with coupled control of $\widehat{P}(0)$ and the nonzero-frequency sum (either via separate budgets or via a proved signed-cancellation mechanism) without invoking a random parameter or pre-assumed Weyl decay. This closure is strictly methodological: our experiment establishes neither the necessity of any particular transfer identity nor a universal theorem excluding every conceivable bridge. Accordingly, **C3 is cleanly closed as a negative methodological outcome (`ROUTE_CLOSED`)**.

---

## 4. Dependency Table, Scope of Computation, and Replay

| Source | Role in C3 | Evidence Status |
| --- | --- | --- |
| OpenAI Dec 25, 2026 (`github.com/openai/math`, commit `0364b3e06d1c3b91010358658966a9ae79491f15`, `Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex`) | Verbatim theorem statements (`halfline`, `padding`, `artinjets`, `ex:bump`, `lem:majorant`) | `External input` (unrefereed); not required by local Thms C3.1–C3.2 |
| Classical Fejér–Riesz, Carathéodory–Toeplitz, and Beurling–Selberg–Vaaler theory | Circle duality, exact Fejér-plus-error-polynomial infimum, and comparison with Erdős–Turán / Weyl | `Paper proof` (self-contained in Thm C3.1) |
| Phase 89 `GF-633` ([Backgrounds.md](../../phase89/Sparse/Backgrounds.md)) | Two-history identical-prefix / chord-bounded-character / opposite-limit construction (Thm C3.3) | Inherited `Paper proof` |

**Scope of finite computation:** Check 4 of [verify.py](verify.py) certifies in exact integer/`Fraction` arithmetic (zero floats, zero `assert` statements) the degree-$2$ Fejér–Riesz SOS identity, $\{1/3, 2/3\}$ dual witness, the signed-cancellation majorant $P_{10} = 10(\cos 2\pi\theta + 1/2)^2 \ge \mathbf{1}_{[0, 1/6)}$ on $\{1/3, 2/3\}$, Carathéodory–Toeplitz determinant factorization and Fejér-plus-error-polynomial exact moment matching; the degree-$2$ two-measure cyclotomic vanishing and directly computed half-open extreme discrepancies; the exact discrete annihilator $q^{(2)}$; strong LP duality $\widehat{P_k^*}(0) = 4T + 15$ on eight sites for $T \in \{4, 8, 20, 40, 100\}$ with rescaled jets, $|\lambda|\varepsilon(4T+15)$ error bound, and independent trivial $h = P_0$ jet vector `(4, 168, 0, 0, 0, 0)`; and the 32-bit two-history prefix-factored match (including depth-$d$ splits at $T + d = M$ and the `000`/`001` split counterexample at $T = M = 2$) alongside identical $k = 0$ characters and a strictly positive $T = k = 1$ character difference strictly inside the chord bound $2\pi \cdot 2^{-32}$. Replay commands are identical to [README.md](README.md) §4 and match [expected.txt](expected.txt) byte-for-byte under both `python -I -B` and `python -I -B -O`.
