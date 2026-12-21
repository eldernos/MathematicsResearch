# Phase 83 · Wave 1 · Blind independent adversarial challenge of Package B (`AnalyticImages/`)

**Reviewed base commit (`HEAD`)** `eca1a074bcfb61366b5fab529272bad5f64ad726`, **tree (`HEAD^{tree}`)** `074404c384b5f84be40290abbc08c6943f22f9a9`. Both were verified with `git rev-parse HEAD` and `git rev-parse "HEAD^{tree}"` on a clean worktree (`git status --short` empty) before any edit. This report is written **blind** in Wave 1 before any Package B draft exists or is viewed, reconstructed directly from [`docs/phase83-dispatch.md`](../../docs/phase83-dispatch.md) (§B and §Independent review), [`docs/phase83-fields.md`](../../docs/phase83-fields.md) (Common experiment and §B), [`notes/phase82/Nonlinear/README.md`](../../notes/phase82/Nonlinear/README.md) ([LS-31](../../docs/results.md#ls-31)), [`reviews/phase82/B-review.md`](../phase82/B-review.md), [`reviews/phase82/ABC-combined-review.md`](../phase82/ABC-combined-review.md), and [`NormalityChecker/Phase82Extensions.lean`](../../NormalityChecker/Phase82Extensions.lean).

**Evidence scope and mandatory disclaimers.** Mathematical conclusions reconstructed below are **Paper proof** deductions extending the **Lean-supported paper proof** baseline [LS-31](../../docs/results.md#ls-31) (whose deterministic Taylor, Hermite, sampling, moving-window, and progression-Azuma lemmas are **Kernel-verified** in `Phase82Extensions.lean`, `Phase82MovingWindow.lean`, and `Phase82ExposureMartingale.lean`, while the infinite-product probability law and Weyl limits remain on paper). The 556 exact `Fraction` checks executed on `Hail` in §6 are **Finite certificate** evidence: **finite checks prove finite facts only** and establish no asymptotic limit. No benchmark status changes. Nothing here bears on the normality of $\ell = \ln 2$ (`BC-09`), $\sqrt{2}$, $e$, $\pi$, or any named classical constant, nor on the all-thin $\log^*$-partition problem. **Cross-model review is not independent human peer review.**

---

## 0. Executive Verdict, Surviving Theorem, and Claim-Level Matrix

**Overall blind challenge verdict: SURVIVES AT SPECIFIED SCOPE WITH SEVEN EXPLICIT PROOF/FORMULATION TRAPS.**
Every naive global or under-localized strengthening of the analytic-image theorem **breaks** (even restricting to entire functions with rational Taylor coefficients at $0$, or assuming $U \subseteq \mathbb{R}^d$ is connected and $f|_{A \cap U}$ is nonconstant!). Conversely, when localized via three-box rational collars $B_{\mathrm{in}} \Subset B_{\mathrm{mid}} \Subset B_{\mathrm{out}} \Subset U$ with smooth cutoffs applied *after* closing a **prescribed countable analytic dictionary** under **all constant-coefficient integer differential operators** $P(\partial_{x_1},\dots,\partial_{x_d})$ ($P \in \mathbb{Z}[y_1,\dots,y_d]$), the full multivariable real-analytic extension follows from [LS-31 §§1–5](../../notes/phase82/Nonlinear/README.md) with zero hidden polynomial assumptions, zero conditioning on future gates, and zero circularity with [LS-30 (A3)](../../notes/phase82/Independence/README.md).

### 0.1 Exact surviving theorem supported by LS-31 (Paper proof)

> **Theorem B-surv (Simultaneous all-base normality for a prescribed countable real-analytic dictionary).**
> Fix **before drawing the partition**:
> 1. a nonempty compact set $C \subset \mathbb{R}$ of upper box dimension zero ($C_0 := C \cup \{0\}$) and a width schedule $(K_r)_{r \ge 1}$ satisfying schedule `(S)` of [LS-31 §1](../../notes/phase82/Nonlinear/README.md#1-the-law-and-the-regular-point-test-paper-proof) ($K_r \to \infty$, $K_r \le r/4$ eventually, $K_r(H_r + \log N + 1) = o(N)$ where $N = 3^r$ and $\exp H_r$ is the $3^{-4N}$-net size of $C_0$);
> 2. a **countable** dictionary $\mathcal{D}_0$ of pairs $(f, U_f)$, where $d_f \ge 1$, $U_f \subseteq \mathbb{R}^{d_f}$ is open, and $f : U_f \to \mathbb{R}$ is real-analytic.
>
> Under the [LS-29 block-permutation law](../../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order) with widths $w_r = \max(1, \lfloor K_r / 3 \rfloor)$, there exists **one measurable event $\Omega^*(\mathcal{D}_0, C, K) \subseteq \Omega$ of probability $1$** such that for **every** $\omega \in \Omega^*$, **every** $d, H \ge 1$, and **every** bounded integer column sequence $(v_i)_{i \ge 0} \subset [-H, H]^d \cap \mathbb{Z}^d$ **chosen after seeing $\omega$**, writing
> $$W_i(\omega) = \sum_{\lambda_\omega(m) = i} \frac{2}{m 3^m}, \qquad X(\omega) = \sum_{i \ge 0} v_i W_i(\omega), \qquad V = \operatorname{span}_{\mathbb{R}}\{v_i - v_0 : i \ge 0\}, \qquad A = \ell v_0 + V,$$
> the following hold simultaneously:
> - **(1) Scalar & outer-translated analytic images.** For every $(f, U) \in \mathcal{D}_0$ with $d_f = d$ and $X(\omega) \in U$, let $A_0(\omega)$ denote the **connected component of $A \cap U$ (in the subspace topology of $A$) containing $X(\omega)$**. If $f|_{A_0(\omega)}$ is **nonconstant**, then:
>   - *(a) Regularity at $X(\omega)$:* there exists a label $i_* \ge 1$ such that $\nabla f(X(\omega)) \cdot (v_{i_*} - v_0) \ne 0$ (no critical point along $V$ is ever hit); and
>   - *(b) All-base normality:* for **every** $y \in C_0$, $y + f(X(\omega))$ is **absolutely normal** (with Weyl averages in each integer base $b \ge 2$ and frequency $h \in \mathbb{Z} \setminus \{0\}$ converging to $0$ uniformly over $y \in C_0$ on each fixed localized stratum).
> - **(2) Zero-avoidance / absence of accidental analytic identities.** For every $(G, U) \in \mathcal{D}_0$ with $d_G = d$ and $X(\omega) \in U$, $G(X(\omega)) = 0$ if and only if $G \equiv 0$ identically on the connected component $A_0(\omega)$ of $A \cap U$ containing $X(\omega)$.
> - **(3) Joint all-base uniformity.** For every finite tuple $(f_1, U_1), \dots, (f_m, U_m) \in \mathcal{D}_0$ ($d_{f_j} = d$) with $X(\omega) \in U_{\mathrm{joint}} := \bigcap_{j=1}^m U_j$, let $A_{\mathrm{joint}}(\omega)$ be the connected component of $A \cap U_{\mathrm{joint}}$ containing $X(\omega)$. If $\sum_{j=1}^m a_j f_j$ is nonconstant on $A_{\mathrm{joint}}(\omega)$ for every $a \in \mathbb{Z}^m \setminus \{0\}$, then $\bigl(b^n (f_1(X(\omega)), \dots, f_m(X(\omega)))\bigr)_{n \ge 0}$ is uniformly distributed modulo $1$ in $\mathbb{T}^m$ for every integer base $b \ge 2$.
> - **(4) Finite-composition closure.** Closing $\mathcal{D}_0$ before the draw under coordinate projections and finite syntax-tree compositions $(g, U_g) \circ ((h_1, U_1), \dots, (h_m, U_m))$ on the inductive open domain $U_{g \circ H} := \{x \in \bigcap_{j=1}^m U_j : (h_1(x),\dots,h_m(x)) \in U_g\}$ preserves countability and openness/analyticity, so (1)–(3) hold simultaneously across the entire composition closure $\mathcal{D}_{\mathrm{comp}}$.
> - **(5) Inner vs outer translations ($f(X + y)$ vs $y + f(X)$).** Under the same schedule `(S)`, for $(f, U) \in \mathcal{D}_0$ and $y \in C_0^d$ (or $y \in C_0$ when $d = 1$), $y_0 + f(X(\omega) + y)$ ($y_0 \in C_0$) is absolutely normal **provided** $X(\omega) + y \in U$ **and** $f$ is nonconstant on the connected component of the **shifted affine slice $(A + y) \cap U$** containing $X(\omega) + y$ (proved via a parameter net on $C_0^d$ transferring centered phases as in [LS-31 §7](../../notes/phase82/Nonlinear/README.md#7-coefficients-generated-by-the-background-paper-proof)). Nonconstancy of $f$ on $A \cap U$ alone **does not** suffice for $f(X + y)$ when $d \ge 2$ (§4.3).

### 0.2 Claim-level verdict matrix

| Packet item (`docs/phase83-fields.md` §B) | Blind Challenge Verdict | Decisive mathematical finding or earliest failure mode | Locator |
| --- | --- | --- | --- |
| **B.1** · Global $C^2$ regular-point theorem from LS-31 §§1–5 | **SURVIVES (Paper proof)** | Zero hidden polynomial step before LS-31 §6. No uniform lower bound on $\|\nabla \tilde f\|$ is needed on the box; frequency $\xi_r \in [-D_*,-\delta]\cup[\delta,D_*]$ varies with $r$, requiring LS-31 Eq. (2)'s $\sup_\xi$ **outside** $\sum_n$. | §3 |
| **B.2** · Countable rational-box localization & off-domain completions | **SURVIVES WITH 3-BOX COLLAR; NAIVE VARIANTS FAIL** | Raw $f(X_{u_n})$ crashes even on $W_5 > 0$ ($X_{u_n}=0$ on early shells); gating by $\mathbf{1}_{\{R \in B_{\mathrm{in}}\}}$ without $\chi$ still lets fresh completions escape $U$; differentiating a $C^2$ Hermite spline $\chi f$ breaks `frozen_taylor` at order $m_* \ge 2$. Use $B_{\mathrm{in}} \Subset B_{\mathrm{mid}} \Subset B_{\mathrm{out}} \Subset U$ and differentiate $f$ *before* multiplying by $\chi \in C^\infty_c(U)$. | §1 |
| **B.3** · Countable derivative dictionary & post-selected $V$ | **SURVIVES WITH $\mathbb{Z}[\partial_x]$ CLOSURE; PURE BASIS POWERS FAIL** | Closing $\mathcal{D}_0$ under all $P(\partial_{x_1},\dots,\partial_{x_d}) f$ ($P \in \mathbb{Z}[y]$) is countable and $V$-independent. Closing only under pure powers $D_{u_j}^m f$ fails on $\sin(t_1)\sin(t_2)$ at $(\pi,\pi)$. | §2.1–2.2 |
| **B.4** · Derivative descent at critical points & noncircularity | **SURVIVES (Paper proof)** | Least **positive** order $m_* \ge 1$ with $\partial_t^\alpha(f\circ\Phi)(t^*) \ne 0$: if $m_* \ge 2$, $|\beta| = m_* - 1 \ge 1$ guarantees $h(X(\omega)) = 0$ even when $f(X(\omega)) \ne 0$, forcing $0$ normal at $y = 0 \in C_0$. Uses no A3. | §2.3 |
| **B.5** · Negative controls & minimal failing hypotheses | **EXACT BOUNDARY ESTABLISHED** | (i) One-sided flat $C^\infty$ fails; (ii) **connected $U \subset \mathbb{R}^2$ with disconnected $A \cap U$** fails on $\sqrt{x_1^2+x_2^2}-x_1$; (iii) **"all entire functions with $\mathbb{Q}$-Taylor coefficients"** is uncountable and **FALSE** (§4.5). | §4.5 |
| **B.6** · Joint tuples, compositions, $(z,e^z,\sin z)$ vs $(\sin^2 z,\cos^2 z)$ | **SURVIVES WITH SEPARATE IDENTITY PROOF FOR INDEPENDENCE** | $(z,e^z,\sin z)$ is jointly normal; $(\sin^2 z,\cos^2 z)$ fails character $(1,1)$; $(\sin z,\cos z)$ **is** jointly normal yet algebraically dependent ($\sin^2+\cos^2=1$). | §4.4 |
| **B.7** · Absence of accidental analytic identities & $f(X)+y$ vs $f(X+y)$ | **SURVIVES ON $(A+y)\cap U$** | $G(X)=0 \iff G|_{A_0}\equiv 0$ holds for fixed countable $\mathcal{D}_0$ (never for classical constants outside the construction). In $d=2$, $f(x_1,x_2)=x_1(x_2-1)$ separates $y+f(X)$ (normal) from $f(X+y)$ ($0$). | §4.3, §4.4 |

---

## 1. Challenge 1 · Countable Localization, Cutoff Support, and the Completion-Escape Trap

We audit every place where alternative block completions $\sigma$ appear in [LS-31 §§2, 4, 5](../../notes/phase82/Nonlinear/README.md): (i) inside the unconditional martingale difference $V_n(\omega') = Z_n(\omega') - \mathbb{E}[Z_n \mid \mathcal{F}_{l_n}](\omega')$ across all $\omega' \in \Omega$ and all deterministic restrictions $\bar c \in ([-H, H]^d)^{w_r}$, and (ii) inside the conditional expectation $A_n(\omega) = \mathbb{E}[Z_n \mid \mathcal{F}_{l_n}](\omega)$ along the realized outcome $\omega \in \Omega^*$.

### 1.1 Four localization traps that break naive proofs

1. **Trap 1A — Raw $f(X_{u_n})$ crashes unconditionally, even for strictly positive class sums $W_L > 0$.**
   In [LS-31 §5](../../notes/phase82/Nonlinear/README.md#5-concentration-and-passage-to-the-limit-b4-paper-proof), Azuma–Hoeffding runs on the unconditional probability space $(\Omega, \mathcal{F}, \mathbb{P})$ for **every** deterministic column restriction $\bar c = (v_0, \dots, v_{w_r - 1}) \in ([-H, H]^d \cap \mathbb{Z}^d)^{w_r}$. That finite union always includes the zero restriction $\bar c = (0, \dots, 0)$, for which $X_{u_n}(\omega') = 0$ identically. Worse, even on the actual pattern $v_i = \mathbf{1}_{\{i = L\}}$ of a single strictly positive class sum $X(\omega) = W_L(\omega) > 0$ (say $L = 5$), on every early shell $r$ with $w_r \le L$, label $L$ has not yet been born, so $X_{u_n}(\omega) = 0 \notin (0, \infty)$! Consequently $\ln(X_{u_n})$ and $1/\sqrt{X_{u_n}}$ are literally undefined on early shells even along the true trajectory.
2. **Trap 1B — Conditioning $\mathbb{P}$ on $\{X \in B_{\mathrm{in}}\}$ destroys block-permutation independence.**
   The event $\{X \in B_{\mathrm{in}}\}$ depends on the infinite tail $\sigma(\pi_{r,j} : \text{all } r, j)$. Conditioning the measure $\mathbb{P}$ on $\{X \in B_{\mathrm{in}}\}$ couples the fresh block permutation $\pi_{J_n}$ to $\mathcal{F}_{l_n}$ and invalidates the uniform without-replacement exposure identity of [LS-31 §4](../../notes/phase82/Nonlinear/README.md#4-sampling-with-a-frozen-real-projection-b3-paper-proof).
3. **Trap 1C — Gating by the past-measurable indicator $\mathbf{1}_{\{R \in B_{\mathrm{in}}\}}$ (or $\mathbf{1}_{\{L \in B_{\mathrm{in}}\}}$) WITHOUT an outer cutoff $\chi$ STILL escapes $B_{\mathrm{in}}$ and $U$!**
   Suppose a builder avoids future conditioning by multiplying $Z_n$ by the $\mathcal{F}_{N-1}$-measurable gate $\mathbf{1}_{\{R \in B_{\mathrm{in}}\}}$ without cutting off $f$ smoothly inside $U$. Because $H \ge 1$ and $B_{\mathrm{in}} \Subset U$ range over all heights and all small rational boxes, on early shells where $\frac{6 H\sqrt{d}\, 3^{-N}}{N} \ge \operatorname{dist}(B_{\mathrm{in}}, \mathbb{R}^d \setminus U)$, a history can satisfy $R \in B_{\mathrm{in}}$ while fresh completions $\sigma$ in $\mathbb{E}[Z_n \mid \mathcal{F}_{l_n}]$ land both in the cutoff transition annulus and **outside $U$ altogether**.
   *Concrete verified witness (§6, `test_trap1_completion_escape`):* Take $d = 1, H = 1, r = 1$ ($N = 3$), $v_0 = 1$, so $R = X_2 = a_1 = \frac{2}{3}$. Set
   $$B_{\mathrm{in}} = \left[\tfrac{2}{3} - \tfrac{1}{2000},\, \tfrac{2}{3} + \tfrac{1}{2000}\right] \Subset B_{\mathrm{mid}} = \left[\tfrac{2}{3} - \tfrac{1}{1000},\, \tfrac{2}{3} + \tfrac{1}{1000}\right] \Subset B_{\mathrm{out}} = \left[\tfrac{2}{3} - \tfrac{1}{100},\, \tfrac{2}{3} + \tfrac{1}{100}\right] \Subset U = \left(\tfrac{2}{3} - \tfrac{1}{50},\, \tfrac{2}{3} + \tfrac{1}{50}\right).$$
   Here $R = \frac{2}{3} \in B_{\mathrm{in}}$ sits dead-center. Yet on the width-$3$ fresh block $(3, 5, 7)$ with column restriction $(1, -1, 0)$:
   - the $4$ permutations placing $\pm 1$ at slot $3$ shift $R$ by $\pm a_3 + O(a_5) = \pm \frac{2}{81} \pm \frac{2}{1215}$ ($\frac{2}{81} \approx 0.02469 > \frac{1}{50} = 0.02$) and **escape $U$ completely**;
   - the $2$ permutations placing $0$ at slot $3$ and $\pm 1$ at slot $5$ shift $R$ by $\pm a_5 = \pm \frac{2}{1215} \approx \pm 0.001646 \in (\frac{1}{1000}, \frac{1}{100})$ and **land inside the transition zone $B_{\mathrm{out}} \setminus B_{\mathrm{mid}}$ where $\nabla \chi \ne 0$**!
4. **Trap 1D — Reusing a $C^2$ Hermite spline cutoff $\chi_{\mathrm{Herm}}$ and differentiating $\chi_{\mathrm{Herm}} f$ breaks `frozen_taylor` during derivative descent.**
   In Phase 82 §6.1, poles of rational functions needed no derivative descent on the regularized function $f_\rho = P g_\rho(Q)$ because algebraic independence was already proved for polynomials first; hence a $C^2$ quintic Hermite splice (`Phase82Extensions.hermite`) sufficed. If Package B constructs a $C^2$ quintic box cutoff $\chi_{\mathrm{Herm}}$ using $s(t) = 10t^3 - 15t^4 + 6t^5$ on $[0, 1]$ and then forms derivatives $\partial_x^\beta(\chi_{\mathrm{Herm}} f)$ ($|\beta| = m_* - 1 \ge 1$) for critical-point descent, the third derivative $s'''(t) = 60 - 360t + 360t^2$ has jumps $s'''(0^+) = s'''(1^-) = 60 \ne 0$ at the splice hyperplanes! Thus $(\chi_{\mathrm{Herm}} f)'$ has a **discontinuous second derivative** on $B_{\mathrm{out}} \setminus B_{\mathrm{mid}}$ (and $(\chi_{\mathrm{Herm}} f)^{(3)}$ is discontinuous!), violating the global $C^2$ / Lipschitz-derivative hypothesis of `frozen_taylor` on escaping completions.
   *Fix:* **Differentiate the analytic functions $f$ on $U$ first**, and apply a $C^\infty_c(\mathbb{R}^d)$ cutoff $\chi$ (built from the standard smooth step $\psi(t) = \theta(t)/(\theta(t) + \theta(1-t))$ with $\theta(t) = e^{-1/t}\mathbf{1}_{t>0}$) to each dictionary derivative $(h, U) \in \mathcal{D}^*$.

### 1.2 How the 3-box rational collar $B_{\mathrm{in}} \Subset B_{\mathrm{mid}} \Subset B_{\mathrm{out}} \Subset U$ resolves all completions cleanly

For any open set $U \subseteq \mathbb{R}^d$, let $\mathcal{B}(U)$ be the **countable** set of pairs of rational boxes $(B_{\mathrm{in}}, B_{\mathrm{out}})$ given by $a'_j < a_j < b_j < b'_j$ ($a_j, b_j, a'_j, b'_j \in \mathbb{Q}$, $1 \le j \le d$) such that $B_{\mathrm{out}} := \prod_{j=1}^d [a'_j, b'_j] \subset U$. Define the inner box and halfway collar
$$B_{\mathrm{in}} := \prod_{j=1}^d [a_j, b_j], \qquad B_{\mathrm{mid}} := \prod_{j=1}^d \left[\frac{a'_j + a_j}{2},\, \frac{b_j + b'_j}{2}\right], \qquad \kappa := \min_{1 \le j \le d} \min\left(\frac{a_j - a'_j}{2},\, \frac{b'_j - b_j}{2}\right) \in \mathbb{Q}_{>0}.$$
Clearly $\bigcup_{(B_{\mathrm{in}}, B_{\mathrm{out}}) \in \mathcal{B}(U)} B_{\mathrm{in}} = U$ because $U$ is open and $\mathbb{Q}^d$ is dense. Fix once and for all one $\chi = \chi_{B_{\mathrm{in}}, B_{\mathrm{out}}} \in C^\infty_c(\mathbb{R}^d)$ satisfying $\chi \equiv 1$ on $B_{\mathrm{mid}}$ and $\operatorname{supp}(\chi) \subseteq B_{\mathrm{out}} \subset U$, and define
$$\tilde{f}_{B_{\mathrm{in}}, B_{\mathrm{out}}}(x) := \begin{cases} \chi(x) f(x) & x \in U, \\ 0 & x \in \mathbb{R}^d \setminus U. \end{cases}$$

Now verify **both** regimes of completions:
1. **Unconditional regime (all shells $r \ge 1$, all histories $\omega' \in \Omega$, all completions $\sigma$ escaping $B_{\mathrm{mid}}$ or $U$):**
   Because $\operatorname{supp}(\chi) \subseteq B_{\mathrm{out}}$ is compact inside $U$ and $f \in C^\infty(U)$, $\tilde{f}_{B_{\mathrm{in}}, B_{\mathrm{out}}} \in C^\infty_c(\mathbb{R}^d)$ is defined and $C^\infty$ at **every** point of $\mathbb{R}^d$, with finite global bounds
   $$\tilde{G} := \max_{x \in B_{\mathrm{out}}} \|\nabla(\chi f)(x)\|_2 < \infty, \qquad \tilde{T} := \max_{x \in B_{\mathrm{out}}} \|\nabla^2(\chi f)(x)\|_{\mathrm{op}} < \infty.$$
   Therefore:
   - In §5 concentration, $Z_n(\omega') = e\bigl(h b^n (y' + \tilde{f}(X_{u_n}(\omega')))\bigr)$ is everywhere well-defined of modulus $1$, with zero conditioning on $\{X \in B_{\mathrm{in}}\}$ or $\{R \in B_{\mathrm{in}}\}$.
   - In §§2 and 4, `Phase82Extensions.frozen_taylor` applies to $\tilde{f}$ on the global convex set $B = \mathbb{R}^d$ with Lipschitz-derivative constant $\tilde{T}$ **even on early shells and off-path histories where completions $\sigma$ cross $B_{\mathrm{out}} \setminus B_{\mathrm{mid}}$ ($\nabla \chi \ne 0$) or exit $U$ ($\tilde{f} = 0$)**!
2. **Late-shell pathwise regime along a realized outcome $\omega \in \Omega^*$ with $X(\omega) \in B_{\mathrm{in}}$:**
   With $B = H\sqrt{d}$ and $N = 3^r$, the scalar odd tail $\sum_{m > t,\ m\text{ odd}} a_m \le \frac{3^{-t}}{t+1}$ ($t \ge 0$) gives, at retained starts $l_n \ge N$, for **every** fresh completion $\sigma$ of $(l_n, u_n]$ and every $t \in [0, 1]$:
   $$\|R(\omega) - X(\omega)\|_2 \le \frac{3 B\, 3^{-N}}{N}, \qquad \|L(\omega) - X(\omega)\|_2 \le \frac{3 B\, 3^{-N}}{N}, \qquad \|D(\sigma)\|_2 \le \frac{3 B\, 3^{-N}}{N},$$
   whence
   $$\bigl\|(L(\omega) + t D(\sigma)) - X(\omega)\bigr\|_\infty \le \bigl\|(L(\omega) + t D(\sigma)) - X(\omega)\bigr\|_2 \le \frac{6 B\, 3^{-N}}{N}.$$
   As soon as $r \ge r_0(d, H, \kappa)$ satisfies $\frac{6 B\, 3^{-N}}{N} < \kappa$ (a **deterministic** threshold independent of $\omega$ and of where $X(\omega)$ sits in $B_{\mathrm{in}}$, including $\partial B_{\mathrm{in}}$!), **every single completion $\sigma$ in $\mathbb{E}[Z_n \mid \mathcal{F}_{l_n}](\omega)$** satisfies $R(\omega), L(\omega), L(\omega) + t D(\sigma) \in B_{\mathrm{mid}}$, where $\chi \equiv 1$ and $\nabla \chi \equiv 0$. In particular, at $X(\omega) \in B_{\mathrm{in}} \subset \operatorname{int}(B_{\mathrm{mid}})$, $\tilde{f}(X(\omega)) = f(X(\omega))$ and $\nabla \tilde{f}(X(\omega)) = \nabla f(X(\omega))$, with uniform stratum decay across $\{X \in B_{\mathrm{in}},\ |\nabla f(X)\cdot(v_u - v_v)| \ge \eta\}$. *(Note: omitting the middle collar $B_{\mathrm{mid}}$, i.e. taking $\chi \equiv 1$ only on $B_{\mathrm{in}}$, destroys deterministic uniformity near $\partial B_{\mathrm{in}}$ and even corrupts $\nabla(\chi f)(X)$ if degenerate boxes $a_j = b_j$ are permitted.)*

---

## 2. Challenge 2 · Analytic Germs, Derivative Dictionary, Mixed Partials, and Quantifier Order

### 2.1 Closing the dictionary before the draw when $V$ is chosen after the draw

Because $(v_i)_{i \ge 0} \subset [-H, H]^d \cap \mathbb{Z}^d$ is chosen **after** the outcome $\omega$, there are $2^{\aleph_0}$ possible pattern sequences, and the subspace $V = \operatorname{span}_{\mathbb{R}}\{v_i - v_0 : i \ge 0\}$ and its basis $u_1 = v_{i_1} - v_0, \dots, u_k = v_{i_k} - v_0 \in [-2H, 2H]^d \cap \mathbb{Z}^d$ are chosen **after** seeing $\omega$ and $(v_i)$. Two facts prevent an uncountable-union failure:

1. **Countable $V$-independent differential closure $\mathcal{D}^*$.**
   Before drawing $\omega$, close $\mathcal{D}_0$ under **all constant-coefficient integer linear differential operators**:
   $$\mathcal{D}^* := \Bigl\{ \bigl(P(\partial_{x_1}, \dots, \partial_{x_d}) f,\, U\bigr) : (f, U) \in \mathcal{D}_0,\ P \in \mathbb{Z}[y_1, \dots, y_d] \Bigr\}$$
   (and, for joint tuples in Theorem B-surv(3), finite $\mathbb{Z}$-linear combinations $\sum_{j=1}^m a_j f_j$ on $\bigcap_{j=1}^m U_j$). Because $\mathcal{D}_0$ is countable and $\mathbb{Z}[y_1, \dots, y_d]$ is countable, **$\mathcal{D}^*$ is countable and does not mention $V$ at all**! Yet for *any* post-selected integer vectors $u_1, \dots, u_k \in \mathbb{Z}^d$ and *any* multi-index $\beta = (\beta_1, \dots, \beta_k) \in \mathbb{N}^k$, the iterated tangent directional derivative
   $$D_{u_1}^{\beta_1} \cdots D_{u_k}^{\beta_k} f = \prod_{j=1}^k (u_{j,1} \partial_{x_1} + \cdots + u_{j,d} \partial_{x_d})^{\beta_j} f$$
   is of the form $P_{u, \beta}(\partial_x) f$ with $P_{u, \beta} \in \mathbb{Z}[y_1, \dots, y_d]$, hence **already belongs to the countable pre-committed dictionary $\mathcal{D}^*$**! *(Even if one used rational basis vectors $w^{(1)}, \dots, w^{(r)} \in \mathbb{Q}^d$, clearing the positive integer common denominator $M \in \mathbb{Z}_{\ge 1}$ scales $D_{w^{(1)}} \cdots D_{w^{(r)}} f$ by $M^{-r} > 0$, preserving zero vs nonzero values and gradients; or one may replace $\mathbb{Z}[y]$ by $\mathbb{Q}[y]$, which is still countable.)*
2. **Countability of attainable affine parametrizations.**
   Independently confirming [`docs/phase83-fields.md` item 3](../../docs/phase83-fields.md#b--analytic-images-and-exceptional-derivatives), even though $(v_i)_{i \ge 0}$ is uncountable, every affine slice $A = \ell v_0 + V$ and integer basis parametrization $\Phi_{v_0, u_1, \dots, u_k}(t) = \ell v_0 + \sum_{j=1}^k t_j u_j$ is uniquely determined by the finite integer tuple $(d, k, v_0, u_1, \dots, u_k) \in \mathbb{Z}_{\ge 1}^2 \times \mathbb{Z}^d \times (\mathbb{Z}^d)^k$, which is itself a **countable** family.

### 2.2 Two multivariable derivative traps: ambient vs slice gradients and mixed partials

- **Trap 2B (Nonzero ambient gradient vanishing along $A$).**
  Take $d = 2$, $v_0 = (0,0)$, $v_1 = (1,1)$, $v_i = (0,0)$ ($i \ge 2$), so $X(\omega) = (W_1(\omega), W_1(\omega))$ and $A = V = \{(t, t) : t \in \mathbb{R}\}$, and test $f(x_1, x_2) = e^{x_1 - x_2}$ on $U = \mathbb{R}^2$. Here $\nabla f(X(\omega)) = (1, -1) \ne (0, 0)$ everywhere on $\mathbb{R}^2$, yet along the sole tangent direction $u_1 = (1, 1)$ we have $D_{u_1} f \equiv 0$ and $f(X(\omega)) = 1 \notin \text{Normal}$. Only **tangent** derivatives along $V$ count.
- **Trap 2C (Closing only under pure unmixed directional powers $D_{u_j}^m f$ fails!).**
  Suppose $k = \dim V = 2$ with basis $u_1, u_2 \in \mathbb{Z}^d$, and a builder tests only pure unmixed derivatives $\partial_{t_j}^m (f \circ \Phi)(t^*) = (D_{u_j}^m f)(X(\omega))$ along the basis vectors $u_1, u_2$. Consider the real-analytic germ $g(t_1, t_2) = \sin(t_1)\sin(t_2)$ at $(t_1^*, t_2^*) = (\pi, \pi)$ (or $(t_1 - c_1)(t_2 - c_2)$ at $(c_1, c_2)$). For **every** $m \ge 1$,
  $$\frac{\partial^m g}{\partial t_1^m}(\pi, \pi) = \sin^{(m)}(\pi)\sin(\pi) = 0, \qquad \frac{\partial^m g}{\partial t_2^m}(\pi, \pi) = \sin(\pi)\sin^{(m)}(\pi) = 0!$$
  Every pure basis-direction derivative of every order vanishes identically at $(\pi, \pi)$, whereas the order-$2$ **mixed partial** $\partial_{t_1}\partial_{t_2} g(\pi, \pi) = \cos^2(\pi) = 1 \ne 0$ detects nonconstancy! Our $\mathbb{Z}[\partial_x]$-closed dictionary $\mathcal{D}^*$ contains **all mixed tangent partials** $D_{u_1}^{\alpha_1} \cdots D_{u_k}^{\alpha_k} f$ for every multi-index $\alpha \in \mathbb{N}^k$.

### 2.3 Noncircular mixed-partial derivative descent and exact quantifier order

**Exact quantifier order:**
$$\forall C,\ \forall (K_r)\text{ satisfying (S)},\ \forall \mathcal{D}_0\text{ countable}\ \Longrightarrow\ \exists \Omega^*\ (\mathbb{P}(\Omega^*) = 1)\ :\ \forall \omega \in \Omega^*,\ \forall d, H \ge 1,\ \forall (v_i)_{i \ge 0} \subset [-H, H]^d \cap \mathbb{Z}^d,\ \forall (f, U) \in \mathcal{D}_0,\ \forall y \in C_0,\ \Bigl[X(\omega) \in U \land f|_{A_0(\omega)}\text{ nonconstant} \implies \exists i_* \ge 1,\ \exists (B_{\mathrm{in}}, B_{\mathrm{out}}) \in \mathcal{B}(U),\ \exists \eta \in \mathbb{Q}_{>0}\text{ witnessing normality of } y + f(X(\omega))\Bigr].$$

**Proof of Theorem B-surv(1)–(2) on $\Omega^*$:**
Construct $\Omega^*$ as the countable intersection of the global-$C^2$ Regular-Point events (§3) over all localized functions $\tilde{h}_{B_{\mathrm{in}}, B_{\mathrm{out}}}$ for all $(h, U) \in \mathcal{D}^*$ and all $(B_{\mathrm{in}}, B_{\mathrm{out}}) \in \mathcal{B}(U)$, all $d, H \ge 1$, $b \ge 2$, $h_{\mathrm{freq}} \in \mathbb{Z} \setminus \{0\}$, and $\varepsilon \in \mathbb{Q}_{>0}$. Fix $\omega \in \Omega^*$, post-selected columns $(v_i)_{i \ge 0} \subset [-H, H]^d \cap \mathbb{Z}^d$, and $(f, U) \in \mathcal{D}_0$ with $X(\omega) \in U$ and $f|_{A_0(\omega)}$ nonconstant.
1. Notice $k := \dim V \ge 1$ (if $k = 0$, $A = \{\ell v_0\}$ is a single point, so $A_0(\omega) = \{\ell v_0\}$ and $f|_{A_0(\omega)}$ is constant). Select $k$ actual column differences $u_1 = v_{i_1} - v_0, \dots, u_k = v_{i_k} - v_0 \in [-2H, 2H]^d \cap \mathbb{Z}^d$ forming a basis of $V$.
2. Define the affine homeomorphism $\Phi : \mathbb{R}^k \xrightarrow{\sim} A$, $\Phi(t) = \ell v_0 + \sum_{j=1}^k t_j u_j$, and let $t^* \in \mathbb{R}^k$ be the unique coordinate tuple with $\Phi(t^*) = X(\omega)$. Then $\widetilde{U} := \Phi^{-1}(A \cap U)$ is open in $\mathbb{R}^k$, $\widetilde{U}_0 := \Phi^{-1}(A_0(\omega))$ is the connected component of $\widetilde{U}$ containing $t^*$, and $g := f \circ \Phi : \widetilde{U}_0 \to \mathbb{R}$ is real-analytic and **nonconstant** on the connected open set $\widetilde{U}_0$.
3. **Analytic identity theorem on $\widetilde{U}_0$:** Suppose $\partial_t^\alpha g(t^*) = 0$ for all multi-indices $\alpha \in \mathbb{N}^k$ with $|\alpha| \ge 1$. Consider $W := \{t \in \widetilde{U}_0 : \partial_t^\alpha g(t) = 0\ \forall |\alpha| \ge 1\}$. Then $W$ is closed in $\widetilde{U}_0$ by continuity of each $\partial_t^\alpha g$, open in $\widetilde{U}_0$ because near any $t_0 \in W$ the convergent Taylor expansion of $g$ reduces to the constant $g(t_0)$, and nonempty ($t^* \in W$). By connectedness $W = \widetilde{U}_0$; since $\widetilde{U}_0 \subseteq \mathbb{R}^k$ is connected open hence path-connected, $\nabla g \equiv 0$ forces $g$ constant on $\widetilde{U}_0$, a contradiction.
4. Hence we may define the **least positive integer**
   $$m_* := \min\bigl\{m \in \mathbb{Z}_{\ge 1} : \exists \alpha \in \mathbb{N}^k\text{ with } |\alpha| = m \text{ and } \partial_t^\alpha g(t^*) \ne 0\bigr\} \ge 1.$$
5. **Suppose $m_* \ge 2$.** Choose $\alpha \in \mathbb{N}^k$ with $|\alpha| = m_*$ and $\partial_t^\alpha g(t^*) \ne 0$, pick any $j \in \{1, \dots, k\}$ with $\alpha_j \ge 1$, and set $\beta := \alpha - e_j$. Crucially, because $m_* \ge 2$, **$|\beta| = m_* - 1 \ge 1$ is strictly positive**! Define
   $$h(x) := \bigl(D_{u_1}^{\beta_1} \cdots D_{u_k}^{\beta_k} f\bigr)(x) \qquad (x \in U).$$
   Then $(h, U) \in \mathcal{D}^*$ (since $u_1, \dots, u_k \in \mathbb{Z}^d$). Because $\Phi$ is affine ($\partial_{t_s} \Phi \equiv u_s$ constant), the chain rule gives $(D_{u_1}^{\gamma_1} \cdots D_{u_k}^{\gamma_k} f)(\Phi(t)) = \partial_t^\gamma g(t)$ for every $\gamma \in \mathbb{N}^k$. Evaluating at $t = t^*$ ($\Phi(t^*) = X(\omega)$):
   - Since $1 \le |\beta| = m_* - 1 < m_*$, minimality of $m_*$ forces **$h(X(\omega)) = \partial_t^\beta g(t^*) = 0$** *(even when $f(X(\omega)) \ne 0$, e.g. $f(z) = \sin z$ at $\pi/2$ where $f(\pi/2) = 1$ but $h(\pi/2) = \cos(\pi/2) = 0$!)*;
   - Meanwhile, $\nabla h(X(\omega)) \cdot (v_{i_j} - v_0) = (D_{u_j} h)(X(\omega)) = \partial_t^\alpha g(t^*) \ne 0$.
   Pick $(B_{\mathrm{in}}, B_{\mathrm{out}}) \in \mathcal{B}(U)$ with $X(\omega) \in B_{\mathrm{in}}$ and rational $\eta \in (0, |\partial_t^\alpha g(t^*)|]$. Then $\tilde{h}_{B_{\mathrm{in}}, B_{\mathrm{out}}}(X(\omega)) = h(X(\omega)) = 0$ and $|\nabla \tilde{h}_{B_{\mathrm{in}}, B_{\mathrm{out}}}(X(\omega)) \cdot (v_{i_j} - v_0)| \ge \eta > 0$. Applying the global-$C^2$ Regular-Point Theorem (§3) on $\Omega^*$ to $\tilde{h}_{B_{\mathrm{in}}, B_{\mathrm{out}}}$ at background **$y = 0 \in C_0$** forces $0 + \tilde{h}_{B_{\mathrm{in}}, B_{\mathrm{out}}}(X(\omega)) = 0$ to be normal in base $2$ — **contradiction**!
6. Therefore **$m_* = 1$ always holds on $\Omega^*$**: for some $j \in \{1, \dots, k\}$, $|\nabla f(X(\omega)) \cdot (v_{i_j} - v_0)| = |\partial_{t_j} g(t^*)| > 0$. Choosing $(B_{\mathrm{in}}, B_{\mathrm{out}}) \in \mathcal{B}(U)$ with $X(\omega) \in B_{\mathrm{in}}$ and rational $\eta \in (0, |\nabla f(X(\omega)) \cdot (v_{i_j} - v_0)|]$, the global-$C^2$ Regular-Point Theorem applied to $\tilde{f}_{B_{\mathrm{in}}, B_{\mathrm{out}}}$ proves that $y + f(X(\omega)) = y + \tilde{f}_{B_{\mathrm{in}}, B_{\mathrm{out}}}(X(\omega))$ is absolutely normal for **every** $y \in C_0$. If furthermore $f(X(\omega)) = 0$, setting $y = 0 \in C_0$ would make $0$ normal, proving Theorem B-surv(2) as well. $\square$

---

## 3. Challenge 3 · Global $C^2$ Regular-Point Audit, Frozen Slope, and Real-Frequency Compactness

Does any step of [LS-31 §§1–5](../../notes/phase82/Nonlinear/README.md) secretly use polynomial structure, uniform lower bounds on $\|\nabla \tilde{f}\|$, or a faulty pointwise-to-compactness step in frequency $\xi$? We audited every equation and Lean lemma:

1. **Frozen slope and Taylor remainder (§2 / `Phase82Extensions.frozen_taylor`).**
   For any $\tilde{f} \in C^2(\mathbb{R}^d)$ and fixed $(d, H)$, every partial sum $X_t$, the limit $X$, and all segments $[L, L+D]$ and $[R, X]$ lie in the compact convex box $Q_H = [-H\ell, H\ell]^d$ (and for $\tilde{f} = \chi f \in C^\infty_c(\mathbb{R}^d)$, $\tilde{G} = \sup_{\mathbb{R}^d} \|\nabla \tilde{f}\|_2 < \infty$ and $\tilde{T} = \sup_{\mathbb{R}^d} \|\nabla^2 \tilde{f}\|_{\mathrm{op}} < \infty$ hold globally on $\mathbb{R}^d$). `Phase82Extensions.frozen_taylor` assumes **only** differentiability on a convex set $B$ and $\|\nabla \tilde{f}(x) - \nabla \tilde{f}(y)\|_{\mathrm{op}} \le \tilde{T}\|x - y\|_2$. Hence with $B = H\sqrt{d}$:
   - $b^n |E_n| \le 27 \tilde{T} B^2 3^{-N} 9^K / N \to 0$ and $b^n |\tilde{f}(X) - \tilde{f}(X_{u_n})| \le 9 \tilde{G} B 3^{-K} \to 0$ deterministically on retained starts;
   - **No uniform lower bound on $\|\nabla \tilde{f}\|$ across $Q_H$ or $B_{\mathrm{in}}$ is ever used.** On histories where $\nabla \tilde{f}(R) = 0$ (including outside $B_{\mathrm{out}}$), `frozen_taylor` still holds ($|E_n| \le \tilde{T}(\|L-R\|_2 + \frac{1}{2}\|D\|_2)\|D\|_2$), and §5 concentration imposes no derivative gate. A lower bound enters **only** pathwise at the single realized point $X(\omega)$ via $|\nabla \tilde{f}(X(\omega))\cdot(v_u - v_v)| \ge \eta$, transferring to the single shell vector $R_r(\omega) = X_{3^r - 1}(\omega)$ once $\frac{6 \tilde{T} B^2 3^{-N}}{N} \le \frac{\eta}{2}$.
2. **Real-frequency moving-block compactness and the moving-$\xi_r$ net trap (§3 / `Phase82MovingWindow.moving_lacunary_le`).**
   In shell $r$ on a path satisfying $|\nabla \tilde{f}(R_r) \cdot (v_u - v_v)| \ge \eta/2$, the modal column $c$ and witness $i_* \in \{u, v\}$ selected by `exists_column_mode` and `projected_label_gap` produce the shell-wide frequency
   $$\xi_r = h\, \nabla \tilde{f}(R_r) \cdot (v_{i_*} - c), \qquad \delta := \frac{|h|\eta}{4} \le |\xi_r| \le 2 |h| B \tilde{G} =: D_* < \infty.$$
   - **Subtle trap for Package B's builder:** While $\xi_r$ is **constant across all starts $n$ within shell $r$**, $\xi_r$ **changes from shell $r$ to shell $r+1$** because $R_r = X_{3^r - 1}$ drifts as $r \to \infty$! Furthermore, one **cannot** deduce uniform decay on $[-D_*, -\delta] \cup [\delta, D_*]$ from a fixed-$\xi$ limit by covering $[\delta, D_*]$ with a finite $\varepsilon$-net, because $\bigl|\partial_\xi M_n(\xi)\bigr| \le 2\pi \max_{m \in J_n} b^n a_m \asymp 9^{K_r} \to \infty$ has an exponentially growing Lipschitz constant!
   - **Why LS-31 §3 Eq. (2) succeeds:** Equation (2) of [LS-31 §3](../../notes/phase82/Nonlinear/README.md#3-real-frequency-moving-blocks-b3-deterministic-paper-proof) proves
     $$\sup_{|\xi| \ge \delta,\ |\xi| 9^K \le C_* \sqrt{N}} \sum_{n\text{ retained}} |M_n(\xi)| \ll_{b, \delta, C_*} N K^{-1/8}$$
     with the **supremum outside the sum** via direct $L^2$-mesh period counting (`Phase82MovingWindow.integral_energy_scale_le`, cost $(9 + 2/|\xi|)K \le (9 + 2/\delta)K$) and quadrature total variation $O_{b,\delta}(|\xi| K 9^K / \sqrt{N})$. Taking $C_* = \max(1, D_*)$, once $9^{K_r} \le \sqrt{N}$ ($K_r \le r/4$), the entire compact range $[-D_*, -\delta] \cup [\delta, D_*]$ lies inside $\{|\xi| \ge \delta,\ |\xi| 9^K \le C_* \sqrt{N}\}$ for every late shell $r$, absorbing the shell-to-shell drift of $\xi_r$ unconditionally!
3. **Auxiliary exposure and progression Azuma concentration (§§4–5 / `Phase82ExposureMartingale`).**
   Neither §4's without-replacement second-moment bound $\mathbb{E}_S |s^{-1}\sum_{m \in S} z_m|^2 \le |M_n(\xi_r)|^2 + (2H+1)^d / w_r$ across the $\le (4H+1)^d$ integer differences $a \in [-2H, 2H]^d \cap \mathbb{Z}^d$ with $|\nabla \tilde{f}(R_r)\cdot a| \ge \eta/4$, nor §5's $8K$-progression Azuma bound $4(4N+1)\exp(H_r + d w_r \log(2H+1) - \varepsilon^2 N / (1024 K_r))$, uses any algebraic property of $\tilde{f}$. Thus LS-31 §§1–5 holds verbatim for **every countable collection of globally $C^2$ functions on $\mathbb{R}^d$**.

---

## 4. Challenge 4 · Concrete Reconstructions, $f(X)+y$ vs $f(X+y)$, Joint Tuples, and Hostile Counterexamples

### 4.1 Simplest $\exp(z)$ reconstruction on $U = \mathbb{R}$
Let $f(z) = e^z$ on $U = \mathbb{R}$ and let $z = X(\omega) = \sum_{i \ge 0} c_i W_i(\omega)$ for any post-selected nonconstant pattern $(c_i) \subset [-H, H] \cap \mathbb{Z}$ ($c_u \ne c_v$).
- **Direct regularity without descent:** Since $z \in [-H\ell, H\ell] = [-H\ln 2, H\ln 2]$, $f \in C^\infty(\mathbb{R})$ needs not even a box cutoff for domain safety: on $[-H\ell, H\ell]$, $G = T = e^{H\ln 2} = 2^H$, and $|f'(z)(c_u - c_v)| = e^z |c_u - c_v| \ge 2^{-H} \in \mathbb{Q}_{>0}$ holds **deterministically** with zero derivative descent! The frozen-slope decomposition is $e^{L+D} = e^L + e^R D + E_n$ with $b^n |E_n| \le 27 \cdot 2^H H^2 3^{-N} 9^K / N$ (certified across all $24$ permutations on the shell-$3$ fixture in §6).
- **Diagonal exclusion:** For the constant all-ones pattern $c_i \equiv 1$, $V = \{0\}$, $z = \ell = \ln 2$, and $e^z = 2 \in \mathbb{Z}$ (non-normal), properly excluded because $f|_{\{\ell\}}$ is constant.
- **$e^z + y$ vs $e^{z + y}$ ($y \in C_0$):** Outer translation $y + e^z$ shifts $e^z$ additively; inner translation $e^{z + y} = e^y \cdot e^z$ **rescales** $e^z$ multiplicatively by $e^y$. Because $C_0 \subseteq [-M_C, M_C]$ is compact, $\partial_z e^{z+y} = e^{z+y} \ge e^{-H\ell - M_C} > 0$ and $|\partial_y e^{x+y}| \le e^{H\ell + M_C}$ on all completions, so centered-phase net transfer on $C_0$ proves **both $y + e^z$ and $e^{z + y}$ (and $y_1 + e^{z + y_2}$) are absolutely normal for all $y, y_1, y_2 \in C_0$** under `(S)`.

### 4.2 Simplest $\log(z)$ (and $\sqrt{z}$) on $U = (0, \infty)$, plus $\sin(z)$ on $\mathbb{R}$
- **$\ln(z)$ and $\sqrt{z}$ on $U = (0, \infty)$:** Unlike $e^z$, $\ln(z)$ and $\sqrt{z}$ blow up / branch at $0$ and are undefined on $(-\infty, 0]$ (and as Trap 1A showed, $X_{u_n} = 0$ occurs on early shells even for $z = W_5 > 0$). Localize via rational pairs $0 < a < b$ in $\mathbb{Q}$ with $B_{\mathrm{in}} = [a, b]$, $B_{\mathrm{mid}} = [\frac{3a}{4}, b + \frac{a}{4}]$, $B_{\mathrm{out}} = [\frac{a}{2}, b + \frac{a}{2}] \Subset (0, \infty)$ and $\tilde{f}_{a,b}(x) = \chi_{a,b}(x)\ln(x)\mathbf{1}_{x>0} \in C^\infty_c(\mathbb{R})$. On $B_{\mathrm{mid}}$, $|\tilde{f}'_{a,b}(x)| = 1/x \in [\frac{1}{b + a/4}, \frac{4}{3a}]$ and $|\tilde{f}''_{a,b}(x)| = 1/x^2 \le \frac{16}{9a^2}$. For **any** nonconstant bounded integer pattern $(c_i)$ whose realized sum satisfies $z = X(\omega) > 0$ (including every nonempty proper union $W_S \in (0, \ell)$, every path sum $z \in \mathcal{P}_\omega$, and any signed pattern landing in $(0, \infty)$), picking $0 < a < z < b$ rational gives $|\tilde{f}'_{a,b}(z)(c_u - c_v)| \ge \frac{1}{b} > 0$, so **$y + \ln(z)$ and $y + \sqrt{z}$ are absolutely normal for all $y \in C_0$**!
- **$\ln(z) + y$ vs $\ln(z + y)$:** Outer translation $y + \ln(z) = \ln(e^y z)$ is defined and normal for **every** $y \in C_0$ whenever $z > 0$. By contrast, inner translation $\ln(z + y)$ is **undefined** whenever $z + y \le 0$ (e.g. if $C \subset [-2, -1]$ and $z = W_0 \in [\frac{2}{3}, \ln 2]$, then $z + y < 0$ for every $y \in C$!). On the open subset $\{y \in C_0 : z + y > 0\}$, localizing $(x, y) \mapsto \chi_{a,b}(x + y)\ln(x + y)$ with the $3^{-4N}$-net of $C_0$ proves $\ln(z + y)$ is absolutely normal whenever $z + y > 0$.
- **$\sin(z)$ on $U = \mathbb{R}$ (exercising derivative descent):** Here $f'(z) = \cos(z)$ has critical points $\frac{\pi}{2} + \pi\mathbb{Z}$. Including $h(z) = f'(z) = \cos(z)$ in $\mathcal{D}^*$, if a nonconstant pattern satisfied $\cos(X(\omega)) = 0$, then $h(X(\omega)) = 0$ while $|h'(X(\omega))| = |-\sin(X(\omega))| = 1 \ge 1$, forcing $0$ to be normal at $y = 0 \in C_0$. Thus $X(\omega) \notin \frac{\pi}{2} + \pi\mathbb{Z}$ and $y + \sin(X(\omega))$ is absolutely normal for all $y \in C_0$.

### 4.3 General dichotomy between $y + f(X)$ and $f(X + y)$ in dimension $d \ge 2$

In dimension $d \ge 2$, inner translation $X \mapsto X + y$ ($y \in C_0^d$) shifts the attainable affine slice from $A = \ell v_0 + V$ to **$A + y = \ell v_0 + y + V$**!
- **Explicit polynomial counterexample separating $y + f(X)$ from $f(X + y)$ (§6, `test_trap3`):**
  Take $d = 2$, $f(x_1, x_2) = x_1(x_2 - 1) \in \mathbb{Q}[x_1, x_2]$, $C = \{0, 1\}$ ($\overline{\dim}_B(C) = 0$), and $v_0 = (0,0), v_1 = (1,0), v_i = (0,0)$ ($i \ge 2$), so $X(\omega) = (W_1(\omega), 0)$ and $A = \mathbb{R} \times \{0\}$.
  - On $A$, $f(x_1, 0) = -x_1$ is **nonconstant**, so **outer** translations $y_0 + f(X(\omega)) = y_0 - W_1(\omega)$ are **absolutely normal** for all $y_0 \in C_0 = \{0, 1\}$.
  - For **inner** translation by $y = (0, 1) \in C_0^2$ (or diagonal $y = (1, 1) \in C_0^2$), the shifted slice is $A + y = \mathbb{R} \times \{1\}$, on which $f(x_1, 1) \equiv 0$ is **identically constant**, so $f(X(\omega) + y) = 0$ is **not normal**!
- **Exact surviving condition for $f(X + y)$:** Under `(S)`, using the $(d+1)$-fold product net of $C_0 \times C_0^d$ at log cost $(d+1)H_r$ (still $o(N/K_r)$ for each fixed $d$, as in [LS-31 §7](../../notes/phase82/Nonlinear/README.md#7-coefficients-generated-by-the-background-paper-proof)) to transfer centered phases of $(x, y) \mapsto y_0 + \tilde{h}(x + y)$ for all $(h, U) \in \mathcal{D}^*$, $y_0 + f(X(\omega) + y)$ is absolutely normal whenever $X(\omega) + y \in U$ **and** $f$ is nonconstant on the connected component of **$(A + y) \cap U$** containing $X(\omega) + y$.

### 4.4 Joint tuples, compositions, and why joint normality never implies algebraic independence

Let $z = X(\omega)$ be one independent prefix-path sum $z \in \mathcal{P}_\omega$ (or any nonconstant 1D pattern sum, so $A = \mathbb{R}$):

| Tuple | Joint normality in all bases $b \ge 2$ | Algebraic independence over countable $F \ni \ell$ | Mathematical reason |
| --- | --- | --- | --- |
| $\bigl(z,\, \exp(z),\, \sin(z)\bigr)$ | **YES (Proved)** | **YES** *(when $F[x, e^x, \sin x] \subseteq \mathcal{D}_0$, via separate functional identity proof below)* | For $0 \ne (a_1,a_2,a_3) \in \mathbb{Z}^3$, $F_a(x) = a_1 x + a_2 e^x + a_3 \sin x$ is nonconstant on $\mathbb{R}$ ($a_2 \ne 0$: $e^{-x}F_a \to a_2$; $a_2=0,a_1 \ne 0$: $x^{-1}F_a \to a_1$; $a_1=a_2=0$: $F_a(\pi/2)=a_3 \ne 0=F_a(0)$). Multidimensional Weyl ([Kuipers–Niederreiter 1974, Ch. 1 §6 Thm 6.2](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64)) applies. |
| $\bigl(\sin^2(z),\, \cos^2(z)\bigr)$ | **NO (Fails in every base)** | **NO** ($u_1 + u_2 - 1 = 0$) | Each marginal $\frac{1 \mp \cos(2z)}{2}$ is **individually absolutely normal**, but character $a = (1, 1)$ gives $\sin^2 x + \cos^2 x \equiv 1$ constant on $\mathbb{R}$, so Weyl mean is $1$ and $\{b^n(\sin^2 z, \cos^2 z)\}$ collapses to $\{u_1 + u_2 \equiv 0 \pmod 1\}$. |
| $\bigl(\sin(z),\, \cos(z)\bigr)$ *(decisive intermediate control)* | **YES (Proved)** | **NO** ($u_1^2 + u_2^2 - 1 = 0$) | For $0 \ne (a_1, a_2) \in \mathbb{Z}^2$, $a_1 \sin x + a_2 \cos x = \sqrt{a_1^2+a_2^2}\sin(x+\phi)$ is nonconstant on $\mathbb{R}$, so $(\sin z, \cos z)$ **is jointly normal in all bases**, yet satisfies $\sin^2 z + \cos^2 z = 1$! |

- **Separate functional-identity proof of algebraic independence of $(z, e^z, \sin z)$ over $F$:**
  Joint normality tests only **linear** combinations $\sum a_j f_j$ and cannot rule out polynomial relations (as $(\sin z, \cos z)$ and $(z, z^2)$ demonstrate). To deduce algebraic independence of $(z, e^z, \sin z)$ over countable $F \ni \ell$ from Theorem B-surv(2), include the **countable** polynomial algebra $\mathcal{A}_F := \{P(x, e^x, \sin x) : P \in F[u_1, u_2, u_3]\}$ in $\mathcal{D}_0$ before the draw, and prove that $P(x, e^x, \sin x) \equiv 0$ on $\mathbb{R}$ implies $P = 0$: by analytic continuation to $\mathbb{C}$, $P\bigl(w, e^w, \frac{e^{iw} - e^{-iw}}{2i}\bigr) \equiv 0$. Multiplying by $(2i)^{\deg_{u_3} P} e^{i(\deg_{u_3} P) w}$ expands the left side as $\sum_{(p, q) \in \mathbb{N} \times \mathbb{N}} Q_{p, q}(w) e^{(p + i(q - \deg_{u_3} P)) w} \equiv 0$ with $Q_{p, q} \in \mathbb{C}[w]$. Because $(p, q) \in \mathbb{R}^2$, the complex frequencies $\lambda_{p, q} = p + i(q - \deg_{u_3} P) \in \mathbb{C}$ are **pairwise distinct**! By standard $\mathbb{C}[w]$-linear independence of exponentials $e^{\lambda w}$ with distinct complex exponents, every $Q_{p, q}(w) \equiv 0$, which means $P\bigl(w, X, \frac{Y - Y^{-1}}{2i}\bigr) = 0$ identically in the Laurent polynomial ring $\mathbb{C}[w][X, Y, Y^{-1}]$, forcing $P = 0$. Applying Theorem B-surv(2) on $\Omega^*$ then yields $P(z, e^z, \sin z) \ne 0$ for all $0 \ne P \in F[u_1, u_2, u_3]$. *(Never infer any consequence for classical inputs such as $e$ or $\pi$ outside the construction.)*
- **Composition bookkeeping nuance (unary vs multivariate compositions):**
  Closing countable $\mathcal{D}_0$ under finite syntax trees $(g, U_g) \circ ((h_1, U_1), \dots, (h_m, U_m))$ on $U_{g \circ H} = H^{-1}(U_g) \subseteq \bigcap_{j=1}^m U_j$ keeps the dictionary countable and every domain open. For **unary 1D** compositions ($d = \dim V = 1$, $m = 1$), if $h$ is nonconstant on the component $I_0 \subseteq U_h$ containing $z$ and $g$ is nonconstant on the component $J_0 \subseteq U_g$ containing $h(z)$, the identity theorem guarantees $(g \circ h)$ is automatically nonconstant on the component of $h^{-1}(U_g)$ containing $z$. For **multivariate** outer compositions ($m \ge 2$), componentwise nonconstancy of $g, h_1, \dots, h_m$ **does not** compose (e.g. $g(u_1, u_2) = u_1 - u_2$ composed with $(h_1(x), h_2(x)) = (\ln(e^x), x)$ gives $0$, and $g(u_1, u_2) = u_1^2 + u_2^2$ composed with $(\sin x, \cos x)$ gives $1$); nonconstancy must always be tested on the **composed** map $(g \circ H)|_{A_0(\omega)}$.

### 4.5 Three hostile counterexamples pinning the exact minimal failing hypotheses

1. **Flat $C^\infty$ zero of infinite order (dropping real-analyticity to $C^\infty$ fails):**
   Let $f(x) = \exp\bigl(-1/(x - \frac{3}{4})^2\bigr)\mathbf{1}_{x > 3/4} \in C^\infty(\mathbb{R})$. Then $f$ is $C^\infty$ and nonconstant on the connected domain $U = \mathbb{R}$. Yet for **every** nonempty proper binary union $z = W_S$, $z < \ln 2 < 0.6932 < \frac{3}{4}$ deterministically, so $f(z) = 0$ (all derivatives $f^{(m)}(z) = 0$ vanish at $z$, defeating step 3 of §2.3) and $f(z)$ is never normal.
2. **Connected 2D domain $U$ with disconnected affine slice $A \cap U$ (replacing "component of $A \cap U$" by "component of $U$ and nonconstant on $A \cap U$" fails!):**
   Let $U := \mathbb{R}^2 \setminus \{(0, 0)\}$ and define
   $$f(x_1, x_2) := \sqrt{x_1^2 + x_2^2} - x_1 \qquad ((x_1, x_2) \in U).$$
   - $U$ is **open and path-connected** in $\mathbb{R}^2$, and $f$ is **real-analytic on all of $U$** (since $x_1^2 + x_2^2 > 0$ on $U$).
   - Choose $v_0 = (0,0), v_1 = (1,0), v_i = (0,0)$ ($i \ge 2$), so $X(\omega) = (W_1(\omega), 0)$ and $A = \mathbb{R} \times \{0\}$.
   - The slice $A \cap U = \bigl((-\infty, 0) \times \{0\}\bigr) \sqcup \bigl((0, \infty) \times \{0\}\bigr)$ is **disconnected**, and $f|_{A \cap U}$ is **nonconstant on $A \cap U$** because $f(x_1, 0) = |x_1| - x_1 = -2x_1$ on $(-\infty, 0) \times \{0\}$!
   - **Yet** $X(\omega) = (W_1(\omega), 0)$ always lands in the positive slice component $A_+ = (0, \infty) \times \{0\}$, on which $f(x_1, 0) = |x_1| - x_1 \equiv 0$ vanishes identically, so **$f(X(\omega)) = 0$ is never normal**! (By contrast, for $v_1 = (-1, 0)$ with the exact same $A$, $X(\omega) = (-W_1(\omega), 0) \in A_-$ gives $f(X(\omega)) = 2W_1(\omega)$, which *is* absolutely normal.)
   This proves that nonconstancy on the **connected component of $A \cap U$ containing $X(\omega)$** is the **exact minimal geometric hypothesis**.
3. **Post-selected entire function with exclusively rational Taylor coefficients (dropping "prescribed countable dictionary" to "all entire functions over $\mathbb{Q}$" fails!):**
   Unlike $\mathbb{Q}[x]$ and $\mathbb{Q}(x)$ (which are countable because each polynomial has finitely many coefficients), the ring of entire real-analytic functions $f(x) = \sum_{k=0}^\infty q_k x^k$ with **rational** coefficients $q_k \in \mathbb{Q}$ has cardinality $2^{\aleph_0}$ and vanishes at **every** realized $z = W_0(\omega) \in [\frac{2}{3}, \ln 2]$!
   *Proof (verified to order $15$ in §6):* Given any $z > 0$, set $q_1 = 1$, pick $q_0 \in \mathbb{Q} \cap (-z - \frac{z^2}{4}, -z)$ so $-\frac{z^2}{2 \cdot 2!} < S_1 = q_0 + z < 0$, and inductively for $n \ge 1$ pick $q_{n+1} \in \mathbb{Q}$ in the nonempty open interval $\bigl(-\frac{S_n}{z^{n+1}} - \frac{z}{2(n+2)!},\, -\frac{S_n}{z^{n+1}}\bigr)$. Then $0 < q_{n+1} < \frac{1}{2(n+1)!}$ for all $n \ge 1$ and $-\frac{z^{n+1}}{2(n+1)!} < S_n = \sum_{k=0}^n q_k z^k < 0$ for all $n \ge 1$. Hence $f_\omega(x) = \sum_{k=0}^\infty q_k x^k$ is **entire on $\mathbb{C}$ with $q_k \in \mathbb{Q}$ for all $k \ge 0$**, nonconstant ($f_\omega(0) = q_0 < -\frac{2}{3} < 0$), and satisfies $f_\omega(W_0(\omega)) = \lim_{n \to \infty} S_n = 0$ (not normal)! Thus the analytic dictionary $\mathcal{D}_0$ **must** be an explicitly countable family fixed before the draw.

---

## 5. Explicit Builder and Reviewer Traps for Package B and Package C

### 5.1 Seven traps for Package B's builder (`notes/phase83/AnalyticImages/`)
1. **Use 3-box rational collars $B_{\mathrm{in}} \Subset B_{\mathrm{mid}} \Subset B_{\mathrm{out}} \Subset U$ with $\chi|_{B_{\mathrm{mid}}} \equiv 1$, $\operatorname{supp}(\chi) \subseteq B_{\mathrm{out}}$.** Never leave raw $f(X_{u_n})$ unlocalized in §5, never condition $\mathbb{P}$ on $\{X \in B_{\mathrm{in}}\}$, and never replace $\chi$ by $\mathbf{1}_{\{R \in B_{\mathrm{in}}\}}$ (§1.1).
2. **Differentiate $f$ on $U$ *before* multiplying by $\chi$ (and use $\chi \in C^\infty_c(\mathbb{R}^d)$).** Do not apply derivative descent directly to a $C^2$ Hermite spline $\chi_{\mathrm{Herm}} f$ (§1.1 Trap 1D).
3. **Close $\mathcal{D}_0$ under all integer differential operators $P(\partial_{x_1},\dots,\partial_{x_d}) f$ ($P \in \mathbb{Z}[y_1,\dots,y_d]$), not pure basis powers $D_{u_j}^m f$.** Required to handle mixed-partial critical points (§2.2 Trap 2C) and post-selected $V$.
4. **State nonconstancy on the connected component of $A \cap U$ containing $X(\omega)$, not on $U$ or $A \cap U$.** Required by the connected-punctured-plane counterexample $\sqrt{x_1^2+x_2^2} - x_1$ (§4.5).
5. **Never write "analytic functions with coefficients in $F$ or $\mathbb{Q}$" without specifying a countable syntax/dictionary $\mathcal{D}_0$.** Entire series in $\mathbb{Q}[[x]]$ are uncountable and fail (§4.5).
6. **Keep $(A + y) \cap U$ explicit for inner translations $f(X + y)$ and never claim uniformity across all boxes.** For $d \ge 2$, $f(X + y)$ requires nonconstancy on the component of $(A + y) \cap U$, not $A \cap U$ (§4.3).
7. **Keep schedule `(S)` separate from slower-width `(S′)`.** Under `(S)` Theorem B-surv rests directly on admitted LS-31 §§1–5; any `(S′)` claim depends on Package D2's blind reconstruction of the held-out nonlinear `(S′)` interface ([`ABC-combined-review.md` §4](../phase82/ABC-combined-review.md)).

### 5.2 Four interface traps for Package C (`notes/phase83/RealClosure/`)
1. **Trap C1 — Reduce defining algebraic equations to independent affine coordinates $t = B_0(X - \ell v_0)$ *before* taking minimal polynomials in $Y$!**
   If $k = \dim V < d$, an ambient polynomial $P(x_1, \dots, x_d, Y) \in F[x, Y]$ can be **irreducible** in $F[x, Y]$ yet specialize on $A$ to a repeated root where $\partial_Y P \equiv 0$! *Explicit counterexample:* $P(x_1, x_2, Y) = (Y - x_1)^2 + (x_1 - x_2)$ is irreducible in $F[x_1, x_2, Y]$ (degree $1$ in $x_2$), yet on the repeated-coordinate slice $A = \{x_1 = x_2\}$ ($X = (W_0, W_0)$) it becomes $(Y - x_1)^2 = 0$ with $\partial_Y P(X, W_0) = 0$! Package C must pass to $t = B_0(X - \ell v_0) \in \mathbb{R}^k$ first, take the minimal polynomial $M(T_1, \dots, T_k, Y) \in F[T, Y]$ over $F(T_1, \dots, T_k)$ (separable in characteristic $0$, so $\partial_Y M(t(\omega), \alpha) \ne 0$ by algebraic independence of $t$ over $F$), and lift back via $\widetilde{M}(x, Y) := M(B_0(x - \ell v_0), Y) \in F[x, Y]$ where $\partial_Y \widetilde{M}(X(\omega), \alpha) = \partial_Y M(t(\omega), \alpha) \ne 0$.
2. **Trap C2 — Countable Implicit-Function chart atlas fixed before the draw.**
   Package C cannot pick an arbitrary analytic branch after seeing $\omega$. It must pre-commit the **countable** IFT dictionary $\mathcal{D}_{\mathrm{IFT}}$ indexed by $(d, \widetilde{M} \in F[x_1,\dots,x_d,Y], B_x, I_Y)$ where $B_x \subset \mathbb{R}^d$ is an open rational box and $I_Y = (a_Y, b_Y)$ is a rational interval on which $\partial_Y \widetilde{M} \ne 0$ on $\overline{B_x} \times \overline{I_Y}$ and $\widetilde{M}(x, a_Y) \cdot \widetilde{M}(x, b_Y) < 0$ on $B_x$, uniquely defining a single real-analytic root branch $\phi : B_x \to I_Y$.
3. **Trap C3 — Ground-field irrationals ($\sqrt{2}, \ell \in F$).**
   Every real-closed subfield $F \subseteq \mathbb{R}$ contains all real algebraic numbers $\overline{\mathbb{Q}} \cap \mathbb{R}$ (including $\sqrt{2}$), and $F \ni \ell = \ln 2$ by hypothesis. Locally constant branches $\phi|_{A_0(\omega)} \equiv c$ satisfy $\widetilde{M}(X(\omega), c) = 0$, forcing $c$ algebraic over $F$, hence $c \in F$ because $F$ is real-closed; normality holds strictly on $R \setminus F$, never for $\sqrt{2}$ or $\ell$.
4. **Trap C4 — The $\exp/\log$ constant-return trap in C's analytic-closure stretch ([`docs/phase83-fields.md` line 68](../../docs/phase83-fields.md#c--real-closed-extensions))!**
   Suppose one starts with $F = \overline{\mathbb{Q}(\ln 2)}^{\mathrm{rc}}$ and closes $R_0 = \overline{F(\mathcal{P}_\omega)}^{\mathrm{rc}}$ under $\exp$, $\log$ (on $(0, \infty)$), real-algebraic roots, and field operations. For any path sum $z \in \mathcal{P}_\omega \subseteq R_0 \setminus F$, both $z$ and $z + 1$ lie outside $F$, so $\exp(z)$ and $\exp(z + 1)$ enter the closed field — **and their quotient $\frac{\exp(z + 1)}{\exp(z)} = e$ (as well as $\ln(3z) - \ln(z) = \ln 3$, $\exp(z + \sqrt{2})/\exp(z) = e^{\sqrt{2}}$, etc.) enters the field as a CONSTANT formal composition!** Claiming every element outside $F = \overline{\mathbb{Q}(\ln 2)}^{\mathrm{rc}}$ is normal would falsely assert that either $e$ is absolutely normal or $e$ is algebraic over $\mathbb{Q}(\ln 2)$ (both major open problems!). To make an $(\exp, \log, \mathrm{rc})$-closed field theorem true, one **must enlarge $F$ BEFORE drawing the partition** to the countable $(\mathcal{D}, \mathrm{rc})$-constant field $F_{\mathcal{D}} \subset \mathbb{R}$ closed under real algebraic roots and all constant values assumed by formal $(\mathcal{D}, \mathrm{rc})$-trees on connected components of their open domains.

---

## 6. Hail Exact Finite Audit Receipt and Embedded Replay Script

To verify finite instances of Traps 1A, 1C, 1D, 2B, 2C, 4.1–4.3, and 4.5(3) without modifying any repository file outside `reviews/phase83/B-independent.md`, an independent zero-`assert`, zero-float (`fractions.Fraction` + certified outward Taylor/artanh brackets) Python script `p83_b_indep_audit.py` was executed on `Hail` over SSH in an isolated temporary directory and cleaned up immediately. **Finite checks establish finite facts only and prove no asymptotic limit.**

| Hail verification item | Value |
| --- | --- |
| Remote host & environment | `Hail` (`ssh -o BatchMode=yes hail`), `Linux 7.0.0-43-generic x86_64 GNU/Linux`, `Python 3.14.4` (WSL not used; `~/wave3b-timing` untouched) |
| Script SHA-256 (LF bytes) | `2bb3856359368f941fc31df7bffe17b8d7e8ee00dfe8f1c8d9b652e55e39978d` |
| Commands executed in `/tmp/p83_bindep.GUyBnU` | `python3 -I -B p83_b_indep_audit.py > plain.txt`<br>`python3 -I -B -O p83_b_indep_audit.py > opt.txt`<br>`cmp plain.txt opt.txt` |
| Exit status & check count | Exit `0` for all commands; `P83_B_INDEP_AUDIT_OK checks=556` (`0` failures) |
| Output SHA-256 (`plain.txt` and `opt.txt`) | `f798476bc31ffd2fb0b3e77afaa341ad64c28d0ab87b3b32984e57dcf6fbab56` (**byte-identical** between `-I -B` and `-I -B -O`) |
| Cleanup verification | `/tmp/p83_bindep.GUyBnU` removed; post-removal `if [ ! -e "$SAVED_D" ]` confirmed `CLEANUP_VERIFIED_ABSENT:/tmp/p83_bindep.GUyBnU` |

<details>
<summary><code>p83_b_indep_audit.py</code> (SHA-256 <code>2bb3856359368f941fc31df7bffe17b8d7e8ee00dfe8f1c8d9b652e55e39978d</code>)</summary>

~~~python
#!/usr/bin/env python3
"""Phase 83 Wave 1 blind independent B challenge: exact Fraction finite checks.

Zero floats, zero asserts (safe under -O). Finite checks establish finite facts
only and prove no asymptotic limit.
"""

from fractions import Fraction
import itertools
import math


CHECKS = 0


def check(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise ValueError(f"CHECK FAILED: {msg}")
    CHECKS += 1


def odd_weight(m: int) -> Fraction:
    check(m >= 1 and m % 2 == 1, f"odd slot required, got {m}")
    return Fraction(2, m * (3 ** m))


def exp_interval(x: Fraction, terms: int = 28) -> tuple[Fraction, Fraction]:
    """Certified outward rational interval for exp(x) on |x| <= 2."""
    check(abs(x) <= 2, "exp_interval domain |x| <= 2")
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = term * x / (k + 1)
    # Remainder for |x| <= 2,exp(|x|) < 8: |R_terms| <= 8 * |x|^terms / terms!
    rem = Fraction(8) * (abs(x) ** terms) / math.factorial(terms)
    return (s - rem, s + rem)


def ln_interval(x: Fraction, terms: int = 40) -> tuple[Fraction, Fraction]:
    """Certified outward rational interval for ln(x) on x in [1/3, 5/3]."""
    check(Fraction(1, 3) <= x <= Fraction(5, 3), f"ln_interval domain: {x}")
    u = (x - 1) / (x + 1)  # |u| <= 1/2, ln(x) = 2 * sum_{k>=0} u^(2k+1)/(2k+1)
    check(abs(u) <= Fraction(1, 2), "artanh u bound")
    s = Fraction(0)
    u2 = u * u
    p = u
    for k in range(terms):
        s += Fraction(2, 2 * k + 1) * p
        p *= u2
    # Geometric tail: 2 * |p| / (2*terms + 1) / (1 - u^2) <= 2 * |p| / (1 - 1/4) = 8/3 * |p|
    rem = Fraction(8, 3) * abs(p)
    return (s - rem, s + rem)


def hermite_quintic(rho: Fraction, s: Fraction) -> Fraction:
    """Phase 82 quintic Hermite spline on [-rho/2, rho/2] matching 1/s jets."""
    return (
        Fraction(12) * s / (rho ** 2)
        - Fraction(48) * (s ** 3) / (rho ** 4)
        + Fraction(64) * (s ** 5) / (rho ** 6)
    )


def box_step_quintic(t: Fraction) -> Fraction:
    """Quintic C^2 step on [0, 1]: 0 at 0, 1 at 1, zero 1st and 2nd derivs at 0, 1."""
    return 10 * (t ** 3) - 15 * (t ** 4) + 6 * (t ** 5)


def box_step_quintic_d1(t: Fraction) -> Fraction:
    return 30 * (t ** 2) - 60 * (t ** 3) + 30 * (t ** 4)


def box_step_quintic_d2(t: Fraction) -> Fraction:
    return 60 * t - 180 * (t ** 2) + 120 * (t ** 3)


def box_step_quintic_d3(t: Fraction) -> Fraction:
    return Fraction(60) - 360 * t + 360 * (t ** 2)


def test_trap1_completion_escape() -> None:
    # (a) Positive late class sum W_5 has X_{u_n} == 0 outside (0, inf) on early shells w_r <= 5
    # Take shell r = 1 (N = 3, K = 3, w = 1) and r = 2 (N = 9, K = 9, w = 3): labels < 3 only.
    active_labels_r2 = {0, 1, 2}
    pattern_w5 = {i: (1 if i == 5 else 0) for i in range(10)}
    trunc_r2 = sum(pattern_w5[0] * odd_weight(m) for m in (1, 3, 5, 7, 9, 11))
    check(trunc_r2 == 0, "W_5 early-shell truncation vanishes identically (0 not in (0, inf))")

    # (b) Past-measurable indicator R in B_in (and even L in B_in) WITHOUT smooth cutoff:
    # Shell r = 1 (N = 3), R = X_2 = a_1 * v_0 = 2/3 with v_0 = 1.
    # Let U = (2/3 - 1/50, 2/3 + 1/50), B_out = [2/3 - 1/100, 2/3 + 1/100],
    # B_mid = [2/3 - 1/1000, 2/3 + 1/1000], B_in = [2/3 - 1/2000, 2/3 + 1/2000].
    R = odd_weight(1) * 1
    check(R == Fraction(2, 3), "R == 2/3")
    u_lo, u_hi = R - Fraction(1, 50), R + Fraction(1, 50)
    bout_lo, bout_hi = R - Fraction(1, 100), R + Fraction(1, 100)
    bmid_lo, bmid_hi = R - Fraction(1, 1000), R + Fraction(1, 1000)
    bin_lo, bin_hi = R - Fraction(1, 2000), R + Fraction(1, 2000)
    check(u_lo < bout_lo < bmid_lo < bin_lo <= R <= bin_hi < bmid_hi < bout_hi < u_hi,
          "nested boxes B_in cc B_mid cc B_out cc U around R")

    # Fresh block on slots (3, 5, 7) with w = 3 and restriction v = (1, -1, 0):
    slots = (3, 5, 7)
    cols = (1, -1, 0)
    in_transition_zone = 0
    escaped_U = 0
    for perm in itertools.permutations(range(3)):
        val = R + sum(cols[perm[idx]] * odd_weight(slots[idx]) for idx in range(3))
        if (bout_lo <= val <= bout_hi) and not (bmid_lo <= val <= bmid_hi):
            in_transition_zone += 1
        if not (u_lo < val < u_hi):
            escaped_U += 1
    check(in_transition_zone == 2 and escaped_U == 4,
          f"2 completions hit B_out\\B_mid (grad chi != 0) and 4 escape U: {in_transition_zone}, {escaped_U}")

    # (c) Conversely, on shell r = 3 (N = 27), fresh block J_57 = (35, 37, 39, 41), l_57 = 30, u_57 = 66:
    # With kappa = 1/2000 and H = 1, 6*H*3^-27/27 << 1/2000, so ALL 24 completions stay inside B_mid.
    N = 27
    tail_bound = Fraction(6, N * (3 ** N))
    kappa = bmid_hi - bin_hi  # 1/2000
    check(tail_bound < kappa, "late-shell tail bound strictly below collar margin kappa")
    L_offset = odd_weight(27) * 1 + odd_weight(29) * (-1)
    X_point = R  # center in B_in
    L_val = X_point + L_offset
    check(bin_lo <= X_point <= bin_hi, "X_point in B_in")
    j_slots = (35, 37, 39, 41)
    j_cols = (1, -1, 1, 0)
    for perm in itertools.permutations(range(4)):
        D_val = sum(j_cols[perm[idx]] * odd_weight(j_slots[idx]) for idx in range(4))
        check(bmid_lo < L_val + D_val < bmid_hi, "all 24 late-shell completions stay strictly in B_mid")
        check(abs((L_val + D_val) - X_point) <= tail_bound, "completion within 6B*3^-N/N")


def test_trap2_c2_spline_vs_derivative_order() -> None:
    # Quintic C^2 step chi(t) = 10 t^3 - 15 t^4 + 6 t^5 on [0, 1], 0 for t <= 0, 1 for t >= 1
    check(box_step_quintic(Fraction(0)) == 0, "chi(0) == 0")
    check(box_step_quintic(Fraction(1)) == 1, "chi(1) == 1")
    for endpt in (Fraction(0), Fraction(1)):
        check(box_step_quintic_d1(endpt) == 0, f"chi'(endpt) == 0 at {endpt}")
        check(box_step_quintic_d2(endpt) == 0, f"chi''(endpt) == 0 at {endpt}")
    # Third derivative jump at t = 0+ and t = 1-: chi'''(0+) = 60 != 0, chi'''(1-) = 60 != 0!
    # Therefore (chi * f)' has DISCONTINUOUS second derivative at the splice points whenever f != 0!
    check(box_step_quintic_d3(Fraction(0)) == 60, "chi'''(0+) == 60 != 0 (not C^3!)")
    check(box_step_quintic_d3(Fraction(1)) == 60, "chi'''(1-) == 60 != 0 (not C^3!)")

    # Also check Phase 82's 1/s Hermite spline at s = rho/2 (rho = 1, s = 1/2):
    # (1/s)'''|_{1/2} = -6 / (1/2)^4 = -96, while hermite'''(1/2) = -288 + 3840 * (1/4) = 672 != -96!
    rho = Fraction(1)
    s = Fraction(1, 2)
    check(hermite_quintic(rho, s) == Fraction(1) / s, "hermite value matches 1/s")
    herm_d3 = Fraction(-288) / (rho ** 4) + Fraction(3840) * (s ** 2) / (rho ** 6)
    recip_d3 = Fraction(-6) / (s ** 4)
    check(herm_d3 == 672 and recip_d3 == -96 and herm_d3 != recip_d3,
          "Phase 82 Hermite cutoff has 3rd-derivative jump 768 at splice")


def test_trap2b_mixed_partials_and_slices() -> None:
    # Polynomial model of g(t1, t2) = (t1 - c1)*(t2 - c2) at (c1, c2) = (1/3, 2/5):
    # All pure powers d^m/dt1^m g(c1, c2) == 0 and d^m/dt2^m g(c1, c2) == 0 for ALL m >= 1,
    # whereas mixed partial d^2/(dt1 dt2) g(c1, c2) == 1 != 0, and predecessor h = d/dt2 g = t1 - c1
    # vanishes at (c1, c2) with d/dt1 h(c1, c2) == 1 != 0.
    c1, c2 = Fraction(1, 3), Fraction(2, 5)
    # Represent polynomial in (dt1, dt2) = (t1 - c1, t2 - c2): g = 1 * dt1^1 * dt2^1
    coeffs = {(1, 1): Fraction(1)}
    for m in range(1, 8):
        pure_t1 = coeffs.get((m, 0), Fraction(0)) * math.factorial(m)
        pure_t2 = coeffs.get((0, m), Fraction(0)) * math.factorial(m)
        check(pure_t1 == 0 and pure_t2 == 0, f"pure axis partials vanish at order {m}")
    mixed_11 = coeffs.get((1, 1), Fraction(0))
    check(mixed_11 == 1, "mixed partial (1,1) is nonzero")

    # Non-axis ambient slice: d = 2, u1 = (1, 1) (A = {(t, t)}), f(x1, x2) = (x1 - x2) + 1:
    # Ambient gradient (1, -1) != (0, 0), yet tangent derivative along u1 is 1 - 1 = 0.
    grad_amb = (Fraction(1), Fraction(-1))
    u1 = (Fraction(1), Fraction(1))
    check(grad_amb != (0, 0), "ambient gradient nonzero")
    check(grad_amb[0] * u1[0] + grad_amb[1] * u1[1] == 0, "tangent derivative vanishes on slice")


def test_trap3_connected_domain_disconnected_slice_and_translations() -> None:
    # Trap 3A: U = R^2 \ {(0,0)} is connected, f(x1, x2) = sqrt(x1^2 + x2^2) - x1 is real-analytic on U.
    # Along A = R x {0}, A \cap U = ((-inf, 0) x {0}) \sqcup ((0, inf) x {0}).
    # Exact Pythagorean points on the semicircle in U connecting (1, 0) in A_+ to (-1, 0) in A_-:
    path_pts = [
        (Fraction(1), Fraction(0)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(0), Fraction(1)),
        (Fraction(-3, 5), Fraction(4, 5)),
        (Fraction(-1), Fraction(0)),
    ]
    expected_vals = [Fraction(0), Fraction(2, 5), Fraction(1), Fraction(8, 5), Fraction(2)]
    for (x1, x2), ev in zip(path_pts, expected_vals):
        r2 = x1 * x1 + x2 * x2
        check(r2 == 1, "unit circle path in connected U = R^2 \\ {(0,0)}")
        val = Fraction(1) - x1  # sqrt(r2) - x1 = 1 - x1
        check(val == ev, f"f({x1},{x2}) == {ev}")

    # On A_+: (q, 0) with q > 0 gives sqrt(q^2) - q = 0 (constant!); on A_-: (-q, 0) gives 2q (nonconstant!)
    for q in (Fraction(1, 7), Fraction(2, 3), Fraction(5, 4)):
        check(abs(q) - q == 0, "f == 0 identically on positive slice component A_+")
        check(abs(-q) - (-q) == 2 * q and 2 * q > 0, "f == -2*x1 nonconstant on negative component A_-")

    # Trap 3C: Outer f(X) + y vs Inner f(X + y) in d = 2:
    # f(x1, x2) = x1 * (x2 - 1), A = R x {0} (X = (W_1, 0)), C_0 = {0, 1}.
    def f_poly(x1: Fraction, x2: Fraction) -> Fraction:
        return x1 * (x2 - 1)

    for w1 in (Fraction(2, 81), Fraction(1, 5), Fraction(1, 2)):
        # Outer: y + f(w1, 0) = y - w1 (slope -1 != 0 in w1 for every y in C_0)
        for y in (Fraction(0), Fraction(1)):
            check(y + f_poly(w1, Fraction(0)) == y - w1, "outer translation nonconstant on A")
        # Inner with y_vec = (0, 1) or diagonal (1, 1): f(w1 + y1, 0 + 1) == 0 identically!
        check(f_poly(w1 + Fraction(0), Fraction(0) + Fraction(1)) == 0, "inner translation vanishes identically")
        check(f_poly(w1 + Fraction(1), Fraction(0) + Fraction(1)) == 0, "diagonal inner translation vanishes identically")


def test_concrete_exp_and_log_frozen_taylor() -> None:
    # Shell r = 3 (N = 27, K = 12, w = 4, b = 3, n = 57): l = 30, J = (35, 37, 39, 41), u = 66.
    # Binary union pattern on {0, 2}: c = (1, 0, 1, 0) on labels 0..3; index 1 has label 0.
    # R = X_{26}: take slot 1 (label 0 -> 1) + slot 3 (label 0 -> 1) + slot 9 (label 2 -> 1).
    R = odd_weight(1) + odd_weight(3) + odd_weight(9)
    # Straddling slots <= 30 in shell 3: slot 27 (label 2 -> 1), slot 29 (label 1 -> 0)
    L = R + odd_weight(27)
    check(Fraction(2, 3) < R < L < Fraction(3, 4), "R, L inside [1/2, 1]")

    j_slots = (35, 37, 39, 41)
    u_extra_slots = (43, 47, 51, 55, 59, 63)  # deterministic extra active slots in (41, 66]
    c_vec = (1, 0, 1, 0)
    b_scale = Fraction(3 ** 57)

    # Bound T_exp on [0, 1]: sup_{x in [0,1]} exp(x) = e < 3; T_ln on [1/2, 1]: sup |-1/x^2| = 4.
    T_exp = Fraction(3)
    T_ln = Fraction(4)

    # Certified intervals for exp(R), exp(L) and ln(L), 1/R
    exp_R_lo2, exp_R_hi2 = exp_interval(R, terms=45)
    exp_L_lo2, exp_L_hi2 = exp_interval(L, terms=45)
    ln_L_lo2, ln_L_hi2 = ln_interval(L, terms=110)
    slope_ln_R = Fraction(1) / R  # exact rational!

    extra_sum = sum(odd_weight(m) for m in u_extra_slots)

    for perm in itertools.permutations(range(4)):
        D = extra_sum + sum(c_vec[perm[idx]] * odd_weight(j_slots[idx]) for idx in range(4))
        X_u = L + D
        check(Fraction(1, 2) < X_u < Fraction(1), "X_u in [1/2, 1]")

        maj_factor = (abs(L - R) + abs(D) / 2) * abs(D)

        # 1) exp(z): check |exp(L+D) - exp(L) - exp(R)*D| <= T_exp * (|L-R| + |D|/2)*|D|
        exp_Xu_lo2, exp_Xu_hi2 = exp_interval(X_u, terms=45)
        err_exp_outer = max(
            abs(exp_Xu_hi2 - exp_L_lo2 - exp_R_lo2 * D),
            abs(exp_Xu_lo2 - exp_L_hi2 - exp_R_hi2 * D),
        )
        check(err_exp_outer <= T_exp * maj_factor, "frozen_taylor certified for exp(z)")
        check(b_scale * T_exp * maj_factor < Fraction(27) * T_exp * (9 ** 12) / (27 * (3 ** 27)),
              "LS-31 B2 scaled remainder bound holds for exp(z)")

        # 2) ln(z) on [1/2, 1]: check |ln(L+D) - ln(L) - (1/R)*D| <= T_ln * (|L-R| + |D|/2)*|D|
        ln_Xu_lo2, ln_Xu_hi2 = ln_interval(X_u, terms=110)
        err_ln_outer = max(
            abs(ln_Xu_hi2 - ln_L_lo2 - slope_ln_R * D),
            abs(ln_Xu_lo2 - ln_L_hi2 - slope_ln_R * D),
        )
        check(err_ln_outer <= T_ln * maj_factor, "frozen_taylor certified for ln(z)")
        check(b_scale * T_ln * maj_factor < Fraction(27) * T_ln * (9 ** 12) / (27 * (3 ** 27)),
              "LS-31 B2 scaled remainder bound holds for ln(z)")


def test_post_selected_rational_entire_series() -> None:
    # Construct rational Taylor coefficients q_0, q_1=1, q_2..q_14 with |q_k| < 1/k! (k >= 2)
    # driving S_n(z) = sum_{k=0}^n q_k z^k into (-z^(n+1)/(2*(n+1)!), 0) at z = 69/100 in (2/3, ln 2).
    z = Fraction(69, 100)
    check(Fraction(2, 3) < z < Fraction(70, 100), "z in (2/3, 0.70)")
    q1 = Fraction(1)
    # Pick rational q0 in (-z - z^2/4, -z)
    lo0 = -z - (z * z) / 4
    hi0 = -z
    q0 = (lo0 + hi0) / 2
    qs = [q0, q1]
    S = q0 + q1 * z
    check(- (z ** 2) / (2 * math.factorial(2)) < S < 0, "base step S_1 bracket")

    for n in range(1, 14):
        # Need -z^(n+2)/(2*(n+2)!) < S + q_{n+1} * z^(n+1) < 0
        z_pow = z ** (n + 1)
        q_lo = (-S / z_pow) - z / (2 * math.factorial(n + 2))
        q_hi = -S / z_pow
        q_next = (q_lo + q_hi) / 2  # exact rational midpoint!
        qs.append(q_next)
        S = S + q_next * z_pow
        check(0 < q_next < Fraction(1, 2 * math.factorial(n + 1)), f"|q_{n+1}| < 1/(2*(n+1)!)")
        check(- (z ** (n + 2)) / (2 * math.factorial(n + 2)) < S < 0, f"inductive bracket S_{n+1}")


def main() -> None:
    test_trap1_completion_escape()
    test_trap2_c2_spline_vs_derivative_order()
    test_trap2b_mixed_partials_and_slices()
    test_trap3_connected_domain_disconnected_slice_and_translations()
    test_concrete_exp_and_log_frozen_taylor()
    test_post_selected_rational_entire_series()
    print(f"P83_B_INDEP_AUDIT_OK checks={CHECKS}")


if __name__ == "__main__":
    main()
~~~

</details>

Cross-model review is not independent human peer review. Finite checks prove finite facts only.
