# Phase 97 · Package H · Bounded Structural Continuations (Binary Champernowne R2/R4 & Critical Saturation at $\varepsilon = 1/2$)

**Execution base:** `854da4bd30c15b402a9e3e7a65e37477fa70f5bb` (`research/phase-97-computational-depth`) · **Scope:** [`docs/phase97-dispatch.md`](../../../docs/phase97-dispatch.md) § H (strictly bounded one-pass structural continuations).

**Evidence status:** `Paper proof` with `Finite certificate` controls ([`verify.py`](verify.py), [`expected.txt`](expected.txt)). Finite computations certify only the finite orbit models, exact rational enclosures, modular quadratures, and negative controls explicitly checked; infinite exclusions, asymptotic bounds, weak-$*$ limits, and almost-sure normality rest exclusively on the analytical proofs below. Cross-model review is not independent human peer review. No metric or singular-measure result here implies anything about any unmodified classical constant ($\pi, e, \ln 2, \ln 3, \sqrt{2}, \varphi, \zeta(3)$).

---

## Executive Verdicts & Editorial Confirmations

| Track | Verdict | Headline Outcome | Editorial Impact |
| --- | --- | --- | --- |
| **H1.1** (Binary Champernowne, squarefree proper-subgroup one-visit R2) | **`SHARP_REDUCTION_BOUNDED_STOP`** | New exact visit-index cap ($i_0 \le b - 2$), cell count ($D \in \{\lfloor d/2^{i_0+1}\rfloor, \lceil d/2^{i_0+1}\rceil\}$), offset-shift identity ($c_0 - b_0 = 5 r_0 2^{P - i_0} + 10 D$), sharper singleton-hull first-kink bound ($m_- < b - \lfloor \log_2 b\rfloor + 8 < b$), exact dyadic barycenter identity ($F = 2^k d(N_s' - N_l')(\theta - \bar{\theta})$), and directional coset-gap coupling ($g_l > \rho/P$, $g_s > (d - \rho)/P$). Leaves the joint localized conditions unresolved; candidate (non-exhaustive) next routes are strengthening the $\Theta(b)$ perturbation oscillation ceiling of [`GF-702`](../../phase96/BinaryProfile/README.md) (3) or coupling the two-period score residues to coset gaps and competing sweep pieces. | **No automatic change to *Profile v2*** |
| **H1.2** (Binary Champernowne, multi-kink R4 for $d = r^e$, $e \ge 2$) | **`GENUINE_NEW_STRUCTURAL_EXCLUSION`** | Proves the exact nonzero even integer invariant $M_0 := J k 2^L - (r - 1)\cdot 5 W_0 \in 2\mathbb{Z} \setminus \{0\}$ ($|M_0| \ge 2$, $r \nmid W_0$), universal geometric multi-kink lower bounds $\Delta = m_+ - m_- \ge \frac{Q - P - 5}{3} \ge \frac{H - 5}{3}$ and $W_0 \ge 2^\Delta + 1 > H^4$ for **every** $D \ge 2$ and $e \ge 2$ (plus the independent algebraic bound $W_0 > \frac{k r^{e-5/2}}{11\,\mathrm{bits}(r)}$ for $e \ge 3$ from $|M_0| \ge 2$), and **unconditional exclusion of all two-kink ($D = 2$) active pairs** for the infinite family $d = r^e$ ($e \ge 3$) with any of: (i) even numerator $a$, (ii) $J \in \{1, 3\}$, or (iii) $r \not\equiv 1 \pmod{2^{N+5}}$ (in particular all $r \equiv 3, 5, 7 \pmod 8$). | **No automatic change to *Profile v2*** |
| **H2** (Critical saturation at $\varepsilon = 1/2$, [`GF-699`](../../phase96/Saturation/README.md) / `BA-373`) | **`OPEN_WITH_SHARPENED_OBSTRUCTION_AND_WITNESS`** | Reproduces exact $\varepsilon = 1/2$ parameters ($p_* \approx 0.32462$, $I(1/2) \approx 0.53230$, floor $\sqrt{2 I(1/2)} \approx 1.03179 > 1$, unit-$c$ witness $\le 133/250$). Constructively pushes the closed-form global singular Jackson witness strictly past $c = 1$ to **$c = \frac{101}{100}$** ($\mu \in \mathcal{M}_{101/100}^{\mathrm{glob}}$, $\mu \perp \mathrm{Leb}$, $\kappa\log L_B > \frac{7}{2} > \lambda$, $\underline{\rho}_R \le \frac{2661}{5000} < I(1/2)$, remaining below $\sqrt{2 I(1/2)}$). Proves via an exact 2-tilt strict concavity theorem that **every** early-prefix degree-bounded multi-base stage density across the entire parameter cube $(\kappa, p, q_{\mathrm{early}}) \in (0, 1) \times (0, 1/2) \times (p, 1]$ (including $q_{\mathrm{early}} = 1$ and intermediate $\kappa$, and $p \in (1/2, 1)$ by complement symmetry) obeys the universal variational ceiling $\frac{\lambda - E_{\mathrm{late}}}{\sqrt{u\lambda}} < \sqrt{2 I(1/2)}$ under `GF-699` Theorem 4.2(1)–(2)'s scoped hypotheses. Finite saturation $c_{\mathrm{sat}, R}^-(1/2) < \infty$ remains `Open`; Package E's stronger Fourier hypothesis does **not** settle it. | **Expanded *BaseRange* retains `0` holds** |

---

## 1. H1.1 · Binary Champernowne: Squarefree Proper-Subgroup One-Visit R2

We adopt the exact notation and inherited localization of [`GF-682`](../../phase94/Binary/README.md), [`GF-692`](../../phase95/Binary/README.md), and [`GF-702`](../../phase96/BinaryProfile/README.md) §1: assume a reduced rational cut $t = a/d$ globally minimizes the binary Champernowne profile $\Psi(t)$, so $d$ is odd with binary length $b := \mathrm{bits}(d) = \lfloor \log_2 d \rfloor + 1 > 66\,068\,479$, sweep period $P = \mathrm{ord}_d(2)$, endpoint period $Q = d$ (odd $a$) or $2d$ (even $a$), $Q < 4 P$, index $J = \varphi(d)/P \in \{1, 2, 3\}$ ($J = 1$ for even $a$), forward agreement length $N \ge 67\,108\,864$, and active hull width $w \le 2^{-N}$.

Specialize to the surviving **squarefree proper-subgroup one-visit R2** configuration:
- Since $J \in \{2, 3\}$ (proper subgroup), $a$ is odd, so $Q = d$, $d$ is squarefree with at most two odd primes ($d = r$ prime with $J \in \{2, 3\}$, or $d = r s$ with $r < s$ odd primes, $J = 2$, $r \nmid (s - 1)$), $\gcd(P, d) = 1$, and $h = \gcd(P, Q) = 1$, $g = \ell = 1$.
- Let $(z_l, z_s)$ be an active R2 pair enclosing the unique intervening sweep visit $u_{i_0} = x/d \in (z_l, z_s)$ ($0 \le i_0 < P$, weight $2^k$ with $k := P - i_0$). Put $A_l := x - d z_l > 0$, $A_s := d z_s - x > 0$, $R_x := \#\{0 \le i < P : x_i < x\}$, and signed coset discrepancy $\rho := P x - d R_x$. When $(z_l, z_s)$ spans the **entire active hull** ($\nu_* = 1$, $Z(t) = \{z_l, z_s\}$, $w = z_s - z_l = (A_l + A_s)/d$), `GF-702` (4) forces $P w > b/500 - 1 > 1$, so the left drift is strictly negative and the right drift strictly positive ($d - P A_s < \rho < P A_l$).

### 1.1 Exact Visit-Index, Cell-Count, Offset-Shift, and First-Kink Constraints

**Proposition 1.1 (Exact kinematic and kink-span constraints for proper-subgroup R2).** *For any active R2 pair $(z_l, z_s)$ in a squarefree proper subgroup ($Q = d$, $J \in \{2, 3\}$, $\gcd(P, d) = 1$):*
1. **Visit-index upper bound and sharpened late-kink floor:** *The intervening visit index satisfies*
   ```math
   39 \le i_0 \le b - 2, \qquad k = P - i_0 \ge P - b + 2,
   ```
   *and the last kink time $m_+ = \max_{j < i \le j + D} m_i$ satisfies $m_+ > d - P + i_0 - 6b - 5$.*
2. **Exact cell count $D$ and offset-shift identity:** *Setting $r_0 := d - D \cdot 2^{i_0 + 1}$, one has $D \in \big\{\lfloor d / 2^{i_0 + 1} \rfloor,\ \lceil d / 2^{i_0 + 1} \rceil\big\}$, $r_0$ is a nonzero odd integer with $|r_0| < 2^{i_0 + 1}$ and $r_0 \equiv d \pmod{2^{i_0 + 1}}$, and the cell offsets $0 < b_0, c_0 < K_0 = 10 B$ satisfy the exact integer identity*
   ```math
   c_0 - b_0 = 5 r_0 2^{P - i_0} + 10 D.
   ```
3. **Sharper singleton-hull first-kink bound (strictly below one $b$-bit block):** *If $(z_l, z_s)$ is the full active hull ($\nu_* = 1$), then the earliest kink time $m_- = \min_{j < i \le j + D} m_i$ satisfies*
   ```math
   2^{m_-} < \frac{5 P}{16(b/500 - 1)} < \frac{157}{J b}\,2^b,
   \qquad
   N \le m_- < b - \lfloor \log_2 b \rfloor + 8 < b,
   ```
   *and consequently $P > \frac{16}{5}(b/500 - 1) 2^N$ (in particular $b > N + \log_2 N - 9$).*

*Proof.*
(1) Since $\Delta L = 2^{P - i_0} / (2^P - 1) \le 2^{-39}$, we have $i_0 \ge 39$. From `GF-702` §3, $D \ge 2$ is forced for every proper-subgroup R2 pair (since $m_- < 6b < Q - P - 6b - 5 \le m_+$). Because $D = \lfloor Y_s \rfloor - \lfloor Y_l \rfloor \ge 2$ implies $Y_s - Y_l > 1$ and $Q = d$, we get
```math
1 < Y_s - Y_l = \frac{d}{2}\Delta L = \frac{d \cdot 2^{P - i_0 - 1}}{2^P - 1} = \frac{d}{2^{i_0 + 1}} \cdot \frac{2^P}{2^P - 1}.
```
If $i_0 \ge b - 1$, then $2^{i_0 + 1} \ge 2^b$, while $d \le 2^b - 1$ and $P > d/4 \gg b$ give $\frac{(2^b - 1)2^P}{2^b(2^P - 1)} < 1$, a contradiction. Thus $i_0 \le b - 2$ and $k = P - i_0 \ge P - b + 2$. Substituting $k = P - i_0$ into `GF-702` §3's 2-adic backward block-agreement bound $d - 5 - m_+ - k < 6b$ gives $m_+ > d - P + i_0 - 6b - 5$.

(2) Multiplying $Y_s - Y_l = D + (c_0 - b_0)/(10 B) = d \cdot 2^{P - i_0 - 1}/B$ by $10 B = 10(2^P - 1)$ yields
```math
10(2^P - 1) D + c_0 - b_0 = 5 d \cdot 2^{P - i_0}
\iff c_0 - b_0 = 5\big(d - D \cdot 2^{i_0 + 1}\big) 2^{P - i_0} + 10 D = 5 r_0 2^{P - i_0} + 10 D.
```
Since $|c_0 - b_0| < 10(2^P - 1)$ and $10 D < 5 d \ll 2^{P - i_0}$, dividing by $5 \cdot 2^{P - i_0}$ forces $|r_0| < 2^{i_0 + 1}$. Because $d$ is odd and $i_0 \ge 39$, $r_0 \equiv d \pmod{2^{i_0 + 1}}$ is odd and nonzero, so $D \in \{\lfloor d/2^{i_0+1}\rfloor, \lceil d/2^{i_0+1}\rceil\}$.

(3) Since the kink times $m_i$ ($j < i \le j + D$) are distinct integers $\ge m_-$, we have $w = \frac{5}{E}\sum_{i=j+1}^{j+D} 2^{Q - 5 - m_i} < \frac{5}{16} 2^{-m_-}$. Combining this with `GF-702` (4) ($P w > b/500 - 1$) and $P < d/J < 2^b/J$ yields $2^{m_-} < \frac{5 P}{16(b/500 - 1)} < \frac{157}{J b} 2^b$ (using $b/500 - 1 > b/501$ for $b > 66\,068\,479$, and $5 \cdot 501 / 16 < 157$). Taking $\log_2$ gives $m_- < b - \lfloor \log_2 b \rfloor + 8 < b$, while $m_- \ge N$ (by forward agreement of $N_l'$ and $N_s'$ on the first $N$ bits) yields $P > \frac{16}{5}(b/500 - 1) 2^N$. $\square$

### 1.2 Exact Barycenter-vs-Drift Coupling and Sharp Reduction to the Long-Gap Problem

**Proposition 1.2 (Exact dyadic barycenter defect identity and directional gap coupling).** *For any R2 pair $(z_l, z_s)$ with intervening visit $u_{i_0} = x/d$ ($k = P - i_0$) and kink times $m_i = (-n i \bmod Q)$ ($j < i \le j + D$), define the normalized dyadic kink weights*
```math
p_i := \frac{2^{-m_i}}{\sum_{t = j + 1}^{j + D} 2^{-m_t}} \qquad (j < i \le j + D),
\qquad
\bar{\theta} := \sum_{i = j + 1}^{j + D} p_i \frac{Y_s - i}{Y_s - Y_l} \in (0, 1),
\qquad
\theta := \frac{A_l}{A_l + A_s} = \frac{x/d - z_l}{z_s - z_l}.
```
1. **Exact score-defect identity:** *The left-minus-right score integer $F = B d E(\mathcal{S}_l - \mathcal{S}_s)$ satisfies identically (for both $Q = d$ and $Q = 2d$)*
   ```math
   F = 2^k d (N_s' - N_l') (\theta - \bar{\theta}),
   ```
   *with dominant first-kink weight $p_{i_-} > \frac{1}{2}$ at the unique boundary $i_-$ achieving $m_- = \min_i m_i$. In particular, a local tie ($F = 0$) is identically equivalent to $\theta = \bar{\theta}$.*
2. **Directional coset-gap bounds and barycenter trapping for a singleton hull:** *Suppose $(z_l, z_s)$ is a placed proper-subgroup singleton hull ($\nu_* = 1$, $F = 0$, $P w > b/500 - 1 > 1$) with adjacent coset gaps $g_l := x - x_{\mathrm{prev}} > A_l$ and $g_s := x_{\mathrm{next}} - x > A_s$ around $x$ in $a\langle 2\rangle \bmod d$. Then negative left drift and positive right drift ($d - P A_s < \rho < P A_l$) force simultaneously:*
   ```math
   g_l + g_s > d w > \frac{d}{P}\left(\frac{b}{500} - 1\right),
   \qquad
   g_l > \frac{\rho}{P},
   \qquad
   g_s > \frac{d - \rho}{P},
   ```
   ```math
   \left|\frac{\rho}{d} - \frac{1}{2}\right| < P w - \frac{1}{2},
   \qquad
   \max\!\left(0,\ \frac{\rho}{d P w}\right) < \theta = \bar{\theta} < \min\!\left(1,\ 1 - \frac{1 - \rho/d}{P w}\right).
   ```
   *When $d = r$ is prime with $J = 2$ ($P = (r - 1)/2$), $\frac{\rho}{r} = \frac{1 - x/r}{2} - \frac{\sigma}{2}\sum_{m=1}^{x-1}\left(\frac{m}{r}\right)$ where $\sigma = \left(\frac{a}{r}\right) \in \{\pm 1\}$.*

*Proof.*
(1) From `GF-702` (1) at $\nu = 1$ ($\Delta U = 2^k x$, $C_I = 2^k$), $F = 2^k(E x - d N_l') - \sum_{i=j+1}^{j+D} W_i 2^{e_i}$ with $W_i = 5 B d(L_s - \xi_i) = \frac{10 B d}{Q}(Y_s - i)$ and $E x - d N_l' = E A_l$. Using $5\sum_{i=j+1}^{j+D} 2^{e_i} = N_s' - N_l' = E(A_l + A_s)/d$, we have $2^{e_i} = \frac{N_s' - N_l'}{5} p_i$ and $10 B(Y_s - Y_l) = 5 Q \cdot 2^k$, so $W_i 2^{e_i} = 2^k d(N_s' - N_l') p_i \frac{Y_s - i}{Y_s - Y_l}$. Since $2^k E A_l = 2^k d(N_s' - N_l')\theta$, subtracting yields $F = 2^k d(N_s' - N_l')(\theta - \bar{\theta})$. Distinctness of $m_i$ gives $\sum_{i \ne i_-} 2^{-m_i} < \sum_{t \ge 1} 2^{-m_- - t} = 2^{-m_-}$, hence $p_{i_-} > \frac{1}{2}$.

(2) Substituting $A_l = \theta d w < g_l$ and $A_s = (1 - \theta) d w < g_s$ into $d - P A_s < \rho < P A_l$ directly yields $g_l > \rho/P$, $g_s > (d - \rho)/P$, $1 - P w < \rho/d < P w$ (i.e. $|\rho/d - 1/2| < P w - 1/2$), and the trapping bounds on $\theta$. For prime $d = r$, $J = 2$, $R_x = \frac{1}{2}\sum_{m=1}^{x-1}(1 + \sigma(\frac{m}{r})) = \frac{x - 1}{2} + \frac{\sigma}{2}\sum_{m=1}^{x-1}(\frac{m}{r})$, and substituting into $\rho = \frac{r - 1}{2} x - r R_x$ gives the exact Legendre identity. $\square$

**Bounded-stop diagnosis for H1.1 (Why a sign contradiction does not follow from the current inputs alone):**
1. *Perturbation oscillation barrier ($\Theta(b)$):* `GF-702` (3) bounds $|D_{8P + i + L}(z_0) - D_{8P + i}(z_0)| \le 20(P w + 1) + 240 + b/10$. Even if one replaces `GF-702` §2's single small-visit run by the orbit-averaged $L^2$ block variance $\frac{1}{P}\sum_{i=0}^{P-1} (\sum_{\ell=0}^{L-1}(z_0 - \mathbf{1}_{u_{i+\ell} < z_0}))^2$, the step function has total variation $O(L^2 2^L)$ against the `GF-702` §2 coset discrepancy $O(\sqrt{d}\log d / P)$, capping the certifiable block length at $L \le b/2$ and hence the guaranteed root-mean-square oscillation at $O(\sqrt{b}) \ll b$. Thus `GF-702` (3) yields only a logarithmic lower requirement $g_l + g_s > J(b/500 - 1)$ of order $\Omega(\log d)$ — which gives no upper bound on the actual gap size $g_l + g_s$, and falls at a scale where gaps of size $\Omega(\log d)$ occur widely in index-$2$ and index-$3$ cosets (though generic gap abundance does not itself establish simultaneous feasibility at the localized visit).
2. *Unresolved joint drift and barycenter conditions:* Current estimates do not rule out $1 - P w < \rho/d < P w$ or $\theta = \bar{\theta}$ individually. While small character sums $\sum_{m=1}^{x-1}(\frac{m}{r})$ at unspecified primes and the range $(0, 1)$ of possible barycenter locations as the first boundary $i_-$ varies illustrate why coarse range bounds yield no sign obstruction, for fixed cut and visit data the barycenter $\bar{\theta}$ takes a single determined value; hence those observations do not prove simultaneous feasibility at the localized visit. Rather, the available estimates leave the joint gap, drift, and barycenter conditions unresolved.
3. *No clash at $m_-$:* Proposition 1.1(3) shows $m_- < b$, which is strictly shorter than one $b$-bit block, so the $5b$-factor-complexity ceiling of `GF-702` §3 does not contradict $m_- \ge N$ when $b \gg N$.

Consequently, we **stop honestly on H1.1**: current estimates leave the joint localized conditions unresolved. Two candidate (non-exhaustive) routes for future work are strengthening the global active-span lower bound beyond the logarithmic scale or developing a uniform arithmetic obstruction coupling the two-period residues (`GF-692` (6)) to coset gaps and global activity over all sweep pieces.

---

## 2. H1.2 · Binary Champernowne: Multi-Kink R4 Exclusions for Repeated Prime Powers $d = r^e$

Let $t = a/d$ be a rational global minimizer with $d = r^e$, $r > 3$ prime, $e \ge 2$, $H := r^{e - 1}$, $r > 2^{N - 1} \ge 2^{67\,108\,863}$ ([`GF-692`](../../phase95/Binary/README.md) §3). Let $(z_l, z_s)$ be any distinct active pair (necessarily R4), with $P = H(r - 1)/J$ ($J \in \{1, 2, 3\}$, $J = 1$ for even $a$), $c := Q/d \in \{1, 2\}$, $s_0 := 2^c \in \{2, 4\}$, $\nu = H k$ ($k \ge 1$), $\lambda_z := z_s - z_l \le 2^{-N}$, $m_1 < m_2 < \dots < m_D$ the sorted kink times ($m_- = m_1$, $m_+ = m_D$), $L := 5 + m_+$, and $W_0 := \sum_{t=1}^D 2^{m_+ - m_t}$ (an odd positive integer). Recall `GF-702` §4's discrepancy bound $|\nu - P \lambda_z| \le A_r := 4\sqrt{r}\,\mathrm{bits}(r)$ ($A_r / H = 4\,\mathrm{bits}(r)/r^{e - 3/2} < 1/1000$).

### 2.1 The Nonzero Even Invariant $M_0$ and Universal Multi-Kink Span and Weight Floors

**Theorem 2.1 (Nonzero even integer invariant $M_0$ and universal multi-kink lower bounds across all $D \ge 2$ and $e \ge 2$).** *Under the R4 hypotheses above for $d = r^e$ ($r > 3$ prime, $e \ge 2$, necessarily $D \ge 2$ by `GF-702` §4):*
1. **Exact nonzero even integer invariant:** *Define*
   ```math
   M_0 := J k 2^L - (r - 1)\cdot 5 W_0,
   \qquad
   \Omega := J k (s_0 - 1) 2^L + s_0 \cdot 5 W_0 - (s_0 - 1) r \cdot 5 W_0.
   ```
   *Then $r \mid \Omega$, $\Omega$ is an odd multiple of $r$ (hence $|\Omega| \ge r$), and*
   ```math
   \Omega - 5 W_0 = (s_0 - 1) M_0,
   \qquad
   M_0 = J 2^L \frac{\nu - P \lambda_z}{H} + (r - 1)\frac{5 W_0}{E}.
   ```
   *Moreover, $r \nmid W_0$ (since $r \mid W_0$ forces $r \mid M_0$ and hence $r \mid k$, contradicting $1 \le k < r$), and $M_0$ is a **nonzero even integer**, so $|M_0| \ge 2$ unconditionally.*
2. **Universal geometric multi-kink span and weight floors (for every $D \ge 2$, $e \ge 2$, and $k \ge 1$):** *Writing $\Delta := m_+ - m_-$ and $B_r := \mathrm{bits}(r)$, every surviving multi-kink active pair satisfies*
   ```math
   \Delta \ge \frac{Q - P - 5}{3} \ge \frac{H - 5}{3} = \frac{r^{e - 1} - 5}{3},
   \qquad
   W_0 \ge 2^\Delta + 1 > H^4 = r^{4(e - 1)},
   ```
   *where at the inherited localization size ($H \ge r > 2^{67\,108\,863}$) one has $\frac{H - 5}{3} > 4 \log_2 H \ge 2(e - 1) B_r$. Independently of the Gap Theorem, the algebraic obstruction $|M_0| \ge 2$ alone yields $W_0 > \frac{k\, r^{e - 5/2}}{11\, B_r}$ for every $e \ge 3$ (which is superlinear in $r$ for $e \ge 4$ even at $k = 1$, though strictly dominated by the geometric bound $W_0 > H^4$).*

*(Scope and novelty note relative to `GF-682` §3 and `GF-702` §4:* The stronger exponential weight floor $W_0 \ge 2^\Delta + 1 > H^4$ and linear-in-$H$ span floor $\Delta \ge (H - 5)/3$ follow from **geometry alone**, by applying `GF-682` §3's four-point Gap Theorem directly to all $D \ge 2$ consecutive boundary kink times on the original active pair (without needing any subpair tie). The algebraic invariant $M_0$ is a separate structural ingredient: it independently gives the $J$-free superlinear bound $W_0 > \frac{k r^{e - 5/2}}{11 B_r}$ for $e \ge 4$ even at $k = 1$ (breaking `GF-702` (6)'s $5 W_0 < r$ ceiling algebraically), and supplies the exact congruence and endpoint-drift identity used in Theorem 2.2.)*

*Proof.*
(1) First bound $k$: $H k = \nu \le P \lambda_z + A_r \le \frac{H(r - 1)}{J} 2^{-N} + A_r$, so dividing by $H = r^{e - 1} \ge r$ gives $1 \le k \le \frac{r - 1}{J} 2^{-N} + \frac{4 B_r}{\sqrt{r}} < r$, whence $r \nmid k$. From `GF-702` §4, $\nu E \equiv P \Delta N' \pmod d$ yields $r \mid \Omega$ and $\Omega$ odd (only the last term in $\Omega$ is odd, since $L = 5 + m_+ \ge 5 + N$ and $s_0 \in \{2, 4\}$ are even while $s_0 - 1, r, 5, W_0$ are odd), so $|\Omega| \ge r$. Direct algebra gives
```math
\Omega - 5 W_0 = J k (s_0 - 1) 2^L + (s_0 - 1) 5 W_0 - (s_0 - 1) r \cdot 5 W_0 = (s_0 - 1)\big[J k 2^L - (r - 1) 5 W_0\big] = (s_0 - 1) M_0.
```
Since $\lambda_z = \frac{5 W_0}{2^L}(1 + \frac{1}{E})$, we have $5 W_0 = 2^L \lambda_z - \frac{5 W_0}{E}$; multiplying by $r - 1 = J P / H$ and subtracting from $J k 2^L = J \nu 2^L / H$ yields the analytic identity $M_0 = J 2^L \frac{\nu - P \lambda_z}{H} + (r - 1)\frac{5 W_0}{E}$. Because $L \ge 5$ and $r - 1$ is even, both summands of $M_0$ are even, so $M_0 \in 2\mathbb{Z}$. If $r \mid W_0$, then $r \mid (\Omega - 5 W_0) = (s_0 - 1) M_0$ with $s_0 - 1 \in \{1, 3\} < r$, forcing $r \mid M_0$ and hence $r \mid (M_0 + (r - 1) 5 W_0) = J k 2^L$; since $J \in \{1, 2, 3\} < r$ and $r > 3$ is prime, this forces $r \mid k$, contradicting $1 \le k < r$. Thus $r \nmid W_0$. Likewise $M_0 = 0$ would give $r \mid \Omega = 5 W_0$ and hence $r \mid W_0$ (as $r > 5$), the same contradiction. Therefore $M_0 \in 2\mathbb{Z} \setminus \{0\}$ and $|M_0| \ge 2$.

(2) *Geometric Gap Theorem proof for every $D \ge 2$:* By `GF-702` §1 and §4, the original active pair satisfies $32(D + 1) \le Q$, $D \ge 2$, and has consecutive boundary labels $j + 1, j + 2, \dots, j + D$ whose kink times $y_i := (-n i \bmod Q) \in [0, Q)$ ($j < i \le j + D$) all lie in $[m_-, m_+]$ of length $\Delta = m_+ - m_-$. By `GF-682` §3's Gap Theorem, the four marked exponents $\{0, n, n D, n(D + 1)\} \bmod Q$ have every circular gap at most $P + 5$ (with multiplicities retained).
- If $3\Delta \ge Q$, then $\Delta \ge Q / 3 > (Q - P - 5) / 3$ is immediate.
- Otherwise $3\Delta < Q$. Then each of the $D - 1 \ge 1$ consecutive ordinary differences $y_{i + 1} - y_i$ ($j < i < j + D$) lies in $[-\Delta, \Delta]$ and equals $-n \pmod Q$. Since $2\Delta < 3\Delta < Q$, there is at most one representative of $-n \pmod Q$ in $[-\Delta, \Delta]$, so these differences are constant with magnitude $t_0 := \min(n, Q - n) \in [1, \lfloor Q / 2 \rfloor]$ (nonzero since $\gcd(n, Q) = 1$). Thus $(D - 1) t_0 = |y_{j + D} - y_{j + 1}| \le \Delta$. Because $D \ge 2$ implies $\frac{D + 1}{D - 1} \le 3$, we get $(D + 1) t_0 \le 3(D - 1) t_0 \le 3\Delta < Q$. Negation modulo $Q$ preserves circular gaps, so up to reflection the four marked points are
  ```math
  0,\quad t_0,\quad D t_0,\quad (D + 1) t_0 \qquad \big((D + 1) t_0 \le 3\Delta < Q\big),
  ```
  in strictly increasing order inside $[0, Q)$. Their wrap-around circular gap is $Q - (D + 1) t_0 \ge Q - 3\Delta$ and by `GF-682` §3 is at most $P + 5$, hence $\Delta \ge (Q - P - 5) / 3$.

For odd $a$, $Q - P = r^e - r^{e - 1}(r - 1)/J \ge r^{e - 1} = H$; for even $a$ ($J = 1$), $Q - P = 2 r^e - r^{e - 1}(r - 1) = H(r + 1) > H$. In both parities $\Delta \ge (Q - P - 5) / 3 \ge (H - 5) / 3$, and since $m_- < m_+$ both contribute to $W_0$, we have $W_0 \ge 2^\Delta + 1$. Because $\frac{d}{dx}(\frac{x - 5}{3} - 4\log_2 x) = \frac{1}{3} - \frac{4}{x\ln 2} > 0$ for $x \ge 18$ and $\frac{128 - 5}{3} = 41 > 28 = 4\log_2 128$, the inherited size $H \ge r > 2^{67\,108\,863} > 128$ (together with $2\log_2 r \ge B_r$ for every $r \ge 2$) gives $\Delta \ge \frac{H - 5}{3} > 4\log_2 H \ge 2(e - 1) B_r$ and $W_0 \ge 2^\Delta + 1 > 2^{4\log_2 H} = H^4$.

*Independent algebraic bound from $|M_0| \ge 2$ ($e \ge 3$):* From $P \lambda_z \ge H k - A_r = H k(1 - \frac{A_r}{H k})$ with $\frac{A_r}{H k} < \frac{1}{1000}$, we obtain
```math
J 2^L = \frac{J \cdot 5 W_0(1 + 1/E)}{\lambda_z} \le \frac{5 W_0(r - 1)(1 + 1/E)}{k(1 - A_r/(H k))} < \frac{5.006\, W_0(r - 1)}{k}.
```
Substituting this into $|M_0| \ge 2$ and using $4(5.006) < 5(4.005) < 21$ (with the remaining $E^{-1}$ tail negligible since $E \ge 2^{r^e} - 1$ and $k < r$) gives
```math
2 \le |M_0| \le J 2^L \frac{A_r}{H} + (r - 1)\frac{5 W_0}{E}
< 5 W_0 \left(\frac{4.005\, B_r}{k\, r^{e - 5/2}} + \frac{r - 1}{E}\right)
< \frac{21\, W_0\, B_r}{k\, r^{e - 5/2}} \qquad (e \ge 3),
```
yielding $W_0 > \frac{k\, r^{e - 5/2}}{11\, B_r}$ for every $e \ge 3$. $\square$

### 2.2 Complete Exclusion of Two-Kink ($D = 2$) Active Pairs for Infinite Families of $d = r^e$ ($e \ge 3$)

**Theorem 2.2 (Forced prime-power arithmetic and complete exclusion of $D = 2$ for infinite classes of $d = r^e$, $e \ge 3$).**
1. **Large first-gap rigidity ($e \ge 3$):** *Suppose $d = r^e$ ($r > 3$ prime, $e \ge 3$) has an active pair with $D \ge 2$ kinks whose first kink-time gap satisfies $m_2 - m_1 \ge \mathrm{bits}(r) + 5$. Then necessarily*
   ```math
   J k 2^{5 + m_1} = 5(r - 1), \qquad
   2^{N + 5} \mid (r - 1), \qquad
   5 \mid k, \qquad
   J = 2, \qquad
   a \text{ odd } (c = 1,\ s_0 = 2).
   ```
   *(For $e = 2$, the identical conclusion holds whenever $m_2 - m_1 \ge \mathrm{bits}(r) + 5$ and $k \ge 22\sqrt{r}\,\mathrm{bits}(r)$.)*
2. **Unconditional exclusion of ALL two-kink ($D = 2$) active pairs for infinite families of repeated prime powers:** *For every $d = r^e$ ($r > 3$ prime, $e \ge 2$), any two-kink active pair ($D = 2$) has first gap equal to its full span $\Delta := m_+ - m_- = m_2 - m_1$, so Theorem 2.1(2) immediately forces $m_2 - m_1 = \Delta \ge \frac{r^{e - 1} - 5}{3} \gg \mathrm{bits}(r) + 5$. Consequently, for **every $e \ge 3$**, no two-kink ($D = 2$) active pair can exist for any repeated prime power $d = r^e$ satisfying ANY of:*
   - *even numerator $a$,*
   - *full unit orbit $J = 1$ or index $J = 3$,*
   - *$r \not\equiv 1 \pmod{2^{N + 5}}$ (in particular **all** primes $r \equiv 3, 5, 7 \pmod 8$).*
   *In the sole surviving subcase ($J = 2$, $a$ odd, $r \equiv 1 \pmod{2^{N + 5}}$), any $D = 2$ active pair further forces $M_0 = -5(r - 1) < 0$ (hence $\nu - P \lambda_z < 0$, a strict net increase of drift between the endpoints $z_l$ and $z_s$, though the drift function itself drops by $1/P$ at each intervening visit rather than increasing monotonically throughout $(z_l, z_s)$) and $2^{\Delta - 1} \equiv -1 \pmod r$.*

*Proof.*
(1) Write $\lambda_z = \frac{5}{2^{5 + m_1}}(1 + S)(1 + \frac{1}{E})$ where $S := \sum_{t=2}^D 2^{-(m_t - m_1)}$ satisfies $0 < S < 2^{1 - (m_2 - m_1)}$ by distinctness of $m_2 < \dots < m_D$. From $|\nu - P \lambda_z| \le A_r$, dividing by $H$ and multiplying by $J 2^{5 + m_1}$ yields
```math
\Big|J k 2^{5 + m_1} - 5(r - 1)\Big| \le 5(r - 1)\left(S + \frac{1 + S}{E}\right) + J 2^{5 + m_1}\frac{A_r}{H}.
```
Since $m_2 - m_1 \ge \mathrm{bits}(r) + 5$ and $r < 2^{\mathrm{bits}(r)}$, we have $S < 2^{-4 - \mathrm{bits}(r)} < \frac{1}{16 r}$, so $5(r - 1) S < \frac{5}{16}$ and $5(r - 1)\frac{1 + S}{E} < \frac{1}{16}$. Moreover, $P \lambda_z \ge H k - A_r$ gives $J 2^{5 + m_1} \le \frac{5(r - 1)(1 + S)(1 + 1/E)}{k - A_r/H} < \frac{5.32(r - 1)}{k}$, so for $e \ge 3$ (and $r > 2^{67\,108\,863}$, certified in [`verify.py`](verify.py)),
```math
J 2^{5 + m_1}\frac{A_r}{H} < \frac{22\,\mathrm{bits}(r)}{k\, r^{e - 5/2}} \le \frac{22\,\mathrm{bits}(r)}{\sqrt{r}} < \frac{1}{16}.
```
Hence for $e \ge 3$ (and likewise for $e = 2$ under the stronger threshold $k \ge 352\sqrt{r}\,\mathrm{bits}(r)$), the integer $J k 2^{5 + m_1} - 5(r - 1)$ has magnitude $< \frac{5}{16} + \frac{1}{16} + \frac{1}{16} = \frac{7}{16} < 1$, forcing $J k 2^{5 + m_1} = 5(r - 1)$. For $e = 2$ under the weaker threshold $k \ge 22\sqrt{r}\,\mathrm{bits}(r)$, the third error term is strictly $< 1$, giving magnitude $< \frac{5}{16} + \frac{1}{16} + 1 = \frac{11}{8} < 2$; because $5 + m_1 \ge 5$ and $r - 1$ is even, $J k 2^{5 + m_1} - 5(r - 1)$ is an **even** integer, so magnitude $< 2$ still forces $J k 2^{5 + m_1} = 5(r - 1)$.

Because all intermediate optimizing words agree on the first $N$ bits, $m_1 \ge N \ge 67\,108\,864$, so $2^{N + 5} \mid 5(r - 1)$ and thus $2^{N + 5} \mid (r - 1)$. In particular $r \equiv 1 \pmod 8$, so by quadratic reciprocity $\left(\frac{2}{r}\right) = (-1)^{(r^2 - 1)/8} = +1$; hence $2$ is a quadratic residue modulo $r$, $\mathrm{ord}_r(2) \mid (r - 1)/2$, $\mathrm{ord}_{r^e}(2) \mid \varphi(r^e)/2$, and $2 \mid J$. Since $J \in \{1, 2, 3\}$, this forces $J = 2$. Because even numerator $a$ requires $J = 1$ (`GF-682` / `GF-692`), $a$ must be odd ($c = 1, s_0 = 2$). Finally $5 \mid 2 k \cdot 2^{5 + m_1}$ gives $5 \mid k$.

(2) For $D = 2$, there are only two kink times $m_1 < m_2$, so the first gap $m_2 - m_1$ equals the full span $\Delta = m_+ - m_-$ (with Gap Theorem marks $\{0, n, 2n, 3n\} \bmod Q$ and $\Delta \in \{t_0, Q - t_0\}$). By Theorem 2.1(2), $m_2 - m_1 = \Delta \ge \frac{r^{e - 1} - 5}{3} > \mathrm{bits}(r) + 5$ (which already holds for all $r \ge 41$). Applying (1) proves all stated exclusions. In the surviving subcase ($D = 2, J = 2, s_0 = 2$), $W_0 = 2^\Delta + 1$ and $L = 5 + m_1 + \Delta$, so substituting $J k 2^{5 + m_1} = 5(r - 1)$ yields $M_0 = (J k 2^{5 + m_1} - 5(r - 1))2^\Delta - 5(r - 1) = -5(r - 1) < 0$ (hence $\nu - P \lambda_z < 0$ from Theorem 2.1(1), giving a strict net increase of drift between the endpoints $z_l$ and $z_s$, whereas the drift function drops by $1/P$ at each visit and is not strictly increasing throughout the interval) and $\Omega = 5 W_0 + M_0 = 5(2^\Delta + 2 - r) \equiv 0 \pmod r$, giving $2^{\Delta - 1} \equiv -1 \pmod r$. $\square$

**Preserved hierarchy and *Profile v2* confirmation:** Every result in §§1–2 strengthens necessary conditions under the rational global-minimizer hypothesis while preserving the strict separation between local score tie ($F = 0$), global activity (maximizing over all sweep pieces at $t$), opposite-drift strict local minimality, and global minimization over all cuts. **No automatic change to *Profile v2*** (`2612.signed-discrepancy-binary-champernowne` v2) is required.

---

## 3. H2 · Critical Saturation at $\varepsilon = 1/2$: Global $c = 101/100$ Witness and Universal $\sqrt{2 I(1/2)}$ Variational Ceiling

### 3.1 Exact $\varepsilon = 1/2$ Parameters, Envelopes, and Finite Attainment vs. Doubly-Exponential Approach

Reproducing [`GF-699`](../../phase96/Saturation/README.md) §§1–2 at $\varepsilon = 1/2$ (independently re-certified in [`verify.py`](verify.py)):
- The unique interior minimizer $p_*(1/2) \in (\frac{1}{4}, \frac{1}{3})$ of $f(p) = D_{\mathrm{KL}}(p + \frac{1}{2} \,\|\, p)$, its optimal Chernoff tilt $M'(\frac{1}{2}) = t_* := \frac{1}{2 p_*(1 - p_*)}$, minimum rate $I(\frac{1}{2})$, and single-base saturation floor $\sqrt{2 I(\frac{1}{2})}$ satisfy
  ```math
  10^{15}\, p_*\left(\frac{1}{2}\right) \in \big(324{,}619{,}762{,}202{,}819,\ 324{,}619{,}762{,}202{,}820\big),
  ```
  ```math
  10^{15}\, I\left(\frac{1}{2}\right) \in \big(532{,}297{,}908{,}891{,}999,\ 532{,}297{,}908{,}892{,}000\big),
  ```
  ```math
  10^{12}\, M'\left(\frac{1}{2}\right) \in \big(2{,}280{,}587{,}294{,}132,\ 2{,}280{,}587{,}294{,}133\big),
  ```
  ```math
  10^{15} \sqrt{2 I\left(\frac{1}{2}\right)} \in \big(1{,}031{,}792{,}526{,}520{,}714,\ 1{,}031{,}792{,}526{,}520{,}715\big),
  ```
  with $\frac{1}{2} < I(\frac{1}{2}) < \frac{1}{2}\ln 3 < \ln 2$ and $\sqrt{2 I(\frac{1}{2})} > 1$.
- **Global vs. eventual vs. Big-$O$ critical envelopes:** $\mathcal{M}_c^{\mathrm{glob}} \subsetneq \mathcal{M}_c^{\mathrm{ev}} \subsetneq \mathcal{M}_c^{\mathrm{O}}$ strictly as measure classes; Lebesgue convex dilution makes class-infimum lower rates coincide ($\lambda_{-, R}^{\mathrm{glob}} = \lambda_{-, R}^{\mathrm{ev}} = \lambda_{-, R}$), whereas single-law singular $\mu$-a.e. counterexamples ($\mu \perp \mathrm{Leb}$) genuinely separate $\mathcal{M}_c^{\mathrm{glob}}$ from $\mathcal{M}_c^{\mathrm{ev}}$ and $\mathcal{M}_c^{\mathrm{O}}$.
- **Finite attainment vs. doubly-exponential approach:** `GF-699` Theorem 1.3 gives $0 \le I(\frac{1}{2}) - \lambda_{-, R}(c, \frac{1}{2}) \le e^2 \exp(-\exp(c/10{,}000))$ for all $c \ge 140{,}000$ across all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$; this proves $\lambda_{-, R}(c, \frac{1}{2}) \to I(\frac{1}{2})$ doubly exponentially as $c \to \infty$ and does **not** settle finite saturation $c_{\mathrm{sat}, R}^-(\frac{1}{2}) < \infty$.
- **Unit-$c$ Jackson witness reproduced:** `GF-699` Proposition 2.1 (`m_1 = 128, m_2 = 512`, $\mu_* = \frac{77{,}442{,}867{,}631{,}060{,}319}{80{,}294{,}198{,}096{,}097{,}280} > \frac{241}{250}$, $\lambda = \frac{133}{250} = 0.532 < I(\frac{1}{2})$, $N_1 = 16{,}000$) gives $\mu \in \mathcal{M}_1^{\mathrm{glob}}$ with $\underline{\rho}_R(x, \frac{1}{2}) \le \frac{133}{250}$ $\mu$-a.e.

### 3.2 Closed-Form Global Singular Jackson Witness Strictly Past $c = 1$ ($c = 101/100$)

To perform our bounded test of Option (b) cleanly, we first push the explicit closed-form zero-leakage global singular witness strictly past $c = 1$ — verifying both its singularity mechanism and its margin away from the $L^2$-density trap $\lambda > \kappa\log L_B$ — while keeping strictly visible that it remains inside $(1, \sqrt{2 I(1/2)})$.

**Proposition 3.1 (Explicit zero-leakage global singular witness in $\mathcal{M}_{101/100}^{\mathrm{glob}}$ at $\varepsilon = 1/2$).** *Retain the zero-leakage degree-$254$ Jackson minorant $\psi_{\mathrm{J}}(t) := \frac{G_{128}(t - 1/256) - 44{,}096{,}486}{128^4 - 44{,}096{,}486} \le \mathbf{1}_{[0, 1/128)}(t)$ of `GF-699` Proposition 2.1 ($p = \frac{1}{128}$, $M_{\mathrm{cap}} = 44{,}096{,}486$), and pair it with the sharper degree-$2046$ Jackson bump*
```math
B_{\mathrm{J}}^{(2)}(t) := \frac{2047}{2048}\,\frac{G_{1024}(t - 1/256)}{\widehat{G_{1024}}(0)} + \frac{1}{2048} \ge \frac{1}{2048} > 0.
```
*Set $\kappa := \frac{514}{1000} = \frac{257}{500}$ and $\lambda := \frac{2661}{5000} = 0.5322 < I(\frac{1}{2})$.*
1. **Exact rational moments and avoidance of the $L^2$-density trap:** *Dual certification in [`verify.py`](verify.py) (exact Fourier convolution over $\mathbb{Q}$ and alias-free $4096$-node spatial quadrature modulo the Lucas-certified $242$-bit Pierpont prime $p_{\mathrm{big}} = 3^{137}\cdot 2^{24} + 1$) establishes*
   ```math
   \mu_* = \int_0^1 \psi_{\mathrm{J}}(t) B_{\mathrm{J}}^{(2)}(t)\,dt = \frac{3{,}481{,}860{,}473{,}101{,}517}{3{,}514{,}925{,}668{,}270{,}080} > \frac{99}{100},
   \qquad
   0 < \sigma_*^2 < \frac{1}{500},
   ```
   ```math
   L_B := \big\|\widehat{B_{\mathrm{J}}^{(2)}}\big\|_{\ell^1(\mathbb{Z})} = \frac{2{,}197{,}950{,}212{,}779}{1{,}431{,}656{,}448} < 1536 < 2048,
   \qquad
   \kappa\log L_B > \frac{7}{2} > \lambda
   ```
   *(staying far outside `GF-699` Theorem 4.2(3)'s $L^2$-density trap $\lambda > \kappa\log L_B$).*
2. **Global $c = \frac{101}{100}$ envelope, checked singularity $\mu \perp \mathrm{Leb}$, and four-range deficit:** *In `GF-689` §3.2 (`d_0 = 254, d = 2046`), for any sequence $(N_j)_{j \ge 1}$ of multiples of $1000$ with $N_1 \ge 10{,}000$, $H_j = \lceil e^{\lambda N_j} \rceil > 10(1 + \sum_{k < j} D_k)$, and $(\log 2048)\sum_{k < j} m_k \le \frac{1}{1000}\lambda N_j$ ($m_j = \kappa N_j$), the weak-$*$ limit $\mu = \lim_{M \to \infty}(\prod_{k=1}^M P_k)\,dx$ is an atomless singular $\mu$-a.s. absolutely normal probability measure ($\mu \perp \mathrm{Leb}$) belonging to $\mathcal{M}_{101/100}^{\mathrm{glob}}$:*
   ```math
   \big|\widehat{\mu}(h)\big| \le \exp\!\left({-}\frac{101}{100}\sqrt{\log |h|}\right) \quad (\forall h \in \mathbb{Z} \setminus \{0\}),
   \qquad
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/2)}{N} \le \frac{2661}{5000} < I\left(\frac{1}{2}\right)\ (\mu\text{-a.e.})
   ```
   *simultaneously across all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$.*

*Proof.* On each shell $\mathcal{S}_j = [\frac{1}{2} H_j, 2 D_j]$ ($D_j = (2 H_j)^{m_j + 1}$), `GF-689` Lemma 3.1 gives $|\widehat{\mu}(h)| \le 2048^{\sum_{k < j} m_k} \cdot \frac{2 \cdot 2046^2 \kappa N_j}{H_j} \le 2 \cdot 2046^2 \kappa N_j \exp(-\frac{999}{1000}\lambda N_j)$, while $\log |h| \le \kappa\lambda N_j^2 + (\kappa + \lambda) N_j + 2$. Dividing the target inequality $\frac{999}{1000}\lambda N - \log(2\cdot 2046^2 \kappa N) > \frac{101}{100}\sqrt{\kappa\lambda N^2 + (\kappa + \lambda) N + 2}$ by $N > 0$, the left side strictly increases on $N \ge 10{,}000$ while the right side strictly decreases; [`verify.py`](verify.py) certifies strict inequality at $N_1 = 10{,}000$, proving $\mu \in \mathcal{M}_{101/100}^{\mathrm{glob}}$ (and $\widehat{\mu}(h) = 0$ for nonzero $h$ off $\bigcup_j \mathcal{S}_j$). Continuous-penalty Borel–Cantelli (`GF-689` §3.2) yields $\max_{H_j \le b < 2 H_j} A_{j, b}(x) > \frac{99}{100}$ eventually $\mu$-a.e., forcing
```math
D_{N_j}^\star\big(x; b_j(x)\big) \ge \kappa\cdot\frac{99}{100} - \frac{1}{128} = \frac{200{,}419}{400{,}000} > \frac{1}{2},
```
hence $\underline{\rho}_R(x, \frac{1}{2}) \le \frac{2661}{5000} < I(\frac{1}{2})$ $\mu$-a.e. Because $\underline{\rho}_R(x, \frac{1}{2}) = I(\frac{1}{2})$ holds $\mathrm{Leb}$-a.e. (`GF-663`), $\mu$ and $\mathrm{Leb}$ concentrate on disjoint Borel sets, certifying $\mu \perp \mathrm{Leb}$. $\square$

*(Scope note:* Proposition 3.1 improves the explicit closed-form global witness from $c = 1$ (`GF-699` Prop. 2.1) to $c = \frac{101}{100} > 1$, but still satisfies $c = 1.01 < \sqrt{2 I(\frac{1}{2})} \approx 1.03179$ and does **not** raise the theoretical floor $\sqrt{2 I(\frac{1}{2})}$.)*

### 3.3 Universal $\sqrt{2 I(1/2)}$ Variational Obstruction Across ALL Early-Prefix Degree-Bounded Multi-Base Stage Densities

Why can an early-prefix multi-base stage density $P_j$ with $\deg(P_j) < H_j^{\lfloor \kappa N_j \rfloor + 1}$ **never** cross $\sqrt{2 I(1/2)}$ under `GF-699` Theorem 4.2(1)–(2)'s scoped hypotheses, even at intermediate $\kappa \in (0, 1)$ and full early bias $q_{\mathrm{early}} = 1$ (the exact regime left open by `GF-699` Theorem 4.2(2), which assumed $\delta \downarrow 0$ and $q_{\mathrm{early}} \le q_{\max} < 1$)?

For $(\kappa, p, q_{\mathrm{early}}) \in (0, 1) \times (0, \frac{1}{2}) \times (p, 1]$, define the **effective bias depth** $u := \kappa \frac{q_{\mathrm{early}} - p}{1 - p} \in (0, \kappa]$, the **maximum tail-probe fraction** $\alpha_{\max} := \frac{q_{\mathrm{early}} - p}{1 - p} \in (0, 1]$ (so $u = \alpha_{\max}\kappa$), and the exact late-orbit KL rate
```math
E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}}) := \begin{cases}
(1 - \kappa) D_{\mathrm{KL}}\!\left(\dfrac{p + 1/2 - \kappa q_{\mathrm{early}}}{1 - \kappa} \,\middle\|\, p\right) & \text{if } \dfrac{p + 1/2 - \kappa q_{\mathrm{early}}}{1 - \kappa} \in (p, 1], \\[8pt]
0 & \text{if } \dfrac{p + 1/2 - \kappa q_{\mathrm{early}}}{1 - \kappa} \le p, \\[4pt]
+\infty & \text{if } \dfrac{p + 1/2 - \kappa q_{\mathrm{early}}}{1 - \kappa} > 1.
\end{cases}
```
For fixed $t > 0$ and $u \in [0, \frac{1}{2}]$, put $w(u, t) := \frac{(1 - u)(e^t - 1)}{t}$ and
```math
g(u, t) := \inf_{p \ge 0} \Big[t\big(p + \tfrac{1}{2} - u\big) - (1 - u)\ln\big(1 + p(e^t - 1)\big)\Big]
= \begin{cases}
t(\frac{1}{2} - u) + (1 - u) - \frac{t}{e^t - 1} - (1 - u)\ln w(u, t) & (w(u, t) > 1), \\[4pt]
t(\frac{1}{2} - u) & (w(u, t) \le 1).
\end{cases}
```

**Theorem 3.2 (Universal 2-tilt concavity obstruction capping early-prefix multi-base stage densities strictly below $\sqrt{2 I(1/2)}$).**
1. **Exact universal variational inequality:** *For **every** $\kappa \in (0, 1)$, **every** $p \in (0, \frac{1}{2})$, **every** $q_{\mathrm{early}} \in (p, 1]$, and **every** $\lambda \in (0, I(\frac{1}{2})]$ with $E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}}) < \infty$:*
   - *If $0 < u < \frac{1}{2}$ ($u = \kappa\frac{q_{\mathrm{early}} - p}{1 - p}$), then*
     ```math
     E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}})
     \ge (1 - u) D_{\mathrm{KL}}\!\left(\frac{p + 1/2 - u}{1 - u} \,\middle\|\, p\right)
     \ge \max\!\Big(g(u, t_*),\ g\big(u, \tfrac{5}{4}\big)\Big)
     > I\left(\frac{1}{2}\right)\big(1 - \sqrt{2 u}\big) + \frac{2}{5}\min\!\left(u,\ \frac{1}{2} - u\right),
     ```
     *where $t_* = M'(\frac{1}{2}) = \frac{1}{2 p_*(1/2)(1 - p_*(1/2))}$.*
   - *Consequently, for **all** $u \in (0, 1)$ (including $u \ge \frac{1}{2}$, where $q_{\mathrm{late}} \le p$ forces $u \ge \frac{1}{2(1 - p)} > \frac{1}{2}$),*
     ```math
     \frac{\lambda - E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}})}{\sqrt{u \lambda}}
     \le \frac{I(\frac{1}{2}) - E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}})}{\sqrt{u\, I(\frac{1}{2})}}
     < \sqrt{2 I\left(\frac{1}{2}\right)} \approx 1.03179.
     ```
   *By complement symmetry $(p, q_{\mathrm{early}}) \mapsto (1 - p, 1 - q_{\mathrm{early}})$, the identical bound holds for deficit deviations on every arc of length $p \in (\frac{1}{2}, 1)$.*
2. **Scoped stage-uniform decay consequence (upgrading `GF-699` Theorem 4.2(2) to the full parameter cube):** *Fix $(\kappa, p, q_{\mathrm{early}}) \in (0, 1) \times (0, \frac{1}{2}) \times (p, 1]$ and $\lambda \in (0, I(\frac{1}{2}))$ with $E_{\mathrm{late}} < \lambda$. Along a sequence $N_j \to \infty$, let $P_j \ge 0$ ($\int_{\mathbb{T}} P_j = 1$) satisfy $\deg(P_j) < H_j^{m_j + 1}$ ($H_j = \lceil e^{\lambda N_j} \rceil$, $m_j = \lfloor \kappa N_j \rfloor$). Suppose (a) on an event $E_j$ of $P_j$-mass $\ge \theta_0 > 0$, at least $K_j$ bases in $[H_j, 2 H_j)$ achieve early hit fraction $\ge q_{\mathrm{early}}$ on $[0, m_j]$, under the explicit count assumption $K_j \ge \exp(E_{\mathrm{late}} N_j - o(N_j))$ (matching the lower bound forced by `GF-699` Theorem 4.2(1) when a predetermined base list or a post-selection conditional tail bound is paired with positive $P_j$-probability $\ge \theta_1 > 0$ of achieving late hit fraction $\ge q_{\mathrm{late}}$ — neither a predetermined list alone nor an early-hit lower bound forces this count, and unrestricted adaptive $|S(x)| = K_j$ does not force it either); and (b) for every $\alpha \in (0, \alpha_{\max})$, choosing a fixed smooth majorant $\psi_\alpha \ge \mathbf{1}_{[0, p)}$ with $\widehat{\psi_\alpha}(0) = p + \frac{1}{2}\gamma(\alpha)$ ($\gamma(\alpha) := \frac{q_{\mathrm{early}} - p - \alpha(1 - p)}{2(1 - \alpha)} > 0$) and letting $\psi_0 := \psi_\alpha - \widehat{\psi_\alpha}(0)$ be its centered (zero-mean) version, the tail averages $A_{b, \alpha}(x) := \frac{1}{m_j - s_j + 1}\sum_{i=s_j}^{m_j} \psi_0(b^i x)$ ($s_j = \lceil \alpha m_j \rceil$) satisfy the all-base negative-part bound $\sum_{b=H_j}^{2 H_j - 1}\mathbb{E}_{P_j}[(A_{b, \alpha})_-] \le \frac{1}{4}\theta_0 \gamma(\alpha) K_j$. Then any stage-uniform critical envelope $|\widehat{P_j}(\xi)| \le e^{-c\sqrt{\log |\xi|}}$ ($\xi \ne 0$, all large $j$) satisfies*
   ```math
   c \le \frac{\lambda - E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}})}{\sqrt{u \lambda}} < \sqrt{2 I\left(\frac{1}{2}\right)}.
   ```

*Proof.*
(1) Write $c_0 := \frac{1}{2} - u(1 - p)$ and $x := 1 - \kappa \in (0, 1 - u]$ (since $u = \kappa\frac{q_{\mathrm{early}} - p}{1 - p} \le \kappa$). Then $q_{\mathrm{late}} = p + \frac{c_0}{x}$.
- If $u \ge \frac{1}{2}$: when $c_0 \le 0$ ($E_{\mathrm{late}} = 0$), $u \ge \frac{1}{2(1 - p)} > \frac{1}{2}$ gives $\frac{\lambda}{\sqrt{u\lambda}} = \sqrt{\lambda/u} \le \sqrt{2(1 - p) I(\frac{1}{2})} < \sqrt{2 I(\frac{1}{2})}$; when $c_0 > 0$, $E_{\mathrm{late}} > 0$ gives $\frac{\lambda - E_{\mathrm{late}}}{\sqrt{u\lambda}} < \sqrt{2\lambda} \le \sqrt{2 I(\frac{1}{2})}$.
- Now assume $0 < u < \frac{1}{2}$, so $c_0 = \frac{1}{2} - u(1 - p) > 0$. Differentiating $h(x) := x D_{\mathrm{KL}}(p + c_0/x \,\|\, p)$ ($q := p + c_0/x \in (p, 1)$) gives
  ```math
  h'(x) = D_{\mathrm{KL}}(q \,\|\, p) - (q - p)\ln\frac{q(1 - p)}{p(1 - q)} = p\ln\frac{q}{p} + (1 - p)\ln\frac{1 - q}{1 - p} = -D_{\mathrm{KL}}(p \,\|\, q) < 0.
  ```
  Since $x = 1 - \kappa \le 1 - u$, this forces $E_{\mathrm{late}}(\kappa, p, q_{\mathrm{early}}) = h(1 - \kappa) \ge h(1 - u) = (1 - u) D_{\mathrm{KL}}(\frac{p + 1/2 - u}{1 - u} \,\|\, p)$.
- Next, by the Legendre–Fenchel duality $D_{\mathrm{KL}}(q \,\|\, p) = \sup_{t \in \mathbb{R}}(t q - \ln(1 + p(e^t - 1)))$, for every $t > 0$ and $p \in (0, \frac{1}{2})$,
  ```math
  (1 - u) D_{\mathrm{KL}}\!\left(\frac{p + 1/2 - u}{1 - u} \,\middle\|\, p\right)
  \ge t\big(p + \tfrac{1}{2} - u\big) - (1 - u)\ln\big(1 + p(e^t - 1)\big)
  \ge g(u, t).
  ```
  Computing derivatives of $g(u, t)$ with respect to $u$: on $\{w(u, t) > 1\}$, $\partial_u g = \ln w(u, t) - t$ and $\partial_u^2 g = -\frac{1}{1 - u} < 0$; on $\{w(u, t) \le 1\}$, $\partial_u g = -t$; at $w(u, t) = 1$, $\ln w(u, t) - t = -t$. Hence $u \mapsto g(u, t)$ is $C^1$ and concave on $[0, \frac{1}{2}]$. Meanwhile $r(u) := I(\frac{1}{2})(1 - \sqrt{2 u})$ has $r''(u) = \frac{I(1/2)}{2 u \sqrt{2 u}} > 0$, so $h_t(u) := g(u, t) - r(u)$ is continuous and **strictly concave** on $[0, \frac{1}{2}]$.
- Evaluating $h_{t_*}$ on $[0, \frac{1}{4}]$ and $h_{5/4}$ on $[\frac{1}{4}, \frac{1}{2}]$:
  - At $u = 0$: $g(0, t_*) = \inf_{p \ge 0}(t_*(p + \frac{1}{2}) - \ln(1 + p(e^{t_*} - 1))) = I(\frac{1}{2}) = r(0)$, so $h_{t_*}(0) = 0$.
  - At $u = \frac{1}{4}$: [`verify.py`](verify.py) certifies $h_{t_*}(\frac{1}{4}) > \frac{1}{10}$ and $h_{5/4}(\frac{1}{4}) > \frac{1}{10}$.
  - At $u = \frac{1}{2}$: [`verify.py`](verify.py) certifies $\frac{1}{2}(e^{5/4} - 1) < \frac{5}{4}$, so $w(\frac{1}{2}, \frac{5}{4}) < 1$, $g(\frac{1}{2}, \frac{5}{4}) = 0 = r(\frac{1}{2})$, and $h_{5/4}(\frac{1}{2}) = 0$.
  By concavity on $[0, \frac{1}{4}]$ and $[\frac{1}{4}, \frac{1}{2}]$, $h_{t_*}(u) \ge 4 h_{t_*}(\frac{1}{4}) u > \frac{2}{5} u$ on $(0, \frac{1}{4}]$ and $h_{5/4}(u) \ge 4 h_{5/4}(\frac{1}{4})(\frac{1}{2} - u) > \frac{2}{5}(\frac{1}{2} - u)$ on $[\frac{1}{4}, \frac{1}{2})$. Rearranging $E_{\mathrm{late}} > I(\frac{1}{2})(1 - \sqrt{2 u})$ gives $\frac{I(1/2) - E_{\mathrm{late}}}{\sqrt{u I(1/2)}} < \sqrt{2 I(\frac{1}{2})}$, and $\lambda \mapsto \frac{\lambda - E_{\mathrm{late}}}{\sqrt{u\lambda}}$ is strictly increasing on $\lambda > 0$.

(2) Fix any $\alpha \in (0, \alpha_{\max})$. By smoothness of $\psi_\alpha$, its centered version $\psi_0 = \psi_\alpha - \widehat{\psi_\alpha}(0)$ has finite $\ell^1$ Fourier norm $L_0(\alpha) := \sum_{h \ne 0} |\widehat{\psi_0}(h)| < \infty$. If base $b$ achieves $\ge q_{\mathrm{early}}(m_j + 1)$ hits in $[0, m_j]$, then at most $s_j = \lceil \alpha m_j \rceil$ hits occur in $[0, s_j)$, leaving hit fraction $\ge \frac{q_{\mathrm{early}} - \alpha}{1 - \alpha} - O(N_j^{-1}) > p + \gamma(\alpha)$ on $[s_j, m_j]$; since $\psi_\alpha \ge \mathbf{1}_{[0, p)}$ and $\widehat{\psi_\alpha}(0) = p + \frac{1}{2}\gamma(\alpha)$, this gives $A_{b, \alpha}(x) \ge \frac{1}{2}\gamma(\alpha)$ for large $N_j$. Subtracting the all-base negative-part bound leaves $\sum_{b = H_j}^{2 H_j - 1} \mathbb{E}_{P_j}[A_{b, \alpha}] \ge \frac{1}{4}\theta_0 \gamma(\alpha) K_j$, so coefficient extraction as in `GF-699` Theorem 4.2(2) produces $(b_*, i_*, h_*)$ with $b_* \in [H_j, 2 H_j)$, $i_* \ge s_j$, $h_* \ne 0$, and
```math
\big|\widehat{P_j}(h_* b_*^{i_*})\big|
\ge \frac{\theta_0 \gamma(\alpha)}{4 L_0(\alpha)}\cdot\frac{K_j}{H_j}
\ge \exp\!\Big({-}(\lambda - E_{\mathrm{late}}) N_j - o(N_j)\Big).
```
Meanwhile $i_* \ge s_j = \lceil \alpha \lfloor \kappa N_j \rfloor \rceil \ge \alpha\kappa N_j - \alpha$, $|h_*| \ge 1$, and $b_* \ge H_j \ge e^{\lambda N_j}$ yield $\log|h_* b_*^{i_*}| \ge \alpha\kappa\lambda N_j^2 - O(N_j)$. Comparing against $|\widehat{P_j}(h_* b_*^{i_*})| \le \exp(-c\sqrt{\log|h_* b_*^{i_*}|})$, dividing by $N_j$, and taking $N_j \to \infty$ forces $c \le \frac{\lambda - E_{\mathrm{late}}}{\sqrt{\alpha\kappa\lambda}}$. Letting $\alpha \uparrow \alpha_{\max}$ ($\alpha\kappa \uparrow u$) yields $c \le \frac{\lambda - E_{\mathrm{late}}}{\sqrt{u\lambda}} < \sqrt{2 I(\frac{1}{2})}$. $\square$

### 3.4 Scope Boundaries: Package E vs. Critical Saturation & Expanded *BaseRange* Clearance

1. **Why Package E does not settle critical saturation:** Package E's stretched-exponential hypothesis $T_\mu(\exp u) \le C \exp(-c\sqrt{u}\,(\log u)^2)$ is strictly stronger than the critical envelope $T_\mu(H) \le C \exp(-c\sqrt{\log H})$ — it already lies inside the universal $\forall A > 0$ regime proved in [`GF-674`](../../phase94/Fourier/Lower/README.md). Therefore no fluctuation or discrepancy theorem under Package E's hypothesis implies finite critical saturation $c_{\mathrm{sat}, R}^-(\frac{1}{2}) < \infty$, which remains `Open`.
2. **Expanded *BaseRange* clearance confirmed:** All registered Phase 94–96 foundations — [`GF-674`](../../phase94/Fourier/Lower/README.md), [`GF-675`](../../phase94/Fourier/Boundary/README.md) (`BA-364`, retaining qualifications `R1`–`R7`), [`GF-689`](../../phase95/Critical/README.md) (`BA-370`), and [`GF-699`](../../phase96/Saturation/README.md) (`BA-373`) — together with **expanded *BaseRange*** retain **zero mathematical defects and zero release holds**.

---

## 4. Dependencies, Preserved Boundaries, and Exact Zero-Float Verification

### 4.1 Input & Nearest-Prior-Work Table

| Source / Result | Evidence Status | Role in Package H |
| --- | --- | --- |
| [`GF-682`](../../phase94/Binary/README.md) | `Paper proof` + `Finite certificate` | Four-power Gap Theorem (used in Theorem 2.1(2) for every $D \ge 2$ to force $\Delta \ge (Q - P - 5)/3 \ge (r^{e-1} - 5)/3$ and $W_0 \ge 2^\Delta + 1 > H^4$, and specialized to $D = 2$ in Theorem 2.2(2)), $p = 0$, $Q < 4 P$, localization. |
| [`GF-692`](../../phase95/Binary/README.md) | `Paper proof` + `Finite certificate` | Exact score reconstruction, two-period residues, exclusion of $d = 3^e$, squarefree R2 and $r > 2^{N-1}$ for R4. |
| [`GF-702`](../../phase96/BinaryProfile/README.md) | `Paper proof` + `Finite certificate` | Perturbation bound $P w + \nu_* > b/500$, proper-subgroup drift criterion, $m_+ \ge Q - P - 6b - 5$, odd-multiple R4 test (6). |
| [`GF-674`](../../phase94/Fourier/Lower/README.md) / [`GF-675`](../../phase94/Fourier/Boundary/README.md) (`BA-364`) | `Lean-supported paper proof` / `Paper proof` | Universal $\forall A > 0$ law and sharp critical-exponent boundary; expanded *BaseRange* clearance confirmed. |
| [`GF-689`](../../phase95/Critical/README.md) (`BA-370`) / [`GF-699`](../../phase96/Saturation/README.md) (`BA-373`) | `Paper proof` + `Finite certificate` | Exact $\varepsilon = 1/2$ constants, doubly-exponential gap bound, unit-$c$ Jackson witness, and scoped early-prefix framework upgraded in Theorem 3.2. |

### 4.2 Exact Zero-Float Verifier Scope & Isolated Scratch Replay

[`verify.py`](verify.py) uses only the Python standard library with pure `int` and `fractions.Fraction` arithmetic. It audits its own source bytes and AST to forbid CR bytes, `float` or `complex` literals/names/attributes, `/` or `/=` operators, and `assert` statements, raising explicit `ValueError` on every failed check and negative control:
- **H1.1 (`certify_h1_r2`):** Rebuilds prime ($15/47$, $35/109$) and two-prime ($11/35$) proper-subgroup R2 models from scratch; verifies the exact offset-shift identity, exact barycenter defect identity with $p_{i_-} > \frac{1}{2}$, both drift-sign orientations, Legendre character-sum identity on $15/47$, the visit-index cap $i_0 \le b - 2$, and the sharper singleton-hull first-kink bound $m_- < b - \lfloor \log_2 b\rfloor + 8 < b$; and separately runs an explicit **rank-only drift/gap control** ($d = 17, a = 1, P = 8, x = 8$, coset neighbors $4, 9$, $R_x = 3$, $z_l = \frac{83}{272}$, $z_s = \frac{35}{68}$, explicitly labeled as a rank-only control rather than an active pair) that exercises the negative-left / positive-right directional-gap and barycenter-trapping branch and enforces branch coverage (`directional_gap_executed >= 1`).
- **H1.2 (`certify_h1_r4`):** Rebuilds prime-power R4 models ($6/25$, $25/121$, and the $e = 3, D = 2$ cube model $41/125$); verifies $M_0 \in 2\mathbb{Z}$, $\Omega - 5 W_0 = (s_0 - 1) M_0$, and the analytic identity for $M_0$; exhaustively verifies the general $D \ge 2$ Gap Theorem bound $3\Delta \ge Q - P - 5$ (and its intermediate step bound whenever $3\Delta < Q$) across $Q \in \{25, 49, 121, 125\}$ for all $2 \le D \le 11$ (covering both $D = 2$ and multi-kink $D \ge 3$); verifies $2 \mid (r - 1)/\mathrm{ord}_r(2)$ across all primes $r \equiv 1 \pmod 8$ up to $200$; verifies the synthetic zero-$M_0$ contradiction, exact $D = 2$ forced identities ($M_0 = -5(r - 1)$, $2^{\Delta - 1} \equiv -1 \pmod r$), the geometric $(H - 5)/3 > 4\log_2 H$ domination threshold, the independent $e \ge 3$ algebraic constant check, and Theorem 2.2's $e \ge 3$ ($7/16 < 1$) and even-parity $e = 2$ ($11/8 < 2$) localization inequalities at $N = 67\,108\,864$.
- **H2 (`certify_h2`):** Re-certifies the 15-digit enclosures for $p_*(1/2)$, $I(1/2)$, and $\sqrt{2 I(1/2)}$, 12-digit enclosure for $M'(1/2)$, doubly-exponential large-$c$ constants, zero-leakage $\sin(\pi/256)^{-4} < 44{,}096{,}486$, `GF-699` unit-$c$ witness reproduction, **dual-method certification** of the new $c = \frac{101}{100}$ Jackson witness (Fourier convolution over $\mathbb{Q}$ + alias-free $4096$-node quadrature modulo Lucas-certified $p_{\mathrm{big}} = 3^{137}\cdot 2^{24} + 1$, excess $\frac{200{,}419}{400{,}000} > \frac{1}{2}$, $\kappa\log L_B > \frac{7}{2} > \lambda$, $N_1 = 10{,}000$), and the exact 2-tilt concavity endpoints ($h_{t_*}(\frac{1}{4}) > \frac{1}{10}$, $h_{5/4}(\frac{1}{4}) > \frac{1}{10}$, $\frac{1}{2}(e^{5/4} - 1) < \frac{5}{4}$) plus five direct exact variational/complement-symmetry spot checks.
- **23 explicit negative-control `ValueError` rejections:** `7` AST source-guard rejections + `5` H1.1 rejections (including the exercised directional-gap branch) + `6` H1.2 rejections (including the general $D \ge 2$ Gap Theorem bound) + `4` H2 rejections + `1` CLI argument rejection (plus mismatch rejection on corrupted `--check` bytes).

Copy only [`verify.py`](verify.py) (and [`expected.txt`](expected.txt) for `--check`) into a fresh empty scratch directory and run:

```sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
```

Every run must exit with code `0`, empty `stderr`, and pure-LF `stdout` byte-identical to [`expected.txt`](expected.txt).
