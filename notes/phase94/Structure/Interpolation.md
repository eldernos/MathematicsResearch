# Phase 94 Wave 1 · Package C3: Artin Positive-Interpolation Experiment and Route Closure

**Execution base:** commit `954b0438fb6298dbc4b98f697540549ffdd8061d` (`research/phase-94-fourier-and-structure`).  
**Companion files:** [README.md](README.md) (C1–C2 scale-survival criterion and diagnostic matrix), [verify.py](verify.py), [expected.txt](expected.txt), [.gitattributes](.gitattributes).

## Executive Verdict

- **C3 Verdict: `ROUTE_CLOSED` (`Paper proof` + `Finite certificate`; external preprint audited as `External input`).**
- **Direct source verification:** We inspected OpenAI's December 25, 2026 release directly on GitHub (`https://github.com/openai/math/blob/main/history.md#december-25-2026`) at pinned commit **`0364b3e06d1c3b91010358658966a9ae79491f15`** (accessed `2026-12-27`), reading the LaTeX source `preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex` verbatim. This preprint is treated strictly as an **unrefereed `External input`** (not independent human peer review, not locally kernel-verified).
- **Why the route is closed:** Attempting to transfer Artin positive interpolation (`Theorem 1.2` / `Theorem padding` / `Corollary artinjets`) to initialized digit normality or ordinary-time discrepancy bounds ($D^+ < 1$) fails on four independent structural grounds proved below:
  1. **Zero-frequency freedom makes circle positivity vacuous (`Theorem C3.1`):** On $\mathbb{T}$, for fixed spectral support $\mathrm{supp}(\hat{P}) \subseteq \mathcal{F}\cup\{0\}$, the minimum zero-frequency mass $c_0^{\mathrm{fixed}}(h)$ of a nonnegative trigonometric polynomial matching fixed nonzero moments $\hat{h}_k$ ($k \in \mathcal{F}$) equals $-\min_{\theta\in\mathbb{T}} h(\theta)$ identically (achieved by exact Fejér–Riesz duality, even against a single deterministic periodic orbit such as $\{1/3, 2/3\}$), while allowing higher harmonics lowers $\hat{P}_0$ to the Carathéodory–Toeplitz SDP value only by introducing uncontrolled higher-frequency tails. Leaving $\hat{P}_0$ free (as in OpenAI's Eq. `\eqref{jets}`, where $\zeta(1/2) \ne 0$ hides $\gamma = 0$) makes $\int P\, d\mu_N \ge 0$ tautologically true for every orbit, while fixing $\hat{P}_0$ strictly repackages Beurling–Selberg–Vaaler / Erdős–Turán and **Weyl's criterion** (requiring external decay of $\widehat{\mu_N}(k)$).
  2. **Unbounded support vs finite horizon (`Example ex:bump`):** Matching infinitely many Artin/zeta zero jets forces $P$ to have unbounded support by Jensen's formula; truncating to a finite orbit horizon destroys the exact zero cancellation.
  3. **Conditioning blowup under half-line translation (`Theorem C3.2`):** Even in an exact finite discrete analogue matching $m = 2$ Hermite jets at $\Gamma = \{\pm \pi/2, \pi\}$ on $\{T, \dots, T + 7\}$ ($T = 4k$), strong LP duality proves that the minimum nonnegative zero-frequency mass grows linearly as **$\widehat{P^*}(0) = 4T + 15$** (analogous to OpenAI's $e^{a|T| + H/\delta}$ norm blowup in Eq. `\eqref{estimate}` and `Lemma lem:majorant`), and matching Mellin/Fourier derivatives at Artin zeros $1/2 + i\gamma$ constrains additive-log harmonics $e^{i\gamma x}$ rather than double-exponential radix characters $e(h b^n x)$.
  4. **Exact two-history matching separation (`Theorem C3.3`):** For any finite list of finite-horizon orbit observations and finite-horizon Artin-zero test functionals, two explicit computable deterministic histories $x^{(+)}, x^{(-)}$ inside Phase 89 `GF-633` match every observation **identically** while having opposite asymptotic conclusions ($D_N(x^{(+)};2) \to 0$ vs $D_N(x^{(-)};2) \to 1$).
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
   *where $c_l \in \mathbb{R}$ are **independent of $h \in J$ but otherwise free**, and $\|(P(T + \cdot, \cdot))\|_{B, j} \le C_j e^{a|T|} \|f\|_{a, j+k}$ with $C_j$ growing as $e^{H/\delta}$ in the minimum nonzero node modulus $\delta = \inf_{\gamma \in \Gamma \setminus \{0\}} |\gamma|$ (via the random-sign positive majorant $q_b$ of `Lemma lem:majorant`, whose transform vanishes to order $m_\gamma$ at every nonzero $i\gamma$ while having strictly positive integral $\widehat{q_b}(0) > 0$).*
3. **`Corollary artinjets` & `Example ex:bump`:** *At $\gamma = 0$, the free jet $c_l$ contributes $c_l$ times projection onto $G$-invariants, which vanishes for nontrivial $\rho$ and is invisible for $\rho = \mathbf{1}$ because $\zeta(1/2) \ne 0$. Applying the result to $-\varphi$ for a nonzero nonnegative bump $\varphi$ yields nonnegative $\varphi + P$ vanishing at all nontrivial zeta zeros; by Jensen's formula against the $\gg r \log r$ Riemann–von Mangoldt zero count, $P$ **must have unbounded support**.*

---

## 2. Concrete Finite Matching Problems and Exact Primal–Dual Theorems

We test nonnegative interpolation in two concrete, fully exact finite settings: (A) trigonometric polynomials on the circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ directly probing radix orbits $\{b^n x\}$, and (B) discrete half-line Hermite-Fourier matching on $\mathbb{Z}$ directly mirroring OpenAI's `Theorem padding` and `Lemma lem:majorant`.

### 2.1 Circle Matching: Exact Fejér–Riesz Duality and Vacuity of Free Zero-Frequency Mass

Let $\mathcal{F} \subset \mathbb{Z} \setminus \{0\}$ be a finite symmetric frequency set ($\mathcal{F} = -\mathcal{F}$, $\max_{k \in \mathcal{F}} |k| = K$), and let $h(\theta) = \sum_{k \in \mathcal{F}} \hat{h}_k e(k\theta)$ be any real trigonometric polynomial with $\hat{h}_0 = 0$. Consider the finite matching problem:

> Find a nonnegative trigonometric polynomial $P(\theta) = \sum_{|k| \le M} \hat{P}_k e(k\theta) \ge 0$ ($\forall \theta \in \mathbb{T}$, $M \ge K$) satisfying $\hat{P}_k = \hat{h}_k$ for all $k \in \mathcal{F}$, minimizing the zero-frequency mass $\hat{P}_0$.

#### Theorem C3.1 (Exact Circle Duality, Carathéodory–Toeplitz Comparison, and Degree-$K$ Matching Indeterminacy)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 4a–4b).

1. **Exact primal–dual minimum zero-frequency mass (fixed spectral support vs unrestricted higher harmonics):**
   - *Fixed spectral support ($\mathrm{supp}(\hat{P}) \subseteq \mathcal{F} \cup \{0\}$):*
     ~~~math
     c_0^{\mathrm{fixed}}(h) := \inf\bigl\{\hat{P}_0 : P(\theta) \ge 0\;\forall\theta\in\mathbb{T},\; \mathrm{supp}(\hat{P}) \subseteq \mathcal{F}\cup\{0\},\; \hat{P}_k = \hat{h}_k\;\forall k \in \mathcal{F}\bigr\}
     = \sup_{\mu \in \mathcal{P}(\mathbb{T})} \left(-\int_{\mathbb{T}} h\, d\mu\right)
     = -\min_{\theta \in \mathbb{T}} h(\theta),
     ~~~
     attained uniquely by $P^*(\theta) = h(\theta) - \min_{\mathbb{T}} h$ (which admits an exact Fejér–Riesz factorization $P^*(\theta) = |Q(e(\theta))|^2$).
   - *Unrestricted higher harmonics ($\mathrm{supp}(\hat{P}) \subseteq \mathbb{Z}$ free outside $\mathcal{F} \cup \{0\}$):* By Carathéodory–Toeplitz / Riesz–Herglotz positivity, for $\mathcal{F} = \{\pm 1, \dots, \pm K\}$ the infimum $c_0^{\mathrm{ext}}(h)$ equals the smallest $c_0$ making the $(K+1) \times (K+1)$ Hermitian Toeplitz matrix $T_K(c_0, \hat{h})_{r, s} = \hat{h}_{r - s}$ ($\hat{h}_0 := c_0$) positive semidefinite. This can be strictly smaller than $c_0^{\mathrm{fixed}}(h)$ (for our degree-$2$ witness below, $c_0^{\mathrm{ext}}(h) = (\sqrt{33} - 1)/8 \approx 0.5931 < 3/4 = c_0^{\mathrm{fixed}}(h)$), at the unavoidable price of introducing nonzero higher harmonics $\hat{P}_k$ ($|k| > K$).
2. **Vacuity for deterministic orbits:** Let $\mu_N = \frac{1}{N}\sum_{n=0}^{N-1} \delta_{\theta_n}$ be the empirical measure of **any** deterministic orbit $\theta_n = \{b^n x\}$.
   - If $\mathrm{supp}(\hat{P}) \subseteq \mathcal{F} \cup \{0\}$, the positive dual inequality $0 \le \int_{\mathbb{T}} P\, d\mu_N = \hat{P}_0 + \sum_{k \in \mathcal{F}} \hat{h}_k \widehat{\mu_N}(-k)$ is simply $\frac{1}{N}\sum_{n=0}^{N-1} h(\theta_n) \ge -\hat{P}_0$. Since $\hat{P}_0 \ge c_0^{\mathrm{fixed}}(h) = -\min_{\mathbb{T}} h$, this inequality holds **identically for every orbit in $\mathbb{T}$** (including constant orbits) and extracts **zero** information about $\mu_N$.
   - If higher harmonics $k \notin \mathcal{F} \cup \{0\}$ are nonzero, $\int P\, d\mu_N \ge 0$ introduces the uncontrolled tail $\sum_{k \notin \mathcal{F} \cup \{0\}} \hat{P}_k \widehat{\mu_N}(-k)$.
   - Conversely, extracting a nontrivial upper bound $\mu_N(I) \le |I| + \varepsilon$ from a nonnegative majorant $P \ge \mathbf{1}_I$ (Vaaler / Beurling–Selberg) **requires** both keeping $\hat{P}_0$ tightly bounded near $|I|$ (forbidding free $c_0$) **and** supplying an external upper bound on $|\widehat{\mu_N}(k)|$ for $1 \le |k| \le K$ — which is literally **Erdős–Turán / Weyl's criterion**.
3. **Explicit rational Fejér–Riesz witness (zero duality gap on a doubling orbit):** For $h(\theta) = \cos(2\pi\theta) + \frac{1}{2}\cos(4\pi\theta)$ ($\hat{h}_{\pm 1} = 1/2$, $\hat{h}_{\pm 2} = 1/4$), writing $u = \cos(2\pi\theta)$ gives $h(\theta) = (u + 1/2)^2 - 3/4 \ge -3/4$, so $c_0^{\mathrm{fixed}}(h) = 3/4$, with exact rational Fejér–Riesz certificate
   ~~~math
   P^*(\theta) = \frac{3}{4} + \cos(2\pi\theta) + \frac{1}{2}\cos(4\pi\theta) = \left|\frac{1 + e(\theta) + e(2\theta)}{2}\right|^2 \ge 0,
   ~~~
   and exact dual witness $\mu_{1/3} = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ (the stationary binary doubling orbit of $x = 1/3$), satisfying $P^*(1/3) = P^*(2/3) = 0$ and $-\int h\, d\mu_{1/3} = 3/4 = c_0^{\mathrm{fixed}}(h)$.
4. **Degree-$K$ matching indeterminacy:** For every $K \ge 1$, the $(K+1)$-point uniform grid $\mu^{(A)} = \frac{1}{K+1}\sum_{j=0}^{K}\delta_{j/(K+1)}$ and any finer $Q$-point uniform grid $\mu^{(B)}$ ($Q > K+1$) satisfy $\widehat{\mu^{(A)}}(k) = \widehat{\mu^{(B)}}(k) = 0$ for all $1 \le |k| \le K$ — hence yield **identical** evaluations $\int P\, d\mu^{(A)} = \int P\, d\mu^{(B)} = \hat{P}_0$ on every degree-$\le K$ nonnegative trigonometric test — while their extreme discrepancies differ by $D(\mu^{(A)}) = \frac{1}{K+1}$ vs $D(\mu^{(B)}) = \frac{1}{Q}$ (verified at $K = 2, Q = 12$ in Check 4b: $1/3$ vs $1/12$).

*Proof of (1).* When $\mathrm{supp}(\hat{P}) \subseteq \mathcal{F} \cup \{0\}$, $P(\theta) = \hat{P}_0 + h(\theta) \ge 0$ for all $\theta \in \mathbb{T}$ iff $\hat{P}_0 \ge -\min_{\mathbb{T}} h = \sup_{\mu \in \mathcal{P}(\mathbb{T})}(-\int h\, d\mu)$, and Fejér–Riesz factors any nonnegative trigonometric polynomial of degree $K$ as $|Q(e(\theta))|^2$. When higher harmonics $|k| > K$ are unrestricted, a sequence $(\hat{P}_k)_{|k| \le K}$ extends to the Fourier coefficients of a nonnegative measure (hence to nonnegative Fejér-smoothed trigonometric polynomials with the same $\hat{P}_k$ up to $o(1)$) iff $T_K(c_0, \hat{h}) \succeq 0$ (Carathéodory–Toeplitz). For $\hat{h}_{\pm 1} = 1/2, \hat{h}_{\pm 2} = 1/4$, the symmetric matrix $T_2(0, \hat{h})$ has eigenvalues $-1/4$ and $(1 \pm \sqrt{33})/8$, giving $c_0^{\mathrm{ext}}(h) = (\sqrt{33} - 1)/8 < 3/4$. $\square$

### 2.2 Discrete Half-Line Positive Hermite Interpolation: Exact Linear Conditioning Blowup

To test OpenAI's `Theorem padding` and `Lemma lem:majorant` directly without hand-waving, we formulate their exact discrete counterpart on $\mathbb{Z}$ with Fourier transform $\widehat{f}(\omega) = \sum_{n \in \mathbb{Z}} f(n) e^{i\omega n}$ and symmetric nonzero frequency set $\Gamma = \{\pm \pi/2, \pi\} \subset \mathbb{R}/2\pi\mathbb{Z}$ (where $e^{i\omega n} \in \{\pm 1, \pm i\}$ are exact Gaussian integers):

- **Negative compact input:** $h = -\delta_0$, so $\widehat{h}(\omega) = -1$ and $\widehat{h}'(\omega) = 0$ at every $\omega \in \Gamma$, while $\widehat{h}(0) = -1 < 0$.
- **Exact discrete positive annihilator (discrete `Lemma lem:majorant`):** Put
  ~~~math
  q^{(m)} := \left(\frac{\delta_0 + \delta_2}{2}\right)^{*m} * \left(\frac{\delta_0 + \delta_1}{2}\right)^{*m}.
  ~~~
  Then $q^{(m)} \ge 0$ is supported on $\{0, 1, \dots, 3m\}$, has total mass $\widehat{q^{(m)}}(0) = 1 > 0$, and satisfies $\partial_\omega^l \widehat{q^{(m)}}(\omega) = 0$ for all $\omega \in \{\pm \pi/2, \pi\}$ and $0 \le l < m$.
- **Shifted half-line matching problem ($m = 2$, support $\{T, T+1, \dots, T+7\}$ with $T = 4k$, $k \ge 1$):** Find $P : \{T, \dots, T+7\} \to \mathbb{R}_{\ge 0}$ matching both value and first derivative of $h = -\delta_0$ at $\Gamma$:
  ~~~math
  \widehat{P}(\omega) = -1 \quad\text{and}\quad \partial_\omega \widehat{P}(\omega) = 0 \qquad (\omega \in \{\pm \pi/2, \pi\}),
  ~~~
  minimizing the zero-frequency mass $\widehat{P}(0) = \sum_{j=0}^7 P(T + j)$.

#### Theorem C3.2 (Exact Strong Duality and Linear Conditioning Blowup $\widehat{P^*}(0) = 4T + 15$)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 4c–4d).

1. **Multiplicity $m = 1$ (values only on $\{T, \dots, T+3\}$, $T = 4k$):** The unique minimum-mass nonnegative interpolant is $P = (0, 1, 1, 1)$ with $\widehat{P}(0) = 3$ (a $+4$ jump above $\widehat{h}(0) = -1$); adding any $c \cdot q^{(1)}$ ($c > 0$) preserves all nonzero values while raising $\widehat{P}(0)$ arbitrarily.
2. **Multiplicity $m = 2$ (values and first derivatives on $\{T, \dots, T+7\}$, $T = 4k \ge 4$):** The **unique** minimum-mass nonnegative Hermite interpolant is the exact integer vector
   ~~~math
   P_k^* = \bigl(0,\; 2k + 2,\; 3k + 3,\; 4k + 4,\; 4k + 3,\; 2k + 2,\; k + 1,\; 0\bigr) \quad\text{on } \{4k, \dots, 4k + 7\},
   ~~~
   with exact zero-frequency mass **$\widehat{P_k^*}(0) = 16k + 15 = 4T + 15$**, certified globally optimal by the exact dual polynomial
   ~~~math
   D_T(n) := (-7 - 2T + 2n)(-1)^n + (-8 - 2T + 2n)\cos\frac{\pi n}{2} + (-6 - 2T + 2n)\sin\frac{\pi n}{2},
   ~~~
   which satisfies $D_T(T + j) = 1 - 16\cdot\mathbf{1}_{j \in \{0, 7\}} \le 1$ for every $0 \le j \le 7$, yielding $\widehat{P}(0) = 4T + 15 + 16 P(T) + 16 P(T + 7) \ge 4T + 15$ for **every** feasible $P \ge 0$ on $\{T, \dots, T + 7\}$.
3. **General finite-width lower bound:** For any compact window $[T, T + L] \subset [T, \infty)$ ($T \ge 1$) and any nonnegative $P \ge 0$ supported on $[T, T + L]$ matching $\widehat{P}(\pi) = -1$ and $\partial_\omega\widehat{P}(\pi) = 0$,
   ~~~math
   \sum_{n=T}^{T+L} (n - T)(-1)^n P(n) = T \quad\Longrightarrow\quad \widehat{P}(0) \ge \frac{T}{L}.
   ~~~

*Proof.*
(3) From $\sum_{n=T}^{T+L}(-1)^n P(n) = -1$ and $\sum_{n=T}^{T+L} n(-1)^n P(n) = 0$, subtracting $T$ times the first from the second yields $\sum_{n=T}^{T+L} (n - T)(-1)^n P(n) = T$. Since $0 \le n - T \le L$ and $P(n) \ge 0$, $T \le L \sum_{n=T}^{T+L} P(n) = L\,\widehat{P}(0)$.
(2) Write $p_j = P(T + j)$ ($T = 4k$). Direct evaluation of $D_T(4k + j)$ gives: for $j = 0, 2, 4, 6$, $D_T(4k + j) = (-7 + 2j) + (-1)^{j/2}(-8 + 2j) = (-15, 1, 1, 1)$; for $j = 1, 3, 5, 7$, $D_T(4k + j) = -(-7 + 2j) + (-1)^{(j-1)/2}(-6 + 2j) = (1, 1, 1, -15)$. Multiplying $1 - D_T(4k + j) = 16(\mathbf{1}_{j=0} + \mathbf{1}_{j=7})$ by $p_j$ and summing over $j = 0, \dots, 7$ uses the six feasibility equations to collapse $\sum_{j=0}^7 D_T(4k + j) p_j = (-7 - 2T)(-1) + (-8 - 2T)(-1) = 4T + 15$, proving $\widehat{P}(0) = 4T + 15 + 16 p_0 + 16 p_7 \ge 4T + 15$ with equality iff $p_0 = p_7 = 0$. Setting $p_0 = p_7 = 0$ solves the six linear equations uniquely to $P_k^*$ (verified for $k \in \{1, 2, 5, 10, 25\}$ in [verify.py](verify.py) Check 4d). Adding $q^{(2)}$ shifted to $T$ leaves all six Hermite jets invariant while shifting $\widehat{P}(0)$ by $+1$ freely. $\square$

### 2.3 Exact Two-History Matching Obstruction

#### Theorem C3.3 (Identical Finite Orbit & Artin-Zero Observations, Opposite Asymptotic Conclusions)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 4e).

Fix any finite horizon $M \ge 1$, any finite list of orbit-word counts, empirical trigonometric moments $\frac{1}{T}\sum_{n=0}^{T-1} e(k 2^n x)$ ($1 \le T \le M - K$, $|k| \le K$), and any finite set of Artin-zero Fourier-matrix jets $F_\rho^{(l)}(s_\gamma; h_M[x])$ of test functions $h_M[x]$ determined by the first $M$ binary digits of $x$. Then there exist **two explicit computable admissible deterministic histories** $x^{(+)}, x^{(-)} \in (0, 1)$ (inside Phase 89 `GF-633`, [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)) such that:

1. $x^{(+)}$ and $x^{(-)}$ share the **exact same** first $M$ binary digits (hence agree with **zero error** on every finite-horizon observation and every finite-horizon Artin-zero test functional above), and both satisfy the **exact same** uniform all-quality Diophantine exclusion $\|D 2^v x\| \le 2^{-v/d} \implies \log v \le 2^{27} d^2 \log^2(2d)$ ($v \ge 1024 d(1 + \log_2 D)$);
2. Yet $x^{(+)}$ is **base-$2$ normal** ($D_N(x^{(+)}; 2) \to 0$, $\eta_T(d) \to 0$ for all $d$), whereas $x^{(-)}$ has **zero density of `1`s**, **zero transition density** ($V_{\mathrm{chg}}(N) \asymp G(N) = o(N)$), and **$D_N(x^{(-)}; 2) \to 1$**.

*Proof.* Take $x^{(+)}$ to be the computable base-$2$ normal de Bruijn-background member of Phase 89 `GF-633`, and take $x^{(-)}$ to match $x^{(+)}$ through the entire shell containing bit $M$ and switch to the zero background thereafter ([Backgrounds.md](../../phase89/Sparse/Backgrounds.md)). Because every listed observation depends only on the first $M$ digits, $x^{(+)}$ and $x^{(-)}$ produce identical outputs while realizing opposite asymptotic limits. (Check 4e of [verify.py](verify.py) verifies an exact finite 32-bit de Bruijn match with identical depth-$\le 4$ word histograms and polynomial-weighted bit moments at $T = 28$ and diverging transition counts $256$ vs $24$ at $T = 512$.) $\square$

---

## 3. Honest Evaluation and Clean Route Closure

We test whether Artin positive interpolation overcomes any of the four obstructions identified in `docs/phase94-dispatch.md` §C3:

| Feature of Artin Positive Interpolation (Dec 25, `0364b3e0`) | Effect when Applied to Initialized Radix Orbits $\{b^n x\}$ | Verdict |
| --- | --- | --- |
| **Free zero-frequency jet $c_l$ (`Eq. \eqref{jets}`, $\zeta(1/2) \ne 0$)** | On $\mathbb{T}$, $\hat{P}_0$ is the main Lebesgue term; letting $\hat{P}_0$ float freely makes $\int P\, d\mu_N \ge 0$ tautological for every orbit (Thm C3.1(2)). Fixing $\hat{P}_0$ forces exact Erdős–Turán / Weyl bounds. | **Fatal mismatch** (repackages Weyl or turns vacuous) |
| **Unbounded half-line support (`Example ex:bump`)** | Required by Jensen's formula against $\gg r \log r$ Artin zeros; cannot be evaluated on a finite orbit prefix without a tail error that breaks zero cancellation. | **Fatal mismatch** (finite horizon vs unbounded support) |
| **Harmonic basis: Artin zeros $s_\gamma = \frac{1}{2} + i\gamma$ on $\mathbb{R} \times G$** | Constrains Mellin/additive-log transforms $\int e^{i\gamma x} x^l P(x)\, dx$, not double-exponential circle characters $\sum_{n=0}^{N-1} e(h b^n x)$. | **Fatal mismatch** (wrong harmonic basis) |
| **Support-shift conditioning (`Eq. \eqref{estimate}`, `Lemma lem:majorant`)** | Incurs $\Omega(T)$ mass blowup even for 2-order discrete Hermite matching (Thm C3.2) and $e^{a|T| + H/\delta}$ in the continuous theorem; rescaling magnifies any residual error exponentially. | **Severe conditioning loss** |
| **Finite observation matching** | Any finite list of finite-horizon orbit or Artin-zero observations is matched identically by both $x^{(+)}$ ($D_N \to 0$) and $x^{(-)}$ ($D_N \to 1$) inside `GF-633` (Thm C3.3). | **Refuted** (no asymptotic separation) |

**Exact first unsupported implication (closure record):** To turn a positive-interpolation theorem on $\mathbb{R} \times G$ into a nontrivial bound on $\{b^n x\}$ for an unmodified initialized constant $x$ (such as $\ln 2$ or $\pi$), one would need **both** (i) a proved transfer identity relating the Mellin/Artin spectral sum $\mathcal{W}(P)$ to the radix-power exponential sums $\frac{1}{N}\sum_{n=0}^{N-1} e(h b^n x)$ of a fixed irrational $x$ (none exists), **and** (ii) strict control of the zero-frequency mass $\widehat{P}(0)$ against the target interval measure without invoking a random parameter or pre-assumed entropy/Weyl decay. Because neither premise holds, **C3 is cleanly closed as a negative result (`ROUTE_CLOSED`)**.

---

## 4. Dependency Table, Scope of Computation, and Replay

| Source | Role in C3 | Evidence Status |
| --- | --- | --- |
| OpenAI Dec 25, 2026 (`github.com/openai/math`, commit `0364b3e06d1c3b91010358658966a9ae79491f15`, `Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex`) | Verbatim theorem statements (`halfline`, `padding`, `artinjets`, `ex:bump`, `lem:majorant`) | `External input` (unrefereed) |
| Classical Fejér–Riesz, Carathéodory–Toeplitz, and Beurling–Selberg–Vaaler theory | Circle duality and comparison with Erdős–Turán / Weyl's criterion | `Paper proof` (self-contained in Thm C3.1) |
| Phase 89 `GF-633` ([Backgrounds.md](../../phase89/Sparse/Backgrounds.md)) | Two-history identical-prefix / opposite-limit construction (Thm C3.3) | Inherited `Paper proof` |

**Scope of finite computation:** Check 4 of [verify.py](verify.py) certifies in exact integer/`Fraction` arithmetic (zero floats, zero `assert` statements) the degree-$2$ Fejér–Riesz SOS identity and $\{1/3, 2/3\}$ dual witness, the degree-$2$ two-measure matching separation, the exact discrete annihilator $q^{(2)}$, strong LP duality $\widehat{P^*}(0) = 4T + 15$ for $T \in \{4, 8, 20, 40, 100\}$, and the 32-bit two-history separation. Replay commands are identical to [README.md](README.md) §4 and match [expected.txt](expected.txt) byte-for-byte under both `python -I -B` and `python -I -B -O`.
