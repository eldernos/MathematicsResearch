# Phase 80 · Wave 3 · Independent Third-Provider Recheck of Package A (All Bases, Effectivity, and R1–R6)

*Independent Wave 3 adversarial recheck of [notes/phase80/Selector/README.md](../../notes/phase80/Selector/README.md) (with [checker.py](../../notes/phase80/Selector/checker.py), [inputs.json](../../notes/phase80/Selector/inputs.json), and [expected_output.txt](../../notes/phase80/Selector/expected_output.txt)) at reviewed commit `c0492eaca4b0458a0767269d967702316f97784e`, evaluated against [reviews/phase80/A-independent.md](A-independent.md) and [reviews/phase80/A-review.md](A-review.md). Cross-model review is not independent human peer review. Mathematical derivations below carry the evidence label **Paper proof** (relying on the **Kernel-verified** pointwise Weyl-to-normality implication [`NormalityChecker.normal_of_fourier`](../../NormalityChecker/Correlations.lean#L113) for word normality in every integer base $b \ge 2$); exact finite replays and numerical probes on Hail are **Finite certificates** or finite measurements of their finite assertions only and never certify an infinite limit or an almost-sure event.*

---

## 0. Executive Verdicts

| Audited Component | Verdict | Evidence Label | Summary of Independent Recheck |
|---|---|---|---|
| **1. All-integer-bases $b \ge 2$ moving-window extension** (`README.md`, lines 294–391) | **PASS** | Paper proof (Lean-supported paper proof for word normality via `normal_of_fourier`, which accepts any `2 ≤ b`) | Every inequality, floor step, exact modulo-$2$ sawtooth identity, stationary-point integral bound, discontinuous total-variation mesh bound, and $8K$-spaced martingale step holds without gap for all integers $b \ge 2$ (including $b = 2, 5, 6, 10, 100$) on the **same** $C$-dependent product law $\mathbb P_C$. |
| **2. Effectivity obstruction** (`README.md`, lines 510–517) | **PASS** | Paper proof | Set-theoretic enumeration $(D_i)_{i \ge 1}$ of all decidable subsets of eligible odd indices produces $C = \{0\} \cup \{y_i\}$ compact with $\overline{\dim}_B(C) = 0$ and $y_i - U(D_i) = -U_i(D_i) \in \mathbb Q$, defeating every computable selector in every integer base $b \ge 2$. |
| **3. Positive effective variant** (`README.md`, lines 519–574) | **PASS** | Paper proof | Omitting the tail infimum, dropping initial starts with $B - 2K < N$, testing **centered** sums $W_n(y_0)$ (avoiding growing-$\lvert h\rvert$ degradation in deterministic means), exact integer-power comparisons $3^N \le b^n < 3^{3N}$ and $3^{B+r} \le b^n < 3^{B+r+2}$, and $1/(4r)$ rational score approximation yield a decidable infinite zero-density selector under computable rational $3^{-4N}$-covers of log size $o(N)$. |
| **4. Wave 2 minor revisions R1–R6** (`A-review.md`, §10) | **PASS** | Paper proof | All six requested revisions (`R1`–`R6`) were applied cleanly and accurately in `notes/phase80/Selector/README.md` between `b306310b5a0c75c64a9c4f97035c5b5047d48d33` and `c0492eaca4b0458a0767269d967702316f97784e`, introducing no secondary defect. |

**Remaining mathematical defects:** **None.** Every attempted adversarial counterexample (hostile stationary points $A \ln 3 = 1/v_0$ paired with sawtooth resets landing at $v_0$ and on mesh points, overhanging end cells past $v = 3$, worst-case floor rounding in $B_{n+8K} - B_n$ at $b = 2$, large bases $b = 10, 100$ against the $3^{-4N}$-net, and oscillating non-monotone $K_r$ in the effective variant) was absorbed with explicit margin.

---

## 1. Line-by-Line Adversarial Audit of the All-Integer-Bases Moving-Window Extension

Recall why the *unmodified* ternary route in [A-independent.md](A-independent.md) (§1.3) failed for $b = 6$ and $b = 10$: keeping unscaled observation shells $n \in [N, 3N)$ makes $b^n \gg 3^{4N}$ for $b > 3$, while keeping a parity mesh in $n/N$ leaves $\{n \log_3 b\}$ oscillating wildly in the numerator of $\frac{2 h b^n}{m 3^m}$. Package A's moving-window proof modifies both the observation shells and the deterministic exponential-sum decomposition while leaving the $3^{-4N}$-net, the schedule $K_r$, and the Bernoulli product law $\mathbb P_C$ **completely unchanged**.

### 1.1 Rescaled shell, observation count, and $3^{-4N}$-net error for all $b \ge 2$

Fix an integer $b \ge 2$, $h \in \mathbb Z \setminus \{0\}$, and shell $r \ge r_1 \ge 12$ ($N = 3^r$, $3 \le K = K_r \le r/4$, $p = q_r = \frac{\ln K}{K}$). Set $\alpha = \log_3 b$ and $x = \alpha n$, and define the rescaled observation shell
$$
\mathcal S_r(b) := \{n \in \mathbb Z_{\ge 0} : N \le \alpha n < 3N\}.
$$

1. **Lower bound on $\alpha$ and shell count $\le 4N + 1$:** Since $b \ge 2 \implies b^2 \ge 4 > 3$ (indeed $2^8 = 256 > 243 = 3^5$), every integer base $b \ge 2$ satisfies
   $$
   \alpha = \log_3 b \ge \log_3 2 \approx 0.63092975 > \frac{5}{8} > \frac{1}{2}.
   $$
   If $\mathcal S_r(b)$ is nonempty with extremal indices $n_{\min} \le n_{\max}$, then $\alpha(n_{\max} - n_{\min}) < 2N$, so $n_{\max} - n_{\min} < \frac{2N}{\alpha} \le \frac{2}{\log_3 2} N \approx 3.169925 N < 4N$. Thus $\#\mathcal S_r(b) = n_{\max} - n_{\min} + 1 \le \lfloor 2N/\alpha \rfloor + 1 \le 4N < 4N + 1$ for **every** $r \ge 1$ and **every** $b \ge 2$ (and $0 \le 4N + 1$ if an early shell is empty when $\alpha > 3N$). Specifically, $\frac{2}{\alpha}$ equals $\approx 3.170$ ($b=2$), $1.365$ ($b=5$), $1.226$ ($b=6$), $0.954$ ($b=10$), and $0.477$ ($b=100$).
2. **Net comparison error across $b = 2, 5, 6, 10, 100$:** For every $n \in \mathcal S_r(b)$, $x = n \log_3 b < 3N$ implies
   $$
   b^n = 3^{\alpha n} = 3^x < 3^{3N}.
   $$
   Comparing any $y \in C$ with its closest point $y_0$ in the deterministic $3^{-4N}$-net ($\lvert y - y_0\rvert \le 3^{-4N}$) cancels $U(D)$ and costs per observation
   $$
   \bigl\lvert e(h b^n (y - U(D))) - e(h b^n (y_0 - U(D))) \bigr\rvert \le 2\pi \lvert h\rvert b^n \lvert y - y_0\rvert < 2\pi \lvert h\rvert 3^{3N} \cdot 3^{-4N} = 2\pi \lvert h\rvert 3^{-N}.
   $$
   Summing over any shell prefix ($\le 4N + 1$ terms; in fact $\sum_{n \in \mathcal S_r(b)} b^n < 3^{3N} \sum_{j \ge 0} b^{-j} \le 2 \cdot 3^{3N}$) gives total shell net error $\le 4\pi \lvert h\rvert 3^{-N} \le 2\pi \lvert h\rvert (4N + 1) 3^{-N} = o_h(1)$, without refining the net to $b^{-4N}$.

### 1.2 Even center $B$, cuts $B - 2K$ and $B + K$, scaled tail, parity elimination, and denominator replacement

For each $n \in \mathcal S_r(b)$ ($x = \alpha n \in [N, 3N)$, $v = x/N \in [1, 3)$), set
$$
B = 2\left\lfloor \frac{x - r}{2} \right\rfloor \in 2\mathbb Z, \qquad \theta = x - r - B \in [0, 2), \qquad l_n = B - 2K, \qquad u_n = B + K.
$$

1. **Exact cut bounds and shell crossings:** Because $x \ge N \in \mathbb Z$, $\lfloor (x - r)/2 \rfloor \ge \lfloor (N - r)/2 \rfloor \ge \frac{N - r - 1}{2}$, so $B \ge N - r - 1$. For all $r \ge 3$ with $3 \le K \le \max(3, r/4)$ (and in particular all $r \ge r_1 \ge 12$ where $K \le r/4$),
   $$
   l_n = B - 2K \ge N - r - 1 - 2K \ge \frac{N}{2} > \frac{N}{3}, \qquad u_n = B + K \le x - r + K < 3N - (r - K) < 3N.
   $$
   Both bounds hold **uniformly for all $b \ge 2$**. Every fresh odd index $m \in (B - 2K, B + K]$ therefore lies in $(N/2, 3N) \subset [3^{r-1}, 3^{r+1})$, i.e., in shell $r - 1$ or shell $r$, so $p \le p_m \le \frac{\ln 3}{3} < \frac{1}{2}$ holds across all crossings.
2. **Scaled geometric tail $\le 18 \cdot 3^{-K}$:** Since $x - B = r + \theta$ with $\theta \in [0, 2)$ ($3^\theta < 9$) and $B + K + 1 > B - 2K \ge N/2$:
   $$
   b^n \sum_{\substack{m > B + K \\ m \in D}} \frac{2}{m 3^m} \le \frac{3^x}{B + K + 1} \sum_{m = B + K + 1}^\infty 2 \cdot 3^{-m} = \frac{3^{x - B - K}}{B + K + 1} = \frac{N \cdot 3^\theta \cdot 3^{-K}}{B + K + 1} < \frac{9 N \cdot 3^{-K}}{N/2} = 18 \cdot 3^{-K}.
   $$
   Thus $\lvert e(h b^n (y - U(D))) - Z_n(y)\rvert \le 36\pi \lvert h\rvert 3^{-K}$ per start, and $O_h(N 3^{-K}) = o_h(N)$ across the shell.
3. **Retained odd indices and elimination of parity alternation:** Because $B$ is **always even**, $m = B - j \in (B - 2K, B]$ is odd if and only if $j$ is odd, i.e., $j \in \{1, 3, \dots, 2K - 1\}$ ($j = 2i + 1$, $0 \le i \le K - 1$). This always selects **exact count $K$** odd integers, all with fixed parity $\eta = 1$, and phase arguments
   $$
   \frac{2 h b^n}{m 3^m} = \frac{2 h 3^{x - (B - j)}}{B - j} = \frac{2 h 3^{r + \theta + j}}{B - j}.
   $$
   By A2 ($2 p_m(1 - p_m) \ge p_m \ge p$ for $p_m \le \frac{\ln 3}{3} < \frac{1}{2}$), $\lvert A_n(y)\rvert \le \exp(-p S_n)$ where $S_n = \sum_{i=0}^{K-1} \sin^2\!\bigl(\pi \frac{2 h 3^{r + \theta + 2i + 1}}{B - (2i+1)}\bigr)$.
4. **Denominator replacement $B - j \to x$:** For $j = 2i + 1 \le 2K - 1$, $0 < x - (B - j) = r + \theta + j < r + 2K + 1 < r + 2K + 2$, while $x \ge N$ and $B - j > N/2$. Using $\lvert \frac{d}{dz}\sin^2(\pi z)\rvert \le \pi$, $3^r = N$, $3^\theta < 9$, and $9^K \le \sqrt{N}$ ($K \le r/4$):
   $$
   \left\lvert S_n - \sum_{i=0}^{K-1} \sin^2\!\left(\pi \frac{2 h 3^{r + \theta + 2i + 1}}{x}\right) \right\rvert < \sum_{i=0}^{K-1} \pi \cdot 2\lvert h\rvert (N \cdot 9 \cdot 3 \cdot 9^i) \frac{r + 2K + 2}{N(N/2)} < \frac{27\pi \lvert h\rvert (r + 2K + 2) 9^K}{2 N} = O_h\!\left(\frac{(r + 2K + 2) 9^K}{N}\right) = o(1).
   $$
   Since $\frac{2 h 3^{r + \theta + 2i + 1}}{x} = 2 h \cdot 3^1 \cdot 9^i \cdot \frac{3^\theta}{x/N} = 6 h \cdot 9^i \cdot \frac{3^\theta}{v}$, the model sum equals $\frac{K}{2} - \frac{1}{2} \Re F_1(3^\theta / v)$ with $F_1(t) = \sum_{i=0}^{K-1} e(6 h \cdot 9^i t)$.

### 1.3 Dirichlet approximation and exact modulo-$2$ sawtooth identity

Set $Q = \lfloor \sqrt{N} \rfloor \ge 1$. Partitioning $[0, 1)$ into $Q$ bins $[m/Q, (m+1)/Q)$ and placing the $Q + 1$ fractional parts $\{i \alpha / 2\}$ ($0 \le i \le Q$) into them produces $0 \le i_1 < i_2 \le Q$, $q = i_2 - i_1 \in \{1, \dots, Q\}$, and $a = \lfloor i_2 \alpha / 2 \rfloor - \lfloor i_1 \alpha / 2 \rfloor \in \mathbb Z$ with $\lvert \frac{q\alpha}{2} - a\rvert < \frac{1}{Q}$, hence $\lvert q\alpha - 2a\rvert \le \frac{2}{Q}$.

Fix a residue class $n = d + qk$ ($0 \le d < q$, $k \in \mathbb Z$). Then $v_k = \frac{\alpha(d + qk)}{N}$ has constant mesh step $\Delta = \frac{\alpha q}{N}$. With $c = \frac{2ad}{q} - r$ and $A = \bigl(\alpha - \frac{2a}{q}\bigr)\frac{N}{\alpha}$:
$$
c + A v_k = \frac{2ad}{q} - r + \left(1 - \frac{2a}{q\alpha}\right) x_n = \frac{2ad}{q} - r + x_n - \frac{2a(d + qk)}{q} = x_n - r - 2ak \equiv x_n - r \pmod 2
$$
**with zero error** because $2ak \in 2\mathbb Z$. Hence $\theta_n = (x_n - r) \bmod 2 \in [0, 2)$ equals $\theta(v_k) := (c + A v_k) \bmod 2 \in [0, 2)$ identically at every mesh point, and
$$
\Delta(1 + \lvert A\rvert) = \frac{\alpha q}{N} + \lvert q\alpha - 2a\rvert \le \frac{\alpha \sqrt{N}}{N} + \frac{2}{\lfloor \sqrt{N}\rfloor} \le \frac{\alpha + 4}{\sqrt{N}} = O_b(N^{-1/2}).
$$

### 1.4 Integral bound in both regimes and hostile stationary-point / reset test

On $v \in [1, 3]$, $\theta(v) \in [0, 2)$ gives $T(v) = 3^{\theta(v)}/v \in [1/3, 9)$. If $A = 0$ (e.g. $b = 3^t$), $\theta(v)$ is constant on a single piece $[1, 3]$. If $A \ne 0$, $L(v) = c + A v$ sweeps an interval of length $2\lvert A\rvert$, so $L(v)/2$ hits $\mathbb Z$ at **at most $\lfloor \lvert A\rvert \rfloor + 1$** reset points in $[1, 3]$, splitting $[1, 3]$ into $M \le \lfloor \lvert A\rvert \rfloor + 2 = O(1 + \lvert A\rvert)$ open smooth pieces $I_1, \dots, I_M$. On each $I_j$, $T'(v) = T(v) g(v)$ where $g(v) = A \ln 3 - \frac{1}{v}$ is **globally smooth on $[1, 3]$** (independent of $c$ and resets) with $g'(v) = \frac{1}{v^2} \ge \frac{1}{9}$. Also, because $F_1$ is $1$-periodic with distinct nonzero integer frequencies $6 h \cdot 9^i$ and $[1/3, 9] \subset [0, 9]$,
$$
\int_{1/3}^9 \lvert F_1(t)\rvert^2 \, dt \le \int_0^9 \lvert F_1(t)\rvert^2 \, dt = 9 \int_0^1 \lvert F_1(t)\rvert^2 \, dt = 9 K.
$$

- **Regime $\lvert A\rvert \ge 2$:** Since $2\ln 3 - 1 = \ln 9 - 1 \approx 1.1972 > 1$ and $1/v \le 1$, $\lvert g(v)\rvert \ge \lvert A\rvert \ln 3 - 1 \ge \lvert A\rvert / 2 > 0$ throughout $[1, 3]$. Thus $\lvert T'(v)\rvert = T(v)\lvert g(v)\rvert \ge \frac{\lvert A\rvert}{6}$ with constant sign on every smooth piece $I_j$, so $t = T(v)$ maps $I_j$ monotonically into $[1/3, 9]$ and $\int_{I_j} G(v)\,dv \le \frac{6}{\lvert A\rvert} \cdot 9K = \frac{54K}{\lvert A\rvert}$. Across $M \le \lfloor \lvert A\rvert \rfloor + 2 \le 2\lvert A\rvert$ pieces, $\int_1^3 G(v)\,dv \le 108 K = O(K)$ **uniformly in $c$**.
- **Regime $\lvert A\rvert < 2$ (including hostile stationary point + reset inside stationary zone):** Consider a worst-case pair $(A, c)$ where $A \in [\frac{1}{3\ln 3}, \frac{1}{\ln 3}]$ (e.g. $A = \frac{1}{2\ln 3} \approx 0.4551$, forcing $g(2) = 0$) **and** $c$ places a sawtooth reset $c + A v_* \in 2\mathbb Z$ inside or right at the stationary point $v_* = 2$.
  1. Because $g'(v) \ge 1/9$ globally on $[1, 3]$, the stationary zone $E := \{v \in [1, 3] : \lvert g(v)\rvert < K^{-1/2}\}$ is a **single subinterval** of $[1, 3]$ of length at most $\frac{2 K^{-1/2}}{1/9} = 18 K^{-1/2}$ by the Mean Value Theorem. Bounding $G(v) \le K^2$ pointwise on $E$ requires **no continuity or smoothness of $T$ on $E$**, so even a reset landing inside $E$ leaves $\int_E G(v)\,dv \le 18 K^{-1/2} \cdot K^2 = 18 K^{3/2}$.
  2. Since $E$ is a single interval and $\lvert A\rvert < 2 \implies M \le \lfloor \lvert A\rvert \rfloor + 2 \le 3$ smooth pieces, removing $E$ splits at most one smooth piece into two parts, leaving **at most $M + 1 \le 4$ open smooth intervals** $U_1, \dots, U_L \subseteq [1, 3] \setminus E$. On each $U_\ell$, $T$ is smooth, $g$ cannot change sign (as $\lvert g\rvert \ge K^{-1/2} > 0$), and $\lvert T'(v)\rvert = T(v)\lvert g(v)\rvert \ge \frac{1}{3} K^{-1/2}$. Changing variables $t = T(v)$ on each $U_\ell$ yields $\int_{U_\ell} G(v)\,dv \le 3 K^{1/2} \cdot 9K = 27 K^{3/2}$.
  3. Summing gives $\int_1^3 G(v)\,dv \le 18 K^{3/2} + 4 \cdot 27 K^{3/2} = 126 K^{3/2} = O(K^{3/2})$ **uniformly in $c \in \mathbb R$ and $\lvert A\rvert < 2$**.

### 1.5 Discrete sum, discontinuous total variation, overhanging end cell, and bias

1. **Total variation on $[1, 3]$:** On each smooth piece, $\lvert F_1\rvert \le K$, $\lvert F_1'(t)\rvert \le \sum_{i=0}^{K-1} 12\pi \lvert h\rvert 9^i < \frac{3\pi}{2}\lvert h\rvert 9^K$, and $\lvert T'(v)\rvert \le 9(\lvert A\rvert \ln 3 + 1) \le (9\ln 3)(1 + \lvert A\rvert)$, giving
   $$
   \lvert G'(v)\rvert \le 2 \lvert F_1\rvert \cdot \lvert F_1'\rvert \cdot \lvert T'\rvert \le (27\pi \ln 3)\lvert h\rvert K 9^K (1 + \lvert A\rvert) = O_h\bigl((1 + \lvert A\rvert) K 9^K\bigr).
   $$
   At each of the $\le \lfloor \lvert A\rvert \rfloor + 1$ reset points $v_* \in [1, 3]$, even if a partition point or mesh sample lands **exactly** at $v_*$, $0 \le G \le K^2$ forces $\lvert G(v_*) - G(v_*^-)\rvert + \lvert G(v_*^+) - G(v_*)\rvert \le K^2 + K^2 = 2K^2$. Hence $\mathrm{Var}_{[1,3]}(G) \le \sum_j \int_{I_j} \lvert G'\rvert + 2(\lfloor \lvert A\rvert \rfloor + 1)K^2 = O_h((1 + \lvert A\rvert) K 9^K)$.
2. **Exact boundary and overhanging last-cell check ($3\Delta K^2$):** Let $w_0 < w_1 < \dots < w_{L-1}$ ($w_\ell = w_0 + \ell\Delta$) be the mesh points of residue $d \bmod q$ in $[1, 3)$. (If $\Delta \le 2$, then $L \ge 1$, $w_0 \in [1, 1 + \Delta)$, and $w_{L-1} \in [3 - \Delta, 3)$ so $C_{L-1} = [w_{L-1}, w_{L-1} + \Delta]$ extends past $v = 3$; even if $\Delta > 2$ for a huge $b$ at small $r$, $L \in \{0, 1\}$ and $\lvert \Delta \sum_{\ell < L} G(w_\ell) - \int_1^3 G\rvert \le \max(\Delta K^2, 2K^2) \le \Delta K^2 < 3\Delta K^2$.) Splitting $[1, 3] = [1, w_0] \cup \bigcup_{\ell=0}^{L-2} [w_\ell, w_{\ell+1}] \cup [w_{L-1}, 3]$ and using exact additivity of total variation across adjacent closed cells $[w_\ell, w_{\ell+1}] \subset [1, 3]$:
   $$
   \left\lvert \Delta \sum_{\ell=0}^{L-1} G(w_\ell) - \int_1^3 G(v)\,dv \right\rvert \le \sum_{\ell=0}^{L-2} \int_{w_\ell}^{w_{\ell+1}} \lvert G(w_\ell) - G(v)\rvert\,dv + \Delta G(w_{L-1}) + \int_1^{w_0} G(v)\,dv + \int_{w_{L-1}}^3 G(v)\,dv \le \Delta\,\mathrm{Var}_{[1,3]}(G) + 3\Delta K^2.
   $$
   Using $\Delta(1 + \lvert A\rvert) = O_b(N^{-1/2})$ and $9^K \le \sqrt{N}$ ($r \ge 12$), this error is $O_{b,h}(K 9^K / \sqrt{N}) = O_{b,h}(K)$ uniformly across all $0 \le d < q$.
3. **Summation over residue classes, exceptional starts, and conditional mean:** Summing the $q$ residue classes and dividing by $\Delta$ uses $\frac{q}{\Delta} = \frac{q}{\alpha q / N} = \frac{N}{\alpha}$ ($q$ cancels identically):
   $$
   \sum_{n \in \mathcal S_r(b)} \bigl\lvert F_1(3^{\theta_n}/v_n)\bigr\rvert^2 \le \frac{q}{\Delta}\bigl(126 K^{3/2} + O_{b,h}(K)\bigr) = O_{b,h}\bigl(N K^{3/2}\bigr).
   $$
   Markov's inequality at $\lvert F_1\rvert > K/2$ ($\lvert F_1\rvert^2 > K^2/4$) bounds exceptional starts by $\frac{4}{K^2} O_{b,h}(N K^{3/2}) = O_{b,h}(N / \sqrt{K})$. Off them, the model sum is $\ge K/4$, so eventually $S_n \ge K/8$ and $\lvert A_n(y)\rvert \le \exp(-p K / 8) = K^{-1/8}$. Across any shell prefix, $\sum \lvert A_n(y)\rvert = O_{b,h}(N/\sqrt{K} + N \exp(-p K/8)) = o_{b,h}(N)$ uniformly in $y$ and histories. As noted in line 389, $q = q(r,b)$ is purely an analytic device to bound this deterministic sum and never alters the cuts or selector law.

### 1.6 Concentration, exact floor arithmetic for $B_{n+8K} - B_n$, and shell summation

1. **Exact floor arithmetic for $B$ under spacing $8K$ in $n$:** Let $n' = n + 8K$, so $x' = x + 8K\alpha$. Because $B = x - r - \theta$ and $B' = x' - r - \theta'$ with $\theta \in [0, 2)$ and $\theta' \in [0, 2)$, we have $\theta - \theta' > 0 - 2 = -2$, so the **strict** inequality
   $$
   B' - B = (x' - x) + (\theta - \theta') > 8 K \alpha - 2
   $$
   holds for **every** real $x$, every $r$, every $K$, and every $\alpha$, even in the worst-case rounding configuration ($\theta \downarrow 0$ and $\theta' \uparrow 2$).
   - **Exact $K$-threshold check:** For every integer base $b \ge 2$, $2^8 = 256 > 243 = 3^5 \implies 8\alpha \ge 8\log_3 2 > 5$, so $8 K \alpha - 2 > 5K - 2 = 3K + (2K - 2) \ge 3K$ holds for **every integer $K \ge 1$** (indeed at $K = 1, b = 2$, $B' - B > 3.0474$ and $B' - B \in 2\mathbb Z$ forces $B' - B \ge 4 > 3$). Even if one uses only the weaker inequality $\alpha > 1/2$, $8K\alpha - 2 > 4K - 2 = 3K + (K - 2) \ge 3K + 1 > 3K$ holds unconditionally for **every $K \ge 3$** (hence in every shell $r \ge 1$).
2. **Filtration nesting, progression length, and Azuma exponent:** Since $B' - B \ge 3K$, $u_n = B + K \le B' - 2K = l_{n+8K}$, so $\mathcal F_{u_n} \subseteq \mathcal F_{l_{n+8K}}$. By the tower property, $\mathbb E[W_{n_k}(y) \mid \mathcal F_{u_{n_{k-1}}}] = \mathbb E[\mathbb E[W_{n_k}(y) \mid \mathcal F_{l_{n_k}}] \mid \mathcal F_{u_{n_{k-1}}}] = 0$ (starting at $\mathcal F_{l_{n_0}}$ for $k = 0$). Each of the $8K$ progressions in $\mathcal S_r(b)$ has length
   $$
   j \le \left\lceil \frac{\#\mathcal S_r(b)}{8K} \right\rceil \le \left\lceil \frac{4N + 1}{8K} \right\rceil \le \frac{N}{K}
   $$
   (readily verified at $r = 1, 2$ with $K = 3$, and for all $r \ge 3$ since $2K + 1 \le 2\max(3, r/4) + 1 < 27 \le N \implies \frac{4N+1}{8K} + 1 < \frac{N}{K}$). If a shell prefix sum of $W_n(y_0)$ exceeds $\epsilon N$, at least one of the $\le 4N + 1$ nonempty progression prefixes exceeds $\frac{\epsilon N}{8K}$ in modulus, so one of its $4$ signed real/imaginary components (each a martingale difference with $\lvert \Delta\rvert \le 2$) exceeds $\lambda = \frac{\epsilon N}{8\sqrt{2}\, K}$. Azuma's inequality gives
   $$
   \exp\!\left(-\frac{\lambda^2}{8j}\right) = \exp\!\left(-\frac{\epsilon^2 N^2}{1024 K^2 j}\right) \le \exp\!\left(-\frac{\epsilon^2 N}{1024 K}\right),
   $$
   and unioning over $4$ signs, $\le 4N + 1$ nonempty progression prefixes, and $\exp(H_r)$ net points yields $4(4N + 1)\exp\bigl(H_r - \frac{\epsilon^2 N}{1024 K}\bigr)$, summable in $r$ by $\frac{K(H_r + \ln N + 1)}{N} \to 0$ and $K \le r/4$.
3. **Countable intersection and final shell summation $\le \frac{3}{2}\delta \alpha M$:** Intersecting the First Borel–Cantelli events over all integers $b \ge 2$, all $h \in \mathbb Z \setminus \{0\}$, all $\epsilon \in \mathbb Q_{>0}$, and the A1 count event retains full $\mathbb P_C$-probability $1$. For fixed $(b, h)$ and $\delta > 0$, once every prefix of $\mathcal S_r(b)$ ($r \ge r_0$) has original phase sum $\le \delta \cdot 3^r$ uniformly on $C$, summing $0 \le n < M$ meets only shells $r \le R$ where $3^R \le \alpha(M - 1) < \alpha M$, so the shells $r_0 \le r \le R$ (with $R$ partial) contribute at most $\delta \sum_{r=r_0}^R 3^r < \frac{3}{2}\delta \cdot 3^R \le \frac{3}{2}\delta \alpha M$ on top of the fixed initial segment $\alpha n < 3^{r_0}$. Dividing by $M \to \infty$ and letting $\delta \downarrow 0$ proves the uniform Weyl limit (and hence pointwise normality via `normal_of_fourier` plus uniform word frequencies via trapezoid trig-polynomial squeeze) in **every** integer base $b \ge 2$.

---

## 2. Adversarial Audit of the Effectivity Section

### 2.1 The obstruction (`README.md`, lines 510–517) — **PASS**

1. **Enumeration and compactness:** There are only countably many total Turing machines, hence countably many decidable subsets $D_i \subseteq \{3, 5, 7, \dots\}$ ($i \ge 1$). No effective enumeration is needed or claimed. For each $i \ge 1$,
   $$
   y_i := U(D_i) - U_i(D_i) = \sum_{\substack{m \in D_i \\ m > i}} \frac{2}{m 3^m} \in \left[0, \frac{3^{-i}}{i + 1}\right] \subset [0, 3^{-i}].
   $$
   Since $y_i \to 0$, $C := \{0\} \cup \{y_i : i \ge 1\}$ is nonempty, closed, and bounded in $\mathbb R$, hence compact.
2. **Upper box dimension zero:** For every integer $j \ge 1$, $\{0\} \cup \{y_1, \dots, y_{j-1}\} \subseteq C$ has cardinality $\le j < j + 1$ and covers every $y_i$ with $i \ge j$ via $\lvert y_i - 0\rvert = y_i \le 3^{-i} \le 3^{-j}$. Interpolating $3^{-(j+1)} < \delta \le 3^{-j}$ gives $\frac{\ln N(C, \delta)}{\ln(1/\delta)} \le \frac{\ln(j + 2)}{j \ln 3} \to 0$, so $\overline{\dim}_B(C) = 0$.
3. **Failure of every computable selector:** Any computable subset $D \subseteq \{3, 5, 7, \dots\}$ (regardless of density) equals $D_i$ for some $i \ge 1$, so $y_i \in C$ satisfies $y_i - U(D) = -U_i(D_i) \in \mathbb Q$, which is periodic and nonnormal in every integer base $b \ge 2$.

### 2.2 The positive effective variant (`README.md`, lines 519–574) — **PASS**

Assume a computable function maps each $r \ge 1$ to a finite nonempty list $\mathcal L_r \subset \mathbb Q$ of closed-radius-$3^{-4N}$ centers covering $C$ (centers need not lie in $C$) with $\ln \lvert \mathcal L_r\rvert = o(N)$.

1. **Omitting the tail infimum:** With $H'_r = \lfloor \log_2 \lvert \mathcal L_r\rvert \rfloor + 1$ (the binary bit length of $\lvert \mathcal L_r\rvert \ge 1$), we have $\lvert \mathcal L_r\rvert < 2^{H'_r} \le e^{H'_r}$ and $H'_r = o(N)$. Setting $K_r = \max(3, \lfloor a_r \rfloor)$ where $a_r = \min(r/4, \sqrt{3^r/(H'_r + r + 1)})$ omits $\inf_{s \ge r}$, so $K_r$ is computable by exact integer comparisons ($4k \le r$ and $k^2(H'_r + r + 1) \le 3^r$). Starting at $r = 12$ (with all bits $< 3^{12}$ fixed to $0$), $3 \le K_r \le r/4$ holds at **every** stage $r \ge 12$ (even if $a_r < 3$), while $H'_r = o(3^r)$ guarantees $a_r \to \infty$, $K_r \to \infty$, and eventually $\frac{K_r(H'_r + \ln N + 1)}{N} \le (\ln 3)\sqrt{\frac{H'_r + r + 1}{N}} \to 0$ even when $K_r$ decreases between stages.
2. **Dropping initial starts with $B - 2K_r < N$ and window internality:** Because $N = 3^r$ is odd and $B - 2K_r$ is even,
   $$
   B - 2K_r < N \iff 2\left\lfloor \frac{x - r}{2} \right\rfloor \le N + 2K_r - 1 \iff x < N + r + 2K_r + 1.
   $$
   Since $x = \alpha n$ increases with $n$, the dropped starts form an initial segment of $\mathcal S_r(b)$ of size at most $\lceil (r + 2K_r + 1)/\alpha \rceil \le 2(r + 2K_r + 1) + 1$ (uniformly for all $b \ge 2$). On the remaining contiguous retained shell $\mathcal S'_r(b)$, every window satisfies $N \le B - 2K_r < m \le B + K_r < 3N$ (for all $r \ge 12, b \ge 2$), so every fresh bit in $(B - 2K_r, B + K_r]$ belongs to the $N$ odd bits of the **current** shell $[N, 3N)$ and carries the exact stage-$r$ comparison probability $q_r = \frac{\ln K_r}{K_r}$. Monotonicity of $q_s$ across $r - 1 \to r$ is never needed, and $W_n(y_0)$ never touches future shells $\ge 3N$.
3. **Exact integer-power decidability, $1/(4r)$ rational approximation, and tie rule:** Because $y \mapsto 3^y$ is strictly increasing,
   $$
   N \le n \log_3 b < 3N \iff 3^N \le b^n < 3^{3N}, \qquad B = 2\left\lfloor \frac{n \log_3 b - r}{2} \right\rfloor \iff B \in 2\mathbb Z \text{ and } 3^{B+r} \le b^n < 3^{B+r+2},
   $$
   deciding both $\mathcal S'_r(b)$ and $B$ via exact positive-integer comparisons (including exact equality when $b = 3^t$). For each candidate $\mathbf v \in \{0,1\}^N$ ($S = \sum \mathbf v$), $y_0 \in \mathcal L_r \subset \mathbb Q$ makes every phase argument rational, so the true score $\Phi_r(\mathbf v) = \max\bigl(\frac{\lvert S - N q_r\rvert}{N q_r},\, \max_{2 \le b \le r,\, 1 \le \lvert h\rvert \le r,\, y_0 \in \mathcal L_r,\, P \subseteq \mathcal S'_r(b)} \frac{1}{N}\lvert \sum_{n \in P} W_n(y_0)\rvert\bigr)$ is an elementary computable real. Computing rational approximations $\widehat{\Phi}_r(\mathbf v) \in \mathbb Q$ within $\frac{1}{4r}$ and picking the minimum under a deterministic tie rule requires only rational comparisons and achieves $\Phi_r(\mathbf v_*^{(r)}) \le \min_{\mathbf v} \Phi_r(\mathbf v) + \frac{2}{4r} < \min_{\mathbf v} \Phi_r(\mathbf v) + \frac{1}{r}$.
4. **Why testing $W_n(y_0)$ (not $Z_n(y_0)$) makes uniformity over $2 \le b \le r, 1 \le \lvert h\rvert \le r$ airtight:** Every threshold and constant in the centered Azuma estimate on $\mathcal S'_r(b)$ ($\#\mathcal S'_r(b) \le 4N + 1$, $B' - B > 8K_r\alpha - 2 \ge 3K_r$, $N \le l_n < u_n < 3N$, progression length $\le N/K_r$, and $\lvert W_n\rvert \le 2$) holds **non-asymptotically for every $r \ge 12$, every $b \ge 2$, and every $h \ne 0$**, independent of $\lvert h\rvert$ and of Dirichlet's $q$. (Had the score tested uncentered $Z_n(y_0)$ instead, the deterministic mesh error $O_{b,h}(N \lvert h\rvert K_r 9^{K_r}/\sqrt{N})$ at $K_r = r/4$ and $\lvert h\rvert = r$ would reach $O(N r^2) \gg N K_r^{3/2}$ and fail uniformity over $\lvert h\rvert \le r$!) Unioning over $(r - 1)(2r) < 2r^2$ pairs $(b, h)$ and $\lvert \mathcal L_r\rvert < e^{H'_r}$ centers gives failure probability $\le 8 r^2 (4N + 1)\exp\bigl(H'_r - \frac{\epsilon^2 N}{1024 K_r}\bigr) \to 0$, while Chebyshev bounds the count test by $\frac{\mathrm{Var}(S)}{\epsilon^2 (N q_r)^2} \le \frac{1}{\epsilon^2 N q_r} \to 0$ (since $N q_r \ge \frac{4\ln 3}{r} 3^r \to \infty$). Hence $\Phi_r(\mathbf v_*^{(r)}) \to 0$.
5. **Fixed-$(b,h)$ Weyl limit, all-prefix $o(X)$ density under oscillating $K_r$, and bit decidability:** Once $(b, h)$ is fixed, every stage $r \ge \max(12, b, \lvert h\rvert)$ tests $(b, h)$; intersecting any prefix of $\mathcal S_r(b)$ with $\mathcal S'_r(b)$ yields a tested prefix of $\mathcal S'_r(b)$ (possibly empty, sum $0$), the $\le 2(r + 2K_r + 1) + 1 = o(N)$ dropped starts and single-shell deterministic bias $O_{b,h}(N/\sqrt{K_r} + N \exp(-q_r K_r/8)) = o_{b,h}(N)$ vanish, and the $18 \cdot 3^{-K_r}$ tail and $3^{-4N}$-cover bounds (valid for centers outside $C$) restore the original phases. Finally, $S_s = (1 + o(1)) 3^s q_s$ diverges ($\implies \lvert D\rvert = \infty$) and satisfies $S_s / 3^s \to 0$; for any $X \in [3^r, 3^{r+1})$, bounding the partial shell $[3^r, X]$ by its full count $S_r$ gives $d_D(X) \le \sum_{s=12}^r S_s = o(3^r) = o(X)$ without needing monotone $q_s$. Freezing stages $12, \dots, r$ without backtracking decides any bit $m < 3^{r+1}$ in finitely many steps.

---

## 3. Verification of Wave 2 Minor Revisions R1–R6

Comparison of `git diff b306310b5a0c75c64a9c4f97035c5b5047d48d33..c0492eaca4b0458a0767269d967702316f97784e -- notes/phase80/Selector/README.md` against [A-review.md](A-review.md) (§10):

- **R1 (natural logarithm $\ln$ throughout):** **PASS.** Line 52 fixes $\log = \ln$ globally and notes $\log_2 3 / 3 \approx 0.528 > 1/2$ would break $2 p_m(1 - p_m) \ge p_m$; lines 79–82 write $\ln K_s / K_s$ explicitly.
- **R2 (explicit early-shell threshold $r_1 \ge 12$):** **PASS.** Lines 71–75 choose $r_1 \ge 12$ with $\lfloor \inf_{s \ge r} a_s \rfloor \ge 3$ for all $r \ge r_1$, absorbing $r < r_1$ into A4's fixed initial segment and guaranteeing $K_r \le a_r \le r/4$ for all $r \ge r_1$.
- **R3 (rescaled shell $N \le \alpha n < 3N$ keeps $3^{-4N}$-net valid for $b > 3$):** **PASS.** Lines 297–300 explain explicitly that $N \le \alpha n < 3N$ keeps $b^n = 3^x < 3^{3N}$ throughout shell $r$ (including $b = 10$).
- **R4 ($3\Delta K^2$ overhanging last-cell bound and uniformity of integral in $c$):** **PASS.** Lines 348 & 355 state uniformity in $c$ in both $\lvert A\rvert \ge 2$ and $\lvert A\rvert < 2$, and lines 360–365 replace $2\Delta K^2$ by $3\Delta K^2$ explicitly accounting for any last sample cell extending past $v = 3$.
- **R5 (displayed modulo-$2$ sawtooth identity):** **PASS.** Line 334 displays $c + A v = \frac{2ad}{q} - r + x - \frac{2an}{q} = x - r - 2ak \equiv x - r \pmod 2$ on $n = d + qk$.
- **R6 (uniformity of moving-window concentration thresholds over $2 \le b \le r$):** **PASS.** Lines 558–562 list all five ingredients (progression length, $8K\alpha - 2 \ge 3K$, cut bounds, $4N + 1$ observations, and dropped-start count) and correctly observe that each depends only on $\alpha = \log_3 b > 1/2$, hence holds uniformly over $2 \le b \le r$.

---

## 4. Independent Hail Replay and Adversarial Probe Receipt (Finite Certificate)

Executed over SSH on `Hail` (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) in a private temporary directory `/tmp/p80-wave3-recheck.XXXXXX` cleaned by an `EXIT` trap (`/tmp` verified clean afterwards; WSL was not used):

1. **Committed checker replay (`Finite certificate`):** Streamed `notes/phase80/Selector` directly from `git -c core.autocrlf=false archive c0492eaca4b0458a0767269d967702316f97784e:notes/phase80/Selector`. Both `python3 -I -B checker.py` and `python3 -I -B -O checker.py` exited `0` with byte-identical 16-line, 1088-byte LF output matching `expected_output.txt` (SHA-256 `8e4b833b9eca417665fc9bc432f30b21f08e5f1d92e1f2bb00987633366cab1f`).
2. **Independent adversarial probe (`Finite certificate` of finite algebraic assertions; numerical quadrature is a finite measurement only):** Under both `python3 -I -B` and `python3 -I -B -O`:
   - Verified across $r \in \{3,4,5,6\}$ and $b \in \{2,3,4,5,6,7,8,9,10,12,15,27,100\}$ (**17,632** shell observations) exact integer-power determination of shell membership $3^N \le b^n < 3^{3N}$ and even center $3^{B+r} \le b^n < 3^{B+r+2}$, cut bounds, scaled tail $b^n \le 18 \cdot 3^B(B + K + 1)$, observation count $\le 4N + 1$, dropped-start count $\le 2(r + 2K + 1) + 1$, strict internality $(B - 2K, B + K] \subset (N, 3N)$ on retained starts, $8K$-step nesting $B_{n+8K} - B_n \ge 3K$, and progression length $\le N/K$.
   - Verified in exact `Fraction` arithmetic (**1,125** residue-mesh points) the Dirichlet construction $\lvert q\alpha - 2a\rvert \le 2/Q$, $\Delta\lvert A\rvert = \lvert q\alpha - 2a\rvert$, and exact identity $(c + A v_k) \bmod 2 = (x_n - r) \bmod 2$.
   - Tested **144** hostile stationary-point configurations $A = \frac{1}{2\ln 3}$ ($g(2) = 0$) with sawtooth resets placed directly at $v = 2$ and overhanging end cells past $v = 3$, confirming $\int_1^3 G(v)\,dv \le 126 K^{3/2}$ and $\lvert \Delta \sum G(w_\ell) - \int_1^3 G\rvert \le \Delta\,\mathrm{Var}_{[1,3]}(G) + 3\Delta K^2$.
