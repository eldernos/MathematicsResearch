# Phase 43 Wave I · Growing Normal Heads and Correlated Remainders

Campaign I, Track B (`W1-B-RaysRemainders-Gemini`).
Base commit: `b226a71` (`research/phase-43-intrinsic-discovery-release`; Wave I repair pass `Repair-W1-B-Gemini` addressing `R3-Campaign1-Sonnet`).
**Cross-provider AI review is not independent human peer review.** Evidence classes are strictly separated throughout: **Lean-supported paper proof** marks deductions invoking a named kernel-verified Lean 4 declaration in this repository; **Paper proof** marks written mathematical proofs (with every published analytic ingredient explicitly tagged **External input**); **Finite certificate** marks 100% exact zero-float (`int` / `fractions.Fraction`) computations in [`scripts/phase43_rays_remainders_gemini.py`](../../scripts/phase43_rays_remainders_gemini.py) certifying only their stated finite assertions and never an asymptotic claim; **Conditional** marks statements carrying an explicit unproved hypothesis; and **Open** marks unresolved problems. No new Lean 4 theorem is claimed here, and no benchmark status field in `BC-01`–`BC-50` or `BF-01`–`BF-27` changes.

## §6 Wave I Structured Header

1. **Exact mathematical target.** (B1) Bypass Phase 42's `BA-128` global-modulus completion wall ($T(S)/\sqrt{N}$ diverging at $S \ge C_0(\log N)^{1/0.66}$) for uniform normality and quantitative discrepancy of growing logarithm-ray heads $F_S$ and smooth sub-heads $F_{S, y}$ / $F_{\infty, y}$ in binary ($b = 2, p = 3$) and native ternary ($b = 3, p = 5$), and pinpoint the exact local-to-global barrier of the bypassing mechanism. (B2) Determine whether Phase 42's low-dimensional unweighted positive four-ray groups (`GF-275`) can cover a positive density of the native $\ln 2$ rays with shared reset intervals, and test rigorously whether collective cancellation survives countable disjoint summation. (B3) Establish new unconditional intrinsic distributional theorems (explicit power-saving discrepancy, exact discrepancy intervals $[D^-, D^+] \subset (0, 1)$, strict lower word frequencies, disjunctivity, simple nonnormality, and widened growing-head diagonal Haar mass) for natural binary and native ternary logarithm-ray families.
2. **Established inputs.** Phase 42 full-head exact zero-valuation theorem, order-$p$ kernel-subgroup vanishing, Selberg Carmichael bound, and Fouvry global-modulus divergence (`GF-267`, `BA-128`, [Phase 42 Track B](../phase42/w1-intrinsic-transfer-gemini.md)); Lean-verified qualitative fixed-support smooth-orbit cancellation (`AC-04`, [`fixed_support_orbit_estimate`](../../NormalityChecker/SmoothOrbit.lean#L207)) and smooth-support qualitative normality (`LS-09`); correlated ray-tuple cell laws, four-ray unweighted positive resets, and growing-head diagonal Haar mass (`GF-258`, `GF-275`, [Phase 42 Track G](../phase42/w1-joint-crossapp-sol.md), [Phase 42 Wave III](../phase42/w3-cross-track-exploitation-astra.md)); nested-tail packing (`GF-199`), entropy-rank deficit (`GF-217`), and classical odd-denominator height (`GF-233`).
3. **Current decisive obstruction.** Two sharp walls govern the two sides of Track B: (i) in `BA-128`, splitting an exponential sum modulo the single global period $T(S) = \operatorname{ord}_C(b)$ requires $\log T(S) < \frac{1}{2} \log N$; replacing single-modulus completion by $m$-step iterated Cauchy–Schwarz stride differencing distributes $T(S)$ across $m$ coprime factors $C_1 \cdots C_m$, widening the budget to $\log T(S) \ll m \log N$, yet Cauchy–Schwarz doubling caps $m \le \log_2 \log N + O(1)$, creating a sharper complete-elimination iterated-differencing barrier at $\log T(S) \ll (\log N)(\log\log N)$ (unconditional divergence via Fouvry 1985 at $S \ge C_1 ((\log N)\log\log N)^{1/0.66}$); (ii) for countable disjoint unions of phase-aligned unweighted positive reset groups of $\ln 2$, although the $3$-adic pole vanishes identically ($v_3 = 0$) on every shared reset gap, every unweighted reset group must contain an odd index so the off-$3$ denominator $Q(N)$ must grow without bound — and depending on its arithmetic structure, this secondary denominator either destroys low-dimensionality (forcing full binary normality for $q_k = 19^{a_k}$, or linear odd-denominator height $\Omega(n)$ on positive-density packings) or preserves low lower dimension and simple nonnormality (for synchronized Mersenne scales $q_k = 2^{e_k} - 1$).
4. **Proposed method.** Combine an unconditional active-prefix exact zero-valuation lemma ($v_p(\operatorname{den}(Y_n)) = \lfloor \log_p n \rfloor$ for every $1 \in M$ and every $n \ge 1$), explicit $m$-step iterated stride differencing with LTE non-collapse control, and large-prime cluster packing at threshold $Z = \frac{1}{8} \log N$ (where every prime $q \le S$ has at most one prime factor $r > Z$ in $\operatorname{ord}_{q^{a_q}}(b)$) for B1; construct explicit scaled disjoint packings $q G_0$, phase-aligned bands $E_\eta$, a $\mathbb{Q}(\zeta_{18})$-irrational primitive-root family $\mathcal{S}_{19}$ (closed via Lean-verified `AC-04`), and a synchronized Mersenne family $\mathcal{S}_{\mathrm{Mersenne}}$ with bounded cyclic Hamming weight for B2; and extend four-ray unweighted positive resets to native ternary $\ln 2$ via $(40n+1, 40n+41, 40n+11, 40n+31)$ with closed-form discrepancy and digit-frequency laws for B3.
5. **Independent alternative.** Reaching the full-head diagonal $S = N$ (or even $S = (\log N)^2$) for $F_S$ requires bypassing iterated Cauchy–Schwarz squaring entirely — e.g., non-multiplicative direct exponential-sum cancellation on $e(h b^n (a/C + r/p^e))$ using additive/multiplicative energy without clearing $C$ factor-by-factor, or bounding the actual rational-orbit discrepancy on $Y_{k, w}$ via the exact harmonic structure of $Y_{k, w}$ rather than worst-case $a/C$. For B2's positive-density phase-aligned subseries $\mathcal{S}_\eta(G_0)$, determining whether $\operatorname{Dim}_{\mathrm{FS}} < 1$ or $= 1$ requires resolving equidistribution under linearly growing odd denominators with $v_3 = 0$.
6. **Weakest sufficient new theorem (sufficient conditions, not shown necessary).** (a) For $F_S$ past Theorem B1.4's iterated-differencing wall: a cell-level exponential-sum bound saving a factor over $X$ whenever $\log C \asymp S \le N^{\delta}$ without paying $\varepsilon_0^{2^m}$ per prime-period factor. (b) For strict $D^+(\ln 2; 2) < 1$ from growing heads: $D_N(F_S; 2) \le 1 - \eta$ at $S = \lfloor c N \rfloor$ for any fixed $c > 0$.
7. **Evidence classification.** Theorem B2.2(a) is a **Lean-supported paper proof** (resting on kernel-verified `AC-04` [`fixed_support_orbit_estimate`](../../NormalityChecker/SmoothOrbit.lean#L207)). Theorems B1.1–B1.4, B2.1, B2.2(b), and B3.1–B3.2 are **Paper proof**. Explicit **External input** dependencies are: Erdős–Turán inequality (Montgomery Ch. 16 Thm 16.3) and Prime Number Theorem (B1.2, B1.3, B2.1(3), B3.2); uniform Selberg upper-bound sieve (Halberstam–Richert / Ford–Luca–Pomerance, for B1.2(1,3) and B3.2 only; B1.2(2) needs PNT only, and B1.3(3) needs Erdős–Turán only); Dickman–de Bruijn smooth-number asymptotic (Hildebrand–Tenenbaum 1993, for the density evaluation in B1.3(1) only); Fouvry (1985) on large prime factors of $q - 1$ (B1.4 lower bound only); and Bourke–Hitchcock–Vinodchandran (2005) aligned block-entropy characterization (for finite-state dimension identities in B2.2 and B3.1). Every finite check (**3,000** exact zero-float mathematical assertions plus **7** AST negative controls = **3,007** total checks) is a **Finite certificate** in [`scripts/phase43_rays_remainders_gemini.py`](../../scripts/phase43_rays_remainders_gemini.py). Normality and $D^+ < 1$ for full $\ln 2$ itself remain **Open**.

---

## Summary of Main Results

| Track | Result | Quantitative Headline | Label |
|---|---|---|---|
| **B1** | Active-Prefix Exact Zero-Valuation & $m$-Step Iterated Stride Differencing (Thm B1.1) | $v_p(\operatorname{den}(Y_n)) = \lfloor \log_p n \rfloor$ identically for **every** $1 \in M$ and **every** $n \ge 1$ (eliminates $n \ge S p^{k_0}$); $m$-step stride differencing clears $C = C_1 \cdots C_m$ with LTE non-collapse $e_m \ge e_0 - m(1 + v_p(T)) - 2^{m+1}\log_p(4/\varepsilon_0)$ | **Paper proof** + **Finite certificate** |
| **B1** | **Breaking `GF-267` & Bypassing `BA-128`** on Full Heads $F_S$ (Thm B1.2) | (1) Power-saving $D_N(F_S; b) \ll N^{-\eta(C)}$ for **every** constant $C > 0$ at $S \le C \frac{\log N \log\log N}{\log\log\log N}$; (2) **sieve-free** (PNT-only) uniform normality up to $S \le c_b^{\mathrm{PNT}}(\log N)(\log\log N)$; (3) large-prime cluster packing + Selberg sieve pushes full-head uniform normality a full $\log\log N$ factor further to **$S \le c_b \frac{(\log N)(\log\log N)^2}{\log\log\log N}$** with $D_N(F_S; b) \ll (\log N)^{-\delta}$ | **Paper proof** (+ **External input**: Erdős–Turán, PNT; Selberg for (1,3)) + **Finite certificate** |
| **B1** | Smooth Sub-Heads Past $(\log N)^{1/0.66}$ & Power-Saving Infinite Smooth Subseries (Thm B1.3) | (1) Positive Dickman-density $\rho(A) + o(1)$ sub-heads $F_{S, y}$ at **every** polynomial power $S = \lfloor (\log N)^A \rfloor$ ($A > 1$, smashing `BA-128`) with $D_N \le N^{-(1/2 - cA) + o(1)}$; (2) **full-diagonal** ($S = N$!) smooth heads $F_{N, y}$ normal up to $y \le c_b (\log\log N)(\log\log\log N)$; (3) infinite fixed-$y$ smooth subseries $F_{\infty, y}$ obey explicit power-saving $D_N \le N^{-\frac{1}{3\cdot 4^K + 2} + o(1)}$ (**$N^{-1/14 + o(1)}$** for $y = 5$ binary, $y = 7$ ternary), upgrading `LS-09` without Vandehey | **Paper proof** (+ **External input**: Erdős–Turán; PNT & Dickman–de Bruijn for (1–2)) + **Finite certificate** |
| **B1** | **Complete-Elimination Iterated-Differencing Barrier** (Thm B1.4) | Any $m$-step Cauchy–Schwarz stride-differencing scheme achieving complete elimination of $C(S)$ ($C(S) \mid \prod_{i=1}^m (b^{v_i} - 1)$) with $v_i \le X \le N$ and base error $\ge N^{-1}$ obeys $m \ge \frac{\log T_{>\sqrt{S}}(S)}{\log N}$ and $m \le \log_2 \log N + O(1)$, forcing unconditional failure at $S \ge C_1 ((\log N)\log\log N)^{1/0.66}$ (Fouvry 1985) and matching Thm B1.2(3) within $\log\log\log N$ conditionally on $\log T_{>\sqrt{S}}(S) \gg S/\log S$ | **Paper proof** (+ **External input**: Fouvry 1985) |
| **B2** | Obstructions & Positive-Density Phase-Aligned Packing of $\ln 2$ (Thm B2.1) | No spread-$< 3$ unweighted reset group contains any prime $q \ge 5$ or $2q$ ($q \ge 13$; $11$-adic pole clearance sharp via $\{22, 44, 55\}$); minimal witness $G_0 = \{70, 85, 119, 170\}$ packs disjointly to exact density $\frac{3072}{354025} \approx 0.8677\%$ of $\mathbb{N}$ ($1.3016\%$ of $\mathcal{M}$); phase-aligned $\mathcal{S}_\eta(G_0)$ has positive lower & upper densities and $v_3 = 0$ on all shared gaps $I_r$, yet $\log \operatorname{den}_{\mathrm{odd}}(Y_n) \ge (\eta + o(1)) 3^r = \Omega(n)$ | **Paper proof** (+ **External input**: PNT for linear height) + **Finite certificate** |
| **B2** | **Countable-Summation Collective-Cancellation Dichotomy** (Thm B2.2) | For every $\varepsilon > 0$, phase-aligned disjoint four-ray groups $q_k G_0$ satisfy $\sup_K \operatorname{Dim}_{\mathrm{FS}}(\sum_{k=1}^K U_{q_k G_0}) < 2\varepsilon$ and $v_3 = 0$ identically on all shared gaps, yet: **(a)** $q_k = 19^{a_k}$ collapses to **full binary normality** ($\dim_{\mathrm{FS}} = \operatorname{Dim}_{\mathrm{FS}} = 1$, strict discontinuity of $\operatorname{Dim}_{\mathrm{FS}}$); **(b)** synchronized Mersenne $q_k = 2^{e_k} - 1$ preserves **strict nonnormality** ($\dim_{\mathrm{FS}} < \frac{1}{3} + \varepsilon$, $D^+ \ge \frac{\lambda}{4 D_0} > 0$, and $D_0 \mathcal{S}_{\mathrm{Mersenne}}$ simply nonnormal with $\limsup f_0 > \frac{2}{3} - \varepsilon$) | **Lean-supported paper proof** (`AC-04` for (a)) + **Paper proof** (b) + **Finite certificate** |
| **B3** | **Intrinsic Distributional Laws** for Binary & New Native Ternary 4-Ray Families + Upgraded Diagonal Haar Mass (Thms B3.1–B3.2) | Exact closed-form discrepancy $[D^-(Q_G U_G; b), D^+(Q_G U_G; b)] \subset (0, 1)$, strict $0 < D^-(U_G) \le D^+(U_G) < 1$, disjunctivity, positive lower word frequencies, transitions, and simple nonnormality of $Q_G U_G$ for binary `GF-275` groups AND the **new native ternary family** $(40n+1, 40n+41, 40n+11, 40n+31)$ with $(\dim_{\mathrm{FS}}, \operatorname{Dim}_{\mathrm{FS}}) = (\frac{\Delta}{4 m_-}, \frac{5\Delta}{4 m_+}) \to (0, 0)$; Wave III diagonal Haar mass upgraded to $S \le c_b \frac{(\log N)(\log\log N)^2}{\log\log\log N}$ | **Paper proof** (+ **External input**: BHV 2005; Thm B1.2 inputs for B3.2) + **Finite certificate** |

---

## 1. Track B1 · Bypassing the `BA-128` Global-Modulus Completion Wall

Throughout §1, fix one of the two native logarithm-ray systems:
- **Binary (`CR-07`):** $(b, p, c) = (2, 3, 1)$ with native seed set $\mathcal{M}_2 := \{m \in \mathbb{Z}_{\ge 1} : 3 \nmid m\}$;
- **Native ternary:** $(b, p, c) = (3, 5, 2)$ with native seed set $\mathcal{M}_3 := \{m \in \mathbb{Z}_{\ge 1} : 2 \nmid m,\ 5 \nmid m\}$.

For any nonempty subset $M \subseteq \mathcal{M}_b$ (finite or infinite), set
$$
F_M := \sum_{m \in M} \frac{c}{m} \sum_{i \ge 0} \frac{b^{-m p^i}}{p^i},
$$
and for any integer shift $n \ge 1$, let $Y_n(M)$ denote its completed rational prefix through index $n$:
$$
Y_n(M) := \sum_{\substack{m \in M,\ i \ge 0 \\ m p^i \le n}} \frac{c}{m p^i b^{m p^i}}.
$$
When $M = \{m \in \mathcal{M}_b : m \le S\}$, $F_S := F_M$ is the **full logarithm-ray head** of cutoff $S$. Write $D(M) := \operatorname{lcm}(M)$, $C(M) := D(M) / b^{v_b(D(M))}$, $T(M) := \operatorname{ord}_{C(M)}(b)$ (with $T = 1$ when $C = 1$), and $L_S := \operatorname{lcm}(1, \dots, S)$.

### Theorem B1.1 (Active-Prefix Exact Zero-Valuation & $m$-Step Iterated Stride Differencing — Paper proof)

1. **Active-Prefix Exact Zero-Valuation Lemma (zero external inputs):** Let $M \subseteq \mathcal{M}_b$ be **any** (finite or infinite) ray subset containing $1$. Then for **every** integer shift $n \ge 1$ (with no threshold $n \ge S p^{k_0}$), the completed rational prefix $Y_n(M)$ satisfies
   $$
   v_p\big(\operatorname{den}(Y_n(M))\big) \;=\; \lfloor \log_p n \rfloor \qquad \text{identically}.
   $$
   In particular, multiplying by $b^n$ leaves $v_p(\operatorname{den}(b^n Y_n(M))) = \lfloor \log_p n \rfloor$ unchanged and clears all $b$-power denominators of $Y_n(M)$ whenever $n - m p^i \ge v_b(m)$ for every active term $m p^i \le n$.
2. **Exact 1-Step and $m$-Step Iterated Stride-Differencing Reduction (zero external inputs):**
   - *(1-step inequality)* For any $f : \mathbb{Z} \to \mathbb{C}$ with $|f(n)| \le 1$ and any integers $X, H, v \ge 1$,
     $$
     \left| \frac{1}{X} \sum_{n=0}^{X-1} f(n) \right|
     \;\le\; \frac{H v}{X} + \sqrt{\frac{1}{H} + \max_{0 \le a < t < H} \left| \frac{1}{X} \sum_{n=0}^{X-1} f(n + t v)\overline{f(n + a v)} \right|}.
     $$
   - *($m$-step elimination modulo $Q = C p^{e_0}$)* Let $y_0 = A_0 / (C_0' p^{e_0}) \in \mathbb{Q}$ with $\gcd(C_0', b p) = 1$, $p \nmid A_0$, and $C_0' \mid C$, where $C \mid D_1 D_2 \cdots D_m$ for any sequence of positive integers $D_1, \dots, D_m$ coprime to $b p$ (not necessarily pairwise coprime) with strides $v_i := \operatorname{ord}_{D_i}(b)$ ($1 \le i \le m$) and $v_{\max, p} := \max_{1 \le i \le m} v_p(v_i)$ (noting $v_{\max, p} \le v_p(\operatorname{ord}_C(b))$ whenever $D_i \mid C$). Fix $\varepsilon_0 \in (0, 1/16]$ and define the recursive schedule
     $$
     \varepsilon_i := \left(\frac{\varepsilon_{i-1}}{2}\right)^2 = 4 \left(\frac{\varepsilon_0}{4}\right)^{2^i}, \qquad H_i := \left\lceil \frac{1}{\varepsilon_i} \right\rceil \qquad (1 \le i \le m).
     $$
     Suppose that for an interval length $X \ge 1$:
     1. *(Stride budget)* $v_i \le \dfrac{\varepsilon_i^{3/2} X}{4}$ for every $1 \le i \le m$ (in particular $v_i \le \dfrac{\varepsilon_m^{3/2} X}{4}$ suffices uniformly);
     2. *(Non-collapse of $p$-adic pole)* $e_0 - m\big(1 + v_{\max, p}\big) - 2^{m+1} \log_p(4 / \varepsilon_0) \;\ge\; 2$;
     3. *(Base Gauss-sum closure)* $\dfrac{\sqrt{p^{e_0}}\,(1 + \log p^{e_0})}{X} \;\le\; \varepsilon_m$.

     Then unconditionally
     $$
     \left| \frac{1}{X} \sum_{n=0}^{X-1} e(b^n y_0) \right| \;\le\; \varepsilon_0.
     $$

*Proof.*
*(1)* Fix $n \ge 1$, put $u := \lfloor \log_p n \rfloor$ (so $p^u \le n < p^{u+1}$), $r := \lfloor n / p^u \rfloor \in \{1, \dots, p - 1\}$, $M_{\le n} := \{m \in M : m \le n\}$, and $D_n := \operatorname{lcm}(M_{\le n})$ (note $p \nmid D_n$). For every $m \in M_{\le n}$, the highest exponent $i_m(n) = \lfloor \log_p(n / m) \rfloor$ satisfies $i_m(n) = u$ if $m \le r$ and $i_m(n) \le u - 1$ if $m > r$. Because $b \in \{2, 3\}$ is coprime to the odd prime $p \in \{3, 5\}$, writing $b^{-1} = \omega (1 + p \alpha)$ with $\omega \in \mathbb{Z}_p^\times$ the Teichmüller lift of $b^{-1} \bmod p$ and $\alpha \in \mathbb{Z}_p$, the lifting-the-exponent (LTE) binomial expansion yields $b^{-m p^i} = \omega^m (1 + p \alpha)^{m p^i} \equiv \omega^m \pmod{p^{i+1} \mathbb{Z}_p}$ for every $i \ge 0$. Hence in $p^u D_n Y_n(M) \in \mathbb{Z}_p$, every term with $i < u$ is divisible by $p$, leaving
$$
p^u D_n Y_n(M) \;\equiv\; \sum_{\substack{m \in M_{\le n} \\ m \le r}} c \frac{D_n}{m} \omega^m \pmod{p \mathbb{Z}_p}.
$$
Since $1 \in M_{\le n}$:
- For $(b, p, c) = (2, 3, 1)$ ($\omega = -1$, $r \in \{1, 2\}$): if $r = 1$ or $2 \notin M_{\le n}$, the sum is $\equiv -D_n \pmod 3$; if $r = 2$ and $2 \in M_{\le n}$, it is $\equiv -D_n + D_n/2 = -D_n/2 \equiv +D_n \pmod 3$. Since $3 \nmid D_n$, $v_3(p^u D_n Y_n(M)) = 0$.
- For $(b, p, c) = (3, 5, 2)$ ($\omega^2 = -1$, $M$ odd, $r \in \{1, 2, 3, 4\}$): only odd $m \le r$, i.e. $m \in \{1, 3\}$, can appear. If $r \in \{1, 2\}$ or $3 \notin M_{\le n}$, the sum is $\equiv 2 D_n \omega \pmod 5$; if $r \in \{3, 4\}$ and $3 \in M_{\le n}$, it is $\equiv 2 D_n \omega (1 - 1/3) = (4/3) D_n \omega \equiv 3 D_n \omega \pmod 5$. Since $5 \nmid D_n$, $v_5(p^u D_n Y_n(M)) = 0$.

In both cases $v_p(Y_n(M)) = -u$, so $v_p(\operatorname{den}(Y_n(M))) = u = \lfloor \log_p n \rfloor$. Multiplying by the $p$-adic unit $b^n$ preserves $v_p$ and turns each term $c/(m p^i b^{m p^i})$ into $c b^{n - m p^i}/(m p^i)$, which is $b$-integral whenever $n - m p^i \ge v_b(m)$.

*(2)* For the 1-step inequality, averaging the shift identity $\big|\sum_{n=0}^{X-1} f(n) - \sum_{n=0}^{X-1} f(n + r v)\big| \le 2 r v$ over $0 \le r < H$ gives
$$
\left| \frac{1}{X} \sum_{n=0}^{X-1} f(n) - \frac{1}{X} \sum_{n=0}^{X-1} \left( \frac{1}{H} \sum_{r=0}^{H-1} f(n + r v) \right) \right| \;\le\; \frac{1}{H} \sum_{r=0}^{H-1} \frac{2 r v}{X} \;=\; \frac{(H - 1) v}{X} \;<\; \frac{H v}{X}.
$$
Applying Cauchy–Schwarz to the outer average over $n \in \{0, \dots, X - 1\}$ and separating the diagonal $a = t$ from the $\binom{H}{2}$ conjugate off-diagonal pairs $0 \le a < t < H$ gives
$$
\left| \frac{1}{X} \sum_{n=0}^{X-1} \left( \frac{1}{H} \sum_{r=0}^{H-1} f(n + r v) \right) \right|^2
\;\le\; \frac{1}{H} + \frac{2}{H^2} \sum_{0 \le a < t < H} \left| \frac{1}{X} \sum_{n=0}^{X-1} f(n + t v) \overline{f(n + a v)} \right|
\;\le\; \frac{1}{H} + M(v, H),
$$
since $\frac{2}{H^2}\binom{H}{2} = 1 - \frac{1}{H} < 1$. Taking square roots and adding $\frac{H v}{X}$ yields the 1-step inequality.

For the $m$-step elimination, induct backward from $i = m$ down to $i = 0$ on the statement: *for every rational $y_i = A_i/(C^{(i)} p^{e_i})$ with $p \nmid A_i$, $C^{(i)} \mid D_{i+1} \cdots D_m$, and $e_i \ge e_0 - i(1 + v_{\max, p}) - \sum_{j=1}^i \log_p H_j$, we have $\big|\frac{1}{X} \sum_{n=0}^{X-1} e(b^n y_i)\big| \le \varepsilon_i$.*

- *Base case $i = m$:* Here $C^{(m)} = 1$. Since $H_j = \lceil 1/\varepsilon_j \rceil \le 2/\varepsilon_j = \frac{1}{2}(4/\varepsilon_0)^{2^j}$ (as $\varepsilon_j < 1$), we have $\sum_{j=1}^m \log_p H_j < \big(\sum_{j=1}^m 2^j\big) \log_p(4/\varepsilon_0) < 2^{m+1} \log_p(4/\varepsilon_0)$, so assumption (2) gives $e_m \ge 2$. Since $b$ is a primitive root modulo $p^2$ ($2^2 - 1 = 3$, $3^4 - 1 = 80$ with $v_3(3) = v_5(80) = 1$), applying Phase 42 Theorem B4.1(2) (`GF-267`) at $C = 1, T = 1, v_p(T) = 0$ (where $e_m \ge 2$ suffices for exact order-$p$ kernel vanishing) gives
  $$
  \left|\frac{1}{X} \sum_{n=0}^{X-1} e(b^n y_m)\right| \;\le\; \frac{\sqrt{p^{e_m}}(1 + \log p^{e_m})}{X} \;\le\; \frac{\sqrt{p^{e_0}}(1 + \log p^{e_0})}{X} \;\le\; \varepsilon_m.
  $$
- *Inductive step $i \to i - 1$ ($1 \le i \le m$):* Apply the 1-step inequality to $f(n) = e(b^n y_{i-1})$ with stride $v_i$ and parameter $H_i$. For every pair $0 \le a < t < H_i$, $f(n + t v_i)\overline{f(n + a v_i)} = e(b^n y_i)$ where $y_i := (b^{(t-a) v_i} - 1) b^{a v_i} y_{i-1}$. Because $v_i = \operatorname{ord}_{D_i}(b)$, $D_i \mid (b^{(t-a) v_i} - 1)$, while $\gcd(b^{a v_i}, D_i p) = 1$, so the new off-$p$ denominator $C^{(i)}$ divides $C^{(i-1)} / \gcd(C^{(i-1)}, D_i) \mid D_{i+1} \cdots D_m$. By LTE (since $p \in \{3, 5\}$ is odd and $v_p(b^{p-1} - 1) = 1$),
  $$
  \delta_i := v_p\big(b^{(t-a) v_i} - 1\big) \;\le\; 1 + v_p(v_i) + v_p(t - a) \;\le\; 1 + v_{\max, p} + \log_p H_i,
  $$
  since $v_p(v_i) \le v_{\max, p}$ and $1 \le t - a < H_i$. Hence $e_i = e_{i-1} - \delta_i$ satisfies the inductive lower bound, so the inductive hypothesis gives $M(v_i, H_i) \le \varepsilon_i$. By assumption (1) and $H_i \le 2/\varepsilon_i$, $\frac{H_i v_i}{X} \le \frac{2}{\varepsilon_i} \cdot \frac{\varepsilon_i^{3/2}}{4} = \frac{1}{2}\sqrt{\varepsilon_i}$, while $\sqrt{1/H_i + \varepsilon_i} \le \sqrt{2 \varepsilon_i} < \frac{3}{2}\sqrt{\varepsilon_i}$ (as $\sqrt{2} < 3/2$). Summing yields
  $$
  \left|\frac{1}{X} \sum_{n=0}^{X-1} e(b^n y_{i-1})\right| \;\le\; \frac{1}{2}\sqrt{\varepsilon_i} + \sqrt{2\varepsilon_i} \;<\; 2 \sqrt{\varepsilon_i} \;=\; \varepsilon_{i-1},
  $$
  completing the induction. $\square$

### Theorem B1.2 (Large-Prime Cluster Packing & Breaking `GF-267` / `BA-128` on Full Heads $F_S$ — Paper proof)

Consider the full logarithm-ray head $F_S$ in binary ($b = 2, p = 3$) or native ternary ($b = 3, p = 5$).

1. **Power-saving discrepancy at arbitrary multiples of the Phase 42 cutoff (External inputs: Erdős–Turán, PNT, uniform Selberg upper-bound sieve):** For **every** fixed constant $C > 0$, there exists an explicit exponent $\eta(C) > 0$ such that uniformly over
   $$
   1 \;\le\; S \;\le\; C \frac{\log N \cdot \log\log N}{\log\log\log N},
   $$
   we have $D_N(F_S; b) \ll_{C, b} N^{-\eta(C)}$ as $N \to \infty$. *(This directly breaks the single-modulus threshold $\log T(S) < \frac{1}{2}\log N$ of `GF-267` / `BA-128`, which forced $C$ to be sufficiently small.)*
2. **Sieve-free (PNT-only) breakthrough beyond `GF-267` (External inputs: Erdős–Turán, PNT only — zero Selberg sieve):** For any fixed $0 < \delta < 1/4$, there exists $c_b^{\mathrm{PNT}} > 0$ such that uniformly over
   $$
   1 \;\le\; S \;\le\; c_b^{\mathrm{PNT}} \, (\log N)(\log\log N),
   $$
   we have $D_N(F_S; b) \ll_{b, \delta} (\log N)^{-\delta} \to 0$.
3. **Sieved large-prime cluster packing — full $\log\log N$ widening beyond `GF-267` (External inputs: Erdős–Turán, PNT, uniform Selberg upper-bound sieve):** For any fixed $0 < \delta < 1/4$, there exists $c_b > 0$ such that uniformly over
   $$
   1 \;\le\; S \;\le\; c_b \frac{(\log N) \cdot (\log\log N)^2}{\log\log\log N},
   $$
   we have $D_N(F_S; b) \ll_{b, \delta} (\log N)^{-\delta} \to 0$.

*Proof.* We first establish the **Large-Prime Cluster Packing Lemma** for $C = C(S) = \prod_{q \le S,\ q \nmid b p} q^{a_q}$ ($a_q = \lfloor \log_q S \rfloor$) and $T(S) = \operatorname{ord}_C(b)$. Fix any threshold $Z \ge \sqrt{S}$ and any bin capacity $V > S \cdot W_{\le Z}$, where $W_{\le Z} := \prod_{r \le Z} r^{v_r(T(S))}$ is the $Z$-smooth part of $T(S)$. For every prime $q \le S$ ($q \nmid b p$), put $t_q := \operatorname{ord}_{q^{a_q}}(b) \mid (q - 1) q^{a_q - 1}$. Because $Z \ge \sqrt{S}$, no prime $r > Z$ can divide $q^{a_q - 1}$ (which forces $a_q \ge 2$ and $r = q \le \sqrt{S} \le Z$), no $r^2$ with $r > Z$ can divide $q - 1$ (since $r^2 > S > q - 1$), and no two distinct primes $r_1, r_2 > Z$ can both divide $q - 1$ (since $r_1 r_2 > S > q - 1$). Thus every prime $q \le S$ ($q \nmid b p$) has **at most one** prime factor $r > Z$ dividing $t_q$, and it occurs to exponent $1$.

Let $\mathcal{R}_Z := \{r > Z : r \text{ prime},\ r \mid T(S)\}$. Partition the primes $\{q \le S : q \nmid b p\}$ into disjoint clusters $G_0 := \{q : P^+(t_q) \le Z\}$ and $G_r := \{q : r \mid t_q\}$ ($r \in \mathcal{R}_Z$). Greedily pack $\mathcal{R}_Z = B_1 \sqcup \dots \sqcup B_{m-1}$ so that $\prod_{r \in B_i} r \le V / W_{\le Z}$ for every $1 \le i \le m - 1$ and each bin except possibly the last has product $> V / (S W_{\le Z})$ (as every $r \in \mathcal{R}_Z$ satisfies $r < S$). Define the pairwise coprime factors
$$
C_0 := \prod_{q \in G_0} q^{a_q}, \qquad C_i := \prod_{r \in B_i} \prod_{q \in G_r} q^{a_q} \qquad (1 \le i \le m - 1).
$$
Then $C = C_0 C_1 \cdots C_{m-1}$, $v_0 = \operatorname{ord}_{C_0}(b) \mid W_{\le Z} \le V$, and for every $1 \le i \le m - 1$,
$$
v_i = \operatorname{ord}_{C_i}(b) = \operatorname{lcm}_{r \in B_i} \operatorname{lcm}_{q \in G_r} t_q \;\Big|\; W_{\le Z} \prod_{r \in B_i} r \;\le\; V.
$$
Because each $r \in \mathcal{R}_Z$ appears in exactly one bin $B_i$, the total number of bins satisfies
$$
m \;\le\; 2 + \left\lfloor \frac{\sum_{r \in \mathcal{R}_Z} \log r}{\log(V / W_{\le Z}) - \log S} \right\rfloor.
$$
Meanwhile, in $W_{\le Z}$, every prime $r \in (\sqrt{S}, Z]$ divides $T(S)$ to exponent at most $1$ and every prime $r \le \sqrt{S}$ satisfies $r^{v_r(T(S))} \le S$, so by PNT (**External input**),
$$
\log W_{\le Z} \;\le\; \vartheta(Z) + \pi(\sqrt{S})\log S \;=\; (1 + o(1)) Z + O(\sqrt{S}).
$$
For $S \le \frac{1}{64}(\log N)^2$ and $Z := \frac{1}{8}\log N$, we have $\sqrt{S} \le Z$ and $\log W_{\le Z} \le (\frac{1}{8} + o(1))\log N$. To bound $\sum_{r \in \mathcal{R}_Z} \log r$, every $r \in \mathcal{R}_Z$ satisfies $q - 1 = 2 j r$ for a prime $q \le S$ and an integer $1 \le j \le Y/2$ with $Y := S / Z = 8 S / \log N$. For each $1 \le j \le Y/2$, $X_j := S/(2j) \ge Z \to \infty$ uniformly in $j$, and the sifting limit $z_j := X_j^{1/10} \le S^{1/10} < Z$ for large $N$, so the Halberstam–Richert uniform Selberg upper-bound sieve from Phase 42 Theorem B4.2(2) (**External input**) applies verbatim to $n(2jn + 1)$ over $1 \le n \le X_j$, giving $O(g(j) X_j / (\log X_j)^2)$ prime pairs $(r, 2jr + 1)$ with $\log X_j \ge \log Z = \log\log N - O(1)$ and $\sum_{j \le Y/2} g(j)/j \ll 1 + \log(2 Y)$. Multiplying by $\log r \le \log S \ll \log\log N$ gives
$$
\sum_{r \in \mathcal{R}_Z} \log r \;\ll\; \frac{S \cdot \log S \cdot \big(1 + \log(2 S / \log N)\big)}{(\log Z)^2} \;\ll\; \frac{S \cdot \log(2 S / \log N)}{\log\log N}.
$$

Now set up the cell decomposition of $[0, N)$ for $F_S$. For any target cell error $\varepsilon_0 \in (0, 1/16]$ and harmonic cutoff $H_{\mathrm{ET}} \ge 1$ (with $H_{\mathrm{ET}} \le N^{1/20}$), discard:
- all shifts $n < \varepsilon_0 N$ (at most $\varepsilon_0 N$ shifts);
- on each remaining shell $[S p^k, S p^{k+1})$ intersecting $[\varepsilon_0 N, N)$ (at most $\log_p(1/\varepsilon_0) + 2$ shells, each having $(p - 1) S$ cells $[w p^k, (w+1) p^k)$ of exact length $p^k \ge \frac{\varepsilon_0 N}{p S}$), left guard $g_{\mathrm{left}} = \lfloor \log_b S \rfloor$ and right guard $g_{\mathrm{right}} = \lceil 2 \log_b N \rceil$ (total guard shifts $O(S (\log N)^2)$);
- the single right-boundary cell containing $N$ if its length is $< \frac{\varepsilon_0 N}{p S}$ (at most $\frac{\varepsilon_0 N}{p S} \le \varepsilon_0 N$ shifts).

On every retained guarded cell $I = [n_0, n_0 + X)$: $X \ge \frac{\varepsilon_0 N}{p S} - g_{\mathrm{left}} - g_{\mathrm{right}} = (1 - o(1))\frac{\varepsilon_0 N}{p S}$; the omitted real tail satisfies $b^n(F_S - Y_{n_0}) \le 4 b^{-g_{\mathrm{right}}} \le 4 N^{-2}$; and by Theorem B1.1(1), $b^{n_0} Y_{n_0}$ has exact $p$-adic denominator $p^{\lfloor \log_p n_0 \rfloor} \ge \varepsilon_0 N / p$ and off-$p$ denominator dividing $C(S)$. For every harmonic $1 \le h \le H_{\mathrm{ET}}$, $y_0 := h b^{n_0} Y_{n_0}$ has $e_0 = \lfloor \log_p n_0 \rfloor - v_p(h) \ge \log_p(\varepsilon_0 N / (p H_{\mathrm{ET}}))$ and $p^{e_0} \le N$.

Applying Erdős–Turán (**External input:** Montgomery Ch. 16 Thm 16.3) on the retained shifts (charging discarded shifts directly and perturbing arcs by $8 N^{-2}$) yields
$$
D_N(F_S; b) \;\le\; 2 \varepsilon_0 + O\!\left(\frac{S (\log N)^2}{N}\right) + \frac{1}{H_{\mathrm{ET}} + 1} + 3(1 + \log H_{\mathrm{ET}}) \max_{\substack{1 \le h \le H_{\mathrm{ET}} \\ I \text{ retained}}} \left|\frac{1}{|I|} \sum_{n \in I} e(h b^n Y_{n_0})\right|.
$$
We now choose $(\varepsilon_0, H_{\mathrm{ET}}, m)$ in each of the three regimes and check assumptions (1)–(3) of Theorem B1.1(2) (using $v_p(T(S)) \le \lfloor \log_p(S - 1) \rfloor$ from Phase 42 Theorem B4.1(2); throughout each regime, every $o(1)$ denotes a quantity tending to $0$ as $N \to \infty$ for the fixed parameters $(b, \delta)$ in (2)–(3) or $(b, C)$ in (1), uniformly over all $S$ in the stated range):

- *(3) Sieved super-logarithmic regime:* Fix $0 < \delta < 1/4$, set $H_{\mathrm{ET}} := \lfloor (\log N)^\delta \rfloor$ and $\varepsilon_0 := (\log N)^{-2\delta}$. Require $\varepsilon_m = 4(\varepsilon_0/4)^{2^m} \ge N^{-1/4}$, which holds for
  $$
  m \;:=\; \left\lfloor \log_2\!\left(\frac{\log N}{4 \log(4/\varepsilon_0)}\right) \right\rfloor \;=\; \log_2 \log N - \log_2 \log\log N - O_\delta(1) \;=\; (1 - o(1)) \log_2 \log N.
  $$
  Then $V := \lfloor \varepsilon_m^{3/2} X / 4 \rfloor \ge N^{5/8 - o(1)}$, so $\log(V / W_{\le Z}) - \log S \ge (\frac{1}{2} - o(1)) \log N$. Assumption (3) holds since $\frac{\sqrt{N}(1 + \log N)}{X} = N^{-1/2 + o(1)} \ll N^{-1/4} \le \varepsilon_m$. Assumption (2) holds since $2^{m+1} \log_p(4/\varepsilon_0) \le \frac{1}{2} \log_p N$, $m(1 + \log_p S) = O((\log\log N)^2) = o(\log N)$, and $e_0 = (1 - o(1))\log_p N$, leaving $e_m \ge (\frac{1}{2} - o(1))\log_p N \ge 2$. Plugging $S \le c_b \frac{(\log N)(\log\log N)^2}{\log\log\log N}$ into the cluster bin count gives
  $$
  m_{\mathrm{needed}} \;\le\; 2 + \frac{O\big(S \log(2 S / \log N) / \log\log N\big)}{(1/2 - o(1)) \log N} \;\le\; C_{\mathrm{sieve}} \, c_b \log\log N \;\le\; m
  $$
  for sufficiently small fixed $c_b > 0$. Hence Theorem B1.1(2) bounds every retained cell sum by $\varepsilon_0$, giving $D_N(F_S; b) \ll (\log N)^{-\delta}$.
- *(2) Sieve-free (PNT-only) regime:* Keep the exact same $(\varepsilon_0, H_{\mathrm{ET}}, m, V)$ as in (3), but bypass the Selberg sieve completely by greedily packing the prime powers $q^{a_q} \parallel C(S)$ directly into $m$ coprime factors $C_1, \dots, C_m$ with $C_i \le V$ (using the trivial bound $v_i = \operatorname{ord}_{C_i}(b) < C_i \le V$). Since every prime power satisfies $q^{a_q} \le S$ and $\log C(S) = (1 + o(1)) S$ by PNT, the bin count is at most $1 + \lceil \frac{\log C(S)}{\log(V / S)} \rceil \le 2 + \frac{(1 + o(1)) S}{(5/8 - o(1)) \log N} \le m$ whenever $S \le c_b^{\mathrm{PNT}} (\log N)(\log\log N)$ for sufficiently small $c_b^{\mathrm{PNT}} > 0$ (any $c_b^{\mathrm{PNT}} < \frac{5}{8 \log 2}$ works!).
- *(1) Arbitrary-constant power-saving regime:* Fix any $C > 0$ and let $S \le C \frac{\log N \log\log N}{\log\log\log N}$. By the Phase 42 Selberg bound, $\sum_{r \in \mathcal{R}_Z} \log r \le \log T(S) \le K_0 \frac{S \log\log S}{\log S} \le (K_0 C + o(1)) \log N$ for an absolute constant $K_0 > 0$. Fix an integer $m \ge 2 + \lceil 2 K_0 C \rceil$, set $\eta := 2^{-(m+3)}$, $\varepsilon_0 := N^{-\eta}$, and $H_{\mathrm{ET}} := \lfloor N^{\eta/2} \rfloor$. Then $2^m \eta = 1/8$, so $\varepsilon_m \ge 4^{1 - 2^m} N^{-1/8}$, $V \ge N^{1 - 3/16 - \eta - o(1)} \ge N^{3/4}$ for large $N$, $\log(V / W_{\le Z}) \ge (5/8 - o(1))\log N$, $m_{\mathrm{needed}} \le 2 + \frac{K_0 C}{5/8 - o(1)} \le m$, $e_m \ge (1 - \frac{1}{4} - \frac{3\eta}{2} - o(1))\log_p N \ge 2$, and $\frac{\sqrt{N}(1+\log N)}{X} = N^{-1/2 + \eta + o(1)} \ll \varepsilon_m$. Theorem B1.1(2) and Erdős–Turán yield $D_N(F_S; b) \ll_{C, b} N^{-\eta/2} \log N \ll N^{-\eta(C)}$ with $\eta(C) := 2^{-(m+5)}$. $\square$

### Theorem B1.3 (Smooth Sub-Heads Smashing Past $(\log N)^{1/0.66}$ & Explicit Power-Saving for Infinite Smooth Subseries — Paper proof)

For $S \ge 1$ and $y \ge 1$, define the $y$-smooth sub-head $F_{S, y} := F_{M(S, y)}$ on $M(S, y) := \{m \in \mathcal{M}_b : m \le S,\ P^+(m) \le y\}$, and for fixed $y \ge 1$, the infinite $y$-smooth subseries of $\ln 2$:
$$
F_{\infty, y} \;:=\; \sum_{\substack{m \in \mathcal{M}_b \\ P^+(m) \le y}} \frac{c}{m} \sum_{i \ge 0} \frac{b^{-m p^i}}{p^i}
\;=\; \begin{cases}
\displaystyle\sum_{n \ge 1,\, P^+(n) \le \max(3, y)} \frac{1}{n 2^n} & (b = 2, p = 3), \\[10pt]
\displaystyle\sum_{n \ge 1 \text{ odd},\, P^+(n) \le \max(5, y)} \frac{2}{n 3^n} & (b = 3, p = 5).
\end{cases}
$$

1. **Positive-density smooth sub-heads at arbitrary polynomial powers of $\log N$ (External inputs: Erdős–Turán, PNT, Dickman–de Bruijn):** Fix **any** real $A > 1$ (including $A > 1/0.66 \approx 1.5152$) and any $0 < c < \frac{1}{2 A}$. Set $S := \lfloor (\log N)^A \rfloor$ and $y := \lfloor c \log N \rfloor$. Then as $N \to \infty$ (with every $o(1)$ depending only on the fixed parameters $A, c, b$):
   - $M(S, y)$ retains a strictly positive asymptotic fraction $\rho(A) + o(1) > 0$ (Dickman's function) of all native rays in $\mathcal{M}_b \cap [1, S]$;
   - $F_{S, y}$ obeys **power-saving discrepancy** $D_N(F_{S, y}; b) \le N^{-(1/2 - c A) + o(1)} \to 0$.
2. **Full-diagonal ($S = N$) growing-smoothness heads (External inputs: Erdős–Turán, PNT):** For any fixed $0 < \delta < 1/4$, there exists $c_b' > 0$ such that uniformly over $1 \le y \le c_b' (\log\log N)(\log\log\log N)$, the full-diagonal $y$-smooth head $F_{N, y}$ (containing all $y$-smooth terms of $\ln 2$ up to $N$, with cardinality up to $\exp(\Theta((\log\log N)^2))$) satisfies $D_N(F_{N, y}; b) \ll_{b, \delta} (\log N)^{-\delta} \to 0$.
3. **Explicit power-saving discrepancy for every infinite fixed-$y$ smooth subseries of $\ln 2$ (External input: Erdős–Turán only — zero Vandehey input):** Fix any $y \ge 5$ (binary) or $y \ge 7$ (native ternary), and let $K := \#\{q \le y \text{ prime} : q \nmid b p\}$ (binary) or $K := \#\{q \le y \text{ prime} : q \nmid 2 b p\}$ (ternary) be the number of off-radix, off-$p$ primes $\le y$. Then $F_{\infty, y}$ is normal in base $b$ with **explicit power-saving discrepancy** (with $o(1) \to 0$ as $N \to \infty$ for fixed $y, b$)
   $$
   D_N(F_{\infty, y}; b) \;\le\; N^{-\eta_K + o(1)}, \qquad \eta_K \;:=\; \frac{1}{3 \cdot 4^K + 2}.
   $$
   In particular, for the $\{2, 3, 5\}$-smooth binary subseries $\sum_{P^+(n) \le 5} \frac{1}{n 2^n}$ ($K = 1$) and the $\{3, 5, 7\}$-smooth odd ternary subseries $\sum_{P^+(n) \le 7,\, n \text{ odd}} \frac{2}{n 3^n}$ ($K = 1$), $D_N(F_{\infty, y}; b) \le N^{-1/14 + o(1)}$. *(Upgrades `LS-09` from qualitative normality to an explicit power-saving rate.)*

*Proof.*
*(1)* (All $o(1)$ terms below are as $N \to \infty$ for fixed $A, c, b$.) Since $1 \in M(S, y)$, Theorem B1.1(1) gives exact $p$-adic valuation $v_p(\operatorname{den}(Y_n)) = \lfloor \log_p n \rfloor$ at every $n \ge 1$. For $u = \frac{\log S}{\log y} = A + O(\frac{\log\log\log N}{\log\log N}) \to A$, the Dickman–de Bruijn theorem (**External input:** Hildebrand–Tenenbaum 1993, Thm 1.1) gives $\Psi(S/d, y) \sim \frac{\rho(A)}{d} S$ for each fixed $d \in \{1, 2, 3, 5, 10\}$; inclusion–exclusion yields $|M(S, y)| \sim \frac{2}{3}\rho(A) S$ (binary) and $\sim \frac{2}{5}\rho(A) S$ (ternary), matching $\rho(A) + o(1)$ of $|\mathcal{M}_b \cap [1, S]|$. For the global period $T(S, y) = \operatorname{ord}_{C(S, y)}(b)$, every prime $q \le y$ ($q \nmid b p$) contributes at most $(q - 1) q^{\lfloor \log_q S \rfloor - 1} \le S$ to $T(S, y)$, so by PNT,
$$
\log T(S, y) \;\le\; \pi(y) \log S \;=\; (1 + o(1)) \frac{c \log N}{\log\log N} \cdot A \log\log N \;=\; (c A + o(1)) \log N.
$$
In each shell $[p^k, p^{k+1})$ ($k_0 \le k \le \lfloor \log_p N \rfloor$), $F_{S, y}$ has at most $|M(S, y)| \le S = (\log N)^A$ event-free cells (each $m \in M(S, y)$ has at most one event $m p^i \in [p^k, p^{k+1})$). On each guarded cell $I$ (using left guard $\lfloor \log_b S \rfloor$ and right guard $\lceil 2\log_b N \rceil$), Phase 42 Theorem B4.1(2) requires **no lower bound on $|I|$** and bounds $|\sum_{n \in I} e(h b^n Y_n)| \le T(S, y) \sqrt{p^k} (1 + \log N)$ for all $1 \le h \le p^u$ once $k_0 = u + v_p(T(S, y)) + 2$ (where $p^{v_p(T(S, y))} \le y$). Summing over all $\le S \log_p N$ cells and optimizing $p^u \asymp \sqrt{N} / (S T(S, y))$ in Erdős–Turán yields $D_N(F_{S, y}; b) \le N^{-(1/2 - c A) + o(1)}$.

*(2) and (3)* For $F_{N, y}$ (which coincides with $F_{\infty, y}$ on all events $\le N$), the total number of event-free cells in $[1, N)$ is at most $\Psi(N, y) + 1$ (taking $y \ge p$ in $\Psi$). Fix $\varepsilon_0 \in (0, 1/16]$ and $H_{\mathrm{ET}} \ge 1$. Discard $n < \varepsilon_0 N$, discard every event-free cell of length $< \frac{\varepsilon_0 N}{\Psi(N, y) + 1}$ (total discarded shifts across all short cells $\le \varepsilon_0 N$), and strip left/right guards $g_{\mathrm{left}} = \lfloor \log_b N \rfloor$, $g_{\mathrm{right}} = \lceil 2 \log_b N \rceil$ on each retained cell (total guard shifts $\le 4 \Psi(N, y) \log_b N$). On every retained cell $I = [n_0, n_0 + X)$, $X \ge \frac{\varepsilon_0 N}{\Psi(N, y) + 1} - 4 \log_b N$; because $1 \in M$, $p^k$ is an event, so $\lfloor \log_p n \rfloor$ is constant on $I$ and Theorem B1.1(1) gives $e_0 = \lfloor \log_p n_0 \rfloor - v_p(h) \ge \log_p(\varepsilon_0 N / (p H_{\mathrm{ET}}))$, while the off-$p$ denominator divides $C_N := \prod_{q \le y,\, q \nmid b p} q^{e_q}$ with $q^{e_q} \le N$.

- For *(3)* (fixed $y$, $K$ primes $q \le y$ with $q \nmid b p$ [or $2 b p$]; all $o(1)$ terms below are as $N \to \infty$ for fixed $y, b, \eta$): we have $\Psi(N, y) \le (\log_2 N + 1)^{\pi(y)} = N^{o(1)}$. Apply Theorem B1.1(2) with the divisor sequence $D_1, \dots, D_{2K}$ formed by taking, for each of the $K$ primes $q$, the two prime-power divisors $q^{\lfloor e_q/2 \rfloor}$ and $q^{\lceil e_q/2 \rceil}$ (whose product is $q^{e_q}$, so $C_N = \prod_{i=1}^{2K} D_i$). Every divisor satisfies $D_i \le \sqrt{q N} \le \sqrt{y N}$, hence every stride satisfies $v_i = \operatorname{ord}_{D_i}(b) < \sqrt{y N}$ and $v_{\max, p} \le \lfloor \log_p y \rfloor = O_y(1)$. Fix any $0 < \eta < \eta_K = \frac{1}{3 \cdot 4^K + 2}$, set $m = 2 K$, $\varepsilon_0 = N^{-\eta}$, and $H_{\mathrm{ET}} = \lfloor N^\eta \rfloor$. Then $\varepsilon_m \asymp N^{-2^m \eta} = N^{-4^K \eta}$, $X = N^{1 - \eta - o(1)}$, and assumptions (1)–(3) of Theorem B1.1(2) hold for all large $N$:
  1. $\varepsilon_m^{3/2} X = N^{1 - (\frac{3}{2} 4^K + 1)\eta - o(1)} \gg \sqrt{N} \ge v_i / \sqrt{y}$ because $(\frac{3}{2} 4^K + 1)\eta < \frac{1}{2} \iff \eta < \frac{1}{3 \cdot 4^K + 2}$;
  2. $2^{m+1}\eta + \eta = (2 \cdot 4^K + 1)\eta < \frac{2}{3} + \eta < 1$, so $e_m \ge (1 - (2 \cdot 4^K + 2)\eta - o(1))\log_p N \ge 2$ (noting $v_p(v_i) = O_y(1)$);
  3. $\frac{\sqrt{N}(1+\log N)}{X} = N^{-1/2 + \eta + o(1)} \ll N^{-4^K \eta} \asymp \varepsilon_m$ because $(4^K + 1)\eta < \frac{1}{2}$.

  Sending $\eta \uparrow \eta_K$ in Erdős–Turán yields $D_N(F_{\infty, y}; b) \le N^{-\eta_K + o(1)}$.
- For *(2)* (growing $y \le c_b'(\log\log N)(\log\log\log N)$; all $o(1)$ terms below are as $N \to \infty$ for fixed $b, \delta$, uniformly over $1 \le y \le c_b'(\log\log N)(\log\log\log N)$): by PNT, $\pi(y) \le (1 + o(1)) c_b' \log\log N$, so $\Psi(N, y) \le (\log_2 N + 1)^{\pi(y)} = \exp(O((\log\log N)^2)) = N^{o(1)}$ and $X \ge N^{1 - o(1)}$ at $\varepsilon_0 = (\log N)^{-2\delta}$, $H_{\mathrm{ET}} = \lfloor (\log N)^\delta \rfloor$. Clearing each $q^{e_q} \le N$ in $2$ steps (stride $\le \sqrt{y N} \ll N^{5/8 - o(1)} \le V$) uses $m = 2 K \le 2 \pi(y) \le (1 - o(1))\log_2 \log N$ steps for sufficiently small $c_b' > 0$ (any $c_b' < \frac{1}{2 \log 2}$), yielding $D_N(F_{N, y}; b) \ll_{b, \delta} (\log N)^{-\delta}$. $\square$

### Theorem B1.4 (The Complete-Elimination Iterated-Differencing Local-to-Global Barrier — Paper proof)

Consider any $m$-step iterated Cauchy–Schwarz stride-differencing scheme applied on a cell of length $X \le N$ to $e(h b^n Y)$ ($Y = a/C + r/p^e$, $C = C(S)$) that achieves **complete elimination** of the off-$p$ denominator $C$ by a sequence of strides $v_1, \dots, v_m \ge 1$ satisfying $C \mid \prod_{i=1}^m (b^{v_i} - 1)$, with each step requiring $v_i \le X$ (for a nontrivial edge term $H_i v_i / X < 1$) and squaring the error tolerance $\varepsilon_{i-1} \mapsto \varepsilon_i \le \varepsilon_{i-1}^2$ down to a base bound $\varepsilon_m \ge N^{-1}$ (note $\sqrt{p^e}/X \ge N^{-1/2}$ already satisfies this). Put $T_{> \sqrt{S}}(S) := \operatorname{lcm}\{\operatorname{ord}_q(b) : \sqrt{S} < q \le S,\ q \text{ prime},\ q \nmid b p\}$. Then:

1. **Exact step-count lower bound & doubling ceiling (zero external inputs):** Every prime $q \in (\sqrt{S}, S]$ ($q \nmid b p$) divides $C$ and hence divides $b^{v_i} - 1$ for some $i$, whence
   $$
   T_{> \sqrt{S}}(S) \;\Big|\; \operatorname{lcm}(v_1, \dots, v_m) \;\Big|\; \prod_{i=1}^m v_i \;\le\; N^m
   \qquad\Longrightarrow\qquad
   m \;\ge\; \frac{\log T_{> \sqrt{S}}(S)}{\log N}.
   $$
   Simultaneously, for any fixed nontrivial target $\varepsilon_0 \le 1/2$, $\varepsilon_0^{2^m} \ge \varepsilon_m \ge N^{-1}$ forces
   $$
   m \;\le\; \log_2 \log N - \log_2 \log(1/\varepsilon_0) \;\le\; \log_2 \log N + 1,
   $$
   and hence
   $$
   \log T_{> \sqrt{S}}(S) \;\le\; \frac{(\log N) \cdot (\log\log N + \log 2)}{\log 2}.
   $$
   *(Since $T(S) / T_{> \sqrt{S}}(S)$ is $\sqrt{S}$-smooth with $\log(T(S) / T_{> \sqrt{S}}(S)) = O(\sqrt{S})$, the full period satisfies $\log T(S) = \log T_{> \sqrt{S}}(S) + O(\sqrt{S})$.)*
2. **Unconditional Fouvry wall (External input: Fouvry 1985 via `BA-128`):** Since $\log T_{> \sqrt{S}}(S) \ge c_1 S^{0.66}$ for all large $S$, no such complete-elimination iterated Cauchy–Schwarz stride-differencing scheme can give a nontrivial discrepancy bound on $F_S$ once
   $$
   S \;\ge\; C_1 \big((\log N)\log\log N\big)^{1/0.66} \qquad (C_1 > (c_1 \log 2)^{-1/0.66}).
   $$
3. **Conditional sharpness of Theorem B1.2(3) & scope remark:** Conditionally on $\log T_{> \sqrt{S}}(S) \gg S / \log S$, the barrier $\log T_{> \sqrt{S}}(S) \ll (\log N)\log\log N$ forces $S \ll (\log N)(\log\log N)^2$, matching Theorem B1.2(3)'s unconditional reach $S \le c_b \frac{(\log N)(\log\log N)^2}{\log\log\log N}$ up to a single $\log\log\log N$ factor. *(Scope: Theorem B1.4 directly governs complete elimination $C \mid \prod_{i=1}^m (b^{v_i} - 1)$; a hybrid scheme that completes a residual modulus of period $\le N^{1/2}$ directly while eliminating the rest by iterated differencing shifts $m$ by at most an additive constant $\le 1$, leaving the $(\log N)\log\log N$ ceiling and Fouvry threshold unchanged.)*

*Proof.* For (1), every prime $q \in (\sqrt{S}, S]$ ($q \nmid b p$) divides $C$ and is prime; therefore $q \mid \prod_{i=1}^m (b^{v_i} - 1)$ forces $q \mid (b^{v_i} - 1)$ for at least one index $i \in \{1, \dots, m\}$, hence $\operatorname{ord}_q(b) \mid v_i$. Taking the least common multiple over all such $q$ yields $T_{> \sqrt{S}}(S) \mid \operatorname{lcm}(v_1, \dots, v_m) \mid \prod_{i=1}^m v_i \le X^m \le N^m$, giving $m \ge \log T_{> \sqrt{S}}(S) / \log N$. Every prime $r \mid T(S)$ with $r > \sqrt{S}$ divides $\operatorname{ord}_q(b)$ only for primes $q > \sqrt{S}$ (since $q - 1 < r$ for $q \le \sqrt{S}$), so $T(S)/T_{>\sqrt{S}}(S)$ is $\sqrt{S}$-smooth of logarithm $O(\sqrt{S})$. Meanwhile $\varepsilon_0^{2^m} \ge N^{-1}$ with $\varepsilon_0 \le 1/2$ yields $2^m \le \log_2 N / \log_2(1/\varepsilon_0) \le \log_2 N$, hence $m \le \log_2 \log_2 N \le \log_2 \log N + 1$. For (2), Phase 42 Theorem B4.3 (`BA-128`, using Fouvry 1985) counts primes $q \in (S^{0.99}, S]$ with $r = P^+(q - 1) > S^{0.66}$ dividing $\operatorname{ord}_q(b)$; every such $q$ exceeds $\sqrt{S}$ and therefore contributes directly to $T_{> \sqrt{S}}(S)$, giving $\log T_{> \sqrt{S}}(S) \ge c_1 S^{0.66}$ and forcing contradiction once $S \ge C_1 ((\log N)\log\log N)^{1/0.66}$. Part (3) is immediate. $\square$

**Finite certificate (B1).** [`scripts/phase43_rays_remainders_gemini.py`](../../scripts/phase43_rays_remainders_gemini.py) certifies:
- **B1-C1 (641 checks):** Direct exact `Fraction` summation verifying $v_p(\operatorname{den}(Y_n(M))) = \lfloor \log_p n \rfloor$ across 5 binary ray subsets ($1 \le n \le 80$) and 4 native ternary ray subsets ($1 \le n \le 60$), plus the adversarial counterexample $M = \{2, 4\}$ ($1 \notin M$) where $v_3(\operatorname{den}(Y_{12})) = 0 < 2 = \lfloor \log_3 12 \rfloor$.
- **B1-C2 (214 checks):** Exact primitivity mod $p^2$, exact LTE valuation $v_p(b^r - 1) = 1 + v_p(r)$ when $(p - 1) \mid r$ (and $0$ otherwise) for $1 \le r \le 60$ in both bases, and 3-factor coprime stride elimination for $S \in \{20, 30, 50\}$.
- **B1-C3/4/5 (748 checks):** Exact large-prime cluster packing for $S \in \{50, 100, 200, 500, 1000\}$ ($b \in \{2, 3\}$), verifying at most one prime $r > \sqrt{S}$ in every $\operatorname{ord}_{q^{a_q}}(b)$ and exact reconstruction $\operatorname{lcm}_i v_i = T(S)$ — at $S = 1000$, compressing global $\log_2 T(1000) = 339$ (bin) / $340$ (ter) bits into **5 coprime bins** with $\max_i \log_2 v_i = 104$ / $106$ bits (against $\log_2 C = 1420$ bits); smooth sub-head compression at $S = 1000$ ($y = 53$ retains $309$ binary / $153$ ternary rays while cutting $\log_2 T$ from $339 \to 49$ and $340 \to 48$ bits); and exact rational verification of $\eta_K = \frac{1}{3 \cdot 4^K + 2}$ for $1 \le K \le 6$.

---

## 2. Track B2 · Correlated Normal Rays, Disjoint Packings & the Countable-Summation Dichotomy

Work in base $2$ with $p = 3$ and native ray set $\mathcal{M} = \{m \in \mathbb{Z}_{\ge 1} : 3 \nmid m\}$, so $\ln 2 = \sum_{m \in \mathcal{M}} T_m$ with $T_m = \sum_{j \ge 0} 2^{-m 3^j} / (m 3^j)$. A finite nonempty subset $G \subset \mathcal{M}$ is an **unweighted positive reset group** if
$$
\sigma(G) \;:=\; \sum_{m \in G} \frac{(-1)^m}{m} \;=\; 0,
$$
and it has a **nonempty reset gap** $[m_+ 3^j, m_- 3^{j+1})$ ($m_- := \min G$, $m_+ := \max G$) precisely when $m_+ < 3 m_-$. For any $G$ with $\sigma(G) = 0$, every completed layer $L_j(G) := \sum_{m \in G} \frac{2^{-m 3^j}}{m 3^j}$ is $3$-integral (since $2^{-m 3^j} \equiv (-1)^m \pmod{3^{j+1}}$ by LTE and $3 \nmid m$), and setting $D_G := \operatorname{lcm}(G)$, $Q_G := D_G / 2^{v_2(D_G)}$, every scaled layer $2^{m_+ 3^j} D_G L_j(G)$ is an exact integer.

### Theorem B2.1 (Obstructions, Minimal Positive-Density Packing & Phase-Aligned Linear-Height Wall — Paper proof)

1. **Exact parity, odd-denominator, and prime-multiplicity obstructions (zero external inputs):**
   - Every unweighted positive reset group $G \subset \mathcal{M}$ contains at least one odd integer and at least one even integer (in particular $2^a G$ is never a reset group for $a \ge 1$). Consequently, every infinite pairwise disjoint family $\{G_k\}_{k \ge 1}$ of unweighted positive reset groups in $\mathcal{M}$ has unbounded odd denominators: $Q_{G_k} \to \infty$.
   - Whenever an unweighted positive reset group $G \subset \mathcal{M}$ has a nonempty reset gap ($m_+ < 3 m_-$), **no odd prime $q \ge 5$ can belong to $G$**, and **no integer $2 q$ with prime $q \ge 13$ can belong to $G$**. *(Sharpness of the local $q$-adic pole obstruction: at $q = 11$, $\{22, 44, 55\} \subset [22, 66)$ clears its $11$-adic pole via $\frac{1}{22} + \frac{1}{44} - \frac{1}{55} = \frac{1}{20}$; this triple is not claimed to extend to a full reset group.)*
2. **Exact positive-density disjoint packing with arbitrarily small uniform dimension (zero external inputs):** Let $G_0 \subset \mathcal{M}$ be any unweighted positive reset group with $m_+ < 3 m_-$, and set $P_0 := \operatorname{rad}(6 D_{G_0})$. Then the odd-scaled family $\{q G_0 : q \ge 1,\ \gcd(q, P_0) = 1\}$ consists of **pairwise disjoint** unweighted positive reset groups in $\mathcal{M}$ sharing the exact spread $m_+/m_-$ and dimension pair $(\dim_{\mathrm{FS}}(U_{q G_0}), \operatorname{Dim}_{\mathrm{FS}}(U_{q G_0})) = (\dim_{\mathrm{FS}}(U_{G_0}), \operatorname{Dim}_{\mathrm{FS}}(U_{G_0}))$, and their union $\mathcal{U}(G_0) := \bigsqcup_{\gcd(q, P_0)=1} q G_0$ has **strictly positive exact asymptotic density**
   $$
   d\big(\mathcal{U}(G_0)\big) \;=\; \frac{\varphi(P_0)}{P_0} \sum_{m \in G_0} \frac{1}{m} \;>\; 0 \quad \text{in } \mathbb{N} \qquad \left(\text{and } \frac{3}{2} d\big(\mathcal{U}(G_0)\big) \text{ in } \mathcal{M}\right).
   $$
   Concretely, the minimal four-ray witness $G_0 = \{70, 85, 119, 170\}$ ($D_0 = 1190$, $Q_0 = 595$, $P_0 = 3570$) packs disjointly to exact density $\frac{3072}{354025} \approx 0.8677\%$ of $\mathbb{N}$ ($1.3016\%$ of $\mathcal{M}$), while choosing $G_0 = G_n^{\mathrm{Sol}}$ (`GF-275`) for large $n$ achieves uniform strong dimension $< \varepsilon$ on a positive-density packing for every $\varepsilon > 0$.
3. **Phase-aligned positive-density packing with universal shared $3$-adic reset gaps vs linear odd-denominator wall (External input: PNT for the odd-denominator lower bound):** Fix $G_0$ with $m_+ < 3 m_-$ and choose $\eta > 0$ so that $(1 + \eta) m_+ < 3 m_-$. Set
   $$
   E_\eta \;:=\; \bigcup_{r \ge 0} \big[3^r,\ (1 + \eta) 3^r\big) \cap \mathbb{N}, \qquad \mathcal{S}_\eta(G_0) \;:=\; \sum_{\substack{q \in E_\eta \\ \gcd(q, P_0) = 1}} U_{q G_0}.
   $$
   Then:
   - The covered native index set $\mathcal{U}_\eta(G_0) := \bigsqcup_{q \in E_\eta,\, \gcd(q, P_0)=1} q G_0 \subset \mathcal{M}$ has **strictly positive lower AND upper asymptotic densities** in $\mathbb{N}$:
     $$
     0 \;<\; \frac{\eta}{2}\, d\big(\mathcal{U}(G_0)\big) \;\le\; \underline{d}\big(\mathcal{U}_\eta(G_0)\big) \;\le\; \overline{d}\big(\mathcal{U}_\eta(G_0)\big) \;\le\; \frac{3 \eta}{2(1 + \eta)}\, d\big(\mathcal{U}(G_0)\big).
     $$
   - Every finite partial sum $S_K$ of $\mathcal{S}_\eta(G_0)$ shares the universal reset gaps $I_r := [(1 + \eta) m_+ 3^r,\ m_- 3^{r+1})$ ($r \ge 0$), and the **full infinite sum $\mathcal{S}_\eta(G_0)$ retains identically zero $3$-adic pole** ($v_3(\operatorname{den}(Y_n)) = 0$) at every shift $n \in I_r$.
   - **Linear odd-denominator wall on the reset gaps:** Despite $v_3(\operatorname{den}(Y_n)) = 0$ identically on $I_r$, for every prime $q \in [3^r, (1 + \eta) 3^r)$ with $q \nmid P_0$ and $q > \operatorname{num}(U_{G_0}^{(0)})$ (where $U_{G_0}^{(0)} := \sum_{m \in G_0} \frac{2^{-m}}{m} > 0$), we have $q \mid \operatorname{den}(Y_n)$ on $I_r$. By PNT (**External input**), for every $n \in I_r$,
     $$
     \log \operatorname{den}_{\mathrm{odd}}\big(Y_n(\mathcal{S}_\eta(G_0))\big) \;\ge\; \big(\eta + o(1)\big) 3^r \;=\; \Omega(n).
     $$

*Proof.*
*(1)* If all elements of $G$ had the same parity, $\sigma(G) = \pm \sum_{m \in G} 1/m \ne 0$. Hence every $G_k$ contains an odd $o_k \in G_k$; pairwise disjointness forces $o_k \to \infty$ and $Q_{G_k} \ge o_k \to \infty$. Next, suppose $G \subset \mathcal{M}$ has $\sigma(G) = 0$, $m_+ < 3 m_-$, and contains $m = k_0 q$ with prime $q \ge 5$ and $k_0 \in \{1, 2\}$. Let $v := \max_{x \in G} v_q(x) \ge 1$ and $S_{q, v} := \{x / q^v : x \in G,\ q^v \mid x\} \subset \mathcal{M}$. If $v \ge 2$, then $x = q^v y \ge q^2 \ge 5 q > 3 k_0 q \ge 3 m_- > m_+$, impossible! Hence $v = 1$, $k_0 \in S_{q, 1}$, and $\max S_{q, 1} < 3 \min S_{q, 1} \le 3 k_0$. Moreover $q \sigma(G) \equiv \sum_{k \in S_{q, 1}} (-1)^k / k \equiv 0 \pmod q$. If $1 \in S_{q, 1}$ (which covers both $k_0 = 1$ and the subcase $k_0 = 2$ with $1 \in S_{q, 1}$), then $\min S_{q, 1} = 1$, so $\max S_{q, 1} < 3$ and $S_{q, 1} \subseteq \{1, 2\}$ (since $3 \notin \mathcal{M}$), whose nonempty signed sums containing $1$ are $-1$ and $-1/2$, never $\equiv 0 \pmod q$ for any prime $q \ge 5$. Otherwise $k_0 = 2$ and $1 \notin S_{q, 1}$, so $\min S_{q, 1} = 2$, $\max S_{q, 1} < 6$, and $S_{q, 1} \subseteq \{2, 4, 5\}$ (since $3 \notin \mathcal{M}$ and $6 = 3 \cdot 2$), whose nonempty signed sums containing $2$ are $1/2, 3/4, 3/10, 11/20$, none divisible by any prime $q \ge 13$.

*(2)* If $q_1 m_1 = q_2 m_2$ with $m_i \in G_0$ and $\gcd(q_i, P_0) = 1$, unique factorization forces $q_1 = q_2$ and $m_1 = m_2$. Since every $q$ with $\gcd(q, P_0) = 1$ is odd and coprime to $3$, $(-1)^{q m} = (-1)^m$, so $\sigma(q G_0) = \sigma(G_0)/q = 0$, the spread $q m_+ / (q m_-) = m_+ / m_-$ is unchanged, and the exact dimension pair from `GF-258`/`GF-275` is unchanged. Summing the exact densities $\frac{\varphi(P_0)}{m P_0}$ of $\{q m : \gcd(q, P_0) = 1\}$ over $m \in G_0$ gives $d(\mathcal{U}(G_0))$.

*(3)* For $q \in [3^r, (1+\eta) 3^r)$, the active layer-$j$ window of $q G_0$ is $[q m_- 3^j, q m_+ 3^j) \subseteq [m_- 3^{r+j}, (1+\eta) m_+ 3^{r+j})$, completely disjoint from $I_k = [(1+\eta) m_+ 3^k, m_- 3^{k+1})$ for every $k \ge 0$. Hence at any $n \in I_k$, every active group $q G_0$ ($q \le (1+\eta) 3^k$) has completed an exact integer number of full layers $0 \le j \le k - r$, each $3$-integral, so $v_3(\operatorname{den}(Y_n)) = 0$ identically. For the asymptotic densities, counting $q \in E_\eta \cap [1, t]$ with $\gcd(q, P_0) = 1$ is periodic modulo $P_0$ on each interval $[3^r, (1+\eta) 3^r)$ (error $O(P_0)$ per shell, $O(P_0 \log t)$ total), so its proportion in $[1, t]$ is $\frac{\varphi(P_0)}{P_0} \phi(t) + O(P_0 \frac{\log t}{t})$, where $\phi(t) := \frac{1}{t}|[1, t] \cap E_\eta|$ takes its exact extrema $\frac{\eta}{2}$ at $t = 3^R$ and $\frac{3\eta}{2(1+\eta)}$ at $t = (1+\eta) 3^R$. Summing over $m \in G_0$ (at scaled cutoffs $t = X / m$ with weight $1/m$) immediately yields
$$
0 \;<\; \frac{\eta}{2} \, d\big(\mathcal{U}(G_0)\big) \;\le\; \underline{d}\big(\mathcal{U}_\eta(G_0)\big) \;\le\; \overline{d}\big(\mathcal{U}_\eta(G_0)\big) \;\le\; \frac{3\eta}{2(1 + \eta)} \, d\big(\mathcal{U}(G_0)\big).
$$

Finally, for any prime $q \in [3^r, (1+\eta) 3^r)$ with $q \nmid P_0$, on $I_r$ only $G_q = q G_0$ (at layer $j = 0$) contributes a $q$-adic pole (any other $q' \in E_\eta \cap [1, (1+\eta) 3^r)$ has $q' < (1+\eta) 3^r < 2 q$, so $q \nmid q'$). Multiplying $Y_n$ by $q$ and using Fermat $2^{-q m} \equiv 2^{-m} \pmod q$ gives
$$
q Y_n \;\equiv\; q \sum_{m \in G_0} \frac{2^{-q m}}{q m} \;\equiv\; \sum_{m \in G_0} \frac{2^{-m}}{m} \;=\; U_{G_0}^{(0)} \pmod q.
$$
Since $U_{G_0}^{(0)} > 0$ is a fixed positive rational, $q \nmid \operatorname{num}(U_{G_0}^{(0)})$ for all large primes $q$, so every prime $q \in [3^r, (1+\eta) 3^r)$ outside a fixed finite set divides $\operatorname{den}_{\mathrm{odd}}(Y_n)$. Summing $\log q$ over $q \in [3^r, (1+\eta) 3^r)$ by PNT yields $\log \operatorname{den}_{\mathrm{odd}}(Y_n) \ge (\eta + o(1)) 3^r = \Omega(n)$. $\square$

### Theorem B2.2 (Countable-Summation Collective-Cancellation Dichotomy — Lean-supported paper proof & Paper proof)

Fix any $\varepsilon > 0$. Choose an unweighted positive four-ray reset group $G_0 \subset \mathcal{M}$ of $\ln 2$ with $m_+ < 3 m_-$, $\frac{3\Delta_0}{2 m_+} < \varepsilon$, $19 \nmid D_0$ ($D_0 = \operatorname{lcm}(G_0)$), all partial sums at layers $j = 0, 1$ nonzero modulo $19$, and $\Lambda_1 := \sum_{m \in G_0} \frac{\zeta^{-m}}{m} + \frac{1}{3} \sum_{m \in G_0} \frac{\zeta^{-3m}}{m} \notin \mathbb{Q}$ in $\mathbb{Q}(\zeta_{18})$ — explicitly realized for every $\varepsilon > 0$ by Sol's four-ray family $G_n^{\mathrm{Sol}}$ at any sufficiently large $n \equiv 5 \pmod{57}$ (while the minimal witness $G_0 = \{70, 85, 119, 170\}$ with $D_0 = 1190$, $Q_0 = 595$ satisfies all arithmetic hypotheses and $\frac{3\Delta_0}{2 m_+} = \frac{15}{17} < \varepsilon$ for any $\varepsilon > \frac{15}{17}$). Choose $\eta > 0$ with $(1+\eta) m_+ < 3 m_-$ and $\frac{3((1+\eta)m_+ - m_-)}{2(1+\eta)m_+} < 2\varepsilon$.

For **every** sequence $q_1 < q_2 < \dots$ in $E_\eta \cap \mathcal{M}_{\mathrm{odd}}$ such that the groups $q_k G_0$ are pairwise disjoint, **every** finite partial sum $S_K := \sum_{k=1}^K U_{q_k G_0}$ satisfies the uniform ceiling
$$
\sup_{K \ge 1} \operatorname{Dim}_{\mathrm{FS}}(S_K; 2) \;\le\; \frac{3\big((1 + \eta) m_+ - m_-\big)}{2(1 + \eta) m_+} \;<\; 2 \varepsilon \;<\; 1,
$$
and the countable sum $\mathcal{S} := \sum_{k=1}^\infty U_{q_k G_0}$ retains $v_3(\operatorname{den}(Y_n(\mathcal{S}))) = 0$ identically on every shared reset gap $I_r = [(1+\eta) m_+ 3^r, m_- 3^{r+1})$. Nevertheless, collective cancellation exhibits a **sharp dichotomy** in the countable limit:

1. **(a) Collapse to Full Binary Normality (`S_{19}` — Lean-supported paper proof via `AC-04`):** Choose $q_k := 19^{a_k} \in E_\eta$ ($19^{a_k} \in [3^{r_k}, (1+\eta) 3^{r_k})$, infinitely many by Kronecker's theorem on $\log_3 19 \notin \mathbb{Q}$) with $a_{k+1} \ge 4 a_k$ and $r_{k+1} - r_k > C_3' := \max_{1 \le s \le 3} v_3\big(\sum_{i=1}^s (-1)^{m_i}/m_i\big)$. Then the countable disjoint unweighted positive sub-sum
   $$
   \mathcal{S}_{19} \;:=\; \sum_{k=1}^{\infty} U_{19^{a_k} G_0}
   $$
   is **fully binary normal**: $D_N(\mathcal{S}_{19}; 2) \to 0$ and $\dim_{\mathrm{FS}}(\mathcal{S}_{19}; 2) = \operatorname{Dim}_{\mathrm{FS}}(\mathcal{S}_{19}; 2) = 1$, establishing strict discontinuity $\sup_K \operatorname{Dim}_{\mathrm{FS}}(S_K) < 2\varepsilon < 1 = \dim_{\mathrm{FS}}(\lim_K S_K)$ under countable disjoint ray summation.
2. **(b) Survival of Strict Nonnormality & Simple Nonnormality (`S_{Mersenne}` — Paper proof, zero external inputs):** Put $Q_0 := D_0 / 2^{v_2(D_0)}$ (the odd part of $D_0$), $B_0 := \operatorname{lcm}(6, \lambda(Q_0))$ (where $\lambda$ is Carmichael's function; e.g., $B_0 = 48$ for $G_0 = \{70, 85, 119, 170\}$), $W_0 := \sum_{m \in G_0} \operatorname{popcount}(D_0 / m)$ ($W_0 = 10$ for $G_0 = \{70, 85, 119, 170\}$), $\lambda := 1 - \frac{(1+\eta)m_+}{3 m_-} \in (0, \frac{2}{3})$, and fix any $\theta \in (0, \frac{1}{100})$ small enough that $\lambda(1 - 2\theta) > \frac{1}{2}$ (when $\lambda > 1/2$) and $2^{-L} < \lambda/2$, $\theta < \frac{1}{4(L+1)}$ for an integer $L \ge 1$. Build inductively odd exponents $e_1 < e_2 < \dots$ with $e_k \equiv 1 \pmod{B_0}$ (which guarantees $e_k \equiv 1 \pmod 6$ and $\gcd(2^{e_k} - 1, 6 D_0) = 1$, i.e. $\gcd(q_k, P_0) = 1$ for $P_0 := \operatorname{rad}(6 D_0)$, securing pairwise disjointness of $\{q_k G_0\}_{k \ge 1}$ in $\mathcal{M}$ by Theorem B2.1(2)), $q_k := 2^{e_k} - 1 \in [3^{r_k}, (1+\eta) 3^{r_k})$, $e_k > \max(W_0 2^k / \theta,\ 3 E_{k-1},\ \log_2(1 + 4/\eta))$ (where $E_k := \operatorname{lcm}(e_1, \dots, e_k)$ and $E_0 := 1$), and the **simultaneous CRT synchronization system**
   $$
   r_k \;\equiv\; r_i \pmod{M_i} \quad \text{for every } 1 \le i < k, \qquad M_i := q_i \operatorname{lcm}\big(\operatorname{ord}_{q_i}(3),\ \operatorname{ord}_{e_i}(3)\big)
   $$
   (consistent by induction via the generalized Chinese Remainder Theorem — collapsing to a unique residue class $r_k \equiv c_k \pmod{\Lambda_k}$ with $\Lambda_k := \operatorname{lcm}(M_1, \dots, M_{k-1})$ — with infinitely many solutions $(e_k, r_k)$ at every step by Kronecker's theorem on $\frac{B_0 \log_3 2}{\Lambda_k} \notin \mathbb{Q}$). Then the countable disjoint unweighted positive sub-sum
   $$
   \mathcal{S}_{\mathrm{Mersenne}} \;:=\; \sum_{k=1}^{\infty} U_{(2^{e_k} - 1) G_0}
   $$
   is **unconditionally strictly nonnormal in base $2$**:
   $$
   \dim_{\mathrm{FS}}(\mathcal{S}_{\mathrm{Mersenne}}; 2) \;\le\; (1 - \lambda) + \lambda H_2(2\theta),
   \qquad
   D^+(\mathcal{S}_{\mathrm{Mersenne}}; 2) \;\ge\; \frac{\lambda}{4 D_0} \;>\; 0,
   $$
   where $H_2(t) = -t\log_2 t - (1-t)\log_2(1-t)$, and whenever $\lambda > \frac{1}{2}$ (e.g., $\lambda \approx \frac{2}{3}$ for $G_n^{\mathrm{Sol}}$), $D_0 \mathcal{S}_{\mathrm{Mersenne}}$ is **simply nonnormal in base $2$** with $\limsup_{N\to\infty} f_0(D_0 \mathcal{S}_{\mathrm{Mersenne}}; 2) \ge \lambda(1 - 2\theta) > \frac{1}{2}$.

*Proof.*
First note the uniform finite-partial-sum bound: for any $K \ge 1$, on every shared gap $I_r$ the completed prefix of $S_K$ has $v_3 = 0$ and fixed odd denominator dividing $Q_0 \operatorname{lcm}(q_1, \dots, q_K)$, so the reset-gap entropy contribution is $O_K(1/L)$ per length-$L$ block, giving $\operatorname{Dim}_{\mathrm{FS}}(S_K; 2) \le 1 - \liminf_N \frac{|[0, N) \cap \bigcup_r I_r|}{N} = \frac{3((1+\eta)m_+ - m_-)}{2(1+\eta)m_+} < 2\varepsilon$ (by `GF-258` / Bourke–Hitchcock–Vinodchandran 2005, **External input**). Also verify that $G_n^{\mathrm{Sol}}$ satisfies all mod-19 and $\mathbb{Q}(\zeta_{18})$ hypotheses for every $n \equiv 5 \pmod{57}$: since $12 \cdot 57 = 684 = 2 \cdot 19 \cdot 18$, shifting $n \mapsto n + 57$ leaves $m_i \bmod (19 \cdot 18)$ invariant, preserving $19 \nmid D_n$ and every mod-19 partial sum from $n = 5$ (where $\Sigma_0 \equiv \Sigma_1 \equiv 14 \pmod{19}$); furthermore, because every $m_i \equiv 1 \pmod 3$, $\zeta^{-m_i} \in \operatorname{span}_{\mathbb{Q}}\{\zeta^2, \zeta^5\}$ (disjoint from $\mathbb{Q}$) and $\zeta^{-3 m_i} = -(-1)^{m_i} \zeta^{-3}$ cancels identically at $j = 1$, leaving $\Lambda_1 \in \operatorname{span}_{\mathbb{Q}}\{\zeta^2, \zeta^5\} \setminus \{0\}$, hence $\Lambda_1 \notin \mathbb{Q}$.

*(a) Proof of full binary normality of $\mathcal{S}_{19}$ (Lean-supported via `AC-04`):* Set the **fixed** odd support modulus $c_0 := 3 \cdot 19 \cdot Q_0$ ($\gcd(2, c_0) = 1$). Fix any harmonic $h \in \mathbb{Z}_{\ge 1}$ and tolerance $\delta, \eta' > 0$. By Lean-verified `AC-04` ([`fixed_support_orbit_estimate`](../../NormalityChecker/SmoothOrbit.lean#L207) at $b = 2, c = c_0, d = 5$), there exists $M = M(c_0, 5, \eta')$ such that every rational $y$ with $y.\mathrm{den} \mid c_0^j$, $M \le y.\mathrm{den} \le T^5$ obeys $|\sum_{t=0}^{T-1} e(2^t y)| \le \eta' T$.

Let $N$ be large, and let $k = k(N)$ be the largest index with $m_- 19^{a_k} \le N$. Since $a_{i+1} \ge 4 a_i$, $k = O(\log\log N)$, so the total number of events of $\mathcal{S}_{19}$ in $[1, N]$ is at most $4 k (\log_3 N + 1) = O(\log N \log\log N)$. Discard $n < \delta N$, discard all event-free cells of length $< \frac{\delta N}{5 k (\log_3 N + 1)}$ (total discarded shifts $\le 2 \delta N$), and strip left/right guards $g_{\mathrm{left}} = \lfloor \log_2 D_0 \rfloor$, $g_{\mathrm{right}} = \lceil 2 \log_2 N \rceil$ on each cell (total $O((\log N)^2 \log\log N) = o(N)$). On every retained cell $I = [n_0, n_0 + T) \subseteq [\delta N, N)$, we have $T \ge \frac{\delta N}{6 k \log_3 N} \ge N^{1/2}$ for large $N$; $y_I := h 2^{n_0} Y_{n_0}$ has reduced denominator $q_I$ dividing a power of $c_0$, with upper bound $q_I \le Q_0 \cdot 3^{\lfloor \log_3 N \rfloor} \cdot 19^{a_k} \le Q_0 (1+\eta) N^2 \le T^5$ for large $N$.

It remains to verify $q_I \ge M$ on **every** retained cell $I \subseteq [\delta N, N)$ for all sufficiently large $N$. Let $k_I$ be the largest index with $m_- 19^{a_{k_I}} \le n_0$ (since $n_0 \ge \delta N$, $k_I \to \infty$ as $N \to \infty$), and let $r \ge r_{k_I}$ be the shell with $m_- 3^r \le n_0 < m_- 3^{r+1}$. Let $\zeta \in \mathbb{Z}_{19}^\times$ be the Teichmüller lift of $2 \bmod 19$ (exact primitive $18$-th root of unity, $\zeta^9 = -1$). Because $2^{19^a} \equiv \zeta \pmod{19^{a+1}}$ and $3^\ell \equiv 9 \pmod{18}$ for all $\ell \ge 2$, every completed layer $\ell \ge 2$ of $G_{k_I} = 19^{a_{k_I}} G_0$ satisfies
$$
19^{a_{k_I}} L_\ell(G_{k_I}) \;\equiv\; \frac{1}{3^\ell} \sum_{m \in G_0} \frac{\zeta^{-9 m}}{m} \;=\; \frac{1}{3^\ell} \sum_{m \in G_0} \frac{(-1)^m}{m} \;=\; 0 \pmod{19^{a_{k_I}} \mathbb{Z}_{19}}.
$$
Put $J_0 := C_3' + \lceil \log_3(M \cdot 3^{v_3(h)}) \rceil$ (fixed!). Every retained cell $I$ falls into one of five exhaustive cases:
- *Cases 1–3 ($r = r_{k_I}$ or $r = r_{k_I} + 1$, partial or complete):* Every partial and complete sum of $G_{k_I}$ at $j = 0, 1$ is nonzero mod $19$ by hypothesis, while earlier groups $k' < k_I$ have $v_{19} \ge -a_{k_I - 1} > -a_{k_I}$. Hence $v_{19}(q_I) = a_{k_I} - v_{19}(h) \to \infty$, so $q_I \ge M$.
- *Case 4 ($r \ge r_{k_I} + 2$ and $G_{k_I}$ is complete in shell $r$, including all reset gaps $I_r$):* All completed layers $\ell \ge 2$ vanish mod $19^{a_{k_I}}$, leaving $19^{a_{k_I}} Y_{n_0} \equiv \Sigma_1 \not\equiv 0 \pmod{19}$, so again $v_{19}(q_I) = a_{k_I} - v_{19}(h) \to \infty$ and $q_I \ge M$.
- *Case 5a ($r - r_{k_I} > J_0$ and $G_{k_I}$ is partial in shell $r$):* Let $k_{\min} \le k_I$ be the smallest index partial at $n_0$, with partial sum $C_{k_{\min}} \ne 0$. In the combined $3$-adic pole $\frac{1}{3^r} \sum_{k'=1}^{k_I} 3^{r_{k'}} C_{k'} / 19^{a_{k'}}$, the $k_{\min}$ term has $3$-adic valuation $r_{k_{\min}} + v_3(C_{k_{\min}}) \le r_{k_{\min}} + C_3' < r_{k_{\min} + 1} \le r_{k'} + v_3(C_{k'})$ for all $k' > k_{\min}$ (since $r_{i+1} - r_i > C_3'$). By ultrametricity of $v_3$, $v_3(q_I) = r - r_{k_{\min}} - v_3(C_{k_{\min}}) - v_3(h) \ge r - r_{k_I} - C_3' - v_3(h) \ge \log_3 M$, so $q_I \ge M$.
- *Case 5b ($2 \le j := r - r_{k_I} \le J_0$ and $G_{k_I}$ is partial with $s \in \{1, 2, 3\}$ rays):* Here $19^{a_{k_I}} \cdot (\text{prefix of } G_{k_I}) \equiv \Lambda_1 + 3^{-j} C_s \pmod{19^{a_{k_I}} \mathbb{Z}_{19}}$. Because $\Lambda_1 \notin \mathbb{Q}$ and $3^{-j} C_s \in \mathbb{Q}$, every one of the finitely many elements $\Lambda_1 + 3^{-j} C_s$ ($2 \le j \le J_0$, $1 \le s \le 3$) is nonzero in $\mathbb{Q}_{19}$, hence has finite valuation $\le V(J_0) < \infty$. Since $a_{k_I} - a_{k_I - 1} \ge \frac{3}{4} a_{k_I} \to \infty$, for all large $N$ we have $v_{19}(q_I) \ge a_{k_I} - V(J_0) - v_{19}(h) \ge \log_{19} M$, so $q_I \ge M$.

Applying `AC-04` to every retained cell and letting $\delta, \eta' \downarrow 0$ gives $\frac{1}{N} \sum_{n=0}^{N-1} e(h 2^n \mathcal{S}_{19}) \to 0$ for every $h \ge 1$, proving full binary normality by Weyl's criterion.

*(b) Proof of nonnormality and simple nonnormality of $\mathcal{S}_{\mathrm{Mersenne}}$:* First verify coprimality and pairwise disjointness for general $G_0$. Because $B_0 = \operatorname{lcm}(6, \lambda(Q_0))$ is divisible by $6$, $e_i \equiv 1 \pmod{B_0}$ gives $e_i \equiv 1 \pmod 6$, hence $e_i$ is odd with $\gcd(3, e_i) = 1$, $q_i = 2^{e_i} - 1$ is odd, and $q_i \equiv 2^1 - 1 = 1 \pmod 3$, so $\gcd(6, q_i) = 1$. Moreover, for every odd prime $p \mid Q_0$ (equivalently every odd prime $p \mid D_0$), $\operatorname{ord}_p(2) \ge 2$ (as $2^1 - 1 = 1 \not\equiv 0 \pmod p$) and $\operatorname{ord}_p(2) \mid (p - 1) \mid \lambda(Q_0) \mid B_0$; hence $e_i \equiv 1 \pmod{B_0}$ forces $e_i \equiv 1 \not\equiv 0 \pmod{\operatorname{ord}_p(2)}$, so $p \nmid (2^{e_i} - 1) = q_i$. Thus $\gcd(q_i, P_0) = 1$ (where $P_0 = \operatorname{rad}(6 D_0)$) for every $i \ge 1$, so by Theorem B2.1(2) the groups $G_i := q_i G_0 \subset \mathcal{M}$ are pairwise disjoint unweighted positive reset groups.

Next verify by induction on $k \ge 1$ that the simultaneous synchronization system $\{r_k \equiv r_i \pmod{M_i}\}_{1 \le i < k}$ is consistent and admits infinitely many phase-aligned solutions $(e_k, r_k)$ with $e_k \equiv 1 \pmod{B_0}$ and $3^{r_k} \le 2^{e_k} - 1 < (1 + \eta) 3^{r_k}$. At $k = 1$ no congruence is imposed ($\Lambda_1 := 1$, $c_1 := 0$). For $k \ge 2$, suppose inductively that $(e_1, r_1), \dots, (e_{k-1}, r_{k-1})$ have been constructed so that $r_\ell \equiv r_i \pmod{M_i}$ holds for every $1 \le i < \ell \le k - 1$. Then for every pair $1 \le i < \ell < k$, since $\gcd(M_i, M_\ell) \mid M_i$, reducing $r_\ell \equiv r_i \pmod{M_i}$ modulo $\gcd(M_i, M_\ell)$ yields
$$
r_\ell \;\equiv\; r_i \pmod{\gcd(M_i, M_\ell)}.
$$
By the generalized Chinese Remainder Theorem, this pairwise compatibility implies that the simultaneous system $\{r_k \equiv r_i \pmod{M_i}\}_{1 \le i < k}$ is consistent and its solution set is a unique residue class $r_k \equiv c_k \pmod{\Lambda_k}$, where $\Lambda_k := \operatorname{lcm}(M_1, \dots, M_{k-1})$ and $c_k \in \{0, 1, \dots, \Lambda_k - 1\}$. Put $\alpha := \log_3 2 \notin \mathbb{Q}$ and $e_k = B_0 t + 1$ ($t \in \mathbb{Z}_{\ge 1}$). Since $(1+\eta) m_+ < 3 m_- < 3 m_+$, we have $1 + \eta < 3$ and therefore $0 < \log_3(1 + \eta/4) < \log_3(1 + \eta) < 1$, whence the half-open interval
$$
J_k \;:=\; \left[\frac{c_k + \log_3(1 + \eta/4)}{\Lambda_k},\ \frac{c_k + \log_3(1 + \eta)}{\Lambda_k}\right) \;\subset\; (0, 1)
$$
is nonempty of positive length $\frac{1}{\Lambda_k} \log_3\!\left(\frac{1 + \eta}{1 + \eta/4}\right)$. Because $\frac{B_0 \alpha}{\Lambda_k} \notin \mathbb{Q}$, Kronecker's theorem gives infinitely many arbitrarily large integers $t \ge 1$ with $\left\{\frac{(B_0 t + 1)\alpha}{\Lambda_k}\right\} \in J_k$. Choosing such a $t$ large enough that $e_k = B_0 t + 1 > \max(W_0 2^k / \theta,\ 3 E_{k-1},\ \log_2(1 + 4/\eta))$ and setting $r_k := \Lambda_k \left\lfloor \frac{(B_0 t + 1)\alpha}{\Lambda_k} \right\rfloor + c_k$, we obtain: (i) $r_k \equiv c_k \pmod{\Lambda_k}$, so $r_k \equiv r_i \pmod{M_i}$ (i.e., $M_i \mid (r_k - r_i)$) for **every** $1 \le i < k$; (ii) $\log_3(1 + \eta/4) \le e_k \alpha - r_k < \log_3(1 + \eta)$, while $2^{e_k} > 1 + 4/\eta$ implies $-\log_3(1 + \eta/4) < \log_3(1 - 2^{-e_k}) < 0$, so $0 < \log_3(2^{e_k} - 1) - r_k < \log_3(1 + \eta)$, i.e., $3^{r_k} < q_k = 2^{e_k} - 1 < (1 + \eta) 3^{r_k}$; and (iii) $e_k > 3 e_{k-1}$ ensures $r_k > r_{k-1}$ for $k \ge 2$, completing the induction.

Now fix $k \ge 1$ and evaluate $D_0 Y_n$ on the shared reset gap $I_{r_k} = [(1+\eta) m_+ 3^{r_k},\ m_- 3^{r_k + 1})$ at cutoff $N_k := m_- 3^{r_k + 1}$ (note $I_{r_k}$ covers exact fraction $\lambda = 1 - \frac{(1+\eta)m_+}{3 m_-}$ of $[0, N_k)$). Writing $c_m := D_0 / m \in \mathbb{Z}_{\ge 1}$, for each group $G_i = q_i G_0$ ($1 \le i < k$) the residue $u_i(j) := 3^{-j} \sum_{m \in G_0} c_m 2^{-q_i m 3^j} \pmod{q_i}$ depends on $j$ only via $3^{-j} \bmod q_i$ and $3^j \bmod e_i$ (since $2^{e_i} \equiv 1 \pmod{q_i}$ and $\gcd(3, q_i e_i) = 1$), so $u_i(j)$ is purely periodic for $j \ge 0$ of period $P_i := \operatorname{lcm}(\operatorname{ord}_{q_i}(3), \operatorname{ord}_{e_i}(3))$. On $I_{r_k}$, each group $G_i$ ($1 \le i < k$) has completed layers $j = 0, 1, \dots, r_k - r_i$. Because $M_i = q_i P_i \mid (r_k - r_i)$ for **every** $1 \le i < k$, the layers $j = 1, \dots, r_k - r_i$ form $\frac{r_k - r_i}{M_i}$ exact multiples of $q_i$ full periods of length $P_i$, whence $\sum_{j=1}^{r_k - r_i} u_i(j) \equiv 0 \pmod{q_i}$. Furthermore, every active term satisfies $q_i m 3^j < (1+\eta) m_+ 3^{r_k} \le n$, so $2^n D_0 \sum_{j=1}^{r_k - r_i} L_j(G_i)$ is $2$-integral, $3$-integral (as every completed layer $L_j(G_i)$ is $3$-integral), and $q_i$-integral (since $\gcd(6, q_i) = 1$ and the numerator modulo $q_i$ vanishes); hence $2^n D_0 \sum_{j=1}^{r_k - r_i} L_j(G_i) \in \mathbb{Z}$ vanishes identically modulo $1$ for every integer $n \in I_{r_k}$.

Hence on $I_{r_k}$, only layer $j = 0$ of each group $G_1, \dots, G_k$ survives modulo $1$:
$$
2^n D_0 Y_n \;\equiv\; \sum_{i=1}^k \frac{2^n A_i}{2^{e_i} - 1} \pmod 1, \qquad
A_i \;:=\; \left(\sum_{m \in G_0} c_m 2^{(-q_i m) \bmod e_i}\right) \bmod (2^{e_i} - 1).
$$
Since binary addition modulo $2^{e_i} - 1$ (cyclic carry) never increases Hamming weight, $\operatorname{popcount}(A_i) \le \sum_{m \in G_0} \operatorname{popcount}(c_m) = W_0 < e_i$. On the common period $E_k = \operatorname{lcm}(e_1, \dots, e_k)$, the cyclic integer sum $S_k^{\mathrm{cyc}} := \big(\sum_{i=1}^k A_i \frac{2^{E_k} - 1}{2^{e_i} - 1}\big) \bmod (2^{E_k} - 1)$ therefore has Hamming weight at most $E_k \sum_{i=1}^k \frac{W_0}{e_i} < \theta E_k < E_k$ (which also rules out $S_k^{\mathrm{cyc}} = 2^{E_k} - 1$, avoiding any all-`1`s base-$2$ ambiguity), so its repeating $E_k$-bit block has `1`-bit density $\le \theta$. Because $e_k > 3 E_{k-1}$ implies $E_k \le e_k E_{k-1} \ll 2^{e_k} \asymp |I_{r_k}|$, the binary expansion of $D_0 Y_n$ on $I_{r_k}$ has `1`-bit density $\le \theta + o(1)$. Outside a right guard of $g := \lceil \log_2 D_0 \rceil + L + 3$ bits before $N_k$, since the groups $q_i G_0$ are pairwise disjoint in $\mathcal{M}$ and $I_{r_k}$ is event-free, the omitted positive tail satisfies $2^n D_0 (\mathcal{S}_{\mathrm{Mersenne}} - Y_n) < 2^{-(L + 2)}$. Whenever $d_{n+1}(D_0 Y_n) = \dots = d_{n+L+1}(D_0 Y_n) = 0$ (which holds on a fraction $\ge 1 - (L + 1)\theta - o(1)$ of $I_{r_k}$), the tail cannot carry past position $n + L + 1$, forcing $d_{n+1}(D_0 \mathcal{S}_{\mathrm{Mersenne}}) = \dots = d_{n+L}(D_0 \mathcal{S}_{\mathrm{Mersenne}}) = 0$ and $\{2^n D_0 \mathcal{S}_{\mathrm{Mersenne}}\} \in [0, 2^{-L})$.
- Setting $L = 1$ gives `0`-digit frequency on $[0, N_k)$ at least $\lambda(1 - 2\theta) - o(1)$, proving $\limsup f_0(D_0 \mathcal{S}_{\mathrm{Mersenne}}; 2) \ge \lambda(1 - 2\theta)$ (simple nonnormality whenever $\lambda(1 - 2\theta) > 1/2$), and subadditivity of block entropy on $I_{r_k}$ (where `1`-bit density of $D_0 \mathcal{S}_{\mathrm{Mersenne}}$ is $\le 2\theta + o(1)$) yields $\dim_{\mathrm{FS}}(\mathcal{S}_{\mathrm{Mersenne}}; 2) = \dim_{\mathrm{FS}}(D_0 \mathcal{S}_{\mathrm{Mersenne}}; 2) \le (1 - \lambda) + \lambda H_2(2\theta)$.
- For discrepancy of $\mathcal{S}_{\mathrm{Mersenne}}$ itself, $\{2^n D_0 \mathcal{S}_{\mathrm{Mersenne}}\} \in [0, 2^{-L})$ places $\{2^n \mathcal{S}_{\mathrm{Mersenne}}\}$ in the union of $D_0$ disjoint arcs $J_t := [\frac{t}{D_0}, \frac{t + 2^{-L}}{D_0})$ ($0 \le t < D_0$), each of length $\frac{2^{-L}}{D_0}$. By pigeonhole, some $J_t$ receives empirical mass at least $\frac{\lambda(1 - (L+1)\theta)}{D_0} - o(1)$ on $[0, N_k)$, giving $D^+(\mathcal{S}_{\mathrm{Mersenne}}; 2) \ge \frac{\lambda(1 - (L+1)\theta) - 2^{-L}}{D_0} > \frac{\lambda}{4 D_0} > 0$. $\square$

**Finite certificate (B2).** [`scripts/phase43_rays_remainders_gemini.py`](../../scripts/phase43_rays_remainders_gemini.py) certifies:
- **B2-C1/2 (585 checks):** Exhaustive verification of the $1 \in S_{q, 1}$ ($q \ge 5$, covering $k_0 = 1$ and $k_0 = 2$ with $1 \in S_{q, 1}$) and $k_0 = 2, 1 \notin S_{q, 1}$ ($q \ge 13$) prime-multiplicity obstructions plus the sharp $11$-adic pole-clearance witness $\{22, 44, 55\}$; nonvanishing of all 14 proper nonempty subsets and positivity of $2^a G$ for the three minimal binary four-ray groups (`[52, 65, 91, 140]`, `[70, 85, 119, 170]`, `[115, 130, 230, 299]`); exact density $3072/354025$ and pairwise disjointness of $q G_0$ for all $\gcd(q, 3570) = 1$, $q \le 500$; direct `Fraction` verification of shared-gap $v_3 = 0$ and $11 \mid \operatorname{den}$ for $U_{G_0} + U_{11 G_0}$ on $[1870, 1890)$; exact primitivity of $2 \bmod 19^2$, $\mathbb{Q}(\zeta_{18})$ irrationality of $\Lambda_1$, and mod-19 partial-sum survival for $G_0$ and Sol's $n = 5 + 57t$ ($0 \le t \le 4$) vs adversarial failures at $n = 1, 2, 3, 4$; exact $19^a$-vanishing of layers $\ell = 2, 3, 4$ at $a = 1, 2$; and exact Fermat mod-$q$ survival across 25 primes $q \nmid 3570$.
- **B2-C3 (116 checks):** Exact $B_0 = \operatorname{lcm}(6, \lambda(Q_0))$ coprimality $\gcd(2^e - 1, P_0) = 1$ for $G_0 = \{70, 85, 119, 170\}$ ($B_0 = 48$) and Sol's $G_2^{\mathrm{Sol}}$ (including the adversarial failure of $e \equiv 1 \pmod 6$ alone at $e = 25$, where $31 \mid \gcd(2^{25} - 1, D(G_2^{\mathrm{Sol}}))$); exact Mersenne layer periodicity $u(j + P) = u(j)$ at $e \in \{7, 13, 25\}$, direct summation $\sum_{j=1}^{127 \cdot 126} u(j) \equiv 0 \pmod{127}$ (with 1-step-early adversarial nonvanishing control); **multi-layer ($k = 3$ and $k = 4$) exact simultaneous CRT synchronization and cancellation** for $(e_1, e_2, e_3) = (7, 13, 25)$ (verifying all pairwise CRT compatibilities, exact $\sum_{j=1}^{r_k - r_i} u_i(j) \equiv 0 \pmod{q_i}$ and 1-step-early nonvanishing for every $i < k$, plus adversarial controls confirming failure of the old single-base congruence $r_3 \equiv r_1 \pmod{\operatorname{lcm}(M_1, M_2)}$, including the exact `5891 mod 8191` residual); and exact cyclic Hamming weight $1 \le \operatorname{popcount}(A_k) \le W_0 = 10$ across $e \in \{13, 19, 25, 31, 37, 43, 61, 127\}$ plus the combined $k = 3$ cyclic sum bound $\operatorname{popcount}(S_3^{\mathrm{cyc}}) \le \sum_{i=1}^3 \frac{E_3}{e_i} W_0 < E_3$ on $E_3 = \operatorname{lcm}(31, 37, 43)$.

---

## 3. Track B3 · Actual Intrinsic Distributional Theorems for Natural Logarithm-Ray Families

Beyond the explicit power-saving normality of every infinite $y$-smooth subseries $F_{\infty, y}$ (Theorem B1.3(3)) and the countable four-ray normality/nonnormality dichotomy of Theorem B2.2, we establish closed-form intrinsic discrepancy, disjunctivity, digit-frequency, and transition laws for binary four-ray sub-sums of $\ln 2$ and for a **new native ternary four-ray family of $\ln 2$**, and upgrade Phase 42 Wave III's growing-head diagonal Haar mass across our new B1 cutoff.

### Theorem B3.1 (Exact Intrinsic Distributional Laws for Binary & Native Ternary Four-Ray Sub-Sums of $\ln 2$ — Paper proof)

1. **Binary four-ray sub-sums of $\ln 2$:** Let $G \subset \mathcal{M}_2$ be any unweighted positive four-ray reset group of $\ln 2$ with $m_+ < 3 m_-$ and no proper nonempty zero-signed subset (e.g., $G_0 = \{70, 85, 119, 170\}$ or Sol's $G_n^{\mathrm{Sol}}$, $n \ge 1$), with $\Delta := m_+ - m_-$, $Q_G := \operatorname{lcm}(G)/2^{v_2(\operatorname{lcm}(G))}$, and $U_G := \sum_{m \in G} T_m$. Then:
   - *(Integer-gauged sub-sum $Q_G U_G$)* The exact limiting binary interval-discrepancy range is the closed interval
     $$
     \big[D^-(Q_G U_G; 2),\ D^+(Q_G U_G; 2)\big] \;=\; \left[1 - \frac{3\Delta}{2 m_+},\ 1 - \frac{\Delta}{2 m_-}\right] \;\subset\; (0, 1).
     $$
     For every binary word $v \in \{0, 1\}^L$ ($L \ge 1$), the exact asymptotic word-frequency range is
     $$
     \big[f_v^-, f_v^+\big](Q_G U_G; 2) \;=\; \begin{cases}
     \left[1 - \dfrac{3\Delta}{2 m_+}(1 - 2^{-L}),\ 1 - \dfrac{\Delta}{2 m_-}(1 - 2^{-L})\right] & \text{if } v = 0^L, \\[10pt]
     \left[\dfrac{\Delta}{2 m_-} 2^{-L},\ \dfrac{3\Delta}{2 m_+} 2^{-L}\right] & \text{if } v \ne 0^L.
     \end{cases}
     $$
     In particular, $Q_G U_G$ is **binary disjunctive**, has positive lower digit-transition density $\ge \frac{\Delta}{4 m_-} > 0$, and is **unconditionally simply nonnormal in base $2$** with $f_0^-(Q_G U_G; 2) = 1 - \frac{3\Delta}{4 m_+} > \frac{1}{2}$ (automatic from $m_+ < 3 m_-$).
   - *(Unweighted sub-sum $U_G$)* Unconditionally, $U_G$ is **binary disjunctive**, satisfies $f_v^-(U_G; 2) \ge \frac{\Delta}{2 m_-} 2^{-|v|} > 0$ for every binary word $v$, has positive lower transition density $\ge \frac{\Delta}{4 m_-} > 0$, and obeys strict two-sided discrepancy separation
     $$
     0 \;<\; \frac{1}{Q_G}\left(1 - \frac{3\Delta}{2 m_+}\right) \;\le\; D^-(U_G; 2) \;\le\; D^+(U_G; 2) \;\le\; 1 - \frac{\Delta}{2 m_-} \;<\; 1.
     $$
2. **New Native Ternary Four-Ray Family of $\ln 2$:** For every integer $n \ge 1$, put
   $$
   (u, v, w, z) \;:=\; (40 n + 1,\ 40 n + 41,\ 40 n + 11,\ 40 n + 31), \qquad q := u v w z,
   $$
   and define the four native ternary seeds $m_i := (q + d_i)/2$ for $(d_1, d_2, d_3, d_4) = (u^2 w z,\ v^2 w z,\ u v w^2,\ u v z^2)$. Then for every $n \ge 1$:
   - $m_1 < m_3 < m_4 < m_2 < 2 m_1 < 5 m_1$, with $m_1, m_2 \equiv 1 \pmod 4$, $m_3, m_4 \equiv 3 \pmod 4$, and $m_i \equiv 1 \pmod 5$ (so all four lie in $\mathcal{M}_3$);
   - The native ternary reset sum $\sigma_3(G_n^{(3)}) := \sum_{i=1}^4 (-1)^{(m_i - 1)/2}/m_i = 0$ vanishes identically while **no proper nonempty subset** has $\sigma_3 = 0$;
   - The unweighted positive native ternary sub-sum $U_n^{(3)} := \sum_{i=1}^4 T_{m_i}^{(3)}$ of $\ln 2$ has exact ternary finite-state dimension pair
     $$
     (\dim_{\mathrm{FS}}, \operatorname{Dim}_{\mathrm{FS}})\big(U_n^{(3)}; 3\big) \;=\; \left(\frac{\Delta}{4 m_-},\ \frac{5\Delta}{4 m_+}\right) \;\longrightarrow\; (0, 0) \qquad (n \to \infty),
     $$
     where $m_- = m_1$, $m_+ = m_2$, $\Delta = m_+ - m_-$;
   - Putting $Q_n := \operatorname{lcm}(m_i)/3^{v_3(\operatorname{lcm}(m_i))}$, the integer-gauged positive sub-sum $Q_n U_n^{(3)}$ has exact ternary discrepancy range
     $$
     \big[D^-(Q_n U_n^{(3)}; 3),\ D^+(Q_n U_n^{(3)}; 3)\big] \;=\; \left[1 - \frac{5\Delta}{4 m_+},\ 1 - \frac{\Delta}{4 m_-}\right] \;\subset\; (0, 1),
     $$
     is **ternary disjunctive** with $f_v^-(Q_n U_n^{(3)}; 3) = \frac{\Delta}{4 m_-} 3^{-|v|} > 0$ for all $v \ne 0^{|v|}$, and is **unconditionally simply nonnormal in base $3$** with $f_0^-(Q_n U_n^{(3)}; 3) = 1 - \frac{5\Delta}{6 m_+} > \frac{1}{3}$;
   - The unweighted sub-sum $U_n^{(3)}$ is **ternary disjunctive** ($f_v^-(U_n^{(3)}; 3) \ge \frac{\Delta}{4 m_-} 3^{-|v|} > 0$), has positive lower ternary transition density $\ge \frac{\Delta}{6 m_-} > 0$, and obeys strict two-sided discrepancy bounds
     $$
     0 \;<\; \frac{1}{Q_n}\left(1 - \frac{5\Delta}{4 m_+}\right) \;\le\; D^-(U_n^{(3)}; 3) \;\le\; D^+(U_n^{(3)}; 3) \;\le\; 1 - \frac{\Delta}{4 m_-} \;<\; 1.
     $$

*Proof.*
*(1)* By `GF-258` and `GF-275`, on every active window $[m_- 3^j, m_+ 3^j)$ the proper nonempty partial sum has nonvanishing $3$-adic pole of depth $3^{j - O(1)}$, producing exact Haar measure $\lambda_{\mathbb{T}}$ on $\mathbb{T}$. The running active proportion $w(N) := \frac{1}{N} |[0, N) \cap \bigcup_{j \ge 0} [m_- 3^j, m_+ 3^j)|$ is monotone between successive endpoints $m_- 3^k$ and $m_+ 3^k$, with cluster interval $[\frac{\Delta}{2 m_-}, \frac{3\Delta}{2 m_+}]$ (summing $\Delta \sum_{j < k} 3^j = \frac{\Delta}{2}(3^k - 1)$).
- For $Q_G U_G$: on every reset gap $[m_+ 3^j, m_- 3^{j+1})$, every completed layer is an exact integer after scaling by $2^{m_+ 3^j}$ (and clearing $v_2(\operatorname{lcm}(G))$), while the omitted tail is strictly positive and $O(2^{-(m_- 3^{j+1} - n)})$. Hence the weak cluster set of empirical measures of $\{2^n Q_G U_G\}$ is exactly $\{w \lambda_{\mathbb{T}} + (1 - w)\delta_{0^+} : w \in [\frac{\Delta}{2 m_-}, \frac{3\Delta}{2 m_+}]\}$. Because $D(w \lambda_{\mathbb{T}} + (1 - w)\delta_0) = 1 - w$ (attained on $[0, \varepsilon)$ as $\varepsilon \downarrow 0$), and $\delta_{0^+}$ assigns mass $1$ to $0^L$ and $0$ to $v \ne 0^L$ (positive tail keeps $\{2^n Q_G U_G\} \in (0, 2^{-L})$ outside the right guard), the exact discrepancy, word-frequency, and simple-nonnormality formulas follow immediately; noting $\frac{3\Delta}{4 m_+} < \frac{1}{2} \iff m_+ < 3 m_-$ gives $f_0^- > 1/2$, and transitions occur on the Haar component at density $1/2$, giving lower transition density $\ge \frac{1}{2} \cdot \frac{\Delta}{2 m_-} = \frac{\Delta}{4 m_-}$.
- For unweighted $U_G$: every weak subsequential limit has the form $\mu = w \lambda_{\mathbb{T}} + (1 - w)\nu$ with $w \in [\frac{\Delta}{2 m_-}, \frac{3\Delta}{2 m_+}]$ and $\nu$ supported on the finite grid $\frac{1}{Q_G}\mathbb{Z}/\mathbb{Z}$. For any arc $I$, $|\mu(I) - |I|| = (1 - w)|\nu(I) - |I|| \le 1 - w$, giving $D^+(U_G; 2) \le 1 - \frac{\Delta}{2 m_-} < 1$. Testing any open arc $J \subset (0, \frac{1}{Q_G})$ of length $\frac{1}{Q_G} - \varepsilon$ (disjoint from $\operatorname{supp}(\nu)$) gives $\mu(J) - |J| = -(1 - w)(\frac{1}{Q_G} - \varepsilon)$, yielding $D^-(U_G; 2) \ge \frac{1}{Q_G}(1 - \frac{3\Delta}{2 m_+}) > 0$. Positivity of $\nu$ on every cylinder yields $f_v^-(U_G; 2) \ge w_{\min} 2^{-|v|} = \frac{\Delta}{2 m_-} 2^{-|v|} > 0$.

*(2)* Check congruences for $(u, v, w, z) = (40n+1, 40n+41, 40n+11, 40n+31)$: modulo $8$, $(u, v, w, z) \equiv (1, 1, 3, 7)$, so $u v \equiv 1$, $w z \equiv 5$, $q = u v w z \equiv 5$, $d_1, d_2 \equiv 5$, $d_3, d_4 \equiv 1 \pmod 8$, whence $q + d_1, q + d_2 \equiv 2 \pmod 8$ ($m_1, m_2 \equiv 1 \pmod 4$) and $q + d_3, q + d_4 \equiv 6 \pmod 8$ ($m_3, m_4 \equiv 3 \pmod 4$). Modulo $5$, $u, v, w, z \equiv 1$, so $q, d_i \equiv 1$ and $q + d_i \equiv 2$, giving $m_i \equiv 1 \pmod 5$ (all in $\mathcal{M}_3$). Since $0 < u < w < z < v$, we have $u/v < w/z < 1 < z/w < v/u$, so $d_1 < d_3 < q < d_4 < d_2$, proving $m_1 < m_3 < m_4 < m_2$; furthermore $m_2 / m_1 = (v/u + 1)/(u/v + 1) = v/u = \frac{40n + 41}{40n + 1} < 2 < 5$ for all $n \ge 1$ and tends to $1$ as $n \to \infty$. Since $d_1 d_2 = d_3 d_4 = q^2$, $\frac{1}{m_1} + \frac{1}{m_2} = \frac{2}{q} = \frac{1}{m_3} + \frac{1}{m_4}$, so $\sigma_3 = 0$. No proper nonempty subset has $\sigma_3 = 0$: singletons are nonzero, two elements of like sign sum two positive/negative terms, two elements of opposite sign have distinct denominators, and three-element sums are negatives of singletons.

At layer $j \ge 0$, since $3^{-m 5^j} \equiv \omega^m = (-1)^{(m-1)/2} \omega \pmod{5^{j+1}}$ in $\mathbb{Z}_5$ ($\omega^2 = -1$, $\omega \equiv 2 \pmod 5$), every completed layer $L_j^{(3)} = \sum_{i=1}^4 \frac{2 \cdot 3^{-m_i 5^j}}{m_i 5^j}$ is $5$-integral, and $3^{m_+ 5^j + v_3(\operatorname{lcm}(m_i))} Q_n L_j^{(3)} \in \mathbb{Z}$. Summing geometric active lengths $\Delta(1 + 5 + \dots + 5^{k-1}) = \frac{\Delta}{4}(5^k - 1)$ at endpoints $m_- 5^k$ and $m_+ 5^k$ gives exact active proportion cluster interval $[\frac{\Delta}{4 m_-}, \frac{5\Delta}{4 m_+}]$. The exact ternary dimension pair (via `GF-258` / Bourke–Hitchcock–Vinodchandran 2005), exact discrepancy interval of $Q_n U_n^{(3)}$, two-sided discrepancy bounds of $U_n^{(3)}$, ternary disjunctivity, lower ternary transition density ($\ge \frac{2}{3} \cdot \frac{\Delta}{4 m_-} = \frac{\Delta}{6 m_-}$, since a Haar ternary orbit transitions with probability $2/3$), and ternary simple nonnormality of $Q_n U_n^{(3)}$ ($f_0^- = (1 - w_{\max}) + \frac{1}{3} w_{\max} = 1 - \frac{2}{3} w_{\max} = 1 - \frac{5\Delta}{6 m_+} > \frac{1}{3} \iff m_+ < 5 m_-$) then follow verbatim from the argument in (1). $\square$

### Theorem B3.2 (Upgraded Growing-Head Diagonal Haar Mass Beyond `GF-267` — Paper proof)

Retain the binary growing-head correlated tuple of Phase 42 Wave III §3 (`GF-275`): for any fixed binary unweighted four-ray group $G$ ($m_- = m_1 < \dots < m_4 = m_+ < 2 m_-$, $\Delta = m_+ - m_-$, $Q = \operatorname{lcm}(G)$, $U = \sum_{m \in G} T_m$) and any fixed $r \ge 2$, consider
$$
\big(F_S,\ F_S + 3 Q U,\ \dots,\ F_S + 3(r - 1) Q U\big).
$$
1. **Arbitrary-constant power-saving marginals (External inputs: Erdős–Turán, PNT, uniform Selberg sieve):** For every fixed $C > 0$, uniformly over $m_+ \le S \le C \frac{\log N \log\log N}{\log\log\log N}$, every marginal obeys power-saving discrepancy $O_{r, G, C}(N^{-\eta(C)})$ for an explicit $\eta(C) > 0$.
2. **Full $\log\log N$ widening of diagonal Haar mass (External inputs: Erdős–Turán, PNT, uniform Selberg sieve):** Uniformly over
   $$
   m_+ \;\le\; S \;\le\; c_2 \frac{(\log N) \cdot (\log\log N)^2}{\log\log\log N}
   $$
   (for sufficiently small fixed $c_2 > 0$), every marginal satisfies $D_N \ll_{r, G} (\log N)^{-\delta} \to 0$, and every weak subsequential joint limit with reset-proportion $\lambda_N \to \lambda$ restricts on the main diagonal to **exactly $\lambda$ times uniform 1D Haar measure**, with sharp mass range $\lambda \in [1 - \frac{3\Delta}{2 m_+},\ 1 - \frac{\Delta}{2 m_-}]$ and strictly positive uniform box discrepancy lower bound $\sup_{x \in (0, 1)} (\lambda_{\min} x - x^r) > 0$.

*Proof.* Every coordinate $F_S + 3 t Q U$ ($0 \le t \le r - 1$) differs from $F_S$ only by adding integer weights $3 t Q \equiv 0 \pmod 3$ on the fixed seeds $m_1, \dots, m_4 \le S$; hence for every $n \ge 1$ the active-prefix zero-valuation modulo $3$ is unchanged ($v_3(\operatorname{den}(Y_n)) = \lfloor \log_3 n \rfloor$ identically by Theorem B1.1(1)), the off-$3$ denominator still divides $C(S)$, and the omitted-tail constant increases only by $1 + 3(r - 1) Q$. Because $m_- < m_+ \le S$, every reset-gap endpoint $m_+ 3^j$ or $m_- 3^{j+1}$ lying in a shell $[S 3^k, S 3^{k+1})$ satisfies $j \ge k$ (respectively $j + 1 \ge k$) and is therefore already a multiple of $3^k$, hence already a cell boundary of Theorem B1.2's partition $[w 3^k, (w+1) 3^k)$. Restricting Theorem B1.2's $m$-step iterated stride-differencing and large-prime cluster packing to the reset-gap shifts $n \in [0, N) \cap \bigcup_j [m_+ 3^j, m_- 3^{j+1})$ therefore introduces no extra breakpoints and preserves every retained cell verbatim. Thus Theorem B1.2(1, 3) yields both the power-saving marginal bound for arbitrary $C > 0$ and the $(\log N)^{-\delta}$ marginal and reset-gap uniform equidistribution up to $S \le c_2 \frac{(\log N)(\log\log N)^2}{\log\log\log N}$. On the active intervals, the coordinate difference $3 Q U$ has fixed support and exact $3$-adic pole $3^{j - O(1)}$, putting zero mass on difference zero exactly as in Phase 42 Wave III §3, proving exactness of the diagonal component $\lambda \cdot \lambda_{\mathbb{T}}$ and the box discrepancy bound. $\square$

**Finite certificate (B3).** [`scripts/phase43_rays_remainders_gemini.py`](../../scripts/phase43_rays_remainders_gemini.py) certifies **B3-C1 (696 checks)**: exact mod-4 residues $(1, 1, 3, 3)$, mod-5 residues $(1, 1, 1, 1)$, strict ordering $m_1 < m_3 < m_4 < m_2 < 2 m_1$, exact $\sigma_3 = 0$, 14-subset nonvanishing, exact ternary dimension/discrepancy/simple-nonnormality inequalities across all 30 native ternary groups $1 \le n \le 30$, direct modular $5$-integrality of layers $j = 0, 1, 2, 3$ for $n = 1, 2, 3$, plus binary discrepancy and simple-nonnormality intervals for $G_0 = \{70, 85, 119, 170\}$ and Sol's $n = 1, \dots, 20$.

---

## 4. Evidence Ledger & Honest Open Gaps

### Evidence Ledger

| Claim | Classification | Exact Dependencies / Replay |
|---|---|---|
| Theorem B1.1 (Active-prefix zero valuation & $m$-step stride differencing) | **Paper proof** + **Finite certificate** | Zero external inputs (uses Phase 42 Thm B4.1(2) at $T = 1$); `B1-C1/C2` (855 checks) |
| Theorem B1.2(2) (Sieve-free $S \le c_b^{\mathrm{PNT}}(\log N)(\log\log N)$) | **Paper proof** + **External input** + **Finite certificate** | Erdős–Turán (Montgomery Ch. 16 Thm 16.3), PNT; `B1-C3` |
| Theorem B1.2(1,3) (Arbitrary-$C$ power-saving & $S \le c_b \frac{(\log N)(\log\log N)^2}{\log\log\log N}$) | **Paper proof** + **External input** + **Finite certificate** | Erdős–Turán, PNT, uniform Selberg upper-bound sieve; `B1-C3` |
| Theorem B1.3(1) (Positive-density smooth $F_{S, y}$ at $S = (\log N)^A$) | **Paper proof** + **External input** + **Finite certificate** | Erdős–Turán, PNT, Dickman–de Bruijn (Hildebrand–Tenenbaum 1993); `B1-C4` |
| Theorem B1.3(2) (Full-diagonal $F_{N, y}$ up to $y \le c_b' (\log\log N)(\log\log\log N)$) | **Paper proof** + **External input** | Erdős–Turán, PNT |
| Theorem B1.3(3) (Power-saving $D_N(F_{\infty, y}; b) \le N^{-\eta_K + o(1)}$) | **Paper proof** + **External input** + **Finite certificate** | Erdős–Turán only (zero Vandehey input); `B1-C5` |
| Theorem B1.4 (Complete-elimination iterated-differencing local-to-global barrier) | **Paper proof** + **External input** (+ **Conditional** part (3)) | Fouvry (1985) via `BA-128`; part (3) conditional on $\log T_{>\sqrt{S}}(S) \gg S/\log S$ |
| Theorem B2.1(1,2) (Obstructions & positive-density disjoint packing) | **Paper proof** + **Finite certificate** | Zero external inputs; `B2-C1/C2` |
| Theorem B2.1(3) (Phase-aligned packing & $\Omega(n)$ odd-denominator wall) | **Paper proof** + **External input** + **Finite certificate** | PNT for odd-denominator lower bound; `B2-C2` |
| Theorem B2.2(a) (`S_{19}` collapse to full binary normality) | **Lean-supported paper proof** + **Finite certificate** | Kernel-verified `AC-04` [`fixed_support_orbit_estimate`](../../NormalityChecker/SmoothOrbit.lean#L207), BHV (2005); `B2-C2` |
| Theorem B2.2(b) (`S_{Mersenne}` survival of nonnormality & simple nonnormality) | **Paper proof** + **Finite certificate** | BHV (2005) for $\dim_{\mathrm{FS}}$; zero external inputs for $D^+ > 0$ and $\limsup f_0 > 1/2$; `B2-C3` |
| Theorem B3.1 (Binary & new native ternary 4-ray intrinsic laws) | **Paper proof** + **External input** + **Finite certificate** | `GF-258`, BHV (2005); `B3-C1` (696 checks) |
| Theorem B3.2 (Upgraded growing-head diagonal Haar mass) | **Paper proof** + **External input** | Theorem B1.2 inputs + Phase 42 Wave III §3 |
| Full $\ln 2$ normality / $D^+(\ln 2; b) < 1$ / distributional status of $\mathcal{S}_\eta(G_0)$ | **Open** | No benchmark status changes in `BC-01`–`BC-50` or `BF-01`–`BF-27` |

### Honest Open Gaps

1. **Gap to the full $\ln 2$ diagonal $S = N$:** Theorem B1.2 pushes uniform full-head normality of $F_S$ from $\frac{\log N \log\log N}{\log\log\log N}$ to $\frac{(\log N)(\log\log N)^2}{\log\log\log N}$ (and power-saving discrepancy across arbitrary multiples of the Phase 42 cutoff), while Theorem B1.4 proves that **no** $m$-step iterated Cauchy–Schwarz stride-differencing scheme achieving complete elimination of $C(S)$ ($C(S) \mid \prod_{i=1}^m (b^{v_i} - 1)$) can reach $S \ge C_1((\log N)\log\log N)^{1/0.66}$ (and the same asymptotic threshold persists if a residual modulus of period $\le N^{1/2}$ is completed directly). Reaching $S = (\log N)^2$, $S = N^\delta$, or the sufficient diagonal $S = N$ for full $F_S$ remains **Open** and requires a genuinely non-Cauchy–Schwarz exponential-sum mechanism.
2. **Distributional status of the positive-density phase-aligned subseries $\mathcal{S}_\eta(G_0)$:** Theorem B2.1(3) shows that $\mathcal{S}_\eta(G_0)$ covers a positive lower and upper density of $\mathcal{M}$ while keeping $v_3(\operatorname{den}(Y_n)) = 0$ identically on all shared reset gaps $I_r$, yet incurs $\log \operatorname{den}_{\mathrm{odd}}(Y_n) \ge (\eta + o(1)) 3^r = \Omega(n)$. Whether $\mathcal{S}_\eta(G_0)$ is binary normal, has $\operatorname{Dim}_{\mathrm{FS}} < 1$, or satisfies $D^+ < 1$ remains **Open**.
3. **Full coverage of $\mathcal{M}$ by unweighted reset groups:** Theorem B2.1(1) proves that no spread-$< 3$ unweighted reset group can ever contain any prime $q \ge 5$ or $2q$ ($q \ge 13$). Determining the supremum asymptotic density in $\mathcal{M}$ achievable by pairwise disjoint unweighted reset groups with spread $< 3$ (or with uniform dimension $< \varepsilon$) remains **Open** (our Theorem B2.1(2) certifies strict positivity, and $0.8677\%$ of $\mathbb{N}$ / $1.3016\%$ of $\mathcal{M}$ from a single seed group $G_0 = \{70, 85, 119, 170\}$).
4. **Classical constant benchmarks:** None of Theorems B1.1–B3.2 establishes $D^+ < 1$, simple normality, or full normality for $\ln 2$ (`BC-09`) itself; all classical-constant benchmark distributional statuses remain **Open**.

### Exact Finite Replay

Run `python -B scripts/phase43_rays_remainders_gemini.py` (assertions enabled, zero floats, embedded AST audit + 7 AST negative controls + 3,000 exact `int`/`Fraction` checks = **3,007** total checks). **Cross-provider AI review is not independent human peer review.**
