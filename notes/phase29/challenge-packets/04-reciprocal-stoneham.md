# Challenge Packet 04 — Normality of $1/\alpha(2, 3)$ and Irrationality of $C_{3,2}$

**Audience:** Uniform distribution mod 1, Stoneham / Bailey–Crandall normal numbers, $p$-adic / Mahler transcendence, and exponential sums\
**Repository Anchors:** `ST-11`, `ST-18`, `GF-58`, `GF-61`, `GF-67`, `GF-71`\
**Target Difficulty:** Clean arithmetic test case for normality under inversion ($x \mapsto 1/x$) and irrationality of non-Mahler natural-boundary Lambert series\

---

## 1. Self-Contained Notation & Exact Open Problem

For coprime integers $b, c \ge 2$, the **Stoneham constant** is $\alpha(b, c) := \sum_{k \ge 1} \frac{1}{c^k b^{c^k}}$. At $(b, c) = (2, 3)$, $\alpha(2, 3) = \sum_{k \ge 1} 3^{-k} 2^{-3^k}$ is famously normal in base $2$ (Stoneham 1973; Bailey–Crandall 2002), and every nonconstant polynomial $P(\alpha(2, 3)) \in \mathbb{Q}[\alpha(2, 3)]$ is base-2 normal (`ST-11`, kernel-verified in this repository). In sharp contrast, the **reciprocal** $1/\alpha(2, 3)$ remains completely open for normality, simple normality, and $D^+ < 1$.

Factoring out the leading term gives $\alpha(2, 3) = \frac{1}{24} A(1/64)$, where for any integer $c \ge 2$ we define the lacunary power series and its reciprocal series
$$A_c(u) := \sum_{j \ge 0} c^{-j} u^{(c^j - 1)/(c - 1)}, \qquad G_c(u) := \frac{1}{A_c(u)} = \sum_{n \ge 0} g_n u^n, \qquad h_n := c^n g_n \in \mathbb{Z},$$
giving $1/\alpha(2, 3) = 24 \sum_{n \ge 0} h_n / 192^n$ ($192 = 3 \cdot 2^6$). Grouping reciprocal orbits by the non-$c$-divisible Lambert expansion defines the **normalized reciprocal Stoneham Lambert series**
$$L_c(z) := \sum_{\substack{m \ge 1 \\ c \nmid m}} \bigl(1 - G_c(z^m)\bigr) = \sum_{r \ge 1} c_r z^r, \qquad H_r := c^r c_r \in \mathbb{Z}, \qquad C_{3, 2} := L_3\!\left(\frac{1}{4}\right) = \sum_{r \ge 1} \frac{H_r}{12^r} = 0.099354181554147684854912533614\ldots$$
(evaluating the normalized $c = 3$ reciprocal Lambert series at $z = 1/4 = 2^{-2}$, audited in `GF-61`/`GF-71`).

> **Primary Open Problem 4A (`Open`):** Determine whether $1/\alpha(2, 3)$ is **normal in base $2$** — or, as a first breakthrough, prove **$D^+(1/\alpha(2, 3); 2) < 1$** or even **sublinear constant binary runs** ($o(N)$ after position $N$, beating `GF-71`'s sharp $\frac{1}{2} N + O((\log N)^2)$).
>
> **Primary Open Problem 4B (`Open`):** Prove that **$C_{3,2} = \sum_{r \ge 1} H_r / 12^r$ is irrational** (currently excluded from $\mathbb{Q}$ up to reduced denominator $2.978 \times 10^{116}$, with all classical Mahler, $p$-adic, and congruence-only routes blocked).

---

## 2. Sharpest Proved Results & Barriers in This Repository

| Result & Registry ID | Statement | Evidence Label |
|---|---|---|
| **Exact prime-power & composite eventual periodicity and minimal onsets (`GF-67`, `GF-71` C1–C2)** | `NormalityChecker/ReciprocalPeriodicity.lean` (2,796 lines, 46 public thms, `leanchecker`-replayed, zero external inputs): via finite-ring Hensel lifting over $\mathbb{Z}/p^t\mathbb{Z}$, $A_t = (1 - \lambda u) B$, inverse series $C = \sum (1 - B)^i$, LTE, and CRT, proves exact minimal eventual period $\operatorname{lcm}(2, c^{\max(0, t - c + 1)})$ mod $c^t$ ($c \ge 3$) and $2^{\max(0, t-2)}$ mod $2^t$ ($c = 2$) for BOTH $h_n$ (`recipCoeff_composite_minimalPeriod_and_onset`) and $H_r$ (`lambertCoeffInt_composite_minimalPeriod_and_onset`, `lambertCoeffInt_two_minimalPeriod_and_onset`), exact minimal onset $N_h = \deg C$ for $h_n$ and $N_H = 2t - 1$ for $H_r$ ($c \ge 3$, exact mod-8 exception at $c = 2, t = 3$), and exact congruence $H_r \equiv -h_r \pmod{c^t}$ for $r \ge 2t - 1$ (`lambertCoeffInt_modEq_neg_recipCoeff`). | `Kernel-verified` |
| **Foundational congruences & $\ell^1$ bound (`GF-58` #5, `GF-61`)** | `NormalityChecker/ExpansionArchitecture.lean`: $h_n \equiv (-1)^n \pmod c$ (`recipCoeff_modEq`), $v_p(g_n) = -n$ (`padicValRat_recipG`), $\sum |g_n| \le \frac{c-1}{c-2}$ for $c \ge 3$ (`sum_abs_recipG_le`), and $H_r \equiv (-1)^{r+1} \pmod c$ (`lambertCoeffInt_modEq`). | `Kernel-verified` |
| **Sharpened binary run bound for $1/\alpha(2, 3)$ (`GF-71` C4)** | Exploiting exact Stoneham prefix structure slashes `GF-61`'s $\frac{3}{2} N$ bound $3\times$ to $\|2^N / \alpha(2, 3)\| \ge 2^{-N/2 - O((\log(N+2))^2)}$, forcing every constant binary run after $N$ to have length $\le \frac{1}{2} N + O((\log N)^2)$, $\chi_N(1/\alpha(2,3)) \ge (\frac{1}{\log_2(3/2)} - o(1))\log_2 N$, and $1 - D_N \gg (\log N)/N$. | `Paper proof` (zero external inputs) + `Finite certificate` |
| **Natural boundary, non-Mahler theorem & $10^{116}$ exclusion for $C_{3,2}$ (`GF-71` C3)** | $L_c(z)$ has the unit circle $|z| = 1$ as a **natural boundary** for every $c \ge 2$; normalized $F(x) = L_c(cx)$ satisfies **no $k$-Mahler functional equation** for any $k \ge 2$; $C_{3,2}$ diverges termwise in both $\mathbb{Q}_2$ and $\mathbb{Q}_3$; and exact prefix certification rules out $C_{3,2} = u/v$ for every $1 \le v < 2.978799 \times 10^{116}$. | `Paper proof` (zero external inputs) + `Finite certificate` |
| **`ST-11` cofactor / protected-prime obstruction (`GF-71` C5)** | Proves why `ST-11`'s kernel-verified polynomial-normality machinery fails on rational functions $R(U_K/V_K)$ (including $1/\alpha(2,3)$): inverting $U_K/V_K$ replaces the fixed-support prime-power denominator $3^K 2^{3^K}$ by an uncontrollable prime-to-$6$ cofactor $U_K \asymp V_K^{d_Q}$ whose multiplicative order modulo $2$ destroys fixed-support exponential-sum estimates. | `Paper proof` + `ST-11` (`Kernel-verified` input) |

---

## 3. Exact Missing Mathematical Input

1. **For Problem 4A ($1/\alpha(2, 3)$):** Writing the $K$-th Stoneham truncation $\alpha_K = U_K / (3^K 2^{3^K})$, its reciprocal $1/\alpha_K = 3^K 2^{3^K} / U_K$ has a rapidly growing odd prime-to-$6$ denominator $U_K \asymp 3^K 2^{3^K - 3}$. **The exact missing estimate is a non-trivial exponential-sum bound on short orbits of $2^n \bmod U_K$:**
   $$\max_{1 \le |a| \le M} \left| \frac{1}{N} \sum_{n=0}^{N-1} e\!\left(\frac{a\, 3^K 2^{3^K + n}}{U_K}\right) \right| = o(1) \qquad \text{at } N \asymp 3^{K+1} \approx 3 \log_2 U_K,$$
   where the orbit length $N \approx 3 \log_2 U_K$ is **logarithmic** in the composite modulus $U_K$ (far below Korobov / Bourgain–Glibichuk–Konyagin / Shparlinski prime-modulus thresholds, and with $U_K$ lacking a growing protected $3$-power factor!). Even bounding a single non-trivial transition scale $o(N)$ requires showing $1/\alpha(2,3)$ has no $2$-adic rational approximations $p/2^M$ matching $\alpha_K^{-1}$ beyond $M + o(M)$ bits — i.e., **an effective $2$-adic Ridout-type improvement on $\mu_2(1/\alpha(2,3)) = 3$** on dyadic fractions.
2. **For Problem 4B ($C_{3,2}$):** Because $L_3(z)$ has a natural boundary $|z| = 1$ and is non-Mahler, standard Mahler-method transcendence (Nishioka / Adamczewski–Bell) and $p$-adic Padé convergence fail. What is missing is a **linear-form / Diophantine approximation construction adapted to eventually periodic $3$-adic coefficients with growing period $3^{t-2}$**, OR an explicit zero-free Padé/Hermite family overcoming the $3^{t(m-1)}$ Hankel mod-$3^t$ degeneracy (`GF-71` C3).

---

## 4. Explicit Countermodels & Dead Ends to Avoid

1. **Congruence-only irrationality proofs for $C_{3,2}$ are IMPOSSIBLE (`GF-71` C3):** `GF-71` constructs an explicit perturbation $\widetilde{H}_r = H_r + c^r d_r$ that satisfies **every single** prime-power congruence and exact eventual-periodicity law of `GF-67` mod $c^t$ for all $t \ge 1$, yet evaluates identically to the rational number $1$! Any irrationality proof for $C_{3,2}$ MUST use **Archimedean size / cancellation** of $H_r$ (not $c$-adic congruences alone).
2. **Naive Hankel / Mahler / $p$-adic methods fail for $C_{3,2}$ (`GF-71` C3):** Shifted $m \times m$ Hankel determinants of $H_r$ degenerate by a factor $p^{t(m-1)}$ modulo $p^t$ because of the exact eventual periodicity of `GF-67`; $L_c(cx)$ satisfies no $k$-Mahler equation; $\limsup |E_n|^{1/n} = c$ blocks naive tail-gap irrationality; and the series diverges termwise in $\mathbb{Q}_2$ and $\mathbb{Q}_3$.
3. **Dense-prefix windows and `ST-11` protected-prime transfer fail for $1/\alpha(2, 3)$ (`GF-61` Thm C3.5, `GF-71` C5):** Exponential period growth blocks dense-prefix rational-orbit windows (`GF-61`), and inverting $\alpha_K$ strips away the protected $3^K$ factor (`GF-71` C5).
4. **Worst-start uniform bounds fail on logarithmic orbit lengths $N \asymp \log_2 U_K$ (`GF-45` / Paper XV Prop 5.2):** Because $D_N(1/U_K; 2) \ge \frac{\min(N, \log_2 U_K - h)}{N} - 2^{-h}$, any proof of normality of $1/\alpha(2,3)$ MUST exploit the **specific starting numerator $3^K 2^{3^K} \bmod U_K$**, not a start-uniform bound on $(\mathbb{Z}/U_K\mathbb{Z})^\times$.

---

## 5. Exact Verification & Testbench Recipe

- **Kernel-verified Lean 4 core (on Linux `hail`, never WSL):**
  ```bash
  lake build NormalityChecker.ReciprocalPeriodicity NormalityChecker.ExpansionArchitecture
  lake env lean Audit.lean
  lake env leanchecker NormalityChecker.ReciprocalPeriodicity
  ```
- **Zero-float exact Python testbench:**
  ```bash
  python -B scripts/phase28_reciprocal_stoneham.py     # 24,266 exact checks (periods, onsets, natural boundary, 10^116 exclusion, N/2 runs)
  python -B scripts/phase27_reciprocal_stoneham.py     # 40,247 exact checks (GF-61 reciprocal Stoneham & C_{3,2} 30-digit dual-route encl)
  ```

---

## Governance Notice

This document is a public/internal research problem packet prepared within the `MathematicsResearch` repository. **No external researcher has been contacted, consulted, or asked to endorse this packet or any result cited herein.** All internal repository audits referenced above are cross-model AI reviews; **cross-model review is not independent human peer review.** Nothing in this packet alters any benchmark status in `docs/benchmarks/classical-constants.toml` (`BC-01`…`BC-50`).
