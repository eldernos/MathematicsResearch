# Algebraic Irrationals, Pell–Ostrowski Dynamics, and Signed Complexity

Phase 28, Track E (`E1`–`E5`). Continues Phase 27 Track D ([`algebraic-quadratic-representations.md`](../phase27/algebraic-quadratic-representations.md), `GF-62`), incorporates all verified corrections and sharpenings from [Audit 3](reviews/audit-3-gf62-quad.md) (`GF-62` deep audit), and builds on the kernel-verified foundations [`CC-04`](../../docs/results.md#cc-04), [`CC-07`](../../docs/results.md#cc-07), [`CC-50`](../../docs/results.md#cc-50), [`NormalityChecker/GoldenOrbit.lean`](../../NormalityChecker/GoldenOrbit.lean), [`NormalityChecker/LogTwoTransitions.lean`](../../NormalityChecker/LogTwoTransitions.lean), [`NormalityChecker/FirstFrequency.lean`](../../NormalityChecker/FirstFrequency.lean), and [`NormalityChecker/ExpansionArchitecture.lean`](../../NormalityChecker/ExpansionArchitecture.lean) (Priority #7: quadratic-field normality equivalence). Companion standard-library exact verification script: [`scripts/phase28_algebraic_pell.py`](../../scripts/phase28_algebraic_pell.py).

---

## 0. Definitions, notation, evidence labels, Audit 3 reconciliations, and scope

**Radix, signed-complexity, and Ostrowski notation.** For $x \in \mathbb{R}$, write $\{x\} = x - \lfloor x \rfloor \in [0, 1)$, $\|x\| = \min_{m \in \mathbb{Z}} |x - m| \in [0, 1/2]$, and binary expansion $x = \lfloor x \rfloor + \sum_{m \ge 1} d_m 2^{-m}$ ($d_m \in \{0, 1\}$, not ending in $1^\infty$). Denote:

- $s_2(x; N) = \#\{1 \le m \le N : d_m = 1\}$ (**ordinary binary Hamming weight** / `1`-bit count),
- $\sigma_1(x; N) = \min\bigl\{\sum_{m=1}^N |a'_m| : a'_m \in \{-1, 0, 1\},\ x - \sum_{m \ge 1} a'_m 2^{-m} \in \mathbb{Z}\bigr\}$ (**minimal signed-binary weight**),
- $\chi_N(x) = \operatorname{nbdc}(N, x, 2) = \#\{1 \le m < N : d_m \ne d_{m+1}\}$ (**adjacent binary digit transitions / changes**),
- $p(n, x, b)$ (**subword / block complexity** in base $b$),
- $w_\pm(n)$ for the minimal signed binary (NAF; Reitwiesner 1960) weight of $n \in \mathbb{Z}$,
- $I_2 = [1/3, 2/3)$, $J_2 = [1/6, 5/6)$, $K_J(x; N) = \#\{0 \le n < N : \{2^n x\} \in J\}$, and for $r = A / q \in \mathbb{Q}$ with $q = 2^e q_{\mathrm{odd}}$ ($q_{\mathrm{odd}} \ge 3$ odd),
  ```math
  c(r) := \lim_{N \to \infty} \frac{1}{N} K_{I_2}(r; N) = \frac{1}{\operatorname{ord}_{q_{\mathrm{odd}}}(2)} \#\left\{0 \le j < \operatorname{ord}_{q_{\mathrm{odd}}}(2) : \{2^{e+j} r\} \in \left[\frac{1}{3}, \frac{2}{3}\right)\right\}.
  ```
- $D_N(x; b)$ for the extreme interval discrepancy of $(\{b^n x\})_{0 \le n < N}$, $D^+(x; b) = \limsup_N D_N(x; b)$, $D^-(x; b) = \liminf_N D_N(x; b)$, and $K_b = \{x \in \mathbb{R} : D_N(x; b) \to 1\}$.
- $P^+(q)$ for the largest prime factor of $q \ge 2$, $v_p(n)$ for the $p$-adic valuation, $\mathcal{W}_2 := \{p \text{ odd prime} : 2^{p-1} \equiv 1 \pmod{p^2}\}$ for the set of base-$2$ **Wieferich primes**, and $w_p := v_p(2^{p-1} - 1) \ge 1$ for every odd prime $p$.
- For $\sqrt{2}$: Pell numbers $P_0 = 0, P_1 = 1, P_{j+1} = 2 P_j + P_{j-1}$, half-companion Pell numbers $H_0 = 1, H_1 = 3, H_{j+1} = 2 H_j + H_{j-1}$, $\delta = 1 + \sqrt{2}$, $\bar{\delta} = 1 - \sqrt{2} = -\delta^{-1}$, and 1-based least nonzero Pell–Ostrowski index $k_{\mathrm{Pell}}(M) = \min\{j \ge 1 : c_j(M) \ne 0\}$ (related to 0-based Ostrowski index by $k_{\mathrm{Pell}}(M) = k_{\{\sqrt{2}\}}(M) + 1$).

**Audit 3 reconciliations incorporated throughout.** Per [`notes/phase28/reviews/audit-3-gf62-quad.md`](reviews/audit-3-gf62-quad.md):

1. `GF-62` Theorem 4.2's quadratic bound $(\sqrt{2/3} - o(1))\sqrt{N}$ applies to **$\sqrt{2}/3$** ($r = 2/9$), NOT to $1/\sqrt{2}$ (whose square $1/2$ is dyadic and which fails Theorem 4.3); the bound $(\frac{1}{\sqrt{2}} - o(1))\sqrt{N}$ applies to $\sqrt{2} + 1/3$; the cubing bound $((3/2)^{1/3} - o(1))N^{1/3}$ applies to **$3^{-1/3}$** ($r = 1/3$), NOT to $2^{-1/3}$ (whose cube $1/2$ is dyadic and which fails Theorem 4.3).
2. Non-invariance counterexamples outside $\mathbb{Q}(\sqrt{D})$ establish failure of invariance under rational-affine maps on $\mathbb{R}$, whereas inside $\mathbb{Q}(\sqrt{D})$ the comparison of $\sqrt{2}$ with $\sqrt{2}/3$ establishes non-invariance of $\mathbb{Z}[1/2]$-integrality and of the polynomial forcing criterion (`GF-62` Thm 4.3).
3. For $\sqrt{2}$, the **same-shift transition cutoff** is 1-based $k_{\mathrm{Pell}}(2^n) \le 2$ (0-based $k_{\{\sqrt{2}\}} \le 1$), whereas Audit 3's **sharper density equivalence** holds already at 1-based **$k_{\mathrm{Pell}}(2^n) = 1$** (0-based $k_{\{\sqrt{2}\}} = 0$).
4. For every irrational $x$, Audit 3's sharpened comparison gives $\sigma_1(x; N) \le \chi_N(x) \le 2\,\sigma_1(x; N)$ with no additive constant (reproved in §5.1).

**Evidence and reading labels** (matching [`docs/research-objectives.md`](../../docs/research-objectives.md) and `GF-62`): *Paper proof*, *Finite certificate* (`[exact]` pure `int`/`Fraction`/exact field arithmetic, AST-verified zero floats), *Repository input*, *External input*, *Conditional*, *Heuristic*, *Finite measurement* (`[finite]`/`[float]`, bears on NO asymptotic limit), *Open*; literature labels `[R]` primary text read directly, `[A]` abstract/arXiv metadata verified, `[S]` secondary source, `[M]` our mathematical deduction.

**Strict scope, benchmark, and review disclaimer.** **Cross-model review is not independent human peer review.** **Nothing in this note proves normality, simple normality, simple nonnormality, disjunctivity, $D^+ < 1$, $D^- > 0$, $D^- = 0$, non-membership in $K_2$, or polynomial-order binary transitions / signed weight for $\sqrt{2}$, $\sqrt{3}$, $\varphi$, or any constant in the permanent 50-constant benchmark roster `BC-01`…`BC-50` or family `BF-22`.** Every polynomial transition/signed-weight bound proved in §1 applies **exclusively** to non-$\mathbb{Z}[1/2]$-integral representatives $a\sqrt{D}/q$ and does **NOT** transfer to $\sqrt{D}$ itself (§2). No existing repository, registry, or benchmark file is modified by this track.

---

## Summary of conclusions

| Section | Headline Result | Evidence | Exact Checks |
| --- | --- | --- | ---: |
| **E1** (§1) | **Exact $M$-grid reduction, non-Wieferich supremum $5/14$, and Wieferich breakout $71/182$** (Thms E1.1–E1.2, Props E1.3–E1.4): proves $c(u/q^2) - 1/3 = \frac{\chi_3(M(q))}{M(q)}(c(M(q)u/q^2) - 1/3)$ for $M(q) = \operatorname{ord}_{q^2}(2)/\operatorname{ord}_q(2) \mid q$, yielding the uniform gap $c(2a^2/q^2) < 2/5$ whenever $M(q) > 1$ and exponential decay $|c - 1/3| \le \frac{1}{3(2^m \pm 1)}$ for $q = 2^m \pm 1$. Proves $v_P(M(q)) = \max(0, 2e - w_P) - \max(0, e - w_P)$ at $P = P^+(q)$, establishing the **exact unconditional maximum** $\max_{P^+(q) \notin \mathcal{W}_2} c(2a^2/q^2) = 5/14$ (uniquely at $q = 21$, $a = 5$, giving $\sqrt{5/7}\sqrt{N}$ for $5\sqrt{2}/21$). Breaks $5/14$ at the Wieferich primes $q = 1093$ (**exact max $71/182$** over all $3,279$ orbits, smallest $a = 10413$, giving $(\sqrt{71/91} - o(1))\sqrt{N} \approx 0.883301\sqrt{N}$ for $10413\sqrt{2}/1093$) and $q = 3511$ (exact max $209/585$ at $a = 8971$). Characterizes $c(u/Q) = 1/2$ via normalized base-$4$ $\{1, 2\}$-words, isolates the conditional Wieferich–Mersenne / square-residue shadowing vs `abc` dichotomy for $71/182 \le S_2 \le 1/2$, and gives exact valuation/coprimality/orbit conditions for general $D a^2/q^2$ (certifying $c = 1/2$ for $v_3(D) = 1$, $v_5(D) = 1$, and $v_7(D) = 1, 3 \nmid D$ with adapted $a$, including $5\sqrt{7}/21 \in \mathbb{Q}(\sqrt{7})$, while locking counterexamples $D = 21, 35, 27, 50$ to naive divisibility). | Paper proof; finite certificate | `5,402` |
| **E2** (§2) | **$q$-torsion measure rigidity, simultaneous inert-prime forcing, four countermodels, and piecewise grid-switching equivalence** (Thms E2.1, E2.3–E2.4, Prop E2.2): characterizes all weak limits $\nu = \lambda_0\delta_0 + \sum \lambda_i\omega_i$ on $\Gamma_q$ when $\mu_{N_r}(\sqrt{2}) \rightharpoonup \delta_0$, with boundary-safe identity $\lim \sigma_1(y; N_r)/N_r = \frac{1}{2}\nu([1/6, 5/6)) = \sum \lambda_i c(\mathcal{O}_i)$ for all odd $q \ge 3$ (including $3 \mid q$) and joint collapse onto 1D $\Gamma_Q \hookrightarrow \mathbb{T}^r$. Proves simultaneous forcing $\min_{0 \le j < q} \sigma_1((\sqrt{2} - j)/q; N) \gg_q \sqrt{N}$ at every inert prime $q \equiv \pm 3 \pmod 8$ (explicitly $\ge (\frac{1}{\sqrt{2}} - o(1))\sqrt{N}$ for $q = 3$) vs exact failure at split primes $q \equiv \pm 1 \pmod 8$. Constructs explicit Countermodels A–D showing even simultaneous **linear** $\sigma_1(x/q_i - j/q_i; N) \gg N$ across all grid points is compatible with $x \in K_2$ and $\sigma_1(x; N) = O(\log N)$ (with exact $\sigma_1(y_B; N) = \lfloor\sqrt{N}\rfloor$ for $N \ge 2$ and exact discrepancy gap $1 - D_N(x_C; 2) = \Theta((\log N)^2/N)$). Proves the exact equivalence $\frac{\sigma_1(x; N)}{B_q} - 1 \le \sigma_1^{\mathrm{pw}}(\Gamma_q; x/q, N) \le \sigma_1(x; N)$, isolating **piecewise grid switching** as the exact missing estimate. | Paper proof; finite certificate | `1,529` |
| **E3** (§3) | **Universal 7-carry Ostrowski doubling transducer, exact $k$-evolution laws, sharper density equivalences ($\sqrt{2}, \sqrt{3}, \varphi$), and Track H1 Priority #5 Lean 4 blueprint** (Thms E3.1–E3.2): proves the universal 7-element carry set $\mathcal{C}$ for multiplication by $2$ across **every** Ostrowski system; constructs the exact 12-state / 25-interior-edge / 8-final-state Pell–Ostrowski transducer and its deterministic $(9, 6)$-state bimachine ($98$ active triples), proving neither one-pass direction is sequential; extends to Zeckendorf $\varphi$ (12 states, 18 edges, $(13, 6)$ bimachine) and period-2 $\sqrt{3}$ (24 states, 43 edges). Proves exact $k_{\mathrm{Pell}}(M) \mapsto k_{\mathrm{Pell}}(2M)$ descent ($k \ge 3 \implies \{k - 2, k\}$, $c_k = 2 \implies k - 2$; $k = 2 \implies \{1, 2\}$, $c_2 = 2 \implies 1$; max dwell $= 3$; unbounded jumps exclusively from $k = 1$, including $2^6 = 64 \mapsto 2^7 = 128$ jumping $1 \to 5$). Proves NEW one-step sharpenings $D^+(\sqrt{3}; 2) < 1 \iff k_{\{\sqrt{3}\}}(2^n) = 1$ and $D^+(\varphi; 2) < 1 \iff k_{\mathrm{Zeck}}(2^n) = 2$ (sharpening `CC-07`) alongside Audit 3's $k_{\mathrm{Pell}}(2^n) = 1$, plus exact binary parity readouts, non-mixing caveat, and full unbuilt Lean 4 blueprint. | Paper proof; finite certificate | `75,044` |
| **E4** (§4) | **Exact Christoffel/Uvarov/Geronimus/coupled arcsine Hankel determinants & Structured Norm-Form Barrier** (Thms E4.1–E4.2): derives closed-form determinants $\det H_r((c - t)d\mu_{\mathrm{arc}}) = 2^{-r(2r-1)}T_r(2c-1)$, $\det H_r(d\mu_{\mathrm{arc}} + w\delta_{x_0}) = 2^{-(2r-1)(r-1)}(1 + \frac{w}{2}(2r-1 + U_{2r-2}(2x_0 - 1)))$, Geronimus $\det H_r(\frac{1}{c-t}d\mu_{\mathrm{arc}}) = 2^{-(2r-3)(r-1)}\eta^{-(r-1)}/\sqrt{c(c-1)}$ via 4-line Bernstein–Szegő Poisson-kernel orthogonality, and exact shifted $\sqrt{2}$ tails $\det K^{(\mathrm{arc})}(M, r)$ for $M = 0, 1, 2$ (unit-norm collapse at $M = 0, 1$; exact polynomial norm $-(8r^2 - 1)/2^{4r^2 - 4r}$ at $M = 2$). Proves the all-$r \ge 2$ coupled $(\sqrt{2}, \sqrt{3})$ norm formula $N(\det H_r(\mu_{2,3})) = 2^{-8r^2 + 28r - 20}/9$ (certified through $r = 5$: $100/9, 16/9, 1/2304, 1/618475290624, 1/10880332376531662572355584$) and proves the **Structured Arcsine Perturbation & Norm-Form Padé Barrier** (fixed finite denominator primes, unit-norm collapse, unreduced linear-form degradation for $|d| > 1$, and exact gcd formula $\gcd(P_r, Q_r) = g^{2r} 2^{\epsilon_2 r}$ giving reduced-height degradation iff odd reduced norm $d_{\mathrm{red}} > 1$ vs Pell collapse when $d_{\mathrm{red}} = 1$, e.g. $(10, 7, 2)$ and $(3, 3, -9)$). | Paper proof; finite certificate | `610` |
| **E5** (§5) | **Consolidated classical complexity frontier ($\sqrt{2}, \sqrt{3}, \varphi$) & honest verdict** (Thm E5.1): proves Audit 3's exact $\sigma_1(x; N) \le \chi_N(x) \le 2\sigma_1(x; N)$ (tightening Bugeaud–Evertse signed-weight and discrepancy-gap constants from $c(\xi)/3$ to $c(\xi)/2$); consolidates primary-text `[R]` vs `[A/S]` vs `[M]` citations strictly separating Hamming weight, signed weight, transitions, and word complexity; concludes honestly that **NO** new unconditional asymptotic bound for $\sqrt{2}, \sqrt{3}$, or $\varphi$ itself follows from E1–E4, and isolates the three exact remaining structural blockers. | Paper proof + external audit; finite certificate | `81` |
| **AST** | Zero-float AST self-audit across all `40` exact top-level functions and module statements | Finite certificate | `1` |
| **TOTAL** | **`82,667` exact checks; exit code `0` in ~3.9 s** | | **`82,667`** |

---

## 1. E1: Supremum of Periodic Orbit Density $c(2 a^2 / q^2)$ and the Wieferich Dichotomy

In `GF-62` Theorem 4.2(1), every rational representative $\alpha = a\sqrt{2}/q \in \mathbb{Q}(\sqrt{2})$ with odd $q \ge 3$ and $\gcd(a, q) = 1$ satisfies $\alpha^2 = r = 2 a^2 / q^2 \in \mathbb{Q} \setminus \mathbb{Z}[1/2]$ (with $\tilde{a}_2 = 1, w_\pm(1) = 1$), yielding the unconditional signed-digit and binary-transition lower bound
```math
\chi_N\!\left(\frac{a\sqrt{2}}{q}\right) \;\ge\; \sigma_1\!\left(\frac{a\sqrt{2}}{q}; N\right) \;\ge\; \bigl(\sqrt{2 c(2 a^2 / q^2)} - o(1)\bigr)\sqrt{N}.
```
Because $t \in I_2 = [1/3, 2/3) \implies \{2t\} \notin I_2$, we always have $c(r) \le 1/2$, hence $\sqrt{2 c(r)} \le 1$. `GF-62` certified $c(2/9) = 1/3$ and $c(2/289) = 23/68 \approx 0.3382$, leaving open `GF-62` Open Question 4: what is
```math
S_2 := \sup_{\substack{q \ge 3\text{ odd} \\ \gcd(a, q) = 1}} c\!\left(\frac{2 a^2}{q^2}\right)?
```
Note first that since $q$ is odd, $2 \in (\mathbb{Z}/q^2\mathbb{Z})^\times$, so the doubling orbit of $2 a^2 / q^2 \bmod 1$ is purely periodic of length $T = \operatorname{ord}_{q^2}(2)$ and coincides with the doubling orbit of $a^2 / q^2 \bmod 1$ (shifted by one step). Moreover, as $a$ varies over all integers coprime to $q$ (not merely $1 \le a < q$, since $(a + kq)^2 \equiv a^2 + 2 k a q \pmod{q^2}$), $2 a^2 \bmod q^2$ ranges over all cosets of squares in $(\mathbb{Z}/q^2\mathbb{Z})^\times$ scaled by $2$.

### 1.1 Universal $M$-grid reduction law and refutation of naive $q = 2^m \pm 1$ families

**Theorem E1.1 (Universal $M$-grid reduction law for square-denominator doubling orbits; Paper proof; Finite certificate).** Let $q \ge 3$ be any odd integer, let $u \in \mathbb{Z}$ satisfy $\gcd(u, q) = 1$, and put $r = u / q^2$. Define
```math
T_0 := \operatorname{ord}_q(2), \qquad T := \operatorname{ord}_{q^2}(2), \qquad M(q) := \frac{T}{T_0}.
```
Then $T_0 \mid T$, $M(q)$ is an odd divisor of $q$, and letting $\chi_3$ be the nontrivial Dirichlet character modulo $3$ ($\chi_3(M) = 0, +1, -1$ for $M \equiv 0, 1, 2 \pmod 3$),
```math
c\!\left(\frac{u}{q^2}\right) - \frac{1}{3} \;=\; \frac{\chi_3(M(q))}{M(q)} \left(c\!\left(\frac{M(q)\, u}{q^2}\right) - \frac{1}{3}\right).
```
Consequently:

1. *(Exact uniform gap whenever $M(q) > 1$)* For **every** odd $q \ge 3$ with $M(q) > 1$ and **every** $\gcd(u, q) = 1$:
   - if $M(q) \equiv 0 \pmod 3$, then $c(u / q^2) = \frac{1}{3}$ identically;
   - if $M(q) \equiv 1 \pmod 3$ ($M(q) \ge 7$), then $c(u / q^2) \le \frac{1}{3} + \frac{1}{6 M(q)} \le \frac{5}{14}$;
   - if $M(q) \equiv 2 \pmod 3$ ($M(q) \ge 5$), then $c(u / q^2) < \frac{1}{3} + \frac{1}{3 M(q)} \le \frac{2}{5}$.
   In all cases with $M(q) > 1$, $c(u / q^2) < \frac{2}{5}$ strictly (a uniform gap of $> 1/10$ below $1/2$).
2. *(Exponential collapse for Mersenne/Fermat denominators)* For every $m \ge 2$ and $q = 2^m \pm 1$, we have $M(q) = q$ identically, whence
   ```math
   \left|c\!\left(\frac{2 a^2}{(2^m \pm 1)^2}\right) - \frac{1}{3}\right| \;\le\; \frac{1}{3(2^m \pm 1)} \longrightarrow 0 \qquad (m \to \infty).
   ```

*Proof.* Since $q \mid q^2$, we have $T_0 \mid T$. By definition of $T_0$, $2^{T_0} \equiv 1 + k q \pmod{q^2}$ for a unique $k \in \mathbb{Z}/q\mathbb{Z}$. For every integer $s \ge 0$, binomial expansion modulo $q^2$ gives
```math
2^{T_0 s} \equiv (1 + k q)^s \equiv 1 + s k q \pmod{q^2}.
```
Hence $2^{T_0 s} \equiv 1 \pmod{q^2} \iff q \mid s k \iff \frac{q}{\gcd(k, q)} \mid s$. Since the multiplicative order of $2^{T_0}$ modulo $q^2$ is $T / T_0 = M(q)$, we obtain $M(q) = q / \gcd(k, q) \mid q$ (so $M(q)$ is odd). Moreover $M(q)(2^{T_0} - 1) \equiv M(q) k q = \frac{k}{\gcd(k, q)} q^2 \equiv 0 \pmod{q^2}$, so $T_0$ is an exact multiple of the doubling period of $M(q) r = u / (q^2 / M(q))$ (whose reduced denominator is $q^2 / M(q) \ge q \ge 3$, so $M(q) r \notin \mathbb{Z}$ and $0 < c(M(q) r) \le 1/2$).

Split the full period $\{0, 1, \dots, T - 1\}$ into $j \in \{0, \dots, T_0 - 1\}$ and $s \in \{0, \dots, M - 1\}$ ($M = M(q)$). For each fixed $j$,
```math
\frac{2^{T_0 s + j} u}{q^2} \equiv \frac{2^j u}{q^2} + s \cdot \frac{2^j u k}{q} \pmod 1.
```
Because $\gcd(2^j u, q) = 1$, the reduced denominator of $2^j u k / q$ is $q / \gcd(k, q) = M$. Thus as $s$ runs over $0, \dots, M - 1$, the points $\{2^{T_0 s + j} r\}$ form the exact uniform $M$-point circle grid $\{\theta_j + t / M \bmod 1 : 0 \le t < M\}$ where $\theta_j = \{2^j r\}$. Writing $\theta_j = (m_j + \tau_j) / M$ with $m_j \in \mathbb{Z}$ and $\tau_j = \{M \theta_j\} = \{2^j M r\} \in [0, 1)$, the number of grid points in $I_2 = [1/3, 2/3)$ is
```math
N_M(\tau_j) := \#\left\{0 \le t < M : \frac{M}{3} \le t + \tau_j < \frac{2M}{3}\right\}.
```
Checking the three residue classes of $M$ modulo $3$:
- If $M = 3\ell$: $\ell \le t + \tau_j < 2\ell \iff \ell \le t \le 2\ell - 1$, so $N_{3\ell}(\tau_j) = \ell = M/3$.
- If $M = 3\ell + 1$: $\ell + 1/3 \le t + \tau_j < 2\ell + 2/3$. For $\ell = 0$ ($M = 1$), $N_1(\tau_j) = \mathbf{1}_{I_2}(\tau_j)$. For $\ell \ge 1$, the interior indices $\ell + 1 \le t \le 2\ell - 1$ give $\ell - 1$ hits, $t = \ell$ hits iff $\tau_j \ge 1/3$, and $t = 2\ell$ hits iff $\tau_j < 2/3$; since $\mathbf{1}_{\tau \ge 1/3} + \mathbf{1}_{\tau < 2/3} = 1 + \mathbf{1}_{I_2}(\tau)$ on $[0, 1)$, we obtain $N_{3\ell+1}(\tau_j) = \ell + \mathbf{1}_{I_2}(\tau_j) = \frac{M - 1}{3} + \mathbf{1}_{I_2}(\tau_j)$ for all $\ell \ge 0$.
- If $M = 3\ell + 2$: $\ell + 2/3 \le t + \tau_j < 2\ell + 1 + 1/3$. The indices $\ell + 1 \le t \le 2\ell$ give $\ell$ hits, $t = \ell$ hits iff $\tau_j \ge 2/3$, and $t = 2\ell + 1$ hits iff $\tau_j < 1/3$; since $\mathbf{1}_{\tau \ge 2/3} + \mathbf{1}_{\tau < 1/3} = 1 - \mathbf{1}_{I_2}(\tau)$ on $[0, 1)$, we obtain $N_{3\ell+2}(\tau_j) = \ell + 1 - \mathbf{1}_{I_2}(\tau_j) = \frac{M + 1}{3} - \mathbf{1}_{I_2}(\tau_j)$ for all $\ell \ge 0$.

All three cases combine into $N_M(\tau_j) - \frac{M}{3} = \chi_3(M)(\mathbf{1}_{I_2}(\tau_j) - \frac{1}{3})$. Dividing by $M$ and averaging over $j = 0, \dots, T_0 - 1$ (using $T_0$ being a multiple of the period of $Mr$) yields $c(r) - \frac{1}{3} = \frac{\chi_3(M)}{M}(c(Mr) - \frac{1}{3})$. Part (1) follows immediately from $0 < c(Mr) \le 1/2$. For (2), if $q = 2^m - 1$ ($m \ge 2$), then $T_0 = m$ and $2^m = 1 + 1 \cdot q$, so $k = 1$ and $M(q) = q$; if $q = 2^m + 1$ ($m \ge 2$), then $T_0 = 2m$ and $2^{2m} = (q - 1)^2 \equiv 1 - 2q \pmod{q^2}$, so $k \equiv -2 \pmod q$, $\gcd(k, q) = 1$, and again $M(q) = q$. $\square$

### 1.2 Exact non-Wieferich supremum and Wieferich-prime breakout

**Theorem E1.2 (Top-prime Wieferich dichotomy, exact non-Wieferich maximum $5/14$, and Wieferich breakout at $1093$ and $3511$; Paper proof; Finite certificate).** Let $q \ge 3$ be odd, let $P = P^+(q)$ be its largest prime factor with $P^e \parallel q$ ($e \ge 1$), and write $w_P = v_P(2^{P-1} - 1) \ge 1$.

1. *(Exact top-prime valuation of $M(q)$)*
   ```math
   v_P(M(q)) = \max(0, 2e - w_P) - \max(0, e - w_P).
   ```
   In particular, if $P \notin \mathcal{W}_2$ ($w_P = 1$), then $P^e \mid M(q)$ and $M(q) \ge P^e \ge P \ge 3$. Conversely, $M(q) = 1$ forces $P^+(q) \in \mathcal{W}_2$ with $2 v_{P^+(q)}(q) \le w_{P^+(q)}$ (and more generally $M(q) < P^+(q)$ forces $P^+(q) \in \mathcal{W}_2$).
2. *(Exact unconditional maximum over ALL non-Wieferich-top-prime denominators)*
   ```math
   \max_{\substack{q \ge 3\text{ odd},\ P^+(q) \notin \mathcal{W}_2 \\ \gcd(a, q) = 1}} c\!\left(\frac{2 a^2}{q^2}\right) \;=\; \frac{5}{14} \;\approx\; 0.357143,
   ```
   attained **uniquely** among denominators with $P^+(q) \notin \mathcal{W}_2$ at **$q = 21$**, e.g. $a = 5$ ($\alpha = 5\sqrt{2}/21$, $r = 50/441$, $M(21) = 7$, $7r = 50/63$, $c(50/63) = 1/2$, $c(50/441) = 15/42 = 5/14$). By `GF-62` Theorem 4.2(1), this yields the unconditional bound
   ```math
   \chi_N\!\left(\frac{5\sqrt{2}}{21}\right) \;\ge\; \sigma_1\!\left(\frac{5\sqrt{2}}{21}; N\right) \;\ge\; \left(\sqrt{\frac{5}{7}} - o(1)\right)\sqrt{N} \;\approx\; 0.845154\sqrt{N}.
   ```
3. *(Exact Wieferich breakout at $q = 1093$ and $q = 3511$ — `[exact]` exhaustive orbit certification)* Both $1093$ and $3511$ lie in $\mathcal{W}_2$ with $w_{1093} = w_{3511} = 2$, $M(1093) = M(3511) = 1$, $\operatorname{ord}_{1093}(2) = \operatorname{ord}_{1093^2}(2) = 364$, and $\operatorname{ord}_{3511}(2) = \operatorname{ord}_{3511^2}(2) = 1755$.
   - Exhaustive exact scan over all $3,279$ coprime doubling orbits modulo $1093^2$ (note $\left(\frac{2}{1093}\right) = -1$, so every orbit contains both squares and $2 \times$ squares) proves:
     ```math
     \max_{\gcd(a, 1093) = 1} c\!\left(\frac{2 a^2}{1093^2}\right) = \frac{71}{182} = \frac{142}{364} \approx 0.390110, \qquad
     \min_{\gcd(a, 1093) = 1} c\!\left(\frac{2 a^2}{1093^2}\right) = \frac{45}{182}.
     ```
     The maximum $71/182$ is attained at smallest positive $a = 10413$ ($2 \cdot 10413^2 = 181 \cdot 1093^2 + 629669$; restricting to $1 \le a < 1093$ gives maximum $69/182 \approx 0.379121$ at $a = 391$). By `GF-62` Theorem 4.2(1), the representative $\alpha = 10413\sqrt{2}/1093 \in \mathbb{Q}(\sqrt{2})$ satisfies the new unconditional record in $\mathbb{Q}(\sqrt{2})$:
     ```math
     \chi_N\!\left(\frac{10413\sqrt{2}}{1093}\right) \;\ge\; \sigma_1\!\left(\frac{10413\sqrt{2}}{1093}; N\right) \;\ge\; \left(\sqrt{\frac{71}{91}} - o(1)\right)\sqrt{N} \;\approx\; 0.883301\sqrt{N}.
     ```
   - Exhaustive exact scan over all $3,511$ quadratic-residue doubling orbits modulo $3511^2$ proves:
     ```math
     \max_{\gcd(a, 3511) = 1} c\!\left(\frac{2 a^2}{3511^2}\right) = \frac{209}{585} = \frac{627}{1755} \approx 0.357265 > \frac{5}{14}, \qquad
     \min_{\gcd(a, 3511) = 1} c\!\left(\frac{2 a^2}{3511^2}\right) = \frac{14}{45},
     ```
     attained at smallest positive $a = 8971$ (yielding $(\sqrt{418/585} - o(1))\sqrt{N} \approx 0.845299\sqrt{N}$).
   - Every odd integer $q$ with $M(q) = 1$ whose Wieferich prime factors lie in $\{1093, 3511\}$ divides $3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 1093 \cdot 3511$; there are exactly **$43$** such integers.

*Proof.* (1) By CRT, $T_0 = \operatorname{lcm}_{p^j \parallel q} \operatorname{ord}_{p^j}(2)$ and $T = \operatorname{lcm}_{p^j \parallel q} \operatorname{ord}_{p^{2j}}(2)$. For every prime $p < P$ dividing $q$, $\operatorname{ord}_{p^{2j}}(2) \mid \phi(p^{2j}) = (p - 1) p^{2j - 1}$ has all prime factors $\le p < P$, so $v_P(\operatorname{ord}_{p^j}(2)) = v_P(\operatorname{ord}_{p^{2j}}(2)) = 0$. For $P$ itself, writing $2^{\operatorname{ord}_P(2)} = 1 + c P^w$ ($P \nmid c$), since $\frac{P-1}{\operatorname{ord}_P(2)}$ is coprime to $P$, we have $w = v_P(2^{P-1} - 1) = w_P$. By Lifting The Exponent (LTE) for odd prime $P$, $v_P(2^{\operatorname{ord}_P(2) P^t} - 1) = w_P + t$ for all $t \ge 0$, so $\operatorname{ord}_{P^m}(2) = \operatorname{ord}_P(2) P^{\max(0, m - w_P)}$ and $v_P(\operatorname{ord}_{P^m}(2)) = \max(0, m - w_P)$ (as $P \nmid \operatorname{ord}_P(2) \mid P - 1$). Taking the difference between $m = 2e$ and $m = e$ gives the exact formula for $v_P(M(q))$.

(2) Assume $P = P^+(q) \notin \mathcal{W}_2$ ($w_P = 1$), so $P^e \mid M(q)$ and $M := M(q) \ge P \ge 3$ is odd. Apply Theorem E1.1:
- If $M \equiv 0 \pmod 3$: $c(2a^2/q^2) = 1/3 < 5/14$.
- If $M \equiv 1 \pmod 3$: $M \ge 7$, so $c \le \frac{1}{3} + \frac{1}{6M} \le \frac{5}{14}$, with equality iff $M = 7$ and $c(7r) = 1/2$. Now $M = 7$ with $P^e \mid M$ forces $P = 7, e = 1$, hence $q = 3^a 5^b \cdot 7$. Since $5 \nmid \operatorname{ord}_3(2) = 2$ and $5 \nmid \operatorname{ord}_7(2) = 3$, $b \ge 1$ would force $5 \mid M$, so $b = 0$. Since $v_3(\operatorname{ord}_7(2)) = 1$, $v_3(M(3^a \cdot 7)) = \max(1, 2a - 1) - \max(1, a - 1)$ for $a \ge 1$, which vanishes iff $a \le 1$, leaving $q \in \{7, 21\}$. At $q = 7$, $\operatorname{ord}_7(2) = 3$ is odd, so $c(2a^2/7) = 1/3 \ne 1/2$ and $c(2a^2/49) = 1/3$. At $q = 21$, $M(21) = 7$ and $a = 5$ gives $7r = 50/63$ with orbit $\{50, 37, 11, 22, 44, 25\}/63$ ($3/6 = 1/2$ hits in $[1/3, 2/3)$), attaining $c(50/441) = 5/14$ uniquely at $q = 21$.
- If $M \equiv 2 \pmod 3$: since $M$ is odd, either $M \ge 17$, or $M = 5$, or $M = 11$.
  - For $M \ge 17$: since $c(Mr) > 0$, $c(r) < \frac{1}{3} + \frac{1}{3M} \le \frac{1}{3} + \frac{1}{51} = \frac{6}{17} < \frac{5}{14}$ ($84 < 85$).
  - For $M = 5$: $P = 5, e = 1 \implies q = 3^a \cdot 5$; since $3 \nmid \operatorname{ord}_5(2) = 4$, $a = 0$, leaving $q = 5$, where $c(2a^2/25) = 3/10 < 5/14$ for all $\gcd(a, 5) = 1$.
  - For $M = 11$: $P = 11, e = 1 \implies q = 3^a 5^b 7^c \cdot 11$. Since $\operatorname{ord}_{11}(2) = 10$ and $\operatorname{ord}_5(2) = 4$ are coprime to $3$ and $7$, we must have $a = c = 0$, and $v_5(\operatorname{ord}_{11}(2)) = 1$ forces $b \le 1$, leaving $q \in \{11, 55\}$. Direct exhaustive orbit enumeration (`verify_e1`) certifies $c(2a^2/121) = 18/55 < 5/14$ for all $\gcd(a, 11) = 1$ and $\max_{\gcd(a, 55) = 1} c(2a^2/3025) = 15/44 < 5/14$.

(3) Exhaustively certified in exact integer arithmetic in [`scripts/phase28_algebraic_pell.py`](../../scripts/phase28_algebraic_pell.py) (`verify_e1`). The prime tree of divisors with $M(q) = 1$ below $\{1093, 3511\}$ follows from $\operatorname{ord}_{1093}(2) = 364 = 2^2 \cdot 7 \cdot 13$, $\operatorname{ord}_{3511}(2) = 1755 = 3^3 \cdot 5 \cdot 13$, $\operatorname{ord}_{13}(2) = 12 = 2^2 \cdot 3$, $\operatorname{ord}_7(2) = 3$, $\operatorname{ord}_5(2) = 4$, and $\operatorname{ord}_3(2) = 2$, bounding exponents to $3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 1093 \cdot 3511$ (yielding exactly $43$ integers with $M(q) = 1$). $\square$

### 1.3 Characterization of $c = 1/2$, global supremum status, and general $D a^2 / q^2$

**Proposition E1.3 (Exact base-$4$ characterization of $c(u/Q) = 1/2$ and global supremum status; Paper proof + Conditional analysis; Finite certificate).**

1. *(Exact characterization of $c(u/Q) = 1/2$)* Let $Q \ge 3$ be odd, $\gcd(u, Q) = 1$, and $T = \operatorname{ord}_Q(2)$, and first normalize $u$ to its least positive residue $u_0 := u \bmod Q \in \{1, \dots, Q - 1\}$. Then $c(u/Q) = \frac{1}{2}$ **if and only if** $T = 2L$ is even and, for at least one of $u_* \in \{u_0,\ (2 u_0) \bmod Q\}$ (allowing the optional one-step shift modulo $Q$), the integer $w := u_* \cdot \frac{4^L - 1}{Q}$ has all $L$ of its base-$4$ digits in $\{1, 2\}$, i.e. $w = \sum_{j=0}^{L-1} d_j 4^j$ with $d_j \in \{1, 2\}$ for every $0 \le j < L$.
2. *(Global supremum status for $S_2 = \sup_{\text{odd } q \ge 3, \gcd(a,q)=1} c(2a^2/q^2)$)* Unconditionally,
   ```math
   \frac{71}{182} \;\le\; S_2 \;\le\; \frac{1}{2},
   ```
   and every witness $(a, q)$ with $c(2a^2/q^2) > 5/14$ MUST satisfy $P^+(q) \in \mathcal{W}_2$ (every witness with $c > 2/5$ MUST satisfy $M(q) = 1$ and $P^+(q) \in \mathcal{W}_2$).
3. *(Wieferich–Mersenne shadowing vs `abc` obstruction — Conditional / Heuristic)* Consider the following two separate hypotheses:
   - **(a) *(Short-period Wieferich–Mersenne sequence)*** There exists a sequence of odd integers $q_k$ with $M(q_k) = 1$ and $2 \log_2 q_k / \operatorname{ord}_{q_k^2}(2) \to 1$ (equivalently $2^{T_k} - 1 = m_k q_k^2$ with $m_k = 2^{o(T_k)}$);
   - **(b) *(Additional square-residue approximation assumption)*** For each $k$, there exists an integer $a_k$ coprime to $q_k$ such that $\bigl|\{2 a_k^2 / q_k^2\} - 1/3\bigr| = O(q_k^{-2})$ (note that (a) alone does not guarantee the existence of a quadratic-residue representative inside an $O(1)$-length interval of numerators modulo $q_k^2$).
   If **both (a) and (b)** held, then the orbit of $2 a_k^2 / q_k^2$ would shadow the period-$2$ orbit $\{1/3, 2/3\}$ for $2\log_2 q_k - O(1)$ consecutive steps, yielding $c(2a_k^2/q_k^2) \ge \frac{\log_2 q_k - O(1)}{T_k} \to \frac{1}{2}$. However, for fixed $m$, $2^T - 1 = m q^2$ has only finitely many solutions (Størmer/Thue), and under the **abc conjecture** (*Conditional*) applied to $1 + m q^2 = 2^T$, every square divisor $q^2 \mid 2^T - 1$ satisfies $q^2 \ll_\varepsilon 2^{\varepsilon T}$, ruling out (a) (and hence $1/3$-shadowing at any positive fraction of the period). Unconditionally determining whether $S_2 = 71/182$, $S_2 \in (71/182, 1/2)$, or $S_2 = 1/2$ is thus entangled with the open Diophantine problem of Wieferich primes and squarefull parts of $2^T - 1$.

*Proof of (1).* Since $c(u/Q) = c(u_0/Q)$ with $1 \le u_0 < Q$, every choice $u_* \in \{u_0, (2 u_0) \bmod Q\}$ lies in $\{1, \dots, Q - 1\}$, so $u_*/Q \in (0, 1)$ has a purely periodic binary expansion $0.\overline{b_1 b_2 \dots b_T}_2$ and $w = u_*(4^L - 1)/Q \in \{1, \dots, 4^L - 1\}$ has at most $L$ base-$4$ digits. (Without first reducing $u$ into $[1, Q)$, the test can fail: e.g. at $Q = 63, u = 88$, $c(88/63) = 1/2$ and $L = 3$, yet raw $w = 88$ has four base-$4$ digits and $(2u)\bmod 63 = 50 = 302_4$, whereas normalizing to $u_0 = 25$ gives $w = 25 = 121_4$.) Because no two consecutive shifts lie in $I_2 = [1/3, 2/3)$, $c(u_0/Q) = 1/2$ forces $T = 2L$ even and, for $u_* = u_0$ or $u_* = (2 u_0) \bmod Q$, $\{2^{2k} u_* / Q\} \in [1/3, 2/3)$ for every $k \ge 0$. Whenever both $t \in [1/3, 2/3)$ and $\{4t\} \in [1/3, 2/3)$, either $t \in [1/3, 5/12)$ (leading bit pair `01`, base-$4$ digit $1$) or $t \in [7/12, 2/3)$ (leading bit pair `10`, base-$4$ digit $2$). Conversely, if every base-$4$ digit of $w = u_*(4^L - 1)/Q$ lies in $\{1, 2\}$, then every even shift $\{4^k u_* / Q\}$ lies strictly between $0.\overline{01}_2 = 1/3$ and $0.\overline{10}_2 = 2/3$ (with equality at $1/3$ when $w = (4^L - 1)/3$, which still lies in $[1/3, 2/3)$, or at $2/3$ whose $1$-step shift is $1/3 \in I_2$), giving exactly $L$ hits in $2L$ steps, i.e. $c(u/Q) = 1/2$. $\square$

**Proposition E1.4 (General $D a^2 / q^2$ asymmetry: coprime square-denominator barrier vs exact valuation/orbit conditions for odd-$D$ witnesses; Paper proof; Finite certificate).** For nonsquare integer $D \ge 2$, odd $q \ge 3$, and $\gcd(a, q) = 1$, consider $\alpha = a\sqrt{D}/q$ with $\alpha^2 = r = D a^2 / q^2$:

1. *(Coprime case $\gcd(D, q) = 1$)* The reduced denominator of $r = D a^2 / q^2$ is the full square $q^2$, so Theorem E1.1 applies verbatim ($c(r) < 2/5$ whenever $M(q) > 1$), and Theorem E1.2(2)'s upper bound $c(r) \le 5/14$ for all $P^+(q) \notin \mathcal{W}_2$ holds for **every** coprime $D$ (since the proof uses only $\gcd(u, q) = 1$, exhaustively certified across all unit orbits at the exceptional denominators $q \in \{5, 7, 11, 21, 55\}$ with respective unit-orbit maxima $3/10, 1/3, 18/55, 5/14, 15/44$). For $D = 2$ (or any nonsquare power of $2$), $\gcd(D, q) = 1$ holds for **every** odd $q \ge 3$.
2. *(Non-coprime case $\gcd(D, q) > 1$: exact valuation, coprimality, and orbit conditions)* When $\gcd(D, q) > 1$, the reduced denominator is $Q = q^2 / \gcd(D, q^2)$, which depends on the exact prime valuations $v_p(D)$ for all $p \mid q$, and $c(r)$ further depends on the doubling orbit of the reduced numerator modulo $Q$. Mere divisibility $p \mid D$ is **insufficient**: higher valuations can collapse $Q$ to $1$ and destroy non-dyadicity ($D = 27, q = 3, a = 1 \implies r = 3 \in \mathbb{Z}, c = 0$; $D = 50, q = 5, a = 1 \implies r = 2 \in \mathbb{Z}, c = 0$), while extra shared primes or mismatched numerator classes change the orbit ($D = 21, q = 21, a = 5 \implies r = 25/21, c = 1/3$; $D = 35, q = 21, a = 5 \implies r = 125/63, c = 1/6$). Under exact valuation and coprimality hypotheses, **exact $c(r) = 1/2$** (yielding $\chi_N(\alpha) \ge \sigma_1(\alpha; N) \ge (1 - o(1))\sqrt{N}$ by `GF-62` Theorem 4.2 with zero external inputs) is proved in the following families:
   - **$v_3(D) = 1$** (automatically nonsquare; e.g. $D \in \{3, 6, 15, 21, 30, \dots\}$): $q = 3, a = 1$ gives reduced denominator $Q = 3$ and $r = (D/3)/3$ with $\gcd(D/3, 3) = 1$. Since $(\mathbb{Z}/3\mathbb{Z})^\times = \langle 2 \rangle$ is a single doubling orbit with $c = 1/2$, **every** such $D$ attains $c = 1/2$. (More generally, if $v_3(D) = 2k + 1$ is odd, taking $q = 3^{k+1}, a = 1$ reduces to $Q = 3$ and $c = 1/2$, e.g. $D = 27, q = 9, a = 1 \implies r = 1/3$.)
   - **$v_5(D) = 1$** (automatically nonsquare; e.g. $D \in \{5, 10, 15, 30, 35, \dots\}$): $q = 5, a = 1$ gives reduced denominator $Q = 5$ and $r = (D/5)/5$ with $\gcd(D/5, 5) = 1$. Since $(\mathbb{Z}/5\mathbb{Z})^\times = \langle 2 \rangle$ is a single doubling orbit with $c = 1/2$, **every** such $D$ attains $c = 1/2$. (More generally, odd $v_5(D) = 2k + 1$ works at $q = 5^{k+1}, a = 1$.)
   - **$v_7(D) = 1$ and $3 \nmid D$** (automatically nonsquare; write $D = 7 m$ with $\gcd(m, 21) = 1$): at $q = 21$, $r = m a^2 / 63$ has reduced denominator $Q = 63$, where $(\mathbb{Z}/63\mathbb{Z})^\times$ decomposes into $6$ doubling orbits of length $6$, of which exactly two — $O_1 = \{11, 22, 25, 37, 44, 50\} = 25\langle 2 \rangle$ and $O_2 = -O_1 = \{13, 19, 26, 38, 41, 52\}$ — have $c(u/63) = 1/2$.
     - The **fixed** witness $(q, a) = (21, 5)$ attains $c = 1/2$ **if and only if** $m \bmod 63 \in \pm\langle 2 \rangle \bmod 63 = \{1, 2, 4, 8, 16, 31, 32, 47, 55, 59, 61, 62\}$ — in particular for **$D = 7$** ($m = 1$: $\alpha = 5\sqrt{7}/21 \in \mathbb{Q}(\sqrt{7})$, $r = 25/63$, $c = 1/2$, exact $(1 - o(1))\sqrt{N}$ witness in $\mathbb{Q}(\sqrt{7})$) and **$D = 14$** ($m = 2$: $r = 50/63$, $c = 1/2$), whereas at $D = 35$ ($m = 5$) fixed $a = 5$ gives $c(125/63) = 1/6$.
     - Allowing $a$ to depend on $m \bmod 63$: because $O_1 \cup O_2$ intersects every one of the $4$ square cosets of $(\mathbb{Z}/63\mathbb{Z})^\times$ in $3$ elements, **every** $D$ with $v_7(D) = 1$ and $3 \nmid D$ admits an explicit $a \in \{1, 2, 4, 5, 8, 10, 11\}$ ($\gcd(a, 21) = 1$) with $m a^2 \bmod 63 \in O_1 \cup O_2$ and $c(D a^2 / 21^2) = 1/2$ (e.g. $D = 35, q = 21, a = 11$ gives $r = 605/63 \equiv 38/63 \pmod 1$, $c = 1/2$).
   - **Verified individual odd-prime champions** (exact finite certificates; no universal divisibility claim): $D = 11$ ($q = 55, a = 7$, $r = 49/275$, $c = 9/20 = 0.45 \implies \sqrt{9/10}\sqrt{N}$); $D = 13$ ($q = 39, a = 5$, $r = 25/117$, $c = 5/12 \implies \sqrt{5/6}\sqrt{N}$); $D = 19$ ($q = 57, a = 5$, $r = 25/171$, $c = 4/9 \implies \sqrt{8/9}\sqrt{N}$). $\square$

> **Mandatory scope warning.** All improved constants in §1 — including $(\sqrt{5/7} - o(1))\sqrt{N}$ for $5\sqrt{2}/21$ and $(\sqrt{71/91} - o(1))\sqrt{N}$ for $10413\sqrt{2}/1093$ — apply **solely** to those non-$\mathbb{Z}[1/2]$-integral representatives $a\sqrt{2}/q \in \mathbb{Q}(\sqrt{2})$. As proved in §2, they do **not** transfer to $\sqrt{2}$ itself.

---

## 2. E2: $q$-Torsion Measure Obstruction and Exact Transfer Analysis Back to $\sqrt{2}$

Why can we prove $\chi_N(10413\sqrt{2}/1093) \ge (\sqrt{71/91} - o(1))\sqrt{N}$ and $\chi_N(\sqrt{2}/3) \ge (\sqrt{2/3} - o(1))\sqrt{N}$ effortlessly while even $\chi_N(\sqrt{2}) \gg N^{0.001}$ remains open? This section gives the exact measure-theoretic, $p$-adic, and combinatorial answer.

### 2.1 $q$-torsion measure decomposition and boundary-safe signed complexity

**Theorem E2.1 ($q$-torsion measure structure, Fourier signature, and joint collapse; Paper proof; Finite certificate).** Fix $x \in \mathbb{R}$ and an odd integer $q \ge 3$, and set $y := x / q$. Suppose along a strictly increasing sequence $(N_r)_{r \ge 1}$ the empirical doubling measures $\mu_{N_r}(x) := \frac{1}{N_r}\sum_{n < N_r} \delta_{\{2^n x\}}$ converge weakly on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ to $\delta_0$ (the unique concentration mode for $D^+(x; 2) = 1$). Let $\nu$ be any weak limit point of $\mu_{N_r}(y)$ along a further subsequence (still denoted $N_r$). Then:

1. *(Exact cycle decomposition on $\Gamma_q$)* $(\times q)_* \nu = \delta_0$, so $\operatorname{supp}(\nu)$ lies inside the finite $q$-torsion grid $\Gamma_q := \{j / q \bmod 1 : 0 \le j < q\}$, and $\nu$ is $T_2$-invariant. Because $\gcd(2, q) = 1$, $T_2$ permutes $\Gamma_q$ into disjoint finite cycles $\Gamma_q = \{0\} \sqcup \mathcal{O}_1 \sqcup \dots \sqcup \mathcal{O}_s$, and $\nu$ decomposes uniquely as
   ```math
   \nu = \lambda_0 \delta_0 + \sum_{i=1}^{s} \lambda_i \omega_i, \qquad \lambda_i \ge 0,\quad \lambda_0 + \sum_{i=1}^{s} \lambda_i = 1,
   ```
   where $\omega_i = \frac{1}{|\mathcal{O}_i|}\sum_{t \in \mathcal{O}_i} \delta_t$ is the uniform probability measure on cycle $\mathcal{O}_i$.
2. *(Exact Fourier and boundary-safe signed-complexity identities)* $\hat{\nu}(q m) = 1$ for every $m \in \mathbb{Z}$ (and conversely $\hat{\nu}(q) = 1 \implies \operatorname{supp}(\nu) \subseteq \Gamma_q$). Because $q$ is **odd**, the boundary points $\{1/6, 5/6\} = \partial J_2$ never lie in $\Gamma_q$, so $\nu(\partial J_2) = 0$ **even when $3 \mid q$**. By `GF-44` Theorem 2.3 ($-2 \le 2\sigma_1(y; N) - K_{J_2}(y; N) \le 1$) and Portmanteau's theorem,
   ```math
   \lim_{r \to \infty} \frac{\sigma_1(y; N_r)}{N_r} = \frac{1}{2} \nu\!\left(\left[\frac{1}{6}, \frac{5}{6}\right)\right) = \sum_{i=1}^{s} \lambda_i\, c(\mathcal{O}_i) \;\in\; \left[\frac{1 - \lambda_0}{\operatorname{ord}_q(2)},\ \frac{1 - \lambda_0}{2}\right].
   ```
   In particular, $\nu = \delta_0 \iff \lim_r \sigma_1(y; N_r)/N_r = 0$, whereas ANY nonzero torsion weight $\lambda_0 < 1$ forces **linear** signed complexity $\sigma_1(y; N_r) \gg_q N_r$ even while $\mu_{N_r}(x) \rightharpoonup \delta_0$.
3. *(Joint-measure collapse across rationally related representatives)* For any finite set of odd integers $q_1, \dots, q_m$ with $Q := \operatorname{lcm}(q_1, \dots, q_m)$, any weak limit $\nu_{\mathrm{joint}}$ on $\mathbb{T}^m$ of the joint empirical measures of $(\{2^n x / q_1\}, \dots, \{2^n x / q_m\})$ along $N_r$ is pushed forward from a single $T_2$-invariant measure on $\Gamma_Q$ via the diagonal homomorphism $t \mapsto ((Q/q_1) t, \dots, (Q/q_m) t)$:
   ```math
   \operatorname{supp}(\nu_{\mathrm{joint}}) \subseteq \bigl\{((Q/q_1) t, \dots, (Q/q_m) t) : t \in \Gamma_Q\bigr\}.
   ```
   Thus joint measures of finitely many quotients $\sqrt{2}/q_1, \dots, \sqrt{2}/q_m$ carry no extra distributional obstruction beyond the single finest torsion grid $\Gamma_Q$.

*Proof.* (1) Continuity of $\times q$ gives $(\times q)_*\nu = \lim (\times q)_*\mu_{N_r}(y) = \lim \mu_{N_r}(x) = \delta_0$, hence $\operatorname{supp}(\nu) \subseteq (\times q)^{-1}(\{0\}) = \Gamma_q$. Telescoping $(T_2)_*\mu_N(y) - \mu_N(y) = \frac{1}{N}(\delta_{\{2^N y\}} - \delta_{\{y\}}) \to 0$ gives $T_2$-invariance, and every invariant probability measure on a finite permutation is a unique convex combination of uniform orbit measures. (2) $\hat{\nu}(qm) = \int e(qm t)\,d\nu = \int e(m \cdot 0)\,d\delta_0 = 1$. Since $q$ is odd, $6 \nmid q$ and hence $1/6, 5/6 \notin \Gamma_q$; thus $\nu(\partial J_2) = 0$. On every nonzero cycle $\mathcal{O}_i \subset \Gamma_q \setminus \{0\}$, $J_2 = I_2 \sqcup T_2^{-1}(I_2)$ (disjoint union) and $T_2$-invariance of $\omega_i$ give $\omega_i(J_2) = 2 \omega_i(I_2) = 2 c(\mathcal{O}_i) \in [2/\operatorname{ord}_q(2), 1]$, while $\delta_0(J_2) = 0$. (3) Because $x / q_i = (Q / q_i)(x / Q)$, the joint empirical measure is the pushforward of $\mu_{N_r}(x/Q)$ under $t \mapsto ((Q/q_1) t, \dots, (Q/q_m) t)$. $\square$

### 2.2 Simultaneous inert-prime forcing on $\Gamma_q$ vs split-prime failure

How strongly does the algebraic equation $y^2 = 2 / q^2$ constrain concentration near ALL grid points $j/q \in \Gamma_q$?

**Proposition E2.2 (Simultaneous grid-point forcing at inert primes $q \equiv \pm 3 \pmod 8$; Paper proof; Finite certificate).** Let $q$ be an odd prime and set $y = \sqrt{2}/q$ and $z_j := y - j / q = (\sqrt{2} - j)/q$ for $0 \le j < q$. Then $z_j$ satisfies the quadratic identity
```math
q z_j^2 + 2 j z_j = \frac{2 - j^2}{q}, \qquad \text{and at } j = 0:\quad z_0^2 = \frac{2}{q^2}.
```
1. *(Inert primes $q \equiv \pm 3 \pmod 8$, i.e. $\left(\frac{2}{q}\right) = -1$)* For **every** $j \in \{0, 1, \dots, q - 1\}$, $q \nmid 2 - j^2$, so $(2 - j^2)/q \in \mathbb{Q} \setminus \mathbb{Z}[1/2]$ and `GF-62` Theorem 4.2 applies **simultaneously** to all $q$ grid translates:
   ```math
   \min_{0 \le j < q} \sigma_1\!\left(\frac{\sqrt{2}}{q} - \frac{j}{q}; N\right) \;\ge\; \left(\sqrt{\frac{2 c_*(q)}{w_\pm(q)}} - o(1)\right)\sqrt{N}, \qquad c_*(q) := \min_{1 \le u < q} c(u / q) > 0.
   ```
   In particular, for $q = 3$ ($w_\pm(3) = 2$, $c(1/3) = c(2/3) = 1/2$, $c(2/9) = 1/3$):
   - $j = 0$: $\sigma_1(\sqrt{2}/3; N) \ge (\sqrt{2/3} - o(1))\sqrt{N}$,
   - $j \in \{1, 2\}$: $\sigma_1(\sqrt{2}/3 - j/3; N) \ge (\frac{1}{\sqrt{2}} - o(1))\sqrt{N}$,
   giving the simultaneous bound $\min_{j \in \{0, 1, 2\}} \sigma_1(\sqrt{2}/3 - j/3; N) \ge (\frac{1}{\sqrt{2}} - o(1))\sqrt{N}$.
2. *(Split primes $q \equiv \pm 1 \pmod 8$, i.e. $\left(\frac{2}{q}\right) = +1$)* There exist two grid points $j_\pm \in \{1, \dots, q - 1\}$ with $j_\pm^2 \equiv 2 \pmod q$ (e.g. $q = 7, j = 3, 4$: $7 z_3^2 + 6 z_3 = -1 \in \mathbb{Z}$). At those $j_\pm$, one $q$-adic conjugate of $z_{j_\pm}$ lies in $\mathbb{Z}_q$ ($|z_{j_\pm}|_q \le 1$), so `GF-62` Theorem 4.3 **excludes** polynomial forcing at $p = q$ for $z_{j_\pm}$.

*Proof.* Expanding $(q z_j + j)^2 = 2$ gives $q^2 z_j^2 + 2 j q z_j = 2 - j^2$, and dividing by $q$ yields $q z_j^2 + 2 j z_j = (2 - j^2)/q$. When $\left(\frac{2}{q}\right) = -1$, $q \nmid 2 - j^2$ for all $j$, so `GF-62` Theorem 4.2 applies with $\tilde{a}_2 = q$ ($j \ge 1$) and $\tilde{a}_2 = 1$ ($j = 0$, where $\frac{2 c(2/q^2)}{1} \ge \frac{2 c_*(q)}{w_\pm(q)}$ for $q = 3$, and in general $\min(\sqrt{2 c(2/q^2)}, \sqrt{2 c_*(q)/w_\pm(q)}) > 0$). When $\left(\frac{2}{q}\right) = +1$, choosing $j$ with $j^2 \equiv 2 \pmod q$ gives $P(X) = q X^2 + 2 j X + (j^2 - 2)/q \in \mathbb{Z}[X]$ with $q \nmid 2j$, so $P$ has a $q$-adic root with $|\beta|_q \le 1$ (Newton polygon slopes $0$ and $-1$), violating `GF-62` Theorem 4.3(3) at $p = q$. $\square$

Similarly, examining the norm-form defect at shifts $n$ where $2^n\sqrt{2} = A_n^* + \eta_n$ ($A_n^* \in \mathbb{Z}$, $|\eta_n| = \|2^n\sqrt{2}\| \ll 1/q$, $j_n = A_n^* \bmod q$): $E_n^* := 2\cdot 4^n - (A_n^*)^2 \equiv 2\cdot 4^n - j_n^2 \pmod q$ is strictly nonzero modulo every inert prime $q \equiv \pm 3 \pmod 8$ regardless of $j_n$, and by `GF-62` Theorem 5.3 this local congruence holds for every real number (including elements of $K_2$).

### 2.3 Four explicit countermodels and exact piecewise grid-switching equivalence

**Theorem E2.3 (Countermodels A–D: high signed complexity on $x/q$ — even linear across every grid translate — is compatible with $x \in K_2$; Paper proof; Finite certificate).** Let $\Lambda := \sum_{k \ge 1} 2^{-2^k} \in K_2$.

- **Countermodel A (Periodic torsion lock):** $x_A := 1 + 3\Lambda \in K_2$ has $\sigma_1(x_A; N) = O(\log N)$ and $D_N(x_A; 2) \to 1$, while $y_A = x_A / 3 = \frac{1}{3} + \Lambda$ achieves maximal linear signed complexity $\sigma_1(y_A; N) = \frac{1}{2} N + O(\log N)$ and $\chi_N(y_A) = N + O(\log N)$ (verified at $N = 500$: $\sigma_1(x_A; 500) = 13$ vs $\sigma_1(x_A/3; 500) = 250$).
- **Countermodel B (Dual $K_2$ with $\Omega(\sqrt{N})$ signed complexity):** $y_B := \sum_{k \ge 1} 2^{-k^2} \in K_2$ and $x_B := 3 y_B \in K_2$ BOTH satisfy $\mu_N \rightharpoonup \delta_0$, yet $y_B$'s binary expansion is already NAF (gaps $2k + 1 \ge 3$), giving $\sigma_1(y_B; N) = \lfloor \sqrt{N} \rfloor$ identically for all **$N \ge 2$** (with the sole exception $\sigma_1(y_B; 1) = 0$, since every irrational has $\sigma_1(y; 1) = 0$ by choosing the nearest integer and a signed tail of magnitude $< 1/2$), exceeding every $\sqrt{2 c}\sqrt{N}$ bound of §1! (Verified exhaustively for all $1 \le N \le 500$: $\sigma_1(y_B; 1) = 0$, $\sigma_1(y_B; N) = \lfloor\sqrt{N}\rfloor$ for $2 \le N \le 500$, including $\sigma_1(y_B; 500) = 22 = \lfloor\sqrt{500}\rfloor$ and $\sigma_1(x_B; 500) = 42$.)
- **Countermodel C (Simultaneous linear lower bound on ALL translates $y - j/3$, yet $3y \in K_2$!):** With even switching scales $S_k := 2^{k+1}$ ($k \ge 0$), define
  ```math
  x_C := \sum_{m=0}^{\infty} \bigl(2^{-S_{2m+1}} - 2^{-S_{2m+2}}\bigr), \qquad y_C := \frac{x_C}{3} = \sum_{m=0}^{\infty} \frac{1}{3}\bigl(2^{-S_{2m+1}} - 2^{-S_{2m+2}}\bigr).
  ```
  Then $x_C \in K_2$ with $\sigma_1(x_C; N) \le \log_2 N$ and exact discrepancy gap
  ```math
  1 - D_N(x_C; 2) = \Theta\!\left(\frac{(\log N)^2}{N}\right) \longrightarrow 0 \qquad (N \to \infty)
  ```
  (specifically $1 - D_N(x_C; 2) \le \frac{(\lceil \log_2 N \rceil - 1)^2 + 2}{N}$ for all $N \ge 4$, and $1 - D_N(x_C; 2) \ge \bigl(\frac{1}{2} - o(1)\bigr)\frac{(\log_2 N)^2}{N}$ as $N \to \infty$, so $D_N(x_C; 2) \to 1$), yet on $[S_{2m}, S_{2m+1})$ the binary expansion of $y_C$ equals $0$ while on $[S_{2m+1}, S_{2m+2})$ it equals $0.\overline{01}_2 = 1/3$; both cumulative regimes occupy density $\ge 1/5$ for all large $N$, forcing **simultaneously**
  ```math
  \min_{j \in \{0, 1, 2\}} \sigma_1\!\left(y_C - \frac{j}{3}; N\right) \;\ge\; \frac{1}{10} N - O(\log N) \qquad (\text{LINEAR in } N!).
  ```
  *Proof of exact discrepancy gap $\Theta((\log N)^2 / N)$ for $x_C$:* The binary digits of $x_C$ consist of alternating constant runs of $0$s on $[1, 4]$ and $(S_{2m}, S_{2m+1}]$ ($m \ge 1$) and $1$s on $(S_{2m+1}, S_{2m+2}]$ ($m \ge 0$), with switching boundaries at $S_k = 2^{k+1}$ ($k \ge 1$). For any shift $n$ in the $k$-th run at distance $r = S_k - n \ge 1$ before $S_k$, the following run has length $S_k \ge 4$, so $\{2^n x_C\} \in (2^{-r}(1 - 2^{-S_k}), 2^{-r}) \subset (2^{-(r+1)}, 2^{-r})$ ($k$ odd, $0$-run) or $1 - \{2^n x_C\} \in (2^{-r}(1 - 2^{-S_k}), 2^{-r}) \subset (2^{-(r+1)}, 2^{-r})$ ($k$ even, $1$-run).
  - *Upper bound ($N \ge 4$, $L' := \lceil \log_2 N \rceil$):* $[0, N) \subseteq [0, 2^{L'})$ is covered by $L' - 1$ runs; in each run at most $L' - 1$ shifts fall inside $I = [2^{-L'}, 1 - 2^{-L'})$, so $1 - D_N(x_C; 2) \le (1 - \lambda(I)) + K_I(x_C; N)/N \le 2/N + (L' - 1)^2/N$.
  - *Lower bound ($N \ge 256$, $L := \lfloor \log_2 N \rfloor \ge 8$, $h := \lfloor L/2 \rfloor \ge 4$):* Inside $[0, 2^L) \subseteq [0, N)$, both the last completed $0$-run and last completed $1$-run have length $\ge 2^{L-2}$, placing at least $2^{L-2} - h > N/10$ points in $A := (0, 2^{-(h+1)}]$ and at least $2^{L-2} - h > N/10$ points in $B := [1 - 2^{-(h+1)}, 1)$. Meanwhile, every completed run $[2^k, 2^{k+1})$ with $\lceil \log_2 h \rceil \le k \le L - 1$ contributes $h$ interior points strictly inside $I_h := (2^{-(h+1)}, 1 - 2^{-(h+1)})$, giving $M_{\mathrm{int}} \ge h(L - \lceil \log_2 h \rceil)$. For any test interval $J = [\alpha, \beta) \subseteq [0, 1)$ with discrepancy $\Delta(J) = |K_J/N - (\beta - \alpha)|$: if $K_J/N \ge \beta - \alpha$, then either $J$ misses $A$ or $B$ (giving $1 - \Delta(J) \ge 1/10$) or $J$ intersects both (giving $\beta - \alpha > 1 - 2^{-h}$ and $1 - \Delta(J) > 1/2$); if $\beta - \alpha > K_J/N$, then either $1 - (\beta - \alpha) > 2^{-(h+1)}$ or $I_h \subseteq J$ (giving $1 - \Delta(J) \ge M_{\mathrm{int}}/N$). Thus $1 - D_N(x_C; 2) \ge \min\bigl(\frac{1}{10},\ 2^{-(h+1)},\ \frac{h(L - \lceil \log_2 h \rceil)}{N}\bigr)$, whose third term governs for all $N \ge 2^{15}$ and equals $\bigl(\frac{1}{2} - o(1)\bigr)\frac{(\log_2 N)^2}{N}$.
  (Certified at $N = 500$: $\sigma_1(x_C; 500) = 7$, while $(\sigma_1(y_C - j/3; 500))_{j=0,1,2} = (164, 86, 250)$. Pure-integer sorted-orbit enclosures of $N(1 - D_N(x_C; 2))$ certify $40 < N(1 - D_N) < 41$ at $N = 256$, $51 < \dots < 52$ at $N = 512$, $64 < \dots < 65$ at $N = 1024$, $79 < \dots < 80$ at $N = 2048$, $95 < \dots < 96$ at $N = 4096$, and $112 < \dots < 113$ at $N = 8192$.)
- **Countermodel D (Simultaneous linear lower bound across multiple torsion grids $\Gamma_{q_1}, \dots, \Gamma_{q_m}$):** For any finite set of odd integers $q_1, \dots, q_m$ with $Q = \operatorname{lcm}(q_1, \dots, q_m)$ and $T = \operatorname{ord}_Q(2)$, taking $S_k = T \cdot 2^k$ and $x_D = \sum_{m \ge 0} (2^{-S_{2m+1}} - 2^{-S_{2m+2}}) \in K_2$ gives $\sigma_1(x_D; N) = O(\log N)$ while $\min_{0 \le j < q_i} \sigma_1(x_D / q_i - j/q_i; N) \gg_{q_i} N$ for EVERY $i \in \{1, \dots, m\}$ (certified for $\{3, 5\}$, $Q = 15, T = 4$ at $N = 500$: $\sigma_1(x_D; 500) = 6$, while $\min_{j < 3} \sigma_1(x_D/3 - j/3; 500) = 84$ and $\min_{j < 5} \sigma_1(x_D/5 - j/5; 500) = 84$). $\square$

Countermodels C and D show that even **simultaneous linear** bounds on $\min_{0 \le j < q} \sigma_1(y - j/q; N)$ fail to prevent $x = q y \in K_2$, because they only test approximation by a **single fixed** grid point $j/q$ over $[1, N]$. To capture $\sigma_1(x; N)$ faithfully in terms of $y = x / q$, define the **piecewise-$q$-grid signed complexity**:
```math
\sigma_1^{\mathrm{pw}}(\Gamma_q; y, N) := \min \left\{\, (m - 1) + \sum_{t=1}^{m} \sigma_1\!\bigl(\{2^{a_{t-1}} y\} - c_t;\ a_t - a_{t-1}\bigr) \,\right\},
```
where the minimum ranges over all $m \ge 1$, partitions $0 = a_0 < a_1 < \dots < a_m = N$, and grid points $c_1, \dots, c_m \in \Gamma_q$ (note $m = 1$ recovers $\min_{0 \le j < q} \sigma_1(y - j/q; N)$).

**Theorem E2.4 (Exact piecewise-$q$-grid complexity equivalence — isolating the exact missing estimate; Paper proof; Finite certificate).** For **every** real number $x \in \mathbb{R}$, **every** odd integer $q \ge 3$ ($y := x/q$), and **every** $N \ge 1$, putting $B_q := \max\!\bigl(w_\pm(q),\ 2 + \lceil \frac{1}{2}\lceil \log_2 q \rceil \rceil\bigr)$ (e.g. $B_3 = 3, B_5 = 4$):
```math
\frac{\sigma_1(x; N)}{B_q} - 1 \;\le\; \sigma_1^{\mathrm{pw}}(\Gamma_q; y, N) \;\le\; \sigma_1(x; N).
```

*Proof.* *(Upper bound)* Let $k = \sigma_1(x; N)$ be attained by $x = A_0 + \sum_{r=1}^k \varepsilon_r 2^{-e_r} + \tau$ ($1 \le e_1 < \dots < e_k \le N$, $\varepsilon_r \in \{\pm 1\}$, $|\tau| \le 2^{-N}$). Set $a_0 = 0$, $a_r = e_r$ ($1 \le r \le k$), and append $a_{k+1} = N$ if $e_k < N$ (so $m \le k + 1$ blocks; if $k = 0$, take $m = 1, a_1 = N$). On block $[a_{r-1}, a_r)$ of length $L_r = a_r - a_{r-1}$, let $x_r := A_0 + \sum_{i < r} \varepsilon_i 2^{-e_i}$, so $2^{a_{r-1}} x_r \in \mathbb{Z}$ and $c_r := \{2^{a_{r-1}} x_r / q\} \in \Gamma_q$. Then $|2^{a_{r-1}} x - 2^{a_{r-1}} x_r| \le 2 \cdot 2^{-L_r}$. Dividing by $q \ge 3$ gives $|2^{a_{r-1}} y - 2^{a_{r-1}} x_r / q| \le \frac{2}{3} 2^{-L_r} < 2^{-L_r}$, so the all-zero prefix of length $L_r$ is admissible for $\{2^{a_{r-1}} y\} - c_r$, giving $\sigma_1(\{2^{a_{r-1}} y\} - c_r; L_r) = 0$ on every block and $\sigma_1^{\mathrm{pw}}(\Gamma_q; y, N) \le m - 1 \le k = \sigma_1(x; N)$.

*(Lower bound)* Let $0 = a_0 < a_1 < \dots < a_m = N$ and $c_t \in \Gamma_q$ attain $\sigma_1^{\mathrm{pw}}(\Gamma_q; y, N) = (m - 1) + \sum_{t=1}^m s_t$, where $s_t = \sigma_1(\{2^{a_{t-1}} y\} - c_t; L_t)$ and $L_t = a_t - a_{t-1}$. Put $h_q := \lceil \log_2 q \rceil \ge 2$ (so $q < 2^{h_q}$). On each block $t$:
- If $L_t \le h_q + 2$: since no two consecutive doubling steps hit $I_2$, $K_{I_2}(\{2^{a_{t-1}} x\}; L_t) \le \lceil (h_q + 2)/2 \rceil = 1 + \lceil h_q/2 \rceil$.
- If $L_t > h_q + 2$: write $\{2^{a_{t-1}} y\} - c_t = I_t + P_t 2^{-L_t} + \rho_t$ with $I_t \in \mathbb{Z}$, $w_\pm(P_t) \le s_t$, and $|\rho_t| \le 2^{-L_t}$. Multiplying by $q$ (using $q c_t \in \mathbb{Z}$) gives $2^{a_{t-1}} x = \text{int} + (q P_t) 2^{-L_t} + q \rho_t$ with $|q \rho_t| < 2^{-(L_t - h_q)} = \frac{1}{4} 2^{-L''_t}$ where $L''_t := L_t - h_q - 2 \ge 1$. Expanding $q P_t$ in canonical NAF (weight $w_\pm(q P_t) \le w_\pm(q) w_\pm(P_t) \le w_\pm(q) s_t$) and truncating at position $L''_t$ leaves a NAF tail $< \frac{2}{3} 2^{-L''_t}$, hence combined residual $< (\frac{1}{4} + \frac{2}{3}) 2^{-L''_t} = \frac{11}{12} 2^{-L''_t} < 2^{-L''_t}$. By `GF-44` Theorem 1.2(2), $K_{I_2}(\{2^{a_{t-1}} x\}; L''_t) - 1 \le \sigma_1(\{2^{a_{t-1}} x\}; L''_t) \le w_\pm(q) s_t$. The remaining $h_q + 2$ positions contribute at most $1 + \lceil h_q / 2 \rceil$ visits to $I_2$, giving $K_{I_2}(\{2^{a_{t-1}} x\}; L_t) \le w_\pm(q) s_t + 2 + \lceil h_q / 2 \rceil$ in all cases.

Summing over $t = 1, \dots, m$ and using $\sigma_1(x; N) \le K_{I_2}(x; N)$ yields $\sigma_1(x; N) \le B_q (m + \sum_{t=1}^m s_t) = B_q (\sigma_1^{\mathrm{pw}}(\Gamma_q; y, N) + 1)$. $\square$

**Exact obstruction summary.** Polynomial forcing (`GF-62` Thm 4.2 + Prop E2.2) bounds ONLY the single-piece quantity $m = 1$ ($\min_{j < q} \sigma_1(y - j/q; N) \gg \sqrt{N}$). Transferring ANY lower bound $\Omega(N^\delta)$ (or positive density for $D^+ < 1$) back to $\sqrt{2}$ is **strictly equivalent** (by Theorem E2.4) to lower-bounding the **piecewise-$q$-grid switching complexity** $\sigma_1^{\mathrm{pw}}(\Gamma_q; \sqrt{2}/q, N)$, which rules out $o(N^\delta)$ (or $o(N)$) phase slips between cycles of $\Gamma_q$.

---

## 3. E3: Pell–Ostrowski Doubling Dynamics ($\sqrt{2}, \sqrt{3}, \varphi$) and Lean 4 Blueprint

### 3.1 Universal 7-carry Ostrowski doubling transducer and bimachine factorization

Recall that for any irrational $\alpha$ with continued fraction $\{\alpha\} = [0; a_1, a_2, \dots]$ and convergent denominators $q_0 = 1, q_1 = a_1, q_{j+1} = a_{j+1} q_j + q_{j-1}$, every $M \ge 0$ has a unique canonical Ostrowski representation $M = \sum_{j \ge 0} c_{j+1} q_j$ ($0 \le c_1 < a_1$; $0 \le c_{j+1} \le a_{j+1}$ for $j \ge 1$; $c_{j+1} = a_{j+1} \implies c_j = 0$), and the maximum integer representable on indices $< j$ is exactly $q_j - 1$.

**Theorem E3.1 (Universal 7-carry Ostrowski doubling transducer & Pell–Ostrowski bimachine; Paper proof; Finite certificate).**

1. *(Universal 7-carry invariance across ALL Ostrowski numeration systems)* Given canonical Ostrowski representations $M = \sum_{j} c_j b_j$ and $2 M = \sum_{j} d_j b_j$ (padded to common top index $L$; for Pell–Ostrowski $b_j = P_j, j \ge 1, a_j \equiv 2$; for Zeckendorf $b_j = F_j, j \ge 2, a_j \equiv 1$; for $\sqrt{3}$ period-2 Ostrowski $b_j = q_j, j \ge 1, a_{2m} = 2, a_{2m+1} = 1$), define the MSB-to-LSB running carry pair $(u_j, v_j) \in \mathbb{Z}^2$ by $(u_{L+1}, v_{L+1}) = (0, 0)$ and
   ```math
   S_j := \sum_{i = j}^{L} (2 c_i - d_i)\, b_i = u_j b_j + v_j b_{j-1}, \qquad
   (u_j, v_j) = \bigl(a_{\mathrm{step}}(j)\, u_{j+1} + v_{j+1} + 2 c_j - d_j,\ u_{j+1}\bigr),
   ```
   where $b_{j+1} = a_{\mathrm{step}}(j)\, b_j + b_{j-1}$ (so $a_{\mathrm{step}}(j) = 2$ for Pell, $1$ for Zeckendorf, and $2$ [odd $j$] / $1$ [even $j$] for $\sqrt{3}$). Then for **every** $M \ge 0$ and **every** index $j$ where $b_{j-1} < b_j$, the carry pair $(u_j, v_j)$ stays **identically inside the universal 7-element set**
   ```math
   \mathcal{C} := \bigl\{(-1, -1),\ (-1, 0),\ (-1, 1),\ (0, -1),\ (0, 0),\ (0, 1),\ (1, -1)\bigr\}.
   ```
   Acceptance holds at the bottom index iff $S_{\mathrm{bot}} = 0$, namely $u_1 = 0$ for Pell ($P_0 = 0, P_1 = 1$), $u_2 + v_2 = 0$ for Zeckendorf ($F_2 = F_1 = 1$), and $u_1 + v_1 = 0$ for $\sqrt{3}$ ($q_1 = q_0 = 1$).
2. *(Exact Pell–Ostrowski ($\sqrt{2}$) transducer, non-sequentiality, and bimachine)* Tracking the legality flags $(p_c, p_d) \in \{0, 1\}^2$ (whether the previous higher digit equaled $2$), the trimmed MSB-to-LSB letter-to-letter doubling transducer for Pell–Ostrowski has exactly **$12$ states**, **$25$ interior transitions** ($j \ge 2$), and **$8$ final-step ($j = 1$) accepting states** (each with a unique valid $(c_1, d_1) \in \{0, 1\}^2$). For every canonical input $c(M)$, there is a **unique** accepted canonical output $d = c(2M)$.
   - *Neither one-pass direction is sequential:* For every $m \ge 2$, the pairs
     ```math
     M_A = \sum_{i=1}^{m} P_{2i}, \quad M_B = M_A + P_{2m} \qquad\text{and}\qquad
     N_A = \sum_{i=2}^{m} P_{2i-1}, \quad N_B = P_1 + N_A
     ```
     satisfy: (i) $M_A, M_B$ agree on all low digits $c_1, \dots, c_{2m-1}$, yet $c_1(2 M_A) = 0 \ne 1 = c_1(2 M_B)$ (arbitrarily long downward carry from MSB to LSB); (ii) $N_A, N_B$ agree on all high digits $c_2, \dots, c_{2m-1}$, yet $c_{2m}(2 N_A) = 0 \ne 1 = c_{2m}(2 N_B)$ (arbitrarily long upward carry from LSB to MSB).
   - *Exact deterministic bimachine:* Subset determinization splits the 12-state transducer into a deterministic **9-state** left-to-right (MSB $\to$ LSB) DFA $A_L$ and a deterministic **6-state** right-to-left (LSB $\to$ MSB) DFA $A_R$: every one of the **$98$** active triples $(q_L, c_j, q_R)$ ($j \ge 2$) determines a **unique** output digit $d_j \in \{0, 1, 2\}$, and at $j = 1$ the pair $(q_L, c_1)$ determines $d_1 \in \{0, 1\}$ uniquely.
3. *(Exact Zeckendorf ($\varphi$) and period-2 ($\sqrt{3}$) transducers)*
   - **Zeckendorf ($\varphi$):** Exact trimmed MSB-to-LSB transducer has **$12$ states**, **$18$ edges**, **$5$ accepting states** ($u + v = 0$), carry set $\mathcal{C}$, and deterministic **$(13, 6)$-state bimachine** ($90$ active triples).
   - **Period-2 Ostrowski ($\sqrt{3}$):** Exact trimmed parity-indexed MSB-to-LSB transducer has **$24$ states** ($12$ even-$j$ + $12$ odd-$j$), **$43$ edges**, **$5$ accepting states** (even parity after reading $j = 1$ with $u + v = 0$), and carry set $\mathcal{C}$ at both parities.

*Proof of universal 7-carry closure (1).* Since $S_j = -\sum_{i < j} (2 c_i - d_i) b_i$ and $0 \le \sum_{i < j} c_i b_i, \sum_{i < j} d_i b_i \le b_j - 1$, every valid pair $(c, d)$ satisfies
```math
-2(b_j - 1) \;\le\; u_j b_j + v_j b_{j-1} \;\le\; b_j - 1.
```
Proceed by downward induction on $j$ from $(u_{L+1}, v_{L+1}) = (0, 0) \in \mathcal{C}$. Assume $(u_{j+1}, v_{j+1}) \in \mathcal{C}$, so $v_j = u_{j+1} \in \{-1, 0, 1\}$, and assume $1 \le b_{j-1} < b_j$:
- If $v_j = -1$: $u_j b_j - b_{j-1} \ge -2 b_j + 2 \implies u_j b_j > -2 b_j \implies u_j \ge -1$, and $u_j b_j - b_{j-1} \le b_j - 1 \implies u_j b_j < 2 b_j \implies u_j \le 1$, so $(u_j, v_j) \in \{(-1, -1), (0, -1), (1, -1)\} \subset \mathcal{C}$.
- If $v_j = 0$: $-2(b_j - 1) \le u_j b_j \le b_j - 1$ forces $u_j \in \{-1, 0\}$, so $(u_j, v_j) \in \{(-1, 0), (0, 0)\} \subset \mathcal{C}$.
- If $v_j = +1$: upper bound $u_j b_j + b_{j-1} \le b_j - 1$ forces $u_j \le 0$. Moreover $u_{j+1} = v_j = +1$ occurs in $\mathcal{C}$ **only** at $(u_{j+1}, v_{j+1}) = (1, -1)$, whence (using $c_j \ge 0$ and $d_j \le a_{\mathrm{step}}(j)$ identically!)
  ```math
  u_j = a_{\mathrm{step}}(j) \cdot 1 + (-1) + 2 c_j - d_j \;\ge\; a_{\mathrm{step}}(j) - 1 - a_{\mathrm{step}}(j) = -1.
  ```
  Thus $u_j \in \{-1, 0\}$ and $(u_j, v_j) \in \{(-1, 1), (0, 1)\} \subset \mathcal{C}$.

This closes the induction on $\mathcal{C}$ for **every** Ostrowski system with zero dependence on the partial quotients! For (2), $2 M_A = P_{2m+1} - 1 = 2 P_2 + \dots + 2 P_{2m}$ ($d_1 = 0$), whereas $2 M_B = P_{2m+1} + P_{2m} + (P_{2m} - 1) = P_{2m+1} + P_{2m} + P_1 + 2 P_3 + \dots + 2 P_{2m-1}$ ($d_1 = 1$); and $2 N_A = P_{2m} - P_2 = 2 P_3 + \dots + 2 P_{2m-1}$ ($d_{2m} = 0$), whereas $2 N_B = P_{2m}$ ($d_{2m} = 1$). Trimmed state/edge counts, bimachine determinism, and uniqueness are certified in [`scripts/phase28_algebraic_pell.py`](../../scripts/phase28_algebraic_pell.py) (`verify_e3`). $\square$

**Table 3.1: Complete 12-state Pell–Ostrowski doubling transducer (MSB $\to$ LSB, state $(u, v, p_c, p_d)$).**

| State $(u, v, p_c, p_d)$ | Interior transitions $(c_j, d_j) \to \text{next}$ ($j \ge 2$) | Final $(j = 1)$ pair $(c_1, d_1)$ |
| --- | --- | --- |
| `(-1,-1,0,0)` | `(1,0)->(-1,-1,0,0)`, `(2,0)->(1,-1,1,0)`, `(2,1)->(0,-1,1,0)` | — |
| `(-1, 0,0,0)` | `(1,0)->(0,-1,0,0)`, `(1,1)->(-1,-1,0,0)`, `(2,1)->(1,-1,1,0)`, `(2,2)->(0,-1,1,1)` | `(1, 0)` |
| `(-1, 0,0,1)` | `(1,0)->(0,-1,0,0)` | `(1, 0)` |
| `(-1, 1,0,1)` | `(0,0)->(-1,-1,0,0)`, `(1,0)->(1,-1,0,0)` | — |
| `( 0,-1,0,0)` | `(0,0)->(-1,0,0,0)`, `(1,1)->(0,0,0,0)`, `(1,2)->(-1,0,0,1)` | `(1, 1)` |
| `( 0,-1,1,0)` | `(0,0)->(-1,0,0,0)` | — |
| `( 0,-1,1,1)` | `(0,0)->(-1,0,0,0)` | — |
| `( 0, 0,0,0)` *(start)* | `(0,0)->(0,0,0,0)`, `(0,1)->(-1,0,0,0)`, `(1,2)->(0,0,0,1)` | `(0, 0)` |
| `( 0, 0,0,1)` | `(0,0)->(0,0,0,0)` | `(0, 0)` |
| `( 0, 1,0,0)` | `(0,1)->(0,0,0,0)`, `(0,2)->(-1,0,0,1)` | `(0, 1)` |
| `( 1,-1,0,0)` | `(0,1)->(0,1,0,0)`, `(0,2)->(-1,1,0,1)` | `(0, 1)` |
| `( 1,-1,1,0)` | `(0,1)->(0,1,0,0)`, `(0,2)->(-1,1,0,1)` | `(0, 1)` |

### 3.2 Exact low-index evolution laws, sharper density criteria, and binary parity readouts

**Theorem E3.2 (Exact $k(M) \mapsto k(2M)$ dynamics, max dwell $= 3$, sharper ground-index criteria, and parity readouts for $\sqrt{2}, \sqrt{3}, \varphi$; Paper proof; Finite certificate).**

1. *(Exact Pell–Ostrowski index evolution $k_{\mathrm{Pell}}(M) \mapsto k_{\mathrm{Pell}}(2M)$)* For every positive integer $M \ge 1$, letting $k = k_{\mathrm{Pell}}(M)$ and $c_k = c_k(M) \in \{1, 2\}$:
   ```math
   k \ge 3 \implies k_{\mathrm{Pell}}(2M) \in \{k - 2,\ k\} \quad (c_k = 2 \implies k_{\mathrm{Pell}}(2M) = k - 2),
   ```
   ```math
   k = 2 \implies k_{\mathrm{Pell}}(2M) \in \{1,\ 2\} \quad (c_2 = 2 \implies k_{\mathrm{Pell}}(2M) = 1),
   ```
   ```math
   k = 1 \implies k_{\mathrm{Pell}}(2M) \text{ takes EVERY value } k' \ge 1 \text{ (unbounded upward jump!)}.
   ```
   Explicit infinite families realizing arbitrary upward jumps $1 \to k'$ in one doubling step:
   - **Even jumps $1 \to 2m$ ($m \ge 1$):** $M = P_{2m} / 2 = \sum_{i=1}^m P_{2i - 1}$ has $k_{\mathrm{Pell}}(M) = 1$ and $2 M = P_{2m}$ ($k_{\mathrm{Pell}}(2M) = 2m$).
   - **Odd jumps $1 \to 2m + 1$ ($m \ge 1$):** $M = P_{2m+1} + P_{2m+2} / 2 = \sum_{i=1}^m P_{2i - 1} + 2 P_{2m+1}$ has $k_{\mathrm{Pell}}(M) = 1$ and $2 M = 2 P_{2m+1} + P_{2m+2}$ ($k_{\mathrm{Pell}}(2M) = 2m + 1$). Notably, $m = 2$ occurs directly on the $2^n$ orbit: $2^6 = 64 = P_1 + P_3 + 2 P_5$ ($k_{\mathrm{Pell}} = 1$) doubles to $2^7 = 128 = 2 P_5 + P_6$ ($k_{\mathrm{Pell}} = 5$)!
2. *(Exact dwell bound and return-time excursion law)* For every fixed $k \ge 2$, the doubling trajectory $(k_{\mathrm{Pell}}(2^j M))_{j \ge 0}$ stays at $k$ for **at most $3$ consecutive steps** (attained for every $k \ge 2$, since $4 < \delta^2 = 3 + 2\sqrt{2} < 8$ and $4\delta^{-3} < \delta^{-1} < 8\delta^{-3}$). Thus every excursion away from $k_{\mathrm{Pell}} = 1$ starts at a visit $k_{\mathrm{Pell}}(2^{n_r}) = 1$, jumps to $k_1 = k_{\mathrm{Pell}}(2^{n_r + 1}) \ge 2$, and glides monotonically downward to $k_{\mathrm{Pell}} = 1$ in $n_{r+1} - n_r = k_1 \log_2 \delta + O(1) \approx 1.27155\, k_1$ steps. Consequently, $D^+(\sqrt{2}; 2) < 1$ holds if and only if the mean excursion height $\frac{1}{R}\sum_{r=1}^R k_{\mathrm{Pell}}(2^{n_r + 1})$ is uniformly bounded as $R \to \infty$.
3. *(Exact one-step sharper ground-index density equivalences for ALL THREE constants $\sqrt{2}, \sqrt{3}, \varphi$)*
   - **$\sqrt{2}$ (Audit 3):** $k_{\mathrm{Pell}}(M) = 1 \iff 3 - 2\sqrt{2} < \{M\sqrt{2}\} < 2 - \sqrt{2}$; every binary transition $\{2^n\sqrt{2}\} \in [1/4, 3/4]$ satisfies $k_{\mathrm{Pell}}(2^n) = 1$ or $k_{\mathrm{Pell}}(2^{n+1}) = 1$ (same-shift cutoff $k_{\mathrm{Pell}} \le 2$), hence
     ```math
     D^+(\sqrt{2}; 2) < 1 \iff \liminf_{N \to \infty} \frac{1}{N} \#\{n < N : k_{\mathrm{Pell}}(2^n) = 1\} > 0.
     ```
   - **$\sqrt{3}$ (NEW sharpening of `GF-62` Thm 6.2):** Since $a_1 = 1 \implies c_1 = 0$, the minimum 0-based index is $k_{\{\sqrt{3}\}}(M) = 1$, characterized by $k_{\{\sqrt{3}\}}(M) = 1 \iff 2 - \sqrt{3} < \{M\sqrt{3}\} < 6 - 3\sqrt{3}$. Every transition $t \in [1/4, 3/4]$ either lies in $(2 - \sqrt{3}, 6 - 3\sqrt{3})$ directly or lies in $[1/4, 2 - \sqrt{3}]$ with $2t \in [1/2, 4 - 2\sqrt{3}] \subset (2 - \sqrt{3}, 6 - 3\sqrt{3})$ at the next shift (same-shift cutoff $k_{\{\sqrt{3}\}} \le 2$). Moreover $k \ge 3 \implies k' \in \{k - 2, k\}$, $k = 2 \implies k' \in \{1, 2\}$, and
     ```math
     D^+(\sqrt{3}; 2) < 1 \iff \liminf_{N \to \infty} \frac{1}{N} \#\{n < N : k_{\{\sqrt{3}\}}(2^n) = 1\} > 0.
     ```
   - **$\varphi$ (NEW sharpening of `CC-07`):** The minimum Zeckendorf index is $k_{\mathrm{Zeck}}(M) = 2$, characterized by $k_{\mathrm{Zeck}}(M) = 2 \iff \varphi^{-2} < \{M\varphi\} < 2\varphi^{-2}$ ($\varphi^{-2} = \frac{3 - \sqrt{5}}{2}$). Every transition $t \in [1/4, 3/4]$ either lies in $(\varphi^{-2}, 2\varphi^{-2})$ directly or lies in $[1/4, \varphi^{-2}]$ with $2t \in [1/2, 2\varphi^{-2}]$ at the next shift (same-shift cutoff $k_{\mathrm{Zeck}} \le 3$). Moreover $k_{\mathrm{Zeck}} \ge 4 \implies k' \in \{k - 2, k\}$, $k_{\mathrm{Zeck}} = 3 \implies k' \in \{2, 3\}$, and
     ```math
     D^+(\varphi; 2) < 1 \iff \liminf_{N \to \infty} \frac{1}{N} \#\{n < N : k_{\mathrm{Zeck}}(2^n) = 2\} > 0.
     ```
4. *(Exact binary digit parity readouts for $n \ge 0$)*
   ```math
   d_{n+1}(\sqrt{2}) \equiv \left(\sum_{j \ge 1} c_j(2^{n+1})\right) + \mathbf{1}_{k_{\mathrm{Pell}}(2^{n+1})\text{ even}} \pmod 2,
   ```
   ```math
   d_{n+1}(\sqrt{3}) \equiv \left(\sum_{m \ge 1} c_{2m}(2^{n+1})\right) + \mathbf{1}_{k_{\{\sqrt{3}\}}(2^{n+1})\text{ odd}} \pmod 2,
   ```
   ```math
   d_{n+1}(\varphi) \equiv \#\bigl\{j \in S_{\mathrm{Zeck}}(2^{n+1}) : j \not\equiv 2 \pmod 3\bigr\} + \mathbf{1}_{k_{\mathrm{Zeck}}(2^{n+1})\text{ even}} \pmod 2.
   ```

*Proof.* (1) For $k \ge 3$, `GF-62` Theorem 6.1(1) gives $Z(M) - M\sqrt{2} = (-1)^k \delta^{-k} S$ with $\delta^{-(k+1)} < \delta^{-k} S < \delta^{-(k-1)} \le \delta^{-2} < 1/4$. Doubling gives $2 Z(M) - 2 M\sqrt{2} = (-1)^k (2\delta^{-k} S)$ with magnitude $< 2\delta^{-2} < 1/2$, so $2 Z(M)$ remains the unique nearest integer to $2 M\sqrt{2}$ with the **exact same error sign $(-1)^k$**, forcing $k_{\mathrm{Pell}}(2M) \equiv k \pmod 2$. Since $2\delta^{-(k+1)} > \delta^{-(k+1)}$, $k' \ge k + 2$ is impossible; since $2\delta^{-(k-1)} < \delta^2 \delta^{-(k-1)} = \delta^{-(k-3)}$, $k' \le k - 4$ is impossible; hence $k' \in \{k - 2, k\}$. When $c_k = 2$, $\delta^{-k} S > \sqrt{2}\delta^{-k}$, so $2\delta^{-k} S > 2\sqrt{2}\delta^{-k} > (1 + \sqrt{2})\delta^{-k} = \delta^{-(k-1)}$, forcing $k' = k - 2$. For $k = 2$, $\{M\sqrt{2}\} \in (2 - \sqrt{2}, 1 - \delta^{-3})$ maps under $t \mapsto 2t - 1$ into $(3 - 2\sqrt{2}, 1 - 2\delta^{-3}) \subset (3 - 2\sqrt{2}, 1 - \delta^{-3})$, which is the union of the $k = 1$ interval $(3 - 2\sqrt{2}, 2 - \sqrt{2})$ and the $k = 2$ interval $(2 - \sqrt{2}, 1 - \delta^{-3})$; when $c_2 = 2$, $\|M\sqrt{2}\| > \sqrt{2}\delta^{-2} > \frac{1}{2}\delta^{-1}$, forcing $2t - 1 < 2 - \sqrt{2}$ and hence $k' = 1$. For $k = 1$, $P_{2m}/2$ gives $\{M\sqrt{2}\} = \frac{1}{2} - \frac{1}{2}\delta^{-2m}$ (since $H_{2m-1}$ is odd) and $2M = P_{2m}$; $P_{2m+1} + P_{2m+2}/2$ gives $2M = 2 P_{2m+1} + P_{2m+2}$ (odd $Z(2M) = 2 H_{2m} + H_{2m+1}$) and $\{M\sqrt{2}\} = \frac{1}{2} + \delta^{-(2m+1)} - \frac{1}{2}\delta^{-(2m+2)} \in (\frac{1}{2}, 2 - \sqrt{2})$, so $k_{\mathrm{Pell}}(M) = 1$ and $k_{\mathrm{Pell}}(2M) = 2m + 1$.

(2) Staying at $k \ge 3$ for $4$ consecutive steps requires $8 \|M\sqrt{2}\| < \delta^{-(k-1)}$, contradicting $\|M\sqrt{2}\| > \delta^{-(k+1)}$ since $8 > \delta^2 = 3 + 2\sqrt{2}$. Staying at $k = 2$ for $4$ consecutive steps requires $8 \|M\sqrt{2}\| < \delta^{-1}$, contradicting $\|M\sqrt{2}\| > \delta^{-3}$ since $8\delta^{-3} > \delta^{-1}$. (3) Follows from `GF-62` Theorem 6.2(1) and the exact endpoint inequalities checked above (identical structure to Audit 3's one-step proof for $\sqrt{2}$). (4) For $\sqrt{3}$, $p_0 = 0, p_1 = 1, p_{2m} = 2 p_{2m-1} + p_{2m-2} \equiv 0 \pmod 2$, $p_{2m+1} = p_{2m} + p_{2m-1} \equiv 1 \pmod 2$, so $p_j \equiv j \pmod 2$ and $\lfloor 2^{n+1}\sqrt{3}\rfloor = 2^{n+1} + \sum c_{j+1} p_j - \mathbf{1}_{k_{\{\sqrt{3}\}}\text{ odd}} \equiv \sum_{m \ge 1} c_{2m} + \mathbf{1}_{k_{\{\sqrt{3}\}}\text{ odd}} \pmod 2$. For $\varphi$, `GoldenOrbit.golden_floor_zeckendorf` gives $\lfloor 2^{n+1}\varphi\rfloor = \sum_{j \in S} F_{j+1} - \mathbf{1}_{k_{\mathrm{Zeck}}\text{ even}}$, and $F_{j+1}$ is odd iff $3 \nmid (j + 1) \iff j \not\equiv 2 \pmod 3$. $\square$

### 3.3 Explicit non-mixing caveat

**Remark E3.2a (Finite-state doubling transducers do NOT imply statistical mixing).** Admitting a tiny 12-state (7-carry) doubling transducer or $(9, 6)$-state bimachine yields **zero** unconditional mixing, equidistribution, or positive lower density for the orbit $2^n$ in Pell–Ostrowski numeration. By direct analogy, in ordinary base $3$, multiplication by $2$ is an even simpler **2-state** deterministic LSB-to-MSB transducer, yet the base-$3$ digit distribution of $2^n$ (Furstenberg's $\times 2, \times 3$ problem / Erdős's ternary digits conjecture) remains wide open. What is hard in Theorem E3.2 is not executing one step $M \mapsto 2M$, but ruling out unboundedly growing excursion heights $k_{\mathrm{Pell}}(2^{n_r + 1})$ along the specific orbit $M = 2^n$.

### 3.4 Self-contained Lean 4 formalization blueprint for Track H1 Priority #5 (`PellOstrowskiOrbit.lean`)

The following **unbuilt Lean 4 formalization blueprint** (not compiled with `lake build` in this track; aligned verbatim with `NormalityChecker/GoldenOrbit.lean`, `NormalityChecker/ArithmeticCertificate.lean`, `NormalityChecker/FirstFrequency.lean`, and `NormalityChecker/LogTwoTransitions.lean`) specifies Track H1 Priority #5, including exact error bounds, disjoint sub-bands, parity readout, same-shift cutoff $k_{\mathrm{Pell}} \le 2$, and Audit 3's sharper density equivalence at $k_{\mathrm{Pell}} = 1$:

```lean
module

-- Unbuilt Lean 4 specification blueprint for Track H1 Priority #5 (`PellOstrowskiOrbit.lean`).
-- Mirrors `NormalityChecker/GoldenOrbit.lean` (`CC-07`) and uses real repository declarations:
-- `turnDistance`, `shift`, `frequency`, `transitionFrequency`, `transitionDensity`,
-- `asymptoticDiscrepancy`, `discrepancy_lt_one_iff_transitions`, `interior_frequency_le_transitions`,
-- `frequency_bounds`, and `count_within_steps`.
public import NormalityChecker.ArithmeticCertificate
public import NormalityChecker.FirstFrequency
public import NormalityChecker.LogTwoTransitions

@[expose] public section
open Finset Real Filter
open scoped Topology
namespace NormalityChecker.PellOstrowski

/-- Pell numbers `P₀ = 0, P₁ = 1, P_{n+2} = 2 P_{n+1} + P_n`. -/
def pell : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | n + 2 => 2 * pell (n + 1) + pell n

/-- Half-companion Pell numbers `H₀ = 1, H₁ = 3, H_{n+2} = 2 H_{n+1} + H_n`. -/
def halfPell : ℕ → ℕ
  | 0 => 1
  | 1 => 3
  | n + 2 => 2 * halfPell (n + 1) + halfPell n

/-- Canonical Pell–Ostrowski representation predicate (1-based on `j ≥ 1`, finite support `< N`). -/
def IsPellRep (N : ℕ) (c : ℕ → ℕ) (M : ℕ) : Prop :=
  c 0 = 0 ∧ c 1 ≤ 1 ∧ (∀ j, 2 ≤ j → c j ≤ 2) ∧
  (∀ j, 2 ≤ j → c j = 2 → c (j - 1) = 0) ∧
  (∀ j, N ≤ j → c j = 0) ∧
  ∑ j ∈ range N, c j * pell j = M

/-- Exact silver ratio `δ = 1 + √2` and inverse `s = δ⁻¹ = √2 - 1`. -/
noncomputable def silverRatio : ℝ := 1 + Real.sqrt 2
noncomputable def silverInv : ℝ := Real.sqrt 2 - 1

/-- Binet error identity: `H_{j-1} - P_j √2 = (-s)^j` for every `j ≥ 1`. -/
theorem pell_binet_error {j : ℕ} (hj : 1 ≤ j) :
    (halfPell (j - 1) : ℝ) - (pell j : ℝ) * Real.sqrt 2 = (-silverInv) ^ j := by
  sorry -- 8-line strong induction using `2 * (-s) + 1 = (-s)^2` (since `s^2 + 2s = 1`)

/-- Every `halfPell j` is odd. -/
theorem halfPell_odd (j : ℕ) : halfPell j % 2 = 1 := by
  sorry -- 3-line two-step induction from `halfPell 0 = 1`, `halfPell 1 = 3`

/-- Existence & uniqueness of canonical Pell–Ostrowski representation (`pellDigits M`). -/
noncomputable def pellDigits (M : ℕ) : ℕ → ℕ := sorry
theorem pellDigits_spec (M : ℕ) : ∃ N, IsPellRep N (pellDigits M) M := sorry
theorem pellRep_unique {N₁ N₂ M : ℕ} {c₁ c₂ : ℕ → ℕ}
    (h₁ : IsPellRep N₁ c₁ M) (h₂ : IsPellRep N₂ c₂ M) (j : ℕ) : c₁ j = c₂ j := sorry

/-- Smallest nonzero 1-based Pell–Ostrowski index `k_Pell(M)` (`0` at `M = 0`). -/
noncomputable def leastPellIndex (M : ℕ) : ℕ := sorry

/-- Signed Pell error envelope: `Z - M√2 = (-s)^k * S` with `(c_k - 1) + s < S < c_k + s`. -/
theorem pell_signed_error {N M : ℕ} {c : ℕ → ℕ} (hM : 0 < M) (hc : IsPellRep N c M)
    {k : ℕ} (hk : 1 ≤ k) (hck : c k ≠ 0) (hmin : ∀ j < k, c j = 0) :
    ∃ S : ℝ, ((c k : ℝ) - 1 + silverInv < S ∧ S < (c k : ℝ) + silverInv) ∧
      ((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℝ) - (M : ℝ) * Real.sqrt 2 =
        (-silverInv) ^ k * S := by
  sorry -- Alternating geometric sum using `c (k+1) ≤ 1`, `2*s + s^2 = 1`, strictness from finiteness

/-- **Two-sided Pell–Ostrowski distance sandwich (`GF-62` Thm 6.1(1)):**
`δ^{-(k+1)} < ‖M√2‖ < δ^{-(k-1)}`, plus disjoint sub-bands at `√2 δ^{-k}` for `k ≥ 2`. -/
theorem pell_ostrowski_bounds {M : ℕ} (hM : 0 < M) :
    silverInv ^ (leastPellIndex M + 1) < turnDistance ((M : ℝ) * Real.sqrt 2) ∧
    turnDistance ((M : ℝ) * Real.sqrt 2) < silverInv ^ (leastPellIndex M - 1) := by
  sorry -- Mirrors `GoldenOrbit.golden_least_bounds` with wrap check at `k = 1`

theorem pell_subband_bounds {M : ℕ} (hM : 0 < M) (hk : 2 ≤ leastPellIndex M) :
    (pellDigits M (leastPellIndex M) = 1 →
      turnDistance ((M : ℝ) * Real.sqrt 2) < Real.sqrt 2 * silverInv ^ leastPellIndex M) ∧
    (pellDigits M (leastPellIndex M) = 2 →
      Real.sqrt 2 * silverInv ^ leastPellIndex M < turnDistance ((M : ℝ) * Real.sqrt 2)) := by
  sorry -- Immediate from `1 + silverInv = √2` and `|Z - M√2| < silverInv < 1/2`

/-- **Exact floor & binary digit parity readout (`GF-62` Thm 6.1(2)).** -/
theorem pell_floor_formula {N M : ℕ} {c : ℕ → ℕ} (hM : 0 < M) (hc : IsPellRep N c M) :
    ⌊(M : ℝ) * Real.sqrt 2⌋ =
      ((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℤ) -
        (if Even (leastPellIndex M) then 1 else 0) := by
  sorry -- Mirrors `GoldenOrbit.golden_floor_zeckendorf` using `|Z - M√2| < 1`

theorem pell_binary_digit_parity (n : ℕ) :
    ∃ N, IsPellRep N (pellDigits (2 ^ (n + 1))) (2 ^ (n + 1)) ∧
      Int.emod ⌊((2 ^ (n + 1) : ℕ) : ℝ) * Real.sqrt 2⌋ 2 =
        (((∑ j ∈ range N, pellDigits (2 ^ (n + 1)) j) +
          (if Even (leastPellIndex (2 ^ (n + 1))) then 1 else 0) : ℕ) % 2 : ℤ) := by
  sorry -- Combine `pell_floor_formula` with `halfPell_odd`

/-- **Audit 3 exact `k_Pell = 1` interval characterization:**
`k_Pell(M) = 1 ↔ 3 - 2√2 < {M√2} < 2 - √2`. -/
theorem pell_k_eq_one_iff {M : ℕ} (hM : 0 < M) :
    leastPellIndex M = 1 ↔
      3 - 2 * Real.sqrt 2 < Int.fract ((M : ℝ) * Real.sqrt 2) ∧
      Int.fract ((M : ℝ) * Real.sqrt 2) < 2 - Real.sqrt 2 := by
  sorry -- Case split on `k = 1` vs odd `k ≥ 3` (`{M√2} < 3 - 2√2`) vs even `k ≥ 2` (`{M√2} > 2 - √2`)

/-- **Same-shift transition cutoff `k_Pell ≤ 2` (`GF-62` Thm 6.1(3)):**
every binary transition forces `k_Pell(2^n) ≤ 2`, and `n = 2` witnesses `k_Pell(2^2) = 2`. -/
theorem pell_same_shift_transition_cutoff (n : ℕ)
    (ht : 1 / 4 ≤ shift 2 (Real.sqrt 2) n ∧ shift 2 (Real.sqrt 2) n < 3 / 4) :
    leastPellIndex (2 ^ n) ≤ 2 := by
  sorry -- `turnDistance (2^n √2) ≥ 1/4 > silverInv ^ 2 = 3 - 2√2` rules out `k ≥ 3`

theorem pell_k_two_transition_exists :
    1 / 4 ≤ shift 2 (Real.sqrt 2) 2 ∧ shift 2 (Real.sqrt 2) 2 < 3 / 4 ∧
      leastPellIndex (2 ^ 2) = 2 := by
  sorry -- `2^2 = 2 * pell 2`, `4√2 ∈ (5.65, 5.66)` gives `shift 2 √2 2 ∈ [1/4, 3/4)`

/-- **Audit 3 one-step descent to `k_Pell = 1`:** every binary transition hits `k_Pell = 1`
at shift `n` or `n + 1`. -/
theorem pell_one_step_to_k_one (n : ℕ)
    (ht : 1 / 4 ≤ shift 2 (Real.sqrt 2) n ∧ shift 2 (Real.sqrt 2) n < 3 / 4) :
    leastPellIndex (2 ^ n) = 1 ∨ leastPellIndex (2 ^ (n + 1)) = 1 := by
  sorry -- If `t := shift 2 √2 n < 2 - √2` then `k(2^n) = 1`; else `2t - 1 ∈ (3 - 2√2, 1/2]`, so `k(2^{n+1}) = 1`

/-- Frequency of shifts `n < N` with `k_Pell(2^n) ≤ K`. -/
noncomputable def smallPellFrequency (K N : ℕ) : ℝ :=
  ((range N).filter (fun n => leastPellIndex (2 ^ n) ≤ K)).card / (N : ℝ)

/-- **Audit 3 sharper density equivalence at `K = 1` (and arbitrary `K ≥ 1`):**
`D⁺(√2; 2) < 1 ↔ k_Pell(2^n) = 1` on a set of positive lower density. -/
theorem sqrtTwo_discrepancy_iff_k_one :
    asymptoticDiscrepancy (Real.sqrt 2) < 1 ↔
      ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ smallPellFrequency 1 N := by
  sorry -- Forward: `discrepancy_lt_one_iff_transitions` + `pell_one_step_to_k_one` + `count_within_steps` (step 1).
        -- Reverse: `pell_ostrowski_bounds` at `K = 1` + `interior_frequency_le_transitions` (as in `GoldenOrbit`).

theorem sqrtTwo_discrepancy_iff_small_pell_index :
    asymptoticDiscrepancy (Real.sqrt 2) < 1 ↔
      ∃ K : ℕ, 1 ≤ K ∧ ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ smallPellFrequency K N := by
  sorry -- Immediate from `sqrtTwo_discrepancy_iff_k_one` and `pell_ostrowski_bounds`

end NormalityChecker.PellOstrowski
```

---

## 4. E4: Algebraic Moment and Determinant Structures Beyond Bare Arcsine Hankel

`GF-62` Theorem 3.2 proved that the bare arcsine measure $d\mu_{\mathrm{arc}}(t) = \frac{dt}{\pi\sqrt{t(1-t)}}$ has moments $m_n = \binom{2n}{n}/4^n \in \mathbb{Z}[1/2]$ and closed-form Hankel determinant $\det H_r = 2^{-(2r-1)(r-1)}$ (numerator $1$, zero odd-prime poles). We now evaluate the standard structured deformations — Christoffel (polynomial), Uvarov (Dirac mass), Geronimus (rational denominator, including the exact $\sqrt{2}$ tail Hankel matrix $K^{(\mathrm{arc})}(M, r)$), coupled multi-point $(\sqrt{2}, \sqrt{3})$ weights, and Chebyshev–Padé norm-form evaluations ($p^2 - 2 q^2 = d$) — and prove exact closed-form determinants and scope-delimited barriers for these families.

### 4.1 Exact closed-form determinants for Christoffel, Uvarov, Geronimus, and shifted $\sqrt{2}$ tail Hankel matrices

**Theorem E4.1 (Exact perturbed arcsine Hankel determinants; Paper proof; Finite certificate).** For every integer $r \ge 1$:

1. *(Christoffel linear perturbation)* For every $c \in \mathbb{Q} \setminus [0, 1]$,
   ```math
   \det H_r\bigl((c - t)\, d\mu_{\mathrm{arc}}\bigr) = 2^{-r(2r - 1)}\, T_r(2 c - 1).
   ```
   In particular, at $c = 2$ ($2c - 1 = 3$), $\det H_r((2 - t) d\mu_{\mathrm{arc}}) = 2^{-r(2r - 1)} p_{2r}$ recovers the exact even Pell numerators $p_{2r} = T_r(3) = 3, 17, 99, 577, \dots$.
2. *(Uvarov point-mass perturbation)* For every $x_0, w \in \mathbb{Q}$,
   ```math
   \det H_r\bigl(d\mu_{\mathrm{arc}} + w\,\delta_{x_0}\bigr) = 2^{-(2r - 1)(r - 1)} \left(1 + \frac{w}{2}\bigl(2r - 1 + U_{2r - 2}(2 x_0 - 1)\bigr)\right).
   ```
3. *(Geronimus / Bernstein–Szegő rational perturbation)* For every $c > 1$, letting $y = 2c - 1 > 1$ and $\eta = y + \sqrt{y^2 - 1} = (\sqrt{c} + \sqrt{c - 1})^2 > 1$, the orthogonal polynomials of $\frac{1}{c - t} d\mu_{\mathrm{arc}}(t)$ for $k \ge 1$ are $\tilde{P}_k(t) = T_k(2t - 1) - \eta^{-1} T_{k-1}(2t - 1)$, and
   ```math
   \det H_r\!\left(\frac{1}{c - t}\, d\mu_{\mathrm{arc}}\right) = \frac{2^{-(2r - 3)(r - 1)}}{\sqrt{c(c - 1)}}\, \eta^{-(r - 1)}.
   ```
4. *(Exact shifted $\sqrt{2}$ arcsine tail determinants $K^{(\mathrm{arc})}(M, r)_{i,j} = \int_0^1 \frac{t^{M+i+j}}{1 - t/2} d\mu_{\mathrm{arc}}(t)$)* Setting $\rho = 3 - 2\sqrt{2} = \delta^{-2}$:
   ```math
   \det K^{(\mathrm{arc})}(0, r) = 2^{-2(r - 1)(r - 2)} \sqrt{2}\,(3 - 2\sqrt{2})^{r - 1}, \qquad
   N_{\mathbb{Q}(\sqrt{2})/\mathbb{Q}}\!\bigl(\det K^{(\mathrm{arc})}(0, r)\bigr) = -2^{1 - 4(r - 1)(r - 2)},
   ```
   ```math
   \det K^{(\mathrm{arc})}(1, r) = 2^{-(2r^2 - 4r + 1)} (\sqrt{2} - 1)^{2r - 1}, \qquad
   N_{\mathbb{Q}(\sqrt{2})/\mathbb{Q}}\!\bigl(\det K^{(\mathrm{arc})}(1, r)\bigr) = -2^{-2(2r^2 - 4r + 1)},
   ```
   ```math
   \det K^{(\mathrm{arc})}(2, r) = 2^{-(2r^2 - 2r + 1)} \sqrt{2}\,(3 - 2\sqrt{2})^{r - 1}\bigl((12 r - 4) + (3 - 8 r)\sqrt{2}\bigr), \qquad
   N_{\mathbb{Q}(\sqrt{2})/\mathbb{Q}}\!\bigl(\det K^{(\mathrm{arc})}(2, r)\bigr) = -\frac{8 r^2 - 1}{2^{4r^2 - 4r}}.
   ```

*Proof.* (1) By Christoffel's theorem, $\det H_r((c - t)d\mu_{\mathrm{arc}}) = \det H_r(\mu_{\mathrm{arc}}) \cdot \pi_r(c) = 2^{-(2r-1)(r-1)} \cdot 2^{-(2r-1)} T_r(2c - 1) = 2^{-r(2r-1)} T_r(2c - 1)$.

(2) By the Matrix Determinant Lemma, $\det(H_r + w v_r(x_0) v_r(x_0)^T) = \det H_r \cdot (1 + w K_{r-1}(x_0, x_0))$, where the Chebyshev reproducing kernel at $y = 2 x_0 - 1$ evaluates to
```math
K_{r-1}(x_0, x_0) = 1 + 2\sum_{k=1}^{r-1} T_k(y)^2 = 1 + \sum_{k=1}^{r-1}(1 + T_{2k}(y)) = r + \frac{U_{2r - 2}(y) - 1}{2} = \frac{2r - 1 + U_{2r - 2}(y)}{2}.
```

(3) Substitute $x = 2t - 1 = \cos\theta$, so $2(c - t) = y - x = \frac{1 - 2\rho\cos\theta + \rho^2}{2\rho}$ ($\rho = \eta^{-1} \in (0, 1)$), hence $\frac{1}{c - t} d\mu_{\mathrm{arc}}(t) = \frac{4\rho}{1 - \rho^2} \cdot \frac{1 - \rho^2}{1 - 2\rho\cos\theta + \rho^2}\frac{d\theta}{\pi}$. Using the Poisson kernel $\frac{1 - \rho^2}{1 - 2\rho\cos\theta + \rho^2} = 1 + 2\sum_{n \ge 1} \rho^n \cos(n\theta)$, for $k \ge 1$ and $1 \le m < k$ we have $\int_0^\pi (T_k - \rho T_{k-1}) T_m \frac{1-\rho^2}{1-2\rho\cos\theta+\rho^2}\frac{d\theta}{\pi} = \frac{1}{2}(\rho^{k-m} + \rho^{k+m}) - \frac{\rho}{2}(\rho^{k-1-m} + \rho^{k-1+m}) = 0$ (and $\rho^k - \rho \cdot \rho^{k-1} = 0$ at $m = 0$). Thus $\tilde{\pi}_k(t) = 2^{-(2k-1)}(T_k(2t - 1) - \rho T_{k-1}(2t - 1))$ ($k \ge 1$) are the exact monic orthogonal polynomials with $L^2$-norms squared $\tilde{h}_0 = \frac{4\rho}{1 - \rho^2} = \frac{1}{\sqrt{c(c-1)}}$ and $\tilde{h}_k = 2^{-2(2k-1)} \cdot 4\rho \cdot \frac{1}{2} = 2^{-(4k - 3)}\rho$ ($k \ge 1$). Multiplying $\tilde{h}_0 \prod_{k=1}^{r-1} \tilde{h}_k$ yields $\frac{2^{-(2r-3)(r-1)}}{\sqrt{c(c-1)}}\eta^{-(r-1)}$.

(4) Since $K^{(\mathrm{arc})}(0, r) = 2 H_r(\frac{1}{2-t} d\mu_{\mathrm{arc}})$, multiplying (3) at $c = 2$ ($\sqrt{c(c-1)} = \sqrt{2}, \eta^{-1} = 3 - 2\sqrt{2}$) by $2^r$ gives $\det K^{(\mathrm{arc})}(0, r) = 2^{r - (2r-3)(r-1) - 1} \sqrt{2}(3 - 2\sqrt{2})^{r-1} = 2^{-2(r-1)(r-2)}\sqrt{2}(3 - 2\sqrt{2})^{r-1}$. For $M = 1$, Christoffel's theorem at $t = 0$ ($x = -1$, $T_k(-1) = (-1)^k$) multiplies by $(-1)^r \tilde{\pi}_r(0) = 2^{-(2r-1)}(1 + \rho) = 2^{-(2r-2)}(2 - \sqrt{2}) = 2^{-(2r-2)}\sqrt{2}(\sqrt{2} - 1)$, yielding $\det K^{(\mathrm{arc})}(1, r) = 2^{-(2r^2 - 4r + 1)}(\sqrt{2} - 1)^{2r - 1}$. For $M = 2$, the double root $t^2$ multiplies $\det K^{(\mathrm{arc})}(0, r)$ by the $2 \times 2$ Wronskian $\tilde{\pi}_r(0)\tilde{\pi}'_{r+1}(0) - \tilde{\pi}_{r+1}(0)\tilde{\pi}'_r(0)$; using $T_k(-1) = (-1)^k$ and $\frac{d}{dt}T_k(2t - 1)|_{t=0} = 2(-1)^{k-1} k^2$, this equals
```math
2^{-(4r - 2)}(2 - \sqrt{2})\bigl(2(1 + \rho) r + (1 - \rho)\bigr) = 2^{-(4r - 3)}\bigl((12 r - 4) + (3 - 8 r)\sqrt{2}\bigr),
```
whose $\mathbb{Q}(\sqrt{2})$-norm is $(12 r - 4)^2 - 2(3 - 8 r)^2 = 16 r^2 - 2 = 2(8 r^2 - 1)$ (the linear $-96r$ terms cancel identically!). Multiplying by $\det K^{(\mathrm{arc})}(0, r)$ yields $\det K^{(\mathrm{arc})}(2, r)$ and its exact norm $-(8r^2 - 1)/2^{4r^2 - 4r}$. $\square$

### 4.2 Structured arcsine perturbation, coupled Bernstein–Szegő, and norm-form Padé barrier

**Theorem E4.2 (Structured Arcsine Perturbation & Norm-Form Padé Barrier; Paper proof; Finite certificate).**

1. *(Fixed finite denominator prime set for rational + Christoffel + Uvarov arcsine perturbations)* Let $d\mu(t) = \frac{P(t)}{Q(t)} d\mu_{\mathrm{arc}}(t) + \sum_{s=1}^\ell w_s \delta_{x_s}$ where $P, Q \in \mathbb{Q}[t]$ ($Q$ nonvanishing on $[0, 1]$) and $w_s, x_s \in \mathbb{Q}$. Then the set of odd primes dividing the denominator of $\det H_r(\mu)$ (or of its field norm $N_{K/\mathbb{Q}}(\det H_r(\mu))$) is confined to a **fixed finite set** $S(P, Q, w, x)$ independent of $r$ — never a growing prime band $p \in (M, M + 2r - 1]$ as in `GF-50` ($\ln 2$).
2. *(Trivial unit-norm collapse for Pell tails and coupled $(\sqrt{2}, \sqrt{3})$ weights — exact for all $r \ge 2$)*
   - For $\sqrt{2}$'s shifted arcsine tails $K^{(\mathrm{arc})}(0, r)$ and $K^{(\mathrm{arc})}(1, r)$, **every odd prime $p \ge 3$ satisfies $v_p(N(\det K^{(\mathrm{arc})}(M, r))) = 0$** (neither numerator nor denominator odd-prime divisibility exists!). For general fixed $M \ge 2$, the ratio $\det K^{(\mathrm{arc})}(M, r) / \det K^{(\mathrm{arc})}(0, r)$ is an $M \times M$ Wronskian of $\tilde{\pi}_{r+i}^{(j)}(0)$, whose norm grows only **polynomially** in $r$ (e.g. $-(8r^2 - 1)$ at $M = 2$), supplying zero exponential numerator amplification.
   - For the coupled $(\sqrt{2}, \sqrt{3})$ Geronimus weight $d\mu_{2,3}(t) = \frac{1}{(2 - t)(3/2 - t)} d\mu_{\mathrm{arc}}(t)$ (degree-$2$ Bernstein–Szegő denominator with unit roots $\rho_1 = 3 - 2\sqrt{2}$ and $\rho_2 = 2 - \sqrt{3}$), the biquadratic norm satisfies the **exact all-$r$ closed form**
     ```math
     N_{\mathbb{Q}(\sqrt{2}, \sqrt{3})/\mathbb{Q}}\!\bigl(\det H_r(\mu_{2,3})\bigr) = \frac{2^{-8r^2 + 28r - 20}}{9} \qquad (r \ge 2),
     ```
     with $r = 1, 2, 3, 4, 5$ values certified directly in $\mathbb{Q}(\sqrt{2}, \sqrt{3})$ as
     ```math
     \frac{100}{9},\quad \frac{16}{9},\quad \frac{1}{2304} = \frac{1}{2^8 \cdot 3^2},\quad \frac{1}{618475290624} = \frac{1}{2^{36} \cdot 3^2},\quad \frac{1}{10880332376531662572355584} = \frac{1}{2^{80} \cdot 3^2}.
     ```
     Since $8r^2 - 28r + 20 = 4(r - 1)(2r - 5) \ge 8 > 0$ for every $r \ge 3$, the biquadratic norm has **numerator $1$** for all $r \ge 3$ and prime support $\subseteq \{2, 3\}$ for all $r \ge 2$.
3. *(Norm-form Chebyshev–Padé linear forms: unreduced degradation vs exact reduced-height gcd dichotomy)* Let $p, q \in \mathbb{Z}_{>0}$ with norm $d := p^2 - 2 q^2 \in \mathbb{Z} \setminus \{0\}$, and evaluate $S(z) = 1/\sqrt{z(z-1)}$ at $z = p^2 / d$. Then the integer Chebyshev–Padé forms $P_r := d^r T_r\bigl(\frac{p^2 + 2q^2}{d}\bigr) = \operatorname{Re}((p + q\sqrt{2})^{2r}) \in \mathbb{Z}$ and $Q_r := 2 p q d^{r-1} U_{r-1}\bigl(\frac{p^2 + 2q^2}{d}\bigr) = \operatorname{Im}_{\sqrt{2}}((p + q\sqrt{2})^{2r}) \in \mathbb{Z}$ satisfy the exact remainder identity
   ```math
   P_r \sqrt{2} - 2 Q_r = \sqrt{2}\,(p - q\sqrt{2})^{2r} = \sqrt{2} \left(\frac{d}{p + q\sqrt{2}}\right)^{2r}.
   ```
   - *(Unreduced linear forms)* In terms of the **unreduced** height $|P_r| \sim \frac{1}{2}(p + q\sqrt{2})^{2r}$, whenever $|d| > 1$ the displayed unreduced linear forms $(P_r, Q_r)$ strictly degrade relative to Pell units ($|d| = 1$): $|P_r\sqrt{2} - 2 Q_r| \asymp |P_r|^{-(1 - \log|d|/\log(p + q\sqrt{2}))}$.
   - *(Exact reduced-height gcd control and dichotomy)* Write $g := \gcd(p, q)$, $p_0 := p/g$, $q_0 := q/g$, $d_0 := p_0^2 - 2 q_0^2 = d / g^2$, $\epsilon_2 := v_2(d_0) \in \{0, 1\}$ ($\epsilon_2 = 1 \iff 2 \mid p_0$), and define the **odd reduced norm** $d_{\mathrm{red}} := |d_0| / 2^{\epsilon_2} \in \mathbb{Z}_{\ge 1}$. Then for **every** $r \ge 1$,
     ```math
     \gcd(P_r, Q_r) = g^{2r} \cdot 2^{\epsilon_2 r}.
     ```
     Putting $A_r := P_r / (g^{2r} 2^{\epsilon_2 r})$ and $B_r := Q_r / (g^{2r} 2^{\epsilon_2 r})$, the denominator $A_r$ is always **odd** with $\gcd(A_r, 2 B_r) = 1$, and setting $\beta := p_0 + q_0\sqrt{2}$ (if $\epsilon_2 = 0$) or $\beta := q_0 + (p_0/2)\sqrt{2}$ (if $\epsilon_2 = 1$; in both cases $|N(\beta)| = d_{\mathrm{red}}$ and $\beta > |\bar{\beta}|$), we have $A_r + B_r\sqrt{2} = \beta^{2r}$ and
     ```math
     |A_r \sqrt{2} - 2 B_r| = \sqrt{2}\left(\frac{d_{\mathrm{red}}}{\beta}\right)^{2r} \;\asymp\; A_r^{-\left(1 - \frac{\log d_{\mathrm{red}}}{\log \beta}\right)}.
     ```
     Hence at **reduced approximation height** $A_r$ (lowest-terms approximants $2 B_r / A_r$):
     - **If $d_{\mathrm{red}} = 1$** (equivalently $|d| \in \{g^2, 2 g^2\}$), cancelling $\gcd(P_r, Q_r) = g^{2r} 2^{\epsilon_2 r}$ collapses $2 Q_r / P_r = 2 B_r / A_r$ back to a subsequence of **exact Pell approximants** with **zero** reduced-height degradation! Explicit certified examples: primitive $(p, q, d) = (10, 7, 2)$ ($\alpha = \sqrt{2}(1+\sqrt{2})^3$, $z = 50 > 1$) has $\gcd(P_r, Q_r) = 2^r$ ($= 2, 4, 8, 16, 32$ for $r = 1, \dots, 5$) and reduced approximants $140/99, 27720/19601, \dots$ identical to the unit $(7, 5, -1)$; $(p, q, d) = (3, 3, -9)$ ($\alpha = 3(1+\sqrt{2})$) has $\gcd(P_r, Q_r) = 3^{2r}$ ($= 9, 81, 729, 6561, 59049$) and reduced approximants $4/3, 24/17, 140/99, 816/577, 4756/3363$; and $(p, q, d) = (9, 6, 9)$ ($z = 9 > 1$) has $\gcd(P_r, Q_r) = 3^{2r}$ and reduced approximants $24/17, 816/577, 27720/19601, \dots$.
     - **If $d_{\mathrm{red}} > 1$** (in particular whenever $\gcd(p, q) = 1$ and $d$ has an odd prime factor, e.g. $(3, 1, 7)$, $(5, 2, 17)$, $(9, 4, 49)$ with $\gcd = 1$, or primitive even-$p$ $(6, 1, 34)$ with $\gcd = 2^r$ and $d_{\mathrm{red}} = 17$), no odd prime factor of $d_{\mathrm{red}}$ cancels, so the **reduced** approximation exponent strictly degrades to $1 - \frac{\log d_{\mathrm{red}}}{\log \beta} < 1$ (matching the adelic product-formula trade-off $\prod_v |\beta|_v = 1$ at odd primes dividing $d_{\mathrm{red}}$, whereas units have $|\beta|_v = 1$ at every finite place). $\square$

*Proof.* (1) follows from `GF-62` Theorem 3.4(2): partial fractions and derivatives of the algebraic arcsine Stieltjes transform place finitely many initial modified moments in a fixed number field $K$, and the rational-denominator recurrence confines all moments, Hankel determinants, and their $K/\mathbb{Q}$-norms to a fixed finite localization of $\mathcal{O}_K$.

(2) The shifted-tail statements follow from Theorem E4.1(4) and the $M \times M$ Christoffel Wronskian at $t = 0$, whose endpoint derivatives are polynomial in $r$ once dyadic factors are extracted. For $d\mu_{2,3}(t)$, substitute $x = 2t - 1 = \cos\theta$: since $2 - t = \frac{1 - 2\rho_1\cos\theta + \rho_1^2}{4\rho_1}$ and $\frac{3}{2} - t = \frac{1 - 2\rho_2\cos\theta + \rho_2^2}{4\rho_2}$ ($\rho_1 = 3 - 2\sqrt{2}, \rho_2 = 2 - \sqrt{3} \in (0, 1)$), setting $D(z) := (1 - \rho_1 z)(1 - \rho_2 z)$ yields $d\mu_{2,3}(t) = \frac{16\rho_1\rho_2}{|D(e^{i\theta})|^2}\frac{d\theta}{\pi}$. For every $k \ge 2$, define $Q_k(\cos\theta) := T_k(\cos\theta) - (\rho_1 + \rho_2) T_{k-1}(\cos\theta) + \rho_1\rho_2 T_{k-2}(\cos\theta) = \operatorname{Re}(e^{ik\theta} D(e^{-i\theta}))$. Then for every $0 \le m \le k$,
```math
\int_0^\pi Q_k(\cos\theta)\cos(m\theta)\,\frac{d\theta}{\pi |D(e^{i\theta})|^2} = \frac{1}{2\pi}\int_{-\pi}^{\pi} \frac{e^{ik\theta}}{D(e^{i\theta})}\,\frac{e^{im\theta} + e^{-im\theta}}{2}\,d\theta = \begin{cases} 0, & 0 \le m < k, \\ \frac{1}{2}, & m = k, \end{cases}
```
because $1/D(z) = 1 + \sum_{n \ge 1} c_n z^n$ is analytic on $|z| \le 1$. Since $Q_k(2t - 1)$ has leading coefficient $2^{2k - 1}$ in $t$, the monic orthogonal polynomial $\tilde{\pi}_k(t) = 2^{-(2k-1)} Q_k(2t - 1)$ ($k \ge 2$) has exact squared norm $\tilde{h}_k = 2^{-2(2k-1)} \cdot 16\rho_1\rho_2 \cdot \frac{1}{2} = 2^{-(4k-5)}\rho_1\rho_2$. Multiplying from $k = 2$ to $r - 1$ ($\sum_{k=2}^{r-1}(4k - 5) = 2r^2 - 7r + 6$), taking the degree-$4$ norm $N = N_{\mathbb{Q}(\sqrt{2},\sqrt{3})/\mathbb{Q}}$ (using $N(\rho_1) = N(\rho_2) = 1$, $N(2) = 2^4$, and the directly computed $N(\det H_2(\mu_{2,3})) = 2^4 / 9$) gives $N(\det H_r(\mu_{2,3})) = \frac{2^4}{9} \cdot 2^{-4(2r^2 - 7r + 6)} = 2^{-8r^2 + 28r - 20}/9$ for every $r \ge 2$.

(3) The unreduced identities follow directly from $(p \pm q\sqrt{2})^2 = (p^2 + 2q^2) \pm 2pq\sqrt{2}$ and the Chebyshev identities $T_r(\frac{u+v}{2\sqrt{uv}}) = \frac{u^r + v^r}{2(uv)^{r/2}}$, $U_{r-1}(\frac{u+v}{2\sqrt{uv}}) = \frac{u^r - v^r}{(u - v)(uv)^{(r-1)/2}}$. For the exact gcd formula, write $\alpha = g \alpha_0$ with $\gcd(p_0, q_0) = 1$. If $2 \nmid p_0$ ($\epsilon_2 = 0$), put $\beta := \alpha_0$; if $2 \mid p_0$ ($\epsilon_2 = 1$), then $2 \nmid q_0$, $2 \parallel d_0$, and $\alpha_0 = \sqrt{2}\,\beta$ with $\beta := q_0 + (p_0/2)\sqrt{2}$. In both cases $\beta = a + b\sqrt{2}$ has $\gcd(a, b) = 1$, $a$ odd, odd norm $|N(\beta)| = d_{\mathrm{red}}$, and $\alpha^{2r} = g^{2r} 2^{\epsilon_2 r} \beta^{2r} = g^{2r} 2^{\epsilon_2 r}(A_r + B_r\sqrt{2})$. Now $\gcd(A_r, B_r) = 1$: $2$ cannot divide both $A_r$ and $B_r$ because $A_r^2 - 2 B_r^2 = d_{\mathrm{red}}^{2r}$ is odd (which also forces $A_r$ odd and hence $\gcd(A_r, 2 B_r) = 1$); and no odd prime $\ell$ can divide both $A_r$ and $B_r$, because $\mathbb{Z}[\sqrt{2}]/(\ell) \cong \mathbb{F}_\ell[X]/(X^2 - 2)$ has discriminant $8 \not\equiv 0 \pmod \ell$ and hence has no nonzero nilpotent elements, so $\beta^{2r} \equiv 0 \pmod{\ell\mathbb{Z}[\sqrt{2}]}$ forces $\beta \equiv 0 \pmod{\ell\mathbb{Z}[\sqrt{2}]}$, contradicting $\gcd(a, b) = 1$. Thus $\gcd(P_r, Q_r) = g^{2r} 2^{\epsilon_2 r}$ for every $r \ge 1$. All formulas, coupled norms ($r \le 5$), orthogonality ($k \le 6$), and reduced-height examples are certified in [`scripts/phase28_algebraic_pell.py`](../../scripts/phase28_algebraic_pell.py) (`verify_e4`). $\square$

> **Scope note for §4.** Theorem E4.2 establishes fixed denominator prime support, unit-norm collapse, and exact unreduced/reduced height trade-offs within the tested structured arcsine perturbation families (rational, Christoffel, Uvarov, Geronimus, coupled $\mu_{2,3}$) and the Chebyshev–Padé norm-form sequence $(p + q\sqrt{2})^{2r}$. It rules out moving-prime denominator bands and unit-norm exponential amplification in those families; it does **not** claim to exclude every conceivable non-arcsine or multi-scale Padé/determinant construction.

---

## 5. E5: Consolidated Primary-Source Classical Complexity Frontier ($\sqrt{2}, \sqrt{3}, \varphi$)

### 5.1 Sharp signed-weight vs transition sandwich

**Theorem E5.1 (Exact irrational signed-weight vs transition sandwich; Paper proof following Audit 3; Finite certificate).** For **every** irrational $x \in \mathbb{R} \setminus \mathbb{Q}$ and **every** $N \ge 1$,
```math
\sigma_1(x; N) \;\le\; \chi_N(x) \;\le\; 2\,\sigma_1(x; N).
```
Combining with Bugeaud–Evertse (2008, *External input*, `[A/S]`) and `GF-62` Theorem 4.1 sharpens the general algebraic irrational constants from $c(\xi)/3$ to **$c(\xi)/2$**:
```math
\sigma_1(\xi; N) \;\ge\; \frac{C(\xi, 2)}{2}\,\frac{(\log N)^{3/2}}{(\log\log N)^{1/2}}, \qquad
K_{J_2}(\xi; N) \;\ge\; C(\xi, 2)\,\frac{(\log N)^{3/2}}{(\log\log N)^{1/2}} - O(1), \qquad
1 - D_N(\xi; 2) \;\ge\; \frac{C(\xi, 2)}{2}\,\frac{(\log N)^{3/2}}{N(\log\log N)^{1/2}} - O\!\left(\frac{1}{N}\right).
```

*Proof.* *(Right inequality)* Let $(s_1, \dots, s_N) \in \{-1, 0, 1\}^N$ attain $\sigma_1(x; N)$ with integer part $A_0$ and carries $c_m := P_m - \lfloor 2^m x \rfloor$ ($0 \le m \le N$). Because $x$ is irrational (non-dyadic), `ExpansionArchitecture.carry_mem` gives $c_m \in \{0, 1\}$ for all $m$, and $s_m = d_m + c_m - 2 c_{m-1}$ ($1 \le m \le N$). Whenever $s_m = 0$, $d_m + c_m = 2 c_{m-1}$ with all variables in $\{0, 1\}$ forces $c_m = c_{m-1} = d_m$. Thus at any binary transition $d_m \ne d_{m+1}$ ($1 \le m < N$), we cannot have $s_m = s_{m+1} = 0$ (which would force $d_m = c_m = d_{m+1}$). Every transition therefore touches at least one nonzero $s_r$ ($1 \le r \le N$), and each nonzero $s_r$ touches at most two adjacent pairs $(r-1, r)$ and $(r, r+1)$, giving $\chi_N(x) \le 2 \sigma_1(x; N)$.

*(Left inequality)* Choose carries $c_m := d_{m+1}$ ($0 \le m < N$) and $c_N := d_N$. Then $s_m = d_m + c_m - 2 c_{m-1} = d_{m+1} - d_m \in \{-1, 0, 1\}$ for $1 \le m < N$ and $s_N = d_N + d_N - 2 d_N = 0$. Since $x$ is irrational, $\{2^N x\} \in (0, 1)$ and $c_N \in \{0, 1\}$, so the residual $|2^N x - P_N| = |\{2^N x\} - c_N| < 1$ extends to an admissible signed binary tail. The prefix has weight exactly $\sum_{m=1}^{N-1} |d_{m+1} - d_m| = \chi_N(x)$, giving $\sigma_1(x; N) \le \chi_N(x)$. $\square$

### 5.2 Consolidated primary-source frontier table for $\sqrt{2}$, $\sqrt{3}$, and $\varphi$

Every row strictly separates: (i) reading label (`[R]` / `[A]` / `[S]` / `[M]`), (ii) the exact complexity quantity (Hamming weight $s_2$, signed weight $\sigma_1$, transitions $\chi_N$, subword complexity $p(n)$, discrepancy $D_N$), and (iii) the target constant ($\sqrt{2}, \sqrt{3}, \varphi$ themselves vs non-integral field representatives).

| Constant / Target | Quantity | Exact Proved Lower Bound | Source & Reading Label | Transfers to $\sqrt{2}, \sqrt{3}, \varphi$? |
| --- | --- | --- | --- | --- |
| **$\sqrt{2}$ (`BC-01`)** | Hamming weight $s_2(N)$ | $\ge (\sqrt{2} - o(1))\sqrt{N}$ eventually; $\ge \bigl(\frac{2}{\sqrt{2\sqrt{2}-1}} - \varepsilon\bigr)\sqrt{N} \approx 1.479\sqrt{N}$ i.o. | `GF-40` Thm 2.2(3) (`[M]`, eventually); Vandehey 2018 (`[A/S]`); BBCP 2004 (`[R]` §9 / `[A/S]` Thm 7.1: $\frac{1}{\sqrt{2}}\sqrt{N}$) | Applies to $\sqrt{2}$ (**Hamming weight ONLY; NOT $\sigma_1$ or $\chi_N$!**) |
| **$\sqrt{3}$ (`BC-02`), $\varphi$ (`BC-04`)** | Hamming weight $s_2(N)$ | $\ge (\frac{1}{\sqrt{2}} - \varepsilon)\sqrt{N}$ eventually | BBCP 2004 Thm 7.1 (`[A/S]`); `GF-40` Thm 2.2(2) (`[M]`, $\Omega(\sqrt{N})$) | Applies to $\sqrt{3}, \varphi$ (**Hamming weight ONLY!**) |
| **$\sqrt{2}, \sqrt{3}, \varphi$** | Transitions $\chi_N$ & signed weight $\sigma_1$ | $\chi_N(\xi) \ge C(\xi, 2)\frac{(\log N)^{3/2}}{(\log\log N)^{1/2}}$; $\sigma_1(\xi; N) \ge \frac{C(\xi, 2)}{2}\frac{(\log N)^{3/2}}{(\log\log N)^{1/2}}$ | Bugeaud–Evertse 2008 Thm 3.1 (`[A/S]`) + Thm E5.1 (`[M]`) | **STRONGEST PROVED BOUND FOR $\sqrt{2}, \sqrt{3}, \varphi$ THEMSELVES** (polylogarithmic; fails `GF-62` Thm 4.3 forcing!) |
| **$\sqrt{2}, \sqrt{3}, \varphi$** | Block complexity $p(n, \xi, b)$ | $\liminf p(n)/n = \infty$; $p(n)/(n(\log n)^\eta)$ unbounded for $\eta < 1/11$ (unrefereed claim: $\eta < 1/4$) | Adamczewski–Bugeaud 2007 (`[A/S]`); Bugeaud–Evertse 2008 (`[A/S]`); Stephan 2026 (`[A]`, **unrefereed preprint**) | Applies to $\sqrt{2}, \sqrt{3}, \varphi$ (no implication for $\chi_N$ or $D^+ < 1$) |
| **$10413\sqrt{2}/1093 \in \mathbb{Q}(\sqrt{2})$** | $\chi_N \ge \sigma_1$ | $\ge (\sqrt{71/91} - o(1))\sqrt{N} \approx 0.883301\sqrt{N}$ | **NEW E1 Thm E1.2(3)** + `GF-62` Thm 4.2 (`[M]`, zero external inputs) | **NO** (§2 Thms E2.3–E2.4; does NOT transfer to $\sqrt{2}$!) |
| **$5\sqrt{2}/21 \in \mathbb{Q}(\sqrt{2})$** | $\chi_N \ge \sigma_1$ | $\ge (\sqrt{5/7} - o(1))\sqrt{N} \approx 0.845154\sqrt{N}$ | **NEW E1 Thm E1.2(2)** (exact non-Wieferich max, `[M]`) | **NO** (does NOT transfer to $\sqrt{2}$!) |
| **$\sqrt{2}/17$, $\sqrt{2}/3 \in \mathbb{Q}(\sqrt{2})$** | $\chi_N \ge \sigma_1$ | $\ge (\sqrt{23/34} - o(1))\sqrt{N}$; $\ge (\sqrt{2/3} - o(1))\sqrt{N}$ | `GF-62` Thm 4.2 + Audit 3 (`[M]`) | **NO** (does NOT transfer to $\sqrt{2}$!) |
| **$1/\sqrt{3} \in \mathbb{Q}(\sqrt{3})$, $1/\sqrt{5} \in \mathbb{Q}(\varphi)$** | $\chi_N \ge \sigma_1$ | $\ge (1 - o(1))\sqrt{N}$ (explicit $\frac{-3+\sqrt{4N-19}}{2}$ for $1/\sqrt{3}, N \ge 5$) | `GF-62` Thm 4.2 (`[M]`, zero external inputs); provisional comparison vs $1/\sqrt{2}$ reported for Kaneko 2010/2012 (`[A/S]`, unverified primary texts) | **NO** (does NOT transfer to $\sqrt{3}$ or $\varphi$!) |
| **$\varphi/3 \in \mathbb{Q}(\varphi)$** | $\chi_N \ge \sigma_1$ | $\ge (\frac{1}{\sqrt{2}} - o(1))\sqrt{N}$ ($3\alpha^2 - \alpha = 1/3$, $w_\pm(3)=2, c(1/3)=1/2$) | `GF-62` Thm 4.2 (`[M]`) | **NO** (does NOT transfer to $\varphi$!) |
| **$5\sqrt{7}/21 \in \mathbb{Q}(\sqrt{7})$** | $\chi_N \ge \sigma_1$ | $\ge (1 - o(1))\sqrt{N}$ ($\alpha^2 = 25/63$, $c(25/63) = 1/2$) | **NEW E1 Prop E1.4** + `GF-62` Thm 4.2 (`[M]`) | **NO** (does NOT transfer to $\sqrt{7}$!) |
| **$\sqrt{2}, \sqrt{3}, \varphi$** | Normality, simple normality, disjunctivity, $D^+ < 1$, $D^- > 0$, $\notin K_2$ | **ALL OPEN** | Benchmark status `BC-01`, `BC-02`, `BC-04` (unchanged) | — |

### 5.3 Honest verdict and the three exact remaining blockers

**Verdict.** **NO new unconditional asymptotic improvement for $\sqrt{2}$, $\sqrt{3}$, or $\varphi$ itself follows from E1–E4.** Specifically:
- Every $\Omega(\sqrt{N})$ bound in E1 (up to $(\sqrt{71/91} - o(1))\sqrt{N}$ for $10413\sqrt{2}/1093$) applies strictly to non-$\mathbb{Z}[1/2]$-integral representatives and is obstructed from transferring to $\sqrt{2}$ by Countermodels A–D and Theorem E2.4.
- The exact 12-state / 7-carry doubling transducer and $(9, 6)$-state bimachine in E3 characterize the mechanics of doubling in Pell–Ostrowski (and tighten `CC-07` / `GF-62` to ground-index return criteria $k_{\mathrm{Pell}} = 1$, $k_{\{\sqrt{3}\}} = 1$, $k_{\mathrm{Zeck}} = 2$), but do not by themselves imply positive lower density of returns.
- All tested rational, Christoffel, Uvarov, Geronimus, shifted-tail, and coupled $(\sqrt{2}, \sqrt{3})$ perturbations of the arcsine Hankel matrix in E4 exhibit fixed-prime denominator support and unit-norm / polynomial collapse, while the norm-form Chebyshev–Padé sequence $(p + q\sqrt{2})^{2r}$ either collapses back to Pell approximants ($d_{\mathrm{red}} = 1$) or strictly degrades at reduced height ($d_{\mathrm{red}} > 1$).

The exact proved frontier for $\sqrt{2}, \sqrt{3}, \varphi$ themselves remains **Bugeaud–Evertse (2008)** for binary transitions and signed weight ($\gg (\log N)^{3/2}(\log\log N)^{-1/2}$, with tightened factor $C(\xi, 2)/2$ via Theorem E5.1), **BBCP (2004) / `GF-40` / Vandehey (2018)** for Hamming weight only, and **Adamczewski–Bugeaud (2007) / Bugeaud–Evertse (2008)** for subword complexity. Three sharply isolated mathematical blockers stand between this frontier and new unconditional progress on $\sqrt{2}, \sqrt{3}, \varphi$:

1. **Blocker 1 (Piecewise grid-switching wall for algebraic integers):** Lower-bounding $\sigma_1^{\mathrm{pw}}(\Gamma_q; \sqrt{2}/q, N) \gg N^\delta$ (equivalently $\sigma_1(\sqrt{2}; N) \gg N^\delta$ by Theorem E2.4) without a $p$-adic polynomial forcing identity (`GF-62` Thm 4.3).
2. **Blocker 2 (Ground-index return-time wall):** Proving bounded average excursion height $\frac{1}{R}\sum_{r=1}^R k_{\mathrm{Pell}}(2^{n_r + 1}) = O(1)$ in the 12-state Pell–Ostrowski doubling dynamics (equivalently positive lower density of $k_{\mathrm{Pell}}(2^n) = 1$, or $D^+(\sqrt{2}; 2) < 1$ by Theorem E3.2(2)–(3), and analogously $k_{\{\sqrt{3}\}} = 1$ or $k_{\mathrm{Zeck}} = 2$).
3. **Blocker 3 (Beyond structured arcsine / single-block Chebyshev–Padé):** Constructing a genuinely multi-scale, radix-coupled determinant or linear form outside the structured arcsine perturbation families of Theorem E4.2 and `CC-50`'s window–denominator barrier.

---

## 6. External inputs and hypothesis verification

| External / Repository Input | Exact Statement Used | Where Used | Hypotheses Checked |
| --- | --- | --- | --- |
| **Bugeaud–Evertse (2008)** (*Acta Arith.* **133**, Thm 3.1, `[A/S]`) | $\operatorname{nbdc}(N, \xi, 2) \ge C(\xi, 2)(\log N)^{3/2}(\log\log N)^{-1/2}$ | §5.1–§5.2 (frontier & Thm E5.1 corollary) | Every real algebraic irrational $\xi$, base $b = 2$ |
| **BBCP (2004)**, **Adamczewski–Bugeaud (2007)**, **Vandehey (2018)**, **Kaneko (2010, 2012)**, **Stephan (2026, unrefereed preprint)** | Audited in §5.2 frontier table; none used as proof dependency in E1–E4 | §5.2 | Reading labels `[R]`/`[A]`/`[S]`/`[M]` strictly separated |
| **Dorais–Klyve (2011) / PrimeGrid** (`[S]`, context only) | Only Wieferich primes below $6.7 \times 10^{15}$ are $1093, 3511$ | §1.2 context only (Thm E1.2(3) stated unconditionally for $\{1093, 3511\}$) | Direct modular check verifies $w_{1093} = w_{3511} = 2$ |
| **Størmer (1897) / Thue (1909)** & **abc conjecture** | Finiteness of $2^T - 1 = m q^2$ (fixed $m$); conditional $q^2 \ll_\varepsilon 2^{\varepsilon T}$ | §1.3 Prop E1.3(3) (clearly labelled *Conditional*) | Not used in any unconditional theorem |
| **Repository inputs** | `CC-04`, `CC-07`, `CC-50`, `GF-40`, `GF-44`, `GF-50`, `GF-62`, Audit 3, `ExpansionArchitecture.lean` | §§0–5 | Exact registry IDs & Audit 3 corrections applied |

---

## 7. Prior art and attribution

Priority claims are provisional (`docs/research-objectives.md`, Rule 5).

- **Classical / external results (zero novelty claimed):** Lifting The Exponent lemma; Wieferich primes $1093$ (Meissner 1913) and $3511$ (Beeger 1922); Christoffel (1858), Uvarov (1969), Geronimus (1940), and Bernstein–Szegő orthogonal-polynomial perturbation formulas; Ostrowski (1922) numeration; Frougny–Sakarovitch / Schützenberger–Eilenberg theory of linear-recurrence normalization automata and bimachines; Reitwiesner (1960) NAF; BBCP (2004), Adamczewski–Bugeaud (2007), Bugeaud–Evertse (2008), Kaneko (2010, 2012), Vandehey (2018), Stephan (2026, unrefereed).
- **Contributions of this track:**
  1. Universal $M$-grid reduction law $c(u/q^2) - 1/3 = \frac{\chi_3(M)}{M}(c(Mu/q^2) - 1/3)$, exact non-Wieferich maximum $5/14$ (uniquely at $q = 21$), uniform gap $< 2/5$ for $M(q) > 1$, Wieferich breakout $71/182$ at $q = 1093, a = 10413$ (new unconditional $\mathbb{Q}(\sqrt{2})$ record $\sqrt{71/91}\sqrt{N}$), normalized base-$4$ $\{1, 2\}$-characterization of $c = 1/2$, and exact valuation/orbit conditions for general $D a^2/q^2$ including the $5\sqrt{7}/21$ exact $(1 - o(1))\sqrt{N}$ witness (§1).
  2. Boundary-safe $q$-torsion measure signed-complexity formula for all odd $q$, inert-prime simultaneous forcing on $\Gamma_q$ vs split-prime failure, Countermodels A–D (with exact $1 - D_N(x_C; 2) = \Theta((\log N)^2/N)$ rate and $\sigma_1(y_B; N) = \lfloor\sqrt{N}\rfloor$ for $N \ge 2$), and exact piecewise-$q$-grid signed complexity equivalence $\sigma_1(x; N) \asymp_q \sigma_1^{\mathrm{pw}}(\Gamma_q; x/q, N)$ (§2).
  3. Universal 7-carry Ostrowski doubling theorem across all continued fractions, explicit 12-state / $(9, 6)$-bimachine Pell–Ostrowski doubling transducer (and Zeckendorf / period-2 $\sqrt{3}$ extensions), exact $k(M) \mapsto k(2M)$ monotonic-descent / dwell-$\le 3$ / ground-index jump laws, new one-step ground-index density sharpenings for $\sqrt{3}$ ($k_{\{\sqrt{3}\}} = 1$) and $\varphi$ ($k_{\mathrm{Zeck}} = 2$), exact parity readouts, and Track H1 Priority #5 Lean 4 blueprint (§3).
  4. Exact closed-form Christoffel, Uvarov, Geronimus, shifted $\sqrt{2}$ tail ($M = 0, 1, 2$), and all-$r \ge 2$ coupled $(\sqrt{2}, \sqrt{3})$ arcsine Hankel determinant norm $2^{-8r^2+28r-20}/9$, proving the Structured Arcsine Perturbation & Norm-Form Padé Barrier with exact reduced-height gcd formula $\gcd(P_r, Q_r) = g^{2r} 2^{\epsilon_2 r}$ (§4).
  5. Consolidated frontier table with Audit 3's sharpened $\sigma_1 \le \chi_N \le 2\sigma_1$ constant improvement ($c(\xi)/3 \to c(\xi)/2$) and exact isolation of the three remaining blockers for $\sqrt{2}, \sqrt{3}, \varphi$ (§5).

---

## 8. Standing objectives advanced

| Result | Standing Objective (`docs/research-objectives.md`) |
| --- | --- |
| Thms E1.1–E1.2, Props E1.3–E1.4 (§1) | **3 & 4** (exact orbit-density reduction, non-Wieferich maximum $5/14$, Wieferich record $71/182$ giving $\sqrt{71/91}\sqrt{N}$ for $10413\sqrt{2}/1093$, exact $M > 1$ uniform gap $< 2/5$, and exact valuation/orbit conditions for general $D a^2/q^2$) |
| Thms E2.1, E2.3–E2.4, Prop E2.2 (§2) | **4** (exact structural barrier proving single-point and simultaneous $q$-torsion forcing cannot transfer to $\sqrt{2}$, isolating $\sigma_1^{\mathrm{pw}}(\Gamma_q; y, N)$) |
| Thms E3.1–E3.2 & §3.4 blueprint (§3) | **3** (universal 7-carry Ostrowski doubling transducer, exact $k$-evolution laws, sharper ground-index criteria for $\sqrt{2}, \sqrt{3}, \varphi$, and Track H1 Priority #5 Lean 4 blueprint) |
| Thms E4.1–E4.2 (§4) | **4** (exact closed-form determinants and Structured Arcsine Perturbation & Norm-Form Padé Barrier ruling out moving-prime bands and unit-norm amplification in the tested arcsine families, with exact reduced-height gcd control) |
| Thm E5.1 & §5.2–§5.3 (§5) | **3 & 4** (tightened $\sigma_1 \le \chi_N \le 2\sigma_1$ corollary, consolidated primary-source frontier, and exact blocker diagnosis for $\sqrt{2}, \sqrt{3}, \varphi$) |

---

## 9. Reproduction and exact finite certificates

Run on Windows (standard library only, no WSL):

```sh
python -B scripts/phase28_algebraic_pell.py
```

Exits `0` in ~3.9 s with **`82,667` `[exact]` verified assertions** and **zero floating-point operations** across all **`40` AST-audited top-level functions** and module-level statements (excluding only the isolated `run_isolated_finite_measurements`):

| Section | `[exact]` Checks | What Is Certified |
| --- | ---: | --- |
| **E1** | `5,402` | Exact $M$-grid reduction for all odd $3 \le q \le 119$ and $a \le 15$; $M(2^m \pm 1) = 2^m \pm 1$ ($2 \le m \le 8$); top-prime LTE valuation $v_P(M(q))$ ($q < 180$ plus Wieferich composites); exhaustive non-Wieferich sweep ($3 \le q \le 151$) certifying unique winner $q = 21, a = 5$ ($5/14$) and $q = 5, 7, 11, 55$ bounds; exact $w_{1093} = w_{3511} = 2$ and exhaustive orbit scans for $q = 1093$ ($3,279$ orbits: max $71/182$ at $a = 10413$, min $45/182$; $a < 1093$ max $69/182$ at $a = 391$) and $q = 3511$ ($3,511$ QR orbits: max $209/585$ at $a = 8971$, min $14/45$); exact count $43$ of $M(q) = 1$ divisors in the $\{1093, 3511\}$ universe; normalized base-$4$ $\{1, 2\}$-characterization of $c = 1/2$ across all odd $3 \le Q \le 127$ plus unreduced $u = 88, Q = 63$ normalization test; all-unit-orbit maxima at $q \in \{5, 7, 11, 21, 55\}$; exact $v_3(D) = 1$, $v_5(D) = 1$, and all $36$ unit classes $m \bmod 63$ for $v_7(D) = 1, 3 \nmid D$; $10$ general-$D$ champions including $5\sqrt{7}/21$ ($c = 1/2$); explicit scope-locking counterexamples $D = 21, 35, 27, 50$ and their repaired witnesses |
| **E2** | `1,529` | $q$-torsion cycle decomposition, $1/6, 5/6 \notin \Gamma_q$, and $\omega_i(J_2) = 2 c(\mathcal{O}_i)$ for all odd $3 \le q \le 55$; simultaneous inert-prime forcing ($q \in \{3, 5, 11, 13, 19\}$) vs split-prime failure ($q \in \{7, 17, 23\}$); exact $N = 500$ prefix verification of Countermodels A ($\sigma_1(x_A) = 13$ vs $\sigma_1(x_A/3) = 250$), B ($\sigma_1(y_B; 1) = 0$ and $\sigma_1(y_B; N) = \lfloor\sqrt{N}\rfloor$ for all $2 \le N \le 500$, $\sigma_1(y_B; 500) = 22, \sigma_1(x_B; 500) = 42$), C ($\sigma_1(x_C) = 7$ vs $(164, 86, 250)$ across $j = 0, 1, 2$, plus exact pure-integer sorted-orbit enclosures of $N(1 - D_N(x_C; 2))$ at $N = 2^8, \dots, 2^{13}$ matching $(40, 41), (51, 52), (64, 65), (79, 80), (95, 96), (112, 113)$ and proved explicit bounds), and D ($\sigma_1(x_D) = 6$ vs $\min_{j < 3} = 84, \min_{j < 5} = 84$); exact DP verification of Theorem E2.4 at $N = 48, q \in \{3, 5\}$ on $\sqrt{2}$ ($\sigma_1 = 16, \sigma_1^{\mathrm{pw}} = 11, B_3 = 3$) and Countermodel C ($\sigma_1 = 4, \sigma_1^{\mathrm{pw}} = 4$) |
| **E3** | `75,044` | Exact 7-carry / 12-state / 25-interior-edge / 8-final-state Pell–Ostrowski transducer and deterministic $(9, 6)$-bimachine ($98$ active triples); unique output check ($M \le 300$), acceptance + $k_{\mathrm{Pell}}(M) \mapsto k_{\mathrm{Pell}}(2M)$ law + Audit 3 interval equivalence + max dwell $= 3$ ($M \le 3000$); constructive even/odd jumps $1 \to 2m, 2m+1$ ($m \le 9$, including $2^6 = 64 \mapsto 2^7 = 128$); MSB $\to$ LSB and LSB $\to$ MSB non-sequentiality pairs ($m \le 12$); Audit 3 one-step $k_{\mathrm{Pell}} = 1$ hit, parity readout, and $k \le 2$ cutoff on $2^n$ ($n \le 250$); Zeckendorf 12-state / 18-edge / 5-accepting transducer, $(13, 6)$-bimachine ($90$ triples), $k$-evolution, parity readout, and sharper $k_{\mathrm{Zeck}} = 2$ criterion ($M \le 2000$, $2^n$ to $n = 200$); period-2 $\sqrt{3}$ 24-state / 43-edge / 5-accepting transducer, $k$-evolution, parity readout, and sharper $k_{\{\sqrt{3}\}} = 1$ criterion ($M \le 2000$, $2^n$ to $n = 200$) |
| **E4** | `610` | Christoffel ($5$ values of $c$, $r \le 7$), Uvarov ($5 \times 3$ pairs $(x_0, w)$, $r \le 7$), exact Bernstein–Szegő orthogonality ($k \le 7$), Geronimus determinant ($4$ pairs $(c, D)$, $r \le 6$), shifted $\sqrt{2}$ tails $K^{(\mathrm{arc})}(M, r)$ ($M \in \{0, 1, 2\}, r \le 6$) and exact field norms, coupled $(\sqrt{2}, \sqrt{3})$ biquadratic norms ($r \le 5$: $100/9, 16/9, 1/2304, 1/618475290624, 1/10880332376531662572355584$) matching closed-form $2^{-8r^2+28r-20}/9$ ($r \ge 2$) plus exact degree-$2$ Bernstein–Szegő orthogonality and $\tilde{h}_k = 2^{-(4k-5)}\rho_1\rho_2$ ($k \le 6$), and norm-form Chebyshev–Padé identities, exact $\gcd(P_r, Q_r) = g^{2r} 2^{\epsilon_2 r}$, and Pell-collapse / reduced-height checks ($r \le 8$ across $(3,1,7), (5,2,17), (9,4,49), (7,5,-1), (10,7,2), (3,3,-9), (9,6,9), (6,1,34)$) |
| **E5** | `81` | Exact sharp sandwich $\sigma_1 \le \chi_N \le 2\sigma_1$ across $10$ targets and $N \in \{16, 32, 64, 128, 256\}$; exact forcing constants for $8$ frontier quadratic representatives; explicit squaring NAF checks on $5\sqrt{2}/21$ and $10413\sqrt{2}/1093$ ($N \in \{64, 128, 256\}$); monic algebraic-integer forcing barrier on $\sqrt{2}, \sqrt{3}, \varphi$ |
| **AST** | `1` | Automated zero-float AST audit across all `40` exact top-level functions and module statements |
| **TOTAL** | **`82,667`** | **Exit code `0` (~3.9 s on Windows)** |

---

## 10. Review Repair Log

All 3 Major findings (M1–M3) and 3 Minor findings (m1–m3) from [`notes/phase28/reviews/track-e-review.md`](reviews/track-e-review.md) have been resolved in this note and [`scripts/phase28_algebraic_pell.py`](../../scripts/phase28_algebraic_pell.py):

- **M1 (`Prop E1.4`):** Replaced the overgeneralized divisibility bullets ($3 \mid D$, $5 \mid D$, $7 \mid D$) with exact valuation, coprimality, and orbit conditions ($v_3(D) = 1$; $v_5(D) = 1$; $v_7(D) = 1, 3 \nmid D$ with exact $m \bmod 63 \in \pm\langle 2 \rangle$ iff condition for fixed $a = 5$ and guaranteed adapted $a \in \{1, 2, 4, 5, 8, 10, 11\}$ across all $36$ classes), retained all verified champions ($5\sqrt{7}/21$, $D = 14$, etc.), certified all-unit exceptional bounds for Prop E1.4(1), and added explicit script checks locking the reviewer's counterexamples ($D = 21, 35, 27, 50$) and their exact repairs.
- **M2 (`Thm E2.3`, Countermodel C):** Replaced the overstated $D_N(x_C; 2) = 1 - O((\log N)/N)$ rate with the proved exact order $1 - D_N(x_C; 2) = \Theta((\log N)^2 / N)$ (proving both $1 - D_N \le \frac{(\lceil\log_2 N\rceil - 1)^2 + 2}{N}$ and $1 - D_N \ge (\frac{1}{2} - o(1))\frac{(\log_2 N)^2}{N}$, preserving $x_C \in K_2$, $\sigma_1(x_C; N) \le \log_2 N$, and simultaneous linear translate lower bounds) and added pure-integer sorted-orbit enclosures at $N = 2^8, \dots, 2^{13}$ matching $(40, 41), (51, 52), (64, 65), (79, 80), (95, 96), (112, 113)$.
- **M3 (`Thm E4.2(3)` & all-$r$ `E4.2(2)`):** Restricted the immediate norm-form degradation statement to the displayed unreduced linear forms $(P_r, Q_r)$, proved the exact reduced-height gcd formula $\gcd(P_r, Q_r) = g^{2r} 2^{\epsilon_2 r}$ characterizing exact Pell collapse ($d_{\mathrm{red}} = 1$, including certified checks for $(10, 7, 2)$, $(3, 3, -9)$, and $(9, 6, 9)$) vs strict reduced-height degradation ($d_{\mathrm{red}} > 1$), proved the all-$r \ge 2$ coupled norm formula $N(\det H_r(\mu_{2,3})) = 2^{-8r^2+28r-20}/9$ (certified through $r = 5$ and degree-$2$ orthogonality $k \le 6$), and toned down "universal method-exclusion" language to match the proved scope.
- **m1 (`Thm E2.3`, Countermodel B):** Restricted $\sigma_1(y_B; N) = \lfloor\sqrt{N}\rfloor$ to $N \ge 2$, explicitly noting $\sigma_1(y_B; 1) = 0$ and certifying all $1 \le N \le 500$ in the script.
- **m2 (`Prop E1.3(1)`):** Explicitly normalized $u$ to its least positive residue $u_0 = u \bmod Q \in \{1, \dots, Q - 1\}$ before allowing the optional one-step shift, and added the $u = 88, Q = 63$ check in the script.
- **m3 (`Prop E1.3(3)`):** Separated the square-residue approximation assumption ($|\{2 a_k^2/q_k^2\} - 1/3| = O(q_k^{-2})$) as an explicit additional hypothesis (b) alongside the Wieferich–Mersenne short-period hypothesis (a) in the Conditional / Heuristic shadowing scenario.
- **Reconciliation:** Reconciled executive summary, headline table, scope disclaimers, and Section 9 certificate table with the updated script output (`82,667` `[exact]` checks across `40` AST-audited zero-float functions, exit `0`).
