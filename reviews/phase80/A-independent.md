# Phase 80 · Wave 1 · Blind Adversarial Reconstruction of Package A

*Independent Wave 1 challenge report for [docs/phase80-selector.md](../../docs/phase80-selector.md) and [docs/phase80-dispatch.md](../../docs/phase80-dispatch.md) (§A), executed at base commit `63decaf191c64a138313b4275d2ddebb36ac5ca3` in an isolated worktree **before** seeing Package A's builder draft. Cross-model review is not independent human peer review. Every mathematical reconstruction or counterexample below carries the evidence label **Paper proof** (relying on the **Kernel-verified** Weyl-to-word bridge [`NormalityChecker.normal_of_fourier`](../../NormalityChecker/Correlations.lean) where noted); finite computations on Hail are **Finite certificates** of their finite assertions only and never certify an infinite limit or a probability-one event.*

---

## 0. Executive Verdict and Claim-by-Claim Summary

**Overall mathematical verdict:** **SURVIVES (with explicit early-shell cutoff $r \ge 2$ in A2 and $r \ge 12$ in A1/A3).** Both the **primary claim** and the **stronger uniform base-3 Weyl limit** of A0 hold almost surely under the single $C$-dependent independent Bernoulli law of A1. No mathematical obstruction defeats the proposed architecture A1–A4. Moreover, the hypothesis $\overline{\dim}_B(C) = 0$ is **sharp**: for every $\alpha > 0$ there exists a nonempty compact set $C \subset \mathbb R$ with $0 < \underline{\dim}_B(C) \le \overline{\dim}_B(C) \le \alpha$ that defeats **every** zero-density selector $D$ ($d_D(X) = o(X)$) by forcing $y - U(D) \in \mathbb Q$ (§6.2).

At the same time, the specification in [docs/phase80-selector.md](../../docs/phase80-selector.md) contains **several sharp domain cutoffs and algebraic traps** that distinguish a valid proof from a faulty estimate:
- **Earliest literal edge-case failure in the packet as stated:** At shell $r = 1$ ($N = 3$, $K_1 = 3$), the lower cut is $l_3 = 3 - 1 - 6 = -4 < 1$, and the retained interval $(l_3, 3 - 1] = (-4, 2]$ has odd integers $\{-3, -1, 1\}$ — none of which carries an active Bernoulli variable ($\xi_1 = 0$ deterministically). Thus A2's assertion *"even for $n = N$"* **fails at $r = 1$** and **holds for all $r \ge 2$** (where $l_9 = 1$ and $(1, 7] \cap \mathcal O = \{3, 5, 7\}$). Similarly, $K_r \le r/4$ fails for $1 \le r \le 11$ (where the floor forces $K_r = 3 > r/4$) and holds unconditionally for **all $r \ge 12$**. Restricting the shell estimates to $r \ge 12$ is harmless for Cesàro averages and Borel–Cantelli, so this is a **fixable domain cutoff**, not a counterexample to the theorem.

| Target / Step | Independent Verdict | Scope & Key Reconstruction Finding | Evidence Label |
| --- | --- | --- | --- |
| **A0 · Primary claim** (one infinite $D \subseteq \mathcal O \setminus \{1\}$, $d_D(X) = o(X)$, $\forall y \in C$ normal in base $3$) | **Holds** | Compatible with LS-23 via quantifier reversal ($C \to \mathbb P_C \to D \to \forall y \in C$). Pointwise normality follows directly from `Correlations.normal_of_fourier` (`Int.fract` handles negative $y - U(D)$ modulo $1$). Upper box dimension $0$ is sharp (§6.2). | Paper proof (using Kernel-verified Weyl bridge) |
| **A0 · Stronger uniform Weyl limit** & uniform word frequencies | **Holds** | Uniform Fourier decay holds a.s. on one countable-intersection event. Uniform word frequencies (and uniform discrepancy) follow because the trapezoid approximants `trapUp`/`trapLo` and their trig polynomials $P_\pm$ depend only on $(a,c,\varepsilon)$ and use finitely many modes $1 \le \lvert h\rvert \le H_0$. | Paper proof |
| **A0 · Extension to bases $3^q$ vs general $3 \mid b$** | **Holds for $3^q$ ($q \ge 1$); fails in A3 for $b = 6$** | Base-$3^q$ normality (both pointwise via Maxfield and uniformly via block averaging of uniform base-3 word frequencies, or direct $q$-spaced shells) holds for the **same** $D$. Non-power-of-3 radices $b = 3c$ (e.g. $b = 6$) break A2's center $n-r$, A4's $3^{-4N}$-net, and fatally A3's smooth $t = N/n$ parity mesh because $\{n \log_3 6\}$ oscillates. | Paper proof |
| **A0 · Effective construction** | **Noneffective in general** | Even before random sampling, both $H_s = \ln N_{\mathrm{int}}(C, 3^{-4 \cdot 3^s})$ and the infinite tail infimum $m_r = \inf_{s \ge r} q_s$ depend on all future scales of $C$ and need not be computable without an effective modulus for $H_s / 3^s \to 0$. | Paper proof |
| **A1 · Law, irregular schedules, shell crossings & all-prefix $o(X)$ count** | **Holds (for $r \ge 12$; crossing valid for $r \ge 2$)** | $H_r = o(N) \iff \overline{\dim}_B(C) = 0$. $K_r$ is nondecreasing, $\to \infty$, $\le r/4$ for $r \ge 12$. Floor $K_s \ge 3$ and natural log $\ln$ are both essential ($\frac{\ln 2}{2} < \frac{\ln 3}{3} < \frac{1}{2}$, whereas $\frac{\log_2 3}{3} > \frac{1}{2}$). Across bottom crossings ($r \ge 2$), $m \in [3^{r-1}, 3^{r+1})$ lands in $s \in \{r-1, r\}$, so $p_m \ge p$. Both $\lvert D\rvert = \infty$ and $\forall X,\, d_D(X)/X \to 0$ hold a.s. (via Kolmogorov SLLN and multiplicative Chernoff). | Paper proof; Finite certificate (checks [1]–[3]) |
| **A2 · Finite window, $1/m$ tail & Bernoulli CF bound** | **Holds for $r \ge 2$ (fails at $r = 1$)** | Coarse Phase 75 Lemma 1 ($3^{n-u_n} = 3^{r-K}$) blows up; retaining $\frac{1}{u_n+1}$ cancels $N = 3^r$ and gives $\le 2 \cdot 3^{-K}$. Exact parity count is $K$ with $\eta = (n - r + 1) \bmod 2$. Exact CF modulus uses $2 p_m (1 - p_m) \ge 2(1 - \frac{\ln 3}{3}) p_m > p_m \ge p$. Furthermore $\lvert \mathbb E[Z_n(y) \mid \mathcal F_{l_n}]\rvert$ is deterministic across all atoms of $\mathcal F_{l_n}$ and independent of $y$. | Paper proof; Finite certificate (checks [3]–[4]) |
| **A3 · Parity meshes, non-complete period & shell bias** | **Holds for $r \ge 12$** | Denominator replacement error is $\le \frac{9\pi \lvert h\rvert r}{4 N^{1/2}} \to 0$. On $[1,3] = \bigsqcup_{k=0}^{N-1} [1+\frac{2k}{N}, 1+\frac{2k+2}{N}]$, odd $n$ are left endpoints and even $n$ are midpoints; both give $\sum \lvert F_\eta\rvert^2 \le \frac{9}{2} NK + 6\pi \lvert h\rvert K 3^{2K}$ and $\lvert \mathcal E_r\rvert \le (36 + 48\pi \lvert h\rvert N^{-1/2}) \frac{N}{K}$. Note $\exp(-c p K_r) = K_r^{-c}$ ($c \le 1/4$) dominates $1/K_r$ and is non-summable in $r$, which is valid because Piece (IV) is deterministic. | Paper proof; Finite certificate (check [5]) |
| **A4 · Filtration, martingale concentration, net & all-prefix passage** | **Holds for $r \ge 12$** | $u_{n-3K} = l_n$ holds identically. With $\mathcal G_0 = \mathcal F_{l_{n_0}}$ and $\mathcal G_k = \mathcal F_{u_{n_{k-1}}} = \mathcal F_{l_{n_k}}$, $(W_{n_k}, \mathcal G_{k+1})$ is a martingale difference sequence; shared histories require no independence. Ville's maximal inequality yields $\le 12 K \exp(-\frac{\varepsilon^2 N}{36 K})$ (standard Azuma prefix union yields $\le 8 N \exp(-\frac{\varepsilon^2 N}{144 K})$). Summability holds with doubly exponential decay $\exp(-\frac{\varepsilon^2 3^r}{18 r})$. | Paper proof; Finite certificate (check [4]) |
| **A5 · Quantitative handoff to Package B** | **Supplies $o(X)$; never supplies $\log^* X$** | Because $K_r \le r/4$ is forced by A3, $d_D(X) \ge (2\ln 3 - o(1)) \frac{X \ln\ln X}{\ln X}$ a.s. even for $C = \{0\}$. Achieves $O(\frac{X \log\log X}{\log X})$ on LS-23's B2 set $C_\gamma$ and $U(\mathcal A)$, and $O(\frac{X \log \log^* X}{\sqrt{\log^* X}}) = o(X)$ on LS-22's residual image $\Psi$ (resolving zero-density selection for both, without yielding $\log^* X$ or disjoint partitions). | Paper proof |

---

## 1. Reconstruction of A0: Quantifiers, LS-23 Compatibility, and the Weyl Bridge

### 1.1 Quantifier order and quantitative reconciliation with LS-23

Let $\mathcal O = \{1, 3, 5, \dots\}$, $a_m = \frac{2}{m 3^m}$, $U(D) = \sum_{m \in D} a_m$, and $d_D(X) = \#(D \cap [1, X])$.

In **LS-23** ([notes/phase79/Selection/README.md](../../notes/phase79/Selection/README.md), Prop. 2.2), a nondecreasing sublinear budget $\beta(X) = o(X)$ is fixed **first**, and the compact image $C_\beta = \{U(E) : E \subseteq \mathcal O \setminus \{1\},\, d_E \le \beta\}$ of upper box dimension $0$ defeats every $D$ satisfying $d_D \le \beta$ via $y = U(D) \in C_\beta$.

In **A0**, the quantifiers are reversed:
1. Fix a nonempty compact $C \subset \mathbb R$ with $\overline{\dim}_B(C) = 0$ (adjoining $0$ preserves compactness and $\overline{\dim}_B(C \cup \{0\}) = 0$).
2. From the deterministic covering numbers of $C$ alone, define one schedule $(K_r(C))_{r \ge 1}$ and one product Bernoulli law $\mathbb P_C$ on $2^{\mathcal O \setminus \{1\}}$ (independent of $y \in C$, $h \in \mathbb Z \setminus \{0\}$, and $\varepsilon > 0$).
3. Prove $\mathbb P_C(\Omega_{\mathrm{good}}) = 1$, where every outcome $D \in \Omega_{\mathrm{good}}$ is infinite, satisfies $d_D(X)/X \to 0$ as $X \to \infty$, and satisfies the uniform Weyl limit simultaneously over all $y \in C$ for every $h \in \mathbb Z \setminus \{0\}$.

**Why $C = C_\beta$ causes no contradiction (and where $C$-dependence enters):** Suppose we feed LS-23's universal budget image $C_\beta$ ($\beta(X) = o(X)$ nondecreasing, $\beta(X) \to \infty$) into A1. For any $m \in \mathcal O$, the later odd terms satisfy $\sum_{k \ge 1} a_{m+2k} < a_m \sum_{k \ge 1} 9^{-k} = \frac{1}{8} a_m$, so distinct subsets of $\mathcal O \cap [3, M']$ have $U$-values separated by at least $\frac{7}{8} a_{M'} = \frac{7}{4 M' 3^{M'}}$. Taking $M' = 4N - r - 10$ ($N = 3^r$, large $r$) gives $\frac{7}{8} a_{M'} > 2 \cdot 3^{-4N}$, so no closed ball of radius $3^{-4N}$ can contain two distinct subsets $E \subseteq \mathcal O \cap [3, M']$ with $\lvert E\rvert \le k' := \min(\lfloor M'/3\rfloor, \beta(3N))$ (note every subset of $\mathcal O \cap [3N, M']$ of size $\le \beta(3N)$ lies in $\mathcal A_\beta$). Hence the minimal $3^{-4N}$-net entropy of $C_\beta$ satisfies
$$
H_r \ge \ln \binom{\lfloor (M' - 3N)/2 \rfloor}{k'} \ge k' \ln\!\left(\frac{N}{3 k'}\right) \gg \beta(3N) \qquad (r \to \infty).
$$
In A1, the condition $K_r (H_r + \ln N + 1)/N \to 0$ forces $\frac{1}{K_r} \gg \frac{H_r}{N}$. Consequently, the selector produced by $\mathbb P_{C_\beta}$ has almost-sure prefix count (§2.4)
$$
d_D(3N) \ge (1 - o(1)) N \frac{\ln K_r}{K_r} \gg H_r \gg \beta(3N),
$$
so $D$ **automatically exceeds the budget $\beta$** that $C_\beta$ was built to defeat ($U(D) \notin C_\beta$), while still maintaining $d_D(X)/X \to 0$ because $H_r = o(N) \implies K_r \to \infty$. Thus dependence on $C$ enters exclusively through $(H_r)_{r \ge 1} \mapsto (K_r)_{r \ge 1} \mapsto (p_m)_{m \in \mathcal O \setminus \{1\}}$, and any schedule $(K_r)$ independent of $C$ would violate LS-23 Prop. 2.2.

### 1.2 Pointwise vs. uniform Weyl-to-word bridge and negative differences

In [`NormalityChecker/Basic.lean`](../../NormalityChecker/Basic.lean#L15-L26), `NormalIn b x` is defined via `shift b x n = Int.fract (b^n * x)` on half-open cylinders $[m/b^k, (m+1)/b^k) \subset [0,1)$. Because `Int.fract z = z - ⌊z⌋ ∈ [0, 1)` for all $z \in \mathbb R$ and [`Correlations.phase_fract`](../../NormalityChecker/Correlations.lean#L107) proves $e(h \,\mathrm{fract}(3^n x)) = e(h 3^n x)$, negative differences $y - U(D)$ are automatically reduced modulo $1$.

- **Pointwise normality (`Primary claim`):** If $\lim_{M \to \infty} \sup_{y \in C} \lvert \frac{1}{M} \sum_{n=0}^{M-1} e(h 3^n (y - U(D))) \rvert = 0$ for every $h \in \mathbb Z \setminus \{0\}$, then for each fixed $y \in C$ the pointwise Fourier mean vanishes for every $h \ne 0$, so [`NormalityChecker.normal_of_fourier`](../../NormalityChecker/Correlations.lean#L113) immediately yields `NormalIn 3 (y - U(D))` with **zero additional argument**.
- **Uniform word frequencies over $y \in C$:** In [`NormalityChecker/Analysis/Weyl.lean`](../../NormalityChecker/Analysis/Weyl.lean#L187-L225), `equidistributed_of_weyl` is stated for one sequence $u : \mathbb N \to \mathbb R$. To deduce
  $$
  \lim_{M \to \infty} \sup_{y \in C} \left| \mathrm{freq}_{3, k, w}\bigl(y - U(D); M\bigr) - 3^{-k} \right| = 0
  $$
  for every length-$k$ ternary word $w$ (encoded by $0 \le m < 3^k$, interval $[a,c) = [m/3^k, (m+1)/3^k)$), one adds one short finite-degree step: given $\varepsilon > 0$, set $\delta = \varepsilon/8$ and form the continuous circle functions $g_+ = \mathrm{trapUp}(a,c,\delta)$ and $g_- = \mathrm{trapLo}(a,c,\delta)$ as in `Weyl.lean` lines 256–263. By Weierstrass density (`span_fourier_closure_eq_top`, or explicitly via Fejér / Beurling–Selberg polynomials), pick finite trigonometric polynomials $P_\pm(t) = \sum_{\lvert h\rvert \le H_0} \hat P_\pm(h) e(ht)$ with $\|g_\pm - P_\pm\|_\infty < \varepsilon/12$. Crucially, **$g_\pm$, $P_\pm$, $H_0$, and $\hat P_\pm(h)$ depend only on $(a,c,\varepsilon)$ and not on $y \in C$**. Thus for $u_y(n) = \{3^n(y - U(D))\}$,
  $$
  \sup_{y \in C} \left| \frac{1}{M}\sum_{n=0}^{M-1} P_\pm(u_y(n)) - \hat P_\pm(0) \right| \le \sum_{1 \le \lvert h\rvert \le H_0} \lvert \hat P_\pm(h)\rvert \cdot \sup_{y \in C} \left| \frac{1}{M}\sum_{n=0}^{M-1} e\bigl(h 3^n (y - U(D))\bigr) \right| \longrightarrow 0
  $$
  as $M \to \infty$, because $H_0$ is finite. The trapezoid squeeze `trapLo ≤ 1_{[a,c)} ≤ trapUp` then gives uniform word-frequency convergence over $y \in C$ (and similarly the Erdős–Turán inequality $D_M^*(u_y) \le \frac{1}{H_0+1} + C_{\mathrm{ET}} \sum_{h=1}^{H_0} \frac{1}{h} \lvert \hat\mu_{M,y}(h)\rvert$ gives uniform star-discrepancy convergence $\sup_{y \in C} D_M^*(u_y) \to 0$).

### 1.3 Extension to powers of three $3^q$ versus failure for general $3 \mid b$

- **Powers of three ($b = 3^q$, integer $q \ge 1$):** Pointwise base-$3^q$ normality for every $y \in C$ follows immediately from base-$3$ normality by Maxfield's theorem (*Pacific J. Math.* 3 (1953), 189–196). Even without external appeal to Maxfield, **uniform** base-$3^q$ word frequencies (and hence the uniform base-$3^q$ Weyl limit) follow deterministically from uniform base-$3$ word frequencies: for a target base-$3^q$ word $w$ of length $L$ (base-$3$ length $qL$) and $\varepsilon > 0$, choose block size $S \gg L$ so that all but a fraction $< \varepsilon/(8q)$ of base-$3$ blocks $B \in \{0,1,2\}^{qS}$ have empirical frequency of $w$ within $\varepsilon/4$ of $3^{-qL}$ along **every** residue offset $r \in \{0, \dots, q-1\} \bmod q$. Uniform convergence of the finitely many ($3^{qS}$) base-$3$ block frequencies on $[0, qM)$ then forces uniform convergence of aligned ($0 \bmod q$) frequencies of $w$ over $y \in C$. (Alternatively, running A2–A4 directly on $n = qk \in [N, 3N)$ works on a mesh of $v$-spacing $\mathrm{lcm}(2,q)/N$ for each fixed $q$, and intersecting over countably many $q \ge 1$ preserves the same law $\mathbb P_C$.)
- **Other multiples of three ($b = 3c$, $c$ not a power of $3$, e.g. $b = 6$):** The A1–A4 proof **breaks in three places**, one of them structural: (i) A2's tail $b^n \sum_{m > u_n} \frac{2}{m 3^m}$ requires shifting the window center from $n - r$ to $\lfloor n \log_3 b \rfloor - r$; (ii) A4's net scale must be refined from $3^{-4N}$ to $b^{-4N}$ (still entropy $o(N)$); (iii) **fatally for A3**, the phase multiplier becomes $\frac{2 h b^n}{m 3^m} \approx 2 h 3^{r + j + \{n \log_3 b\}} \frac{N}{n}$, whose numerator carries the erratically oscillating fractional-part factor $3^{\{n \log_3 b\}}$, destroying the smooth function $v = n/N \mapsto F_\eta(1/v)$ and the derivative bound $O_h(K 3^{2K})$ on the parity mesh.

---

## 2. Reconstruction of A1: Covering Entropy, Irregular Schedules, Shell Crossings, and All-Prefix Counts

### 2.1 Covering convention and equivalence of $H_r = o(N)$ with $\overline{\dim}_B(C) = 0$

For nonempty compact $C \subset \mathbb R$ and $\delta > 0$, let $N_{\mathrm{int}}(C, \delta) = \min\{\lvert F\rvert : F \subseteq C,\ \forall y \in C,\ \exists y_0 \in F,\ \lvert y - y_0\rvert \le \delta\}$ be the minimal internal $\delta$-net size, and $N_{\mathrm{diam}}(C, \delta)$ the minimal number of sets of diameter $\le \delta$ covering $C$. Choosing one point of $C$ in each nonempty member of a minimal diameter-$\delta$ cover gives $1 \le N_{\mathrm{int}}(C, \delta) \le N_{\mathrm{diam}}(C, \delta) \le N_{\mathrm{int}}(C, \delta/2)$.
- **Singletons and finite sets:** Since $C \ne \varnothing$, $\lvert F_r\rvert = N_{\mathrm{int}}(C, 3^{-4N}) \ge 1$ for every $r \ge 1$, so $H_r := \ln \lvert F_r\rvert \ge 0$ is always finite. For a singleton $C = \{y_0\}$, $F_r = \{y_0\}$ has $\lvert F_r\rvert = 1$ and $H_r = 0$.
- **Doubly exponential scale check:** Although $\delta_r = 3^{-4 \cdot 3^r}$ shrinks doubly exponentially in $r$, its log-scale $\ln(1/\delta_r) = 4 \cdot 3^r \ln 3$ grows geometrically by a factor of $3$. For any $\varepsilon \in (0, 3^{-4})$, picking $r \ge 0$ with $\delta_{r+1} \le \varepsilon < \delta_r$ gives $\frac{\ln N_{\mathrm{int}}(C, \varepsilon)}{\ln(1/\varepsilon)} \le 3 \frac{H_{r+1}}{4 \cdot 3^{r+1} \ln 3}$. Hence $\frac{1}{3}\overline{\dim}_B(C) \le \limsup_{r \to \infty} \frac{H_r}{4 N \ln 3} \le \overline{\dim}_B(C)$, so **$H_r = o(N)$ holds if and only if $\overline{\dim}_B(C) = 0$**.

### 2.2 Audit of the proposed envelope $K_r$ on irregular schedules

For $s \ge 1$, define
$$
q_s := \min\!\left(\frac{s}{4},\ \sqrt{\frac{3^s}{H_s + s + 1}}\right), \qquad m_r := \inf_{s \ge r} q_s, \qquad K_r := \max\bigl(3, \lfloor m_r \rfloor\bigr).
$$

1. **Well-definedness and monotonicity:** Since $H_s \ge 0$ and $s \ge 1$, the denominator $H_s + s + 1 \ge 2$ never vanishes (even at $H_s = 0$), and $0 < q_s \le s/4$. Taking the tail infimum over $s \ge r$ makes $m_r \le m_{r+1}$, so $K_r \in \mathbb Z_{\ge 3}$ is **nondecreasing for every sequence $H_s \ge 0$**, regardless of spikes or oscillations.
2. **Divergence under irregular $H_s = o(3^s)$:** Since $H_s / 3^s \to 0$ and $(s+1)/3^s \to 0$, $\frac{3^s}{H_s + s + 1} \to +\infty$, so $q_s \to +\infty$. Thus $m_r = \inf_{s \ge r} q_s \to +\infty$ and $K_r \to +\infty$. When $H_s$ has huge sparse spikes (e.g. $H_s = 0$ except $H_{s_k} = 3^{s_k}/k^2$), $K_r$ forms long flat plateaus anticipating each future bottleneck $s_k$ and steps upward at $r = s_k + 1$.
3. **Exact onset of $K_r \le r/4$:** Because $\lfloor m_r \rfloor \le m_r \le q_r \le r/4$, we have $K_r = \max(3, \lfloor m_r \rfloor) \le r/4$ **for every $r \ge 12$** (since $3 \le r/4$ for $r \ge 12$), whereas for $1 \le r \le 11$ we always have $K_r = 3 > r/4$.
4. **Decay of $K_r(H_r + \ln N + 1)/N$:** Once $r \ge r_1$ is large enough that $\lfloor m_r \rfloor \ge 3$ (note $r_1 \ge 12$), $K_r = \lfloor m_r \rfloor \le q_r$. Since $H_r \ge 0$ and $\ln N = r \ln 3$, $H_r + \ln N + 1 \le (\ln 3)(H_r + r + 1)$.
   - If $q_r = \sqrt{\frac{3^r}{H_r + r + 1}}$, then $\frac{K_r(H_r + \ln N + 1)}{3^r} \le (\ln 3) q_r \cdot \frac{1}{q_r^2} = \frac{\ln 3}{q_r}$.
   - If $q_r = \frac{r}{4} < \sqrt{\frac{3^r}{H_r + r + 1}}$, then $\frac{H_r + r + 1}{3^r} < \frac{16}{r^2}$ and $K_r \le \frac{r}{4}$, so $\frac{K_r(H_r + \ln N + 1)}{3^r} < (\ln 3) \frac{r}{4} \cdot \frac{16}{r^2} = \frac{4 \ln 3}{r} = \frac{\ln 3}{q_r}$.
   In **both** cases (even inside a flat plateau where $K_r \ll q_r$), for all $r \ge r_1$,
   $$
   \frac{K_r (H_r + \ln N + 1)}{N} \le \frac{\ln 3}{q_r} \longrightarrow 0 \qquad (r \to \infty).
   $$

### 2.3 Monotonicity of $p_m = \frac{\ln K_s}{K_s}$ and explicit shell crossings

For odd $m \ge 3$ with $3^s \le m < 3^{s+1}$ ($s \ge 1$), set $p_m = \frac{\ln K_s}{K_s}$ (using the **natural logarithm** $\ln$), and $\xi_m = 0$ for $m = 1$ and all even $m$.

- **Why the floor $K_s \ge 3$ and natural logarithm $\ln$ are both load-bearing:** The function $f(x) = \frac{\ln x}{x}$ has $f'(x) = \frac{1 - \ln x}{x^2}$, which is positive on $(0, e)$ and negative on $(e, \infty)$ ($e \approx 2.71828 < 3$). Among positive integers,
  $$
  \frac{\ln 1}{1} = 0 < \frac{\ln 2}{2} \approx 0.34657359 < \frac{\ln 3}{3} \approx 0.36620410, \qquad \text{and strictly decreasing on } \{3, 4, 5, \dots\}.
  $$
  Had the floor on $K_s$ been $2$ instead of $3$, a transition from $K_{r-1} = 2$ to $K_r = 3$ would give $p_m = \frac{\ln 2}{2} < \frac{\ln 3}{3} = p$, **violating $p_m \ge p$ across the bottom shell crossing**. Similarly, had $\log_2$ been used instead of $\ln$, $K_s = 3$ would give $p_m = \frac{\log_2 3}{3} \approx 0.52832 > \frac{1}{2}$, **violating $p_m \le \frac{1}{2}$**. With natural $\ln$ and $K_s \ge 3$, every $s \ge 1$ satisfies $0 < p_m \le \frac{\ln 3}{3} < \frac{1}{2}$, and $s \le r \implies 3 \le K_s \le K_r \implies p_m \ge p := \frac{\ln K_r}{K_r}$.
- **Bottom and top shell crossings for retained indices:** In shell $r$ ($N = 3^r \le n < 3^{r+1}$, $K = K_r$), A2 retains the odd indices $m = n - r - j$ for $0 \le j \le 2K - 1$, i.e. $m \in (l_n, n - r]$ where $l_n = n - r - 2K$.
  - **Failure at $r = 1$:** For $r = 1, N = 3, K_1 = 3, n = 3$, $l_3 = -4$ and $(l_3, 2] \cap (2\mathbb Z + 1) = \{-3, -1, 1\}$, none of which is an active odd index $\ge 3$.
  - **Validity for all $r \ge 2$:**
    - At $r = 2$ ($N = 9, K_2 = 3$): for all $9 \le n < 27$, $l_n \ge l_9 = 9 - 2 - 6 = 1$, so every odd $m \in (l_n, n - 2]$ satisfies $3 = 3^1 \le m \le 24 < 3^3$.
    - For $3 \le r \le 11$ ($K_r = 3$): $l_n \ge 3^r - r - 6 \ge 3^{r-1}$ (at $r = 3$, $27 - 3 - 6 = 18 \ge 9$).
    - For $r \ge 12$ ($K_r \le r/4$): $l_n \ge 3^r - \frac{3}{2}r > 3^{r-1}$.
    And at the top of the shell ($n \le 3^{r+1} - 1$), every retained index satisfies $m \le n - r < 3^{r+1}$. (Note: at $r = 2, n = 26$, the upper cut $u_{26} = 26 - 2 + 3 = 27 = 3^3$ crosses into shell $s = 3$, and for $r \ge 3$, $K_r \le \max(3, r/4) \le r \implies u_n \le 3^{r+1} - 1$; either way, indices $m \in (n - r, u_n]$ are bounded in modulus by $1$ in A2 without using $p_m \ge p$.)
    Thus **for every $r \ge 2$ and every $n \in [3^r, 3^{r+1})$, every retained odd index $m \in (l_n, n - r]$ lies in $[3^{r-1}, 3^{r+1})$** — crossing at most into shell $s = r - 1 \ge 1$, never two shells back — so $s \in \{r - 1, r\}$, $3 \le K_s \le K_r$, and $p \le p_m \le \frac{\ln 3}{3} < \frac{1}{2}$ holds everywhere.

### 2.4 Independent proof of $\lvert D\rvert = \infty$ and all-prefix $d_D(X)/X \to 0$ almost surely

1. **Infinitude ($\lvert D\rvert = \infty$ a.s.):** In shell $s \ge 12$, $[3^s, 3^{s+1})$ contains exactly $3^s$ odd integers and $K_s \le s/4$, so $\sum_{3^s \le m < 3^{s+1},\, m\text{ odd}} p_m = 3^s \frac{\ln K_s}{K_s} \ge \frac{4 \ln 3}{s} 3^s$. Hence $\sum_{m \ge 3\text{ odd}} p_m = +\infty$, and by the second Borel–Cantelli lemma (applicable by mutual independence of $(\xi_m)$), $\lvert D\rvert = \infty$ almost surely.
2. **All-prefix zero density ($d_D(X)/X \to 0$ a.s. across all $X \ge 1$):** Enumerate $\mathcal O \setminus \{1\}$ as $m_k = 2k + 1$ ($k \ge 1$). The centered variables $Y_k = \xi_{m_k} - p_{m_k}$ are independent, zero-mean, with $\sum_{k=1}^\infty \frac{\mathrm{Var}(Y_k)}{k^2} \le \frac{1}{4} \sum_{k=1}^\infty \frac{1}{k^2} < \infty$. By Kolmogorov's strong law (variance criterion + Kronecker's lemma), $\frac{1}{M}\sum_{k=1}^M (\xi_{m_k} - p_{m_k}) \to 0$ almost surely along **all integers** $M \to \infty$. Since $K_s \to \infty$, $p_{m_k} \to 0$, so $\frac{1}{M}\sum_{k=1}^M p_{m_k} \to 0$ by Stolz–Cesàro. For every real $X \ge 3$, setting $M(X) = \lfloor (X - 1)/2 \rfloor \le X/2$ gives $d_D(X) = \sum_{k=1}^{M(X)} \xi_{m_k}$ and $0 \le \frac{d_D(X)}{X} \le \frac{1}{2 M(X)} \sum_{k=1}^{M(X)} \xi_{m_k} \to 0$ a.s.
3. **Quantitative all-prefix concentration and the between-shell jump trap (for Package B):** Let $\mu(X) := \mathbb E[d_D(X)] = \sum_{3 \le m \le X\text{ odd}} p_m$. Because $K_s \le s/4$ for $s \ge 12$, $\mu(m_M) \gg \frac{M \log\log M}{\log M}$ for large $M$. By the multiplicative Chernoff bound $\Pr(\lvert d_D(m_M) - \mu(m_M)\rvert > \delta \mu(m_M)) \le 2 \exp(-\delta^2 \mu(m_M)/3)$, which is summable over **all integers $M \ge 1$** for every $\delta \in \mathbb Q \cap (0, 1]$, First Borel–Cantelli yields almost surely
   $$
   d_D(X) = \bigl(1 + o(1)\bigr) \mu(X) = \bigl(1 + o(1)\bigr)\left( \sum_{s=1}^{r-1} 3^s \frac{\ln K_s}{K_s} + \left(\left\lfloor \frac{X - 3^r}{2} \right\rfloor + 1\right) \frac{\ln K_r}{K_r} \right) \qquad (3^r \le X < 3^{r+1}).
   $$
   **Between-shell jump trap:** When $K_s$ has a sharp upward jump from $K_{r-1}$ to $K_r$ (e.g. $H_{39} = 3^{39}/15$ and $H_s = 0$ for $s \ge 40$, where $K_{39} = 3$ jumps to $K_{40} = 10$), at $X = 3^r$ shell $r - 1$ contributes $3^{r-1} \frac{\ln K_{r-1}}{K_{r-1}} = \frac{X}{3} \frac{\ln K_{r-1}}{K_{r-1}} \gg X \frac{\ln K_r}{K_r}$. Thus **one cannot write $d_D(X) = O(X \frac{\ln K_r}{K_r})$ on $3^r \le X < 3^{r+1}$ for arbitrary irregular schedules**; the general all-prefix bound is $d_D(X) = O(\sqrt{X} + X \frac{\ln K_{\lfloor r/2 \rfloor}}{K_{\lfloor r/2 \rfloor}})$, which reduces to $\Theta(X \frac{\ln K_r}{K_r})$ whenever $K_{\lfloor r/2 \rfloor} \asymp K_r$ (in particular whenever $K_r = \lfloor r/4 \rfloor$ or $K_r = \Theta(\sqrt{\log^* N})$).

---

## 3. Reconstruction of A2: Finite Window, Exact Tail Cancellation, Parity Count, and CF Bound

Fix $h \in \mathbb Z \setminus \{0\}$ and shell $r \ge 2$ ($N = 3^r$, $K = K_r \ge 3$, $N \le n < 3N$). Let $\mathcal F_t = \sigma(\xi_m : 3 \le m \le t,\ m\text{ odd})$, $l_n = n - r - 2K$, $u_n = n - r + K$, and $Z_n(y) = e\bigl(h 3^n (y - U_{u_n}(D))\bigr)$ where $U_{u_n}(D) = \sum_{3 \le m \le u_n\text{ odd}} \xi_m a_m$.

1. **Deterministic tail bound (why $1/m$ is essential):** Applying Phase 75 Lemma 1 coarsely ($\sum_{m > u_n} a_m \le 3^{-u_n}$) would yield $3^n \cdot 3^{-u_n} = 3^{r - K} \ge 3^{3r/4} \to \infty$, which **blows up**. Retaining $m \ge u_n + 1$ before summing over all integers $m \ge u_n + 1$ gives
   $$
   3^n \sum_{\substack{m > u_n \\ m \in D}} \frac{2}{m 3^m} \le \frac{3^n}{u_n + 1} \sum_{m = u_n + 1}^\infty 2 \cdot 3^{-m} = \frac{3^{n - u_n}}{u_n + 1} = \frac{N \cdot 3^{-K}}{n - r + K + 1} \le 2 \cdot 3^{-K} \qquad (r \ge 2),
   $$
   since for $r = 2, K = 3$ we have $n - r + K + 1 \ge 11 > 9 = N$, and for $r \ge 3, K \ge 3$ we have $n - r + K + 1 \ge 3^r - r + 4 > \frac{1}{2} 3^r = \frac{1}{2} N$. By `Correlations.phase_sub_le`, $\lvert e(h 3^n(y - U(D))) - Z_n(y)\rvert \le 2\pi \lvert h\rvert \frac{3^{n-u_n}}{u_n+1} \le 4\pi \lvert h\rvert 3^{-K_r}$ uniformly in $y \in \mathbb R$, $n \in [N, 3N)$, and $D \subseteq \mathcal O$.
2. **Exact parity count and the parity shift $\eta = (n - r + 1) \bmod 2$:** As $j$ ranges over $\{0, 1, \dots, 2K - 1\}$, $m = n - r - j$ traverses $2K$ consecutive integers, so **every** $n$ yields **exact count $K$** of odd indices $m \in (l_n, n - r]$. Specifically, $m = n - r - j$ is odd iff $j \equiv n - r + 1 \pmod 2$. Defining $\eta := (n - r + 1) \bmod 2 \in \{0, 1\}$, the retained odd indices are parameterized by $j = 2i + \eta$ ($0 \le i \le K - 1$), giving $3^{r + j} = 3^r \cdot 3^\eta \cdot 9^i = N 3^\eta 9^i$. **Note:** When $r$ is even, odd $n \leftrightarrow \eta = 0$ and even $n \leftrightarrow \eta = 1$; when $r$ is odd, this correspondence flips (even $n \leftrightarrow \eta = 0$, odd $n \leftrightarrow \eta = 1$).
3. **Conditional expectation factorization and exact constant $1$ in the exponent:** Factoring $Z_n(y)$ at $l_n \ge 1$ ($r \ge 2$),
   $$
   \mathbb E\bigl[Z_n(y) \mid \mathcal F_{l_n}\bigr] = \underbrace{e(h 3^n y) \prod_{\substack{3 \le m \le l_n \\ m\text{ odd}}} e\!\left(-\xi_m \frac{2 h 3^{n-m}}{m}\right)}_{\text{$\mathcal F_{l_n}$-measurable, modulus $\equiv 1$}} \cdot \prod_{\substack{l_n < m \le u_n \\ m\text{ odd}}} \Bigl(1 - p_m + p_m e(-\theta_m)\Bigr), \qquad \theta_m := \frac{2 h 3^{n-m}}{m},
   $$
   where the factor $2$ in $\theta_m$ comes directly from the numerator of $a_m = \frac{2}{m 3^m}$. Because the $\mathcal F_{l_n}$-measurable prefactor has modulus identically $1$, **$\lvert \mathbb E[Z_n(y) \mid \mathcal F_{l_n}]\rvert$ is completely deterministic (constant across all atoms of $\mathcal F_{l_n}$) and independent of $y$** — requiring zero mixing of the early rational offset. For each factor,
   $$
   \bigl\lvert 1 - p_m + p_m e(-\theta_m) \bigr\rvert^2 = (1 - p_m)^2 + p_m^2 + 2 p_m(1 - p_m)\bigl(1 - 2\sin^2(\pi \theta_m)\bigr) = 1 - 4 p_m(1 - p_m)\sin^2(\pi \theta_m).
   $$
   Bounding the unused fresh factors ($n - r < m \le u_n$) by $1$, taking the square root on the $K$ retained indices $m = n - r - j$, and applying $(1 - u)^{1/2} \le e^{-u/2}$ gives exponent $-\sum_j 2 p_m(1 - p_m)\sin^2(\pi \theta_m)$. Since §2.3 proved $p \le p_m \le \frac{\ln 3}{3} < \frac{1}{2}$ on all retained indices ($r \ge 2$), we have $2(1 - p_m) \ge 2(1 - \frac{\ln 3}{3}) \approx 1.26759 > 1$, so $2 p_m(1 - p_m) \ge p_m \ge p$. Hence for all $r \ge 2$, all $n \in [N, 3N)$, all $y \in \mathbb R$, and all early histories,
   $$
   \left\lvert \mathbb E\bigl[Z_n(y) \mid \mathcal F_{l_n}\bigr] \right\rvert \le \exp\!\left(-p \sum_{\substack{0 \le j < 2K \\ n - r - j\text{ odd}}} \sin^2\!\left(\pi \frac{2 h 3^{r+j}}{n - r - j}\right)\right).
   $$

---

## 4. Reconstruction of A3: Denominator Replacement, Non-Complete Period, and Both Parity Meshes

Work in shell $r \ge 12$, so $N = 3^r$, $3 \le K = K_r \le r/4$, and $3^{2K} \le 3^{r/2} = N^{1/2}$.

1. **Denominator replacement $n - r - j \to n$:** Let $S_{\mathrm{act}}(n)$ be the sine-square sum in A2 and $S_{\mathrm{mod}}(n)$ the sum with denominator $n$. Using $\lvert \frac{d}{du}\sin^2(\pi u)\rvert = \pi \lvert \sin(2\pi u)\rvert \le \pi$, $n \ge N$, and $n - r - j \ge N - \frac{3}{2}r > \frac{1}{2}N$ ($r \ge 12$),
   $$
   \left\lvert S_{\mathrm{act}}(n) - S_{\mathrm{mod}}(n) \right\rvert \le \pi \sum_{\substack{0 \le j < 2K \\ j \equiv \eta \ (2)}} 2 \lvert h\rvert 3^{r+j} \frac{r + j}{n(n - r - j)} \le \frac{4\pi \lvert h\rvert (r + 2K)}{N} \sum_{i=0}^{K-1} 3^{2i+1} \le \frac{3\pi \lvert h\rvert (r + 2K)}{2 N} 3^{2K} \le \frac{9\pi \lvert h\rvert r}{4 N^{1/2}} =: E_{r,h} \longrightarrow 0.
   $$
2. **Lacunary exponential sum and non-complete period integral:** With $t = N/n$ and $\eta = (n - r + 1) \bmod 2$, $\sin^2(\pi \cdot 2 h 3^\eta 9^i t) = \frac{1}{2} - \frac{1}{2} \mathrm{Re}\, e(2 h 3^\eta 9^i t)$, so $S_{\mathrm{mod}}(n) = \frac{K}{2} - \frac{1}{2} \mathrm{Re}\, F_\eta(t)$, where $F_\eta(t) = \sum_{i=0}^{K-1} e(2 h 3^\eta 9^i t)$. Because the nonzero integers $\lambda_i = 2 h 3^\eta 9^i$ ($0 \le i < K$) have strictly increasing moduli, orthogonality on $[0,1]$ gives $\int_0^1 \lvert F_\eta(t)\rvert^2 \, dt = K$. Substituting $v = n/N \in [1, 3]$ ($t = 1/v \in [1/3, 1]$, $dv = -t^{-2} dt$), the shell covers only $[1/3, 1] \subsetneq [0, 1]$, but nonnegativity $\lvert F_\eta(t)\rvert^2 \ge 0$ and the Jacobian bound $t^{-2} \le 9$ on $[1/3, 1]$ yield
   $$
   \int_1^3 \left\lvert F_\eta\!\left(\frac{1}{v}\right) \right\rvert^2 dv = \int_{1/3}^1 \lvert F_\eta(t)\rvert^2 \frac{dt}{t^2} \le 9 \int_{1/3}^1 \lvert F_\eta(t)\rvert^2 \, dt \le 9 \int_0^1 \lvert F_\eta(t)\rvert^2 \, dt = 9 K.
   $$
3. **Derivative bound and simultaneous proof for BOTH parity meshes (no endpoint overhang):** Let $g_\eta(v) := \lvert F_\eta(1/v)\rvert^2$ on $v \in [1, 3]$. Since $\lvert F_\eta\rvert \le K$, $v \ge 1$, and $3^\eta \le 3$,
   $$
   \lvert g_\eta'(v)\rvert \le 2 \lvert F_\eta(1/v)\rvert \cdot \left\lvert \frac{d}{dv} F_\eta(1/v) \right\rvert \le 2 K \cdot \frac{4\pi \lvert h\rvert 3^\eta}{v^2} \sum_{i=0}^{K-1} 9^i \le 24\pi \lvert h\rvert K \frac{9^K - 1}{8} < 3\pi \lvert h\rvert K \cdot 3^{2K}.
   $$
   Now partition $[1, 3]$ into the $N$ exact subintervals $I_k = [1 + \frac{2k}{N},\, 1 + \frac{2k+2}{N}]$ ($k = 0, \dots, N - 1$) of width $\frac{2}{N}$. Because $N = 3^r$ is **odd**:
   - **Odd mesh ($n = N + 2k$, $0 \le k < N$):** $v_k = 1 + \frac{2k}{N}$ is the **left endpoint** of $I_k \subset [1, 3]$.
   - **Even mesh ($n = N + 1 + 2k$, $0 \le k < N$):** $v_k' = 1 + \frac{2k+1}{N}$ is the **exact midpoint** of $I_k \subset [1, 3]$.
   For **either** mesh point $w_k \in \{v_k, v_k'\} \subset I_k$, every $v \in I_k$ satisfies $\lvert v - w_k\rvert \le \frac{2}{N}$, so $g_\eta(w_k) \le g_\eta(v) + \frac{6\pi \lvert h\rvert K 3^{2K}}{N}$. Integrating over $I_k$, summing over $0 \le k < N$, and multiplying by $\frac{N}{2}$ gives, for **both** parities of $n$ and both $\eta \in \{0, 1\}$,
   $$
   \sum_{\substack{N \le n < 3N \\ n \equiv n_0 \ (2)}} \left\lvert F_\eta\!\left(\frac{N}{n}\right) \right\rvert^2 \le \frac{N}{2} \int_1^3 g_\eta(v) \, dv + 6\pi \lvert h\rvert K 3^{2K} \le \frac{9}{2} N K + 6\pi \lvert h\rvert K N^{1/2} = \left(\frac{9}{2} + \frac{6\pi \lvert h\rvert}{N^{1/2}}\right) N K.
   $$
   By Chebyshev/Markov at threshold $\lvert F_{\eta(n)}(N/n)\rvert > K/2$ ($\lvert F_\eta\rvert^2 > K^2/4$), summing the two parity classes of $n$ bounds the exceptional set $\mathcal E_r := \{n \in [N, 3N) : \lvert F_{\eta(n)}(N/n)\rvert > K/2\}$ by
   $$
   \lvert \mathcal E_r\rvert \le \left(36 + \frac{48\pi \lvert h\rvert}{N^{1/2}}\right) \frac{N}{K} = O_h\!\left(\frac{N}{K}\right).
   $$
4. **Sum of conditional means and the $K_r^{-c}$ decay trap:** For $n \in [N, 3N) \setminus \mathcal E_r$, $S_{\mathrm{mod}}(n) \ge \frac{K}{2} - \frac{K}{4} = \frac{K}{4}$, so $\exp(-p S_{\mathrm{act}}(n)) \le \exp(p E_{r,h}) \exp(-\frac{1}{4} p K_r)$. Since $p \le \frac{1}{2}$ and $E_{r,h} \le \frac{9\pi \lvert h\rvert \cdot 12}{4 \cdot 3^6} < 0.12 \lvert h\rvert$ for $r \ge 12$, for every $t \in [N, 3N]$ we obtain
   $$
   \sum_{n=N}^{t-1} \left\lvert \mathbb E\bigl[Z_n(y) \mid \mathcal F_{l_n}\bigr] \right\rvert \le \lvert \mathcal E_r\rvert + 2 N e^{p E_{r,h}} \exp\!\left(-\frac{1}{4} p K_r\right) = O_h\!\left(\frac{N}{K_r} + N K_r^{-1/4}\right) = O_h\bigl(N K_r^{-1/4}\bigr),
   $$
   because **$p K_r = \frac{\ln K_r}{K_r} K_r = \ln K_r \implies \exp(-c p K_r) = K_r^{-c}$**. Notice that for every valid threshold ($c \le 1/4 < 1$), $K_r^{-c} \gg K_r^{-1}$ is the **slower** of the two terms and is **not summable over $r$** (e.g. $K_r = \lfloor r/4 \rfloor \implies \sum_r r^{-1/4} = \infty$). This is valid solely because Piece (IV) is deterministic and never summed in Borel–Cantelli.
5. **What fails for growing $\lvert h\rvert$ or windows $K \gg r$:** If $\lvert h\rvert = h(r) \to \infty$, A2's tail $O(\lvert h\rvert 3^{-K_r})$ breaks once $\lvert h\rvert \gtrsim 3^{K_r}$ (and $K_r$ can grow arbitrarily slowly as $H_r/N \to 0$ slowly!), while A3's mesh error $6\pi \lvert h\rvert K 3^{2K}$ exceeds $NK$ once $\lvert h\rvert \gtrsim N / 3^{2K}$. If the window satisfies $K \ge r/2$, then $3^{2K} \ge N$, destroying both $E_{r,h} = o(1)$ and the mesh bound $K 3^{2K} = O(NK)$; if $r + 2K \ge N$, $l_N \le 0$ runs below index $1$.

---

## 5. Reconstruction of A4: Filtration, Shared Histories, Martingale Bounds, and All-Prefix Passage

### 5.1 Exact cut alignment, filtration indexing, and shared histories

For every $n$, $u_{n - 3K} = (n - 3K) - r + K = n - r - 2K = l_n$ **identically**. Fix $y \in \mathbb R$, $h \in \mathbb Z \setminus \{0\}$, shell $r \ge 12$, and set $W_n(y) := Z_n(y) - \mathbb E[Z_n(y) \mid \mathcal F_{l_n}]$. Since $l_n < u_n$, $W_n(y)$ is $\mathcal F_{u_n}$-measurable with $\lvert W_n(y)\rvert \le 2$ and $\mathbb E[W_n(y) \mid \mathcal F_{l_n}] = 0$.

Partition $[N, 3N)$ into the $3K$ residue progressions $n_{a,k} = N + a + 3 K k$ ($a \in \{0, \dots, 3K - 1\}$, $0 \le k < L_a$). For all $r \ge 2$, $\frac{N}{3K} \ge 1$, so
$$
1 \le L_a \le \left\lceil \frac{2N}{3K} \right\rceil < \frac{2N}{3K} + 1 \le \frac{2N}{3K} + \frac{N}{3K} = \frac{N}{K}, \qquad \text{and} \qquad \sum_{a=0}^{3K-1} L_a = 2N.
$$
For fixed $a$, define the filtration $\mathcal G_{a,0} := \mathcal F_{l_{n_{a,0}}}$ and $\mathcal G_{a,k} := \mathcal F_{u_{n_{a,k-1}}}$ for $1 \le k \le L_a$.
- **Monotonicity:** $l_{n_{a,0}} < u_{n_{a,0}} < u_{n_{a,1}} < \dots < u_{n_{a, L_a - 1}}$, so $\mathcal G_{a,0} \subseteq \mathcal G_{a,1} \subseteq \dots \subseteq \mathcal G_{a, L_a}$.
- **Adaptedness:** $W_{n_{a,k}}(y)$ is $\mathcal F_{u_{n_{a,k}}} = \mathcal G_{a, k+1}$-measurable for every $0 \le k < L_a$.
- **Martingale difference at $k = 0$ and $k \ge 1$:** At $k = 0$, $\mathbb E[W_{n_{a,0}}(y) \mid \mathcal G_{a,0}] = \mathbb E[W_{n_{a,0}}(y) \mid \mathcal F_{l_{n_{a,0}}}] = 0$. For $k \ge 1$, $u_{n_{a,k-1}} = u_{n_{a,k} - 3K} = l_{n_{a,k}}$, so $\mathcal G_{a,k} = \mathcal F_{l_{n_{a,k}}}$ and $\mathbb E[W_{n_{a,k}}(y) \mid \mathcal G_{a,k}] = 0$.
- **Shared histories:** Within one progression $a$, $W_{n_{a,k}}(y)$ depends on early choices $\xi_{\le l_{n_{a,k}}}$ shared with $W_{n_{a,0}}, \dots, W_{n_{a,k-1}}$, so the increments are **not independent**; Azuma–Hoeffding requires only the martingale difference property. Across distinct $a \ne a'$, the $3K$ progressions share the same underlying $\xi_m$, so they are **not independent**; the union bound over $a \in \{0, \dots, 3K-1\}$ uses only finite subadditivity of $\Pr$. (By contrast, if spacing is shortened to $d < 3K$, then $u_{n_k - d} > l_{n_k}$, so $\mathcal F_{u_{n_k - d}}$ reveals variables in $(l_{n_k}, u_{n_k - d}]$ and $\mathbb E[W_{n_k} \mid \mathcal F_{u_{n_k - d}}] \ne 0$ whenever a non-resonant odd index lies in $(l_{n_k}, u_{n_k - d}]$, confirmed in check [4].)

### 5.2 Independent concentration and covering bounds

For every $t \in [N, 3N]$, $[N, t) \cap (N + a + 3K\mathbb N) = \{n_{a,0}, \dots, n_{a, m_a(t)-1}\}$ is an **initial prefix** ($0 \le m_a(t) \le L_a$) of progression $a$. Thus $\max_{N \le t \le 3N} \lvert \sum_{N \le n < t} W_n(y)\rvert > \varepsilon N$ implies that for some $a \in \{0, \dots, 3K - 1\}$ and some $1 \le m \le L_a$, $\lvert \sum_{k=0}^{m-1} W_{n_{a,k}}(y)\rvert > \frac{\varepsilon N}{3K}$, hence either $\lvert \mathrm{Re}(\dots)\rvert > \lambda$ or $\lvert \mathrm{Im}(\dots)\rvert > \lambda$ with $\lambda := \frac{\varepsilon N}{3\sqrt{2}\, K}$.

We record two self-contained elementary bounds (valid for **all $r \ge 2$**, all $y \in \mathbb R$, all $h \ne 0$, all $\varepsilon > 0$):
1. **Conditional-range Hoeffding + Ville's supermartingale maximal inequality (sharper):** Conditional on $\mathcal G_{a,k}$, $\mu_k = \mathrm{Re}\,\mathbb E[Z_{n_{a,k}}(y) \mid \mathcal G_{a,k}]$ is fixed and $\mathrm{Re}\, Z_{n_{a,k}}(y) \in [-1, 1]$, so $U_{a,k} = \mathrm{Re}\, W_{n_{a,k}}(y)$ has conditional mean $0$ and lies in $[-1 - \mu_k, 1 - \mu_k]$ of **width $2$**. By Hoeffding's lemma (e.g. Hoeffding, *J. Amer. Statist. Assoc.* 58 (1963), 13–30, Lemma 1; MIT 18.657 Fall 2015 Lecture 3, Lemma 4 & Thm. 5), $\mathbb E[e^{s U_{a,k}} \mid \mathcal G_{a,k}] \le e^{s^2 / 2}$ for all $s \in \mathbb R$. Thus $M_m^{(s)} := \exp(s \sum_{k=0}^{m-1} U_{a,k} - \frac{1}{2} m s^2)$ is a nonnegative supermartingale with $M_0^{(s)} = 1$. By Ville's maximal inequality ($\Pr(\max_{1 \le m \le L_a} M_m^{(s)} \ge e^{s\lambda - L_a s^2 / 2}) \le e^{-s\lambda + L_a s^2 / 2}$) at $s = \lambda / L_a$, using $L_a \le N/K$:
   $$
   \Pr\!\left(\max_{1 \le m \le L_a} \left\lvert \sum_{k=0}^{m-1} U_{a,k} \right\rvert \ge \lambda\right) \le 2 \exp\!\left(-\frac{\lambda^2}{2 L_a}\right) \le 2 \exp\!\left(-\frac{\varepsilon^2 N}{36 K}\right).
   $$
   Taking a union bound over Re/Im ($\times 2$) and $3K$ progressions ($\times 3K$) gives
   $$
   \Pr\!\left(\max_{N \le t \le 3N} \left\lvert \sum_{N \le n < t} W_n(y) \right\rvert > \varepsilon N\right) \le 12 K \exp\!\left(-\frac{\varepsilon^2 N}{36 K}\right).
   $$
2. **Symmetric Azuma ($\lvert U_{a,k}\rvert \le 2$) + direct union over all $\sum_a L_a = 2N$ progression prefixes (no maximal inequality needed):** Using $\lvert U_{a,k}\rvert \le 2$ gives $\Pr(\lvert \sum_{k=0}^{m-1} U_{a,k}\rvert \ge \lambda) \le 2 \exp(-\frac{\lambda^2}{8 m}) \le 2 \exp(-\frac{\varepsilon^2 N}{144 K})$ for each fixed $(a, m)$. Since there are $\sum_{a=0}^{3K-1} L_a = 2N$ pairs $(a, m)$ in total ($\times 2$ for Re/Im),
   $$
   \Pr\!\left(\max_{N \le t \le 3N} \left\lvert \sum_{N \le n < t} W_n(y) \right\rvert > \varepsilon N\right) \le 8 N \exp\!\left(-\frac{\varepsilon^2 N}{144 K}\right) \le 8 N K \exp\!\left(-\frac{\varepsilon^2 N}{144 K}\right).
   $$
   *(Tightness check:* Using the true progression length $L_a \le N/K$ rather than $2N$ is **load-bearing**: replacing $L_a$ by $2N$ would degrade the exponent to $-c_2 \varepsilon^2 N / K^2$, and under A1's square-root cap $K_r \le \sqrt{3^r / (H_r + r + 1)}$ the ratio $K_r^2 H_r / N$ can stay $\Theta(1)$, which would fail to beat $H_r$ when $c_2 \varepsilon^2 < 1$!)*

### 5.3 Net union bound, summability, compact extension, and all-prefix passage

Let $F_r \subseteq C$ be the deterministic minimal internal $3^{-4N}$-net ($\lvert F_r\rvert = \exp(H_r)$), and let $\Omega_{r,h,\varepsilon}$ be the event that $\max_{N \le t \le 3N} \lvert \sum_{n=N}^{t-1} W_n(y_0)\rvert \le \varepsilon N$ holds for **all** $y_0 \in F_r$.
- **Summability in $r$:** By (1) above, $\Pr(\Omega_{r,h,\varepsilon}^c) \le 12 \exp\bigl(H_r + \ln K_r - \frac{\varepsilon^2 N}{36 K_r}\bigr)$. Since $\frac{K_r(H_r + \ln K_r)}{N} \le \frac{K_r(H_r + \ln N + 1)}{N} \to 0$ (§2.2), for all $r \ge r_0(h,\varepsilon) \ge 12$ we have $H_r + \ln K_r \le \frac{\varepsilon^2 N}{72 K_r}$, and since $K_r \le r/4 \implies \frac{N}{K_r} \ge \frac{4 \cdot 3^r}{r}$,
  $$
  \Pr(\Omega_{r,h,\varepsilon}^c) \le 12 \exp\!\left(-\frac{\varepsilon^2 N}{72 K_r}\right) \le 12 \exp\!\left(-\frac{\varepsilon^2 3^r}{18 r}\right),
  $$
  which is summable over $r$. By First Borel–Cantelli (requiring no independence across shells), $\Pr(\Omega_{h,\varepsilon}) = 1$ where $\Omega_{h,\varepsilon} := \liminf_{r \to \infty} \Omega_{r,h,\varepsilon}$.
- **Four-piece shell ledger and net-to-compact extension:** Write $E_n(y) := e(h 3^n (y - U(D)))$. For **any** $y \in C$, pick $y_0 \in F_r$ with $\lvert y - y_0\rvert \le 3^{-4N}$. Notice $U(D)$ cancels in $E_n(y) - E_n(y_0)$, so $\sum_{n=N}^{t-1} \lvert E_n(y) - E_n(y_0)\rvert \le 2\pi \lvert h\rvert \cdot 3^{-4N} \sum_{n=N}^{3N-1} 3^n < \pi \lvert h\rvert 3^{3N} \cdot 3^{-4N} = \pi \lvert h\rvert 3^{-N}$. Combining all four pieces on $\Omega_{r,h,\varepsilon}$ ($r \ge 12$, $t \in [N, 3N]$):
  $$
  \sup_{y \in C} \max_{N \le t \le 3N} \left\lvert \sum_{n=N}^{t-1} E_n(y) \right\rvert \le \underbrace{\pi \lvert h\rvert 3^{-N}}_{\text{(I) net}} + \underbrace{8\pi \lvert h\rvert N 3^{-K_r}}_{\text{(II) A2 tail}} + \underbrace{\varepsilon N}_{\text{(III) martingale}} + \underbrace{C_h N K_r^{-1/4}}_{\text{(IV) A3 bias}} \le 2 \varepsilon N
  $$
  for all $r \ge r_*(\omega, h, \varepsilon) := \max(R_{h,\varepsilon}(\omega), r_1(h,\varepsilon))$, where $r_*$ is **independent of $y \in C$ and $t$**.
- **All-prefix passage on one probability-one event:** Intersect $\Omega_{\mathrm{good}} := \{\lvert D\rvert = \infty\} \cap \{d_D(X)/X \to 0\} \cap \bigcap_{h \in \mathbb Z \setminus \{0\}} \bigcap_{\varepsilon \in \mathbb Q_{>0}} \Omega_{h,\varepsilon}$; countability gives $\Pr(\Omega_{\mathrm{good}}) = 1$. For $\omega \in \Omega_{\mathrm{good}}$, fixed $h \ne 0$, fixed $\varepsilon \in \mathbb Q_{>0}$, and any integer $M \ge 3^{r_*}$, choose $R \ge r_*$ with $3^R \le M < 3^{R+1}$ and split $[0, M) = [0, 3^{r_*}) \sqcup \bigsqcup_{r=r_*}^{R-1} [3^r, 3^{r+1}) \sqcup [3^R, M)$:
  $$
  \sup_{y \in C} \left\lvert \frac{1}{M}\sum_{n=0}^{M-1} E_n(y) \right\rvert \le \frac{3^{r_*}}{M} + \frac{1}{M}\sum_{r=r_*}^{R-1} 2\varepsilon \cdot 3^r + \frac{2\varepsilon \cdot 3^R}{M} < \frac{3^{r_*}}{M} + \varepsilon + 2\varepsilon = \frac{3^{r_*}}{M} + 3\varepsilon.
  $$
  Letting $M \to \infty$ and $\varepsilon \downarrow 0$ in $\mathbb Q_{>0}$ establishes the uniform Weyl limit for every $h \ne 0$ on $\Omega_{\mathrm{good}}$. $\square$

---

## 6. Reconstruction of A5: Controls, Sharp Positive-Dimension Counterexample, Hail Checks, and Wave 2 Checklist

### 6.1 Quantitative relation and controls (handoff to Package B)

**Sufficient relation:** Any nondecreasing integer sequence $K_r \ge 3$ with $K_r \to \infty$, $K_r \le r/4$ eventually, and $K_r (H_r + \ln N)/N \to 0$ (with $p_m = \frac{\ln K_s}{K_s}$ on $[3^s, 3^{s+1})$) yields a common infinite selector $D$ serving all of $C$ uniformly in base $3$ (and $3^q$) with a.s. all-prefix count $d_D(X) = (1 + o(1)) \sum_{3 \le m \le X\text{ odd}} p_m$. Because $K_r \le r/4$ is required by A3's $3^{2K}/N \to 0$ estimates, **this method always gives density zero ($o(X)$) when $\overline{\dim}_B(C) = 0$, and never gives the $\log^* X$ budget** (its sparsest possible output is $d_D(X) = (2\ln 3 + o(1)) \frac{X \ln\ln X}{\ln X}$).

| Control set $C$ | Minimal $3^{-4N}$-net entropy $H_r$ ($N = 3^r$) | Resulting $K_r$ (large $r$) | Almost-sure all-prefix count $d_D(X)$ | Implications & Boundaries |
| --- | --- | --- | --- | --- |
| Singleton $\{0\}$ (or finite $C$) | $H_r = 0$ (for $\{0\}$) or $O(1)$ | $\lfloor r/4 \rfloor$ | $(2\ln 3 + o(1)) \frac{X \ln\ln X}{\ln X}$ | Works, but far denser than LS-12 ($\log^* X$) due to A3's cap $K_r \le r/4$. |
| LS-23 B1 log-star image $U(\mathcal A)$ | $H_r \le L(4N)\ln(4N+1) = O(r \log^* r)$ | $\lfloor r/4 \rfloor$ | $(2\ln 3 + o(1)) \frac{X \ln\ln X}{\ln X}$ | Serves all of $U(\mathcal A)$ uniformly; escapes LS-23 because $d_D(X) \gg \log^* X$. |
| LS-23 B1 general budget image $C_\beta$ ($\beta(X) = o(X)$) | $H_r \le k_r(1 + \ln\frac{4N}{k_r}) = o(N)$, $k_r = \min(4N, \beta(4N))$ | $\lfloor \inf_{s \ge r} \min(s/4, \sqrt{\frac{3^s}{H_s+s+1}}) \rfloor \to \infty$ | $o_C(X)$, automatically $\gg \beta(X)$ | Consistent with LS-23 Prop. 2.2 on every sublinear $\beta$. |
| LS-23 B2 rapid-decay set $C_\gamma$ | $H_r \le \lceil 2\sqrt{N}\rceil \ln 2 = O(3^{r/2})$ | $\lfloor r/4 \rfloor$ (since $3^{s/4} \gg s/4$) | $(2\ln 3 + o(1)) \frac{X \ln\ln X}{\ln X}$ | **Resolves Phase 79's open existence question for $C_\gamma$** at zero density; leaves gap vs LS-23's $\Omega(\log\log X)$ lower bound. |
| LS-22 residual grouped image $\Psi$ | $H_r \le K_\Psi(4N)\ln 2 \le (2\ln 2 + o(1))\frac{N}{\log^* N}$ ([Phase 78 Thm. 6.1(3) & Prop. 6.2](../../notes/phase78/Partitions/README.md#L224-L256)) | $\Theta(\sqrt{\log^* N})$ | $O\!\left(\frac{X \log \log^* X}{\sqrt{\log^* X}}\right) = o(X)$ | **Establishes a common zero-density selector for $\Psi$** (all oscillating unions), but does **not** supply $\log^* X$ cost or disjointness from $\Psi$'s groups (does not settle $\mathcal T$). |

### 6.2 Sharp positive-dimension counterexample: $\overline{\dim}_B(C) = 0$ cannot be relaxed (*Paper proof*)

**Proposition (Sharpness of $\overline{\dim}_B(C) = 0$).** *For every $\alpha > 0$, there exists a nonempty compact set $C \subset \mathbb R$ with $0 < \underline{\dim}_B(C) \le \overline{\dim}_B(C) \le \alpha$ such that **no** zero-density set $D \subseteq \mathcal O$ ($d_D(X) = o(X)$) makes $y - U(D)$ normal in base $3$ for all $y \in C$.*

*Proof.* Choose $\varepsilon_0 \in (0, 1/2)$ with $\frac{\varepsilon_0(1 + \ln(1/\varepsilon_0))}{\ln 3} \le \alpha$. Define $\mathcal A_{\varepsilon_0} := \{E \subseteq \mathcal O \setminus \{1\} : \forall X \ge 1,\ d_E(X) \le \lfloor \varepsilon_0 X \rfloor\}$ and $C := U(\mathcal A_{\varepsilon_0})$. As in Phase 79 Theorem 2.1, $\mathcal A_{\varepsilon_0}$ is closed in $\{0,1\}^{\mathcal O \setminus \{1\}}$ and $U$ is continuous, so $C$ is nonempty and compact, and the binomial covering bound of Phase 79 Prop. 2.2 gives $\overline{\dim}_B(C) \le \frac{\varepsilon_0(1 + \ln(1/\varepsilon_0))}{\ln 3} \le \alpha$. Conversely, let $q := \lceil 2/\varepsilon_0 \rceil$; every subset $E \subseteq \{2qj + 1 : j \ge 1\}$ satisfies $d_E(X) = 0$ for $X < 2q + 1$ and $d_E(X) \le \lfloor \frac{X-1}{2q}\rfloor \le \lfloor \varepsilon_0 X \rfloor$ for $X \ge 2q + 1$ (since $\varepsilon_0(2qj + 1) > 4j \ge j$), so all $2^{\lfloor (N-11)/(2q)\rfloor}$ subsets of $\{2qj + 1\} \cap [3, N - 10]$ belong to $\mathcal A_{\varepsilon_0}$ and have $U$-values pairwise separated by $\ge \frac{7}{8} a_{N-10} > 2 \cdot 3^{-N}$, giving $\underline{\dim}_B(C) \ge \frac{\ln 2}{2 q \ln 3} > 0$. Finally, let $D \subseteq \mathcal O$ satisfy $d_D(X)/X \to 0$. Choose $X_0 \ge 2/\varepsilon_0$ such that $d_D(X) \le \frac{\varepsilon_0}{2} X \le \lfloor \varepsilon_0 X \rfloor$ for all $X > X_0$, and set $E := D \cap (X_0, \infty) \subseteq \mathcal O \setminus \{1\}$. Then $d_E(X) = 0 \le \lfloor \varepsilon_0 X \rfloor$ for $1 \le X \le X_0$ and $d_E(X) \le d_D(X) \le \lfloor \varepsilon_0 X \rfloor$ for $X > X_0$, so $E \in \mathcal A_{\varepsilon_0}$ and $y := U(E) \in C$. However, $y - U(D) = -\sum_{m \in D,\, m \le X_0} a_m \in \mathbb Q$ is rational, hence has an eventually periodic base-$3$ expansion and is not normal in base $3$. $\square$

### 6.3 Independent exact Python replay on Hail (`/tmp`, cleaned up)

Executed over SSH on `Hail` (`Linux Hail 7.0.0-43-generic x86_64`, `Python 3.14.4`) via temporary script `/tmp/phase80_a_indep_$$.py` under both `python3 -I -B` and `python3 -I -B -O` (both exit `0`, **8,338 explicit checks passed**, `/tmp` verified clean afterwards):
1. **Certified rational logarithm & Bernoulli intervals (`Fraction`):** Certified $\frac{\ln 2}{2} = 0.34657359\dots < \frac{\ln 3}{3} = 0.36620410\dots < \frac{1}{2}$, strict decrease of $\frac{\ln k}{k}$ for $3 \le k \le 120$, and $2(1 - \frac{\ln k}{k}) \ge 1$ for $3 \le k \le 120$.
2. **Exact integer `isqrt` schedule vs. IEEE-754 float64 absorption bug:** Verified $K_r$ on singleton and spike schedules ($H_{15k} = 3^{15k}/k^2$) and confirmed the between-shell count jump ($K_{39} = 3 \to K_{40} = 10$ gives $(p_{39}/3)/p_{40} = 0.5301$). Demonstrated that at $s = 60$ ($H_{60} = 3^{60}/16$), **naive `float64` rounds `H_60 + 61.0` to `3^60 / 16` and falsely outputs $\lfloor q_{60}\rfloor = 4$ instead of the exact value $3$**.
3. **Cut indices, shell crossings, parity & exact rational tails:** Witnessed $r = 1$ failure ($l_3 = -4$, odds $\{-3,-1,1\}$); exhaustively verified for $r \in \{2,3,4,5\}$ and all $n \in [3^r, 3^{r+1})$ that $l_n \ge 1$, odd count $= K$, $m \in [3^{r-1}, 3^{r+1})$, $j \bmod 2 = (n - r + 1) \bmod 2$, and exact rational tails $< \frac{3^{r-K}}{u_n+1} \le 2 \cdot 3^{-K}$ at $r = 2, 16$.
4. **Exact $2^{13} = 8,192$-atom product-space enumeration on shell $r = 2$ ($N = 9, K = 3, 3K = 9$):** Over all $8,192$ states of $\{3, 5, \dots, 27\}$, verified $\lvert \mathbb E[Z_n(y) \mid \mathcal F_{l_n}]\rvert$ is constant across atoms and $\le \exp(-p \sum \sin^2)$, verified $\max \lvert \mathbb E[W_{n_0} \mid \mathcal F_{l_{n_0}}]\rvert$ and $\max \lvert \mathbb E[W_{n_1} \mid \mathcal F_{u_{n_0}}]\rvert \le 1.46 \times 10^{-14}$ across all $9$ progressions, and verified the **shortened-spacing negative control** $d = 6 < 9$: at $n_0 = 11 \to n_1' = 17$ (overlap $(9,12]$ hits $m = 11$), $\max \lvert \mathbb E[W_{17} \mid \mathcal F_{u_{11}}]\rvert = 0.282785 > 0$ (whereas at $n_0 = 9 \to n_1' = 15$, overlap $(7,10]$ hits only $m = 9 = 3^2$, a power-of-$3$ resonance where $\theta_9 = 162 \in \mathbb Z$ makes $Z_{15}$ independent of $\xi_9$).
5. **Discrete parity meshes & sharp positive-dimension fixture:** Verified both odd and even $n$ meshes satisfy $\sum \lvert F_\eta(N/n)\rvert^2 \le \frac{9}{2}NK + 6\pi\lvert h\rvert K 3^{2K}$ for $r \in \{5,6,7\}, K \in \{3,4\}, h \in \{1,2\}, \eta \in \{0,1\}$ (with normalized value $\approx 0.97\text{–}1.00$), and verified all $32$ subsets of $\{17,33,49,65,81\}$ in $C_{1/4}$ satisfy $d_E(X) \le \lfloor X/4 \rfloor$ on $[1,100]$ with exact minimum $U$-gap $\frac{2}{81 \cdot 3^{81}} = 2 \cdot 3^{-85}$.

### 6.4 Ten Specific Traps and Checks for the Wave 2 Referee of Package A

1. **Shell $r = 1$ & $r < 12$ cutoff:** Reject any unqualified claim that $l_n \ge 1$ or $m \ge 3$ holds at $r = 1$ ($l_3 = -4$, $(l_3,2]$ contains $1$ with $\xi_1 = 0$), or that $K_r \le r/4$ holds for $1 \le r \le 11$ ($K_r = 3 > r/4$). The proof must restrict shell bounds to $r \ge 12$ (or $r \ge r_0 \ge 12$).
2. **Logarithm base and $K_s \ge 3$ floor:** Check that $p_m = \frac{\ln K_s}{K_s}$ uses natural $\ln$ (not $\log_2$, where $\frac{\log_2 3}{3} > \frac{1}{2}$) and enforces $K_s \ge 3$ for all $s \ge 1$ (not $K_s \ge 2$, where $\frac{\ln 2}{2} < \frac{\ln 3}{3}$ breaks $p_m \ge p$ across $K_{r-1} = 2 \to K_r = 3$).
3. **Bottom shell-crossing proof ($m \ge 3^{r-1}$):** At $n = N = 3^r$, every retained $m = N - r - j$ lies strictly below $N$; verify the builder proves $m \ge 3^{r-1}$ so $m$ cannot cross two shells back into $s \le r - 2$ or hit $m = 1$.
4. **Tail truncation uses $\frac{1}{u_n+1}$, NOT Phase 75 Lemma 1:** Check that $3^n \sum_{m > u_n} a_m$ keeps $\frac{1}{m} \le \frac{1}{u_n+1} \asymp N^{-1}$ to cancel $3^{n - u_n} = N \cdot 3^{-K}$; citing $\sum_{m > u_n} a_m \le 3^{-u_n}$ gives $3^{r-K} \to \infty$.
5. **Parity flip $\eta = (n - r + 1) \bmod 2$ when $r$ is odd:** Check that the builder does not hardcode "odd $n \implies \eta = 0$, even $n \implies \eta = 1$" without accounting for $r \bmod 2$, and bounds **both** even and odd $n$ meshes in $[N, 3N)$.
6. **Algebra trap $\exp(-c p K_r) = K_r^{-c} \gg 1/K_r$:** Since $p K_r = \ln K_r$ and $c \le 1/4 < 1$ under A2's bound, $N \exp(-c p K_r) = N K_r^{-c}$ decays **slower** than $N/K_r$ and is **not summable in $r$**. Flag any step that drops $N \exp(-c p K_r)$ into $O(N/K_r)$ or tries to apply Borel–Cantelli to Piece (IV).
7. **Progression-length scaling $L_a \le \lceil 2N/(3K)\rceil$ & partial sums:** Verify Azuma–Hoeffding is applied to **all partial sums** $\max_{N \le t \le 3N}$ (needed for the final incomplete shell $[3^R, M)$) with per-progression length $O(N/K)$, not $2N$ (which loses a factor of $K$ in the exponent and fails A1's $\sqrt{3^s/(H_s+s+1)}$ schedule for small $\varepsilon$).
8. **First step of each progression ($\mathcal G_0 = \mathcal F_{l_{n_0}}$):** Check that $k = 0$ conditions on $\mathcal F_{l_{n_0}}$ (not an undefined $u_{n_{-1}}$) and that no false independence is claimed along a progression or between the $3K$ progressions.
9. **All-prefix selector density & between-shell jumps:** Check that $d_D(X)/X \to 0$ a.s. is proved across all prefixes $X$ (not just $\mathbb E[d_D(X)] = o(X)$ or $X = 3^r$), and that any quantitative handoff to B does not write $d_D(X) = O(X \frac{\ln K_r}{K_r})$ on $[3^r, 3^{r+1})$ without accounting for earlier shells when $K_r$ jumps.
10. **IEEE-754 float64 trap in any builder checker:** If the builder includes a Python checker computing $K_r$ for $s \ge 35$, verify it uses exact `Fraction` / `math.isqrt` rather than `float64` (which absorbs $+ s + 1$ into $H_s$ and miscomputes $\lfloor q_s \rfloor$ at integer boundaries such as $s = 60, H_{60} = 3^{60}/16$).
