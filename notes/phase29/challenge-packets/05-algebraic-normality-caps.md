# Challenge Packet 05 — Lowering Computable Badly Approximable Normal Caps Below $M = 4$ (Linear) and $M = 7$ (Algebraic Functions) Toward $M = 2$

**Audience:** Harmonic analysis / Fourier decay on Cantor sets (Kaufman, Queffélec–Ramaré, Jordan–Sahlsten, Dolgopyat transfer operators), Diophantine approximation, and computable analysis\
**Repository Anchors:** `GF-46`, `GF-54`, `GF-61` (C5.B), `GF-63` (F1), `GF-70` (Track B)\
**Target Difficulty:** Sharply calibrated gap between constructive/computable modular-hyperbola caps (`M = 4` linear, `M = 7` algebraic) and the classical non-constructive cap `M = 2` (Queffélec–Ramaré 2003)\

---

## 1. Self-Contained Notation & Exact Open Problem

For an integer $M \ge 2$, let $F_M := \{[0; a_1, a_2, \dots] \in (0, 1) : 1 \le a_k \le M \text{ for all } k \ge 1\}$ denote the Cantor set of badly approximable reals with partial quotients bounded by $M$. Every $x \in F_M$ satisfies $q\|q x\| > \frac{1}{M + 2}$ for all $q \ge 1$. A real number $x$ is **Turing-computable** if an algorithm outputs a rational within $2^{-n}$ of $x$ on input $n \ge 1$, **absolutely normal** if it is normal in every integer base $b \ge 2$, and **algebraic-function absolutely normal** if **every** real number $y$ algebraic over $\mathbb{Q}(x)$ and transcendental over $\mathbb{Q}$ (in particular $P(x), R(x), \sqrt[d]{R(x)}$) is absolutely normal.

**Classical non-constructive landscape:** Kaufman (1980) constructed a Rajchman measure (polynomial Fourier decay $|\widehat{\mu}(\xi)| \ll |\xi|^{-\eta}$) on $F_M$ whenever $\dim_H(F_M) > 2/3$, which holds for **$M \ge 3$** (since $\dim_H(F_2) \approx 0.53128 < 2/3 < 0.70566 \approx \dim_H(F_3)$). Queffélec–Ramaré (2003) lowered the Fourier-decay threshold to $\dim_H(F_M) > 1/2$, reaching the optimal continued-fraction cap **$M = 2$** non-constructively (and Jordan–Sahlsten 2016, Hochman–Shmerkin 2015, Sahlsten–Stevens 2024, Baker–Banaji 2025, and Algom–Rodriguez Hertz–Wang 2026 establish power Fourier decay / absolute normality on non-constructive Cantor measures down to $M = 2$ and nonlinear smooth images).

By contrast, in the **Turing-computable** regime, `GF-46` $\to$ `GF-54` $\to$ `GF-61` $\to$ `GF-63` $\to$ `GF-70` lowered the explicit computable caps all the way to **$M = 4$** (plain absolute normality, zero external inputs) and **$M = 11$ (elementary) / $M = 7$ (Weil–Estermann)** for full algebraic-function absolute normality and computable real closed fields of arbitrary countable transcendence degree — and **proved exact completion barriers showing the current modular-hyperbola / slanted-strip architecture CANNOT reach $M \le 3$ (linear) or $M \le 6$ (algebraic/polynomial)**!

> **Primary Open Problem 5A (`Open` — Linear Computable Cap):** Construct a **Turing-computable** absolutely normal number $x \in F_3$ (breaking `GF-63`'s `M = 4` zero-Kloosterman cap), and ultimately **$x \in F_2$** (matching Queffélec–Ramaré 2003's classical cap `M = 2` computably).
>
> **Primary Open Problem 5B (`Open` — Algebraic-Function Computable Cap):** Lower the computable **algebraic-function** (or even polynomial) absolute-normality cap below **`M = 7`** (Weil–Estermann) and **`M = 11`** (zero external inputs) toward `M = 2` — in particular, break `GF-63`'s tangent-strip barrier $\mathcal{H}^{7/8}(F_6) = 0$ at $M = 6$ (or $\mathcal{H}^{13/14}(F_{10}) = 0$ without Kloosterman bounds).

---

## 2. Sharpest Proved Results & Exact Completion Barriers in This Repository

| Result & Registry ID | Statement | Evidence Label |
|---|---|---|
| **Zero-Kloosterman linear cap $M = 4$ (`GF-63` F1.3)** | For degree 1 (ordinary absolute normality + rational-affine consequences), $p \mapsto -\bar{p} \pmod q$ gives horizontal-strip count $\le \lfloor W_0 \rfloor + 1$ ($\rho = 0$, zero external inputs), lowering the Frostman threshold to $s > 3/4$ and certifying $\Sigma(4, 90, 39/50) > 1$ (55 digits) for a Turing-computable absolutely normal $x \in F_4$ ($q\|qx\| > 1/6$). **Optimal** within this framework against $\mathcal{H}^{3/4}(F_3) = 0$. | `Paper proof` (zero external inputs) + `Finite certificate` |
| **Unified algebraic-function caps $M = 11$ / $M = 7$ & arbitrary countable transcendence degree (`GF-61` C5.B, `GF-63` F1, `GF-70` B1–B2)** | Combining tangent-strip modular hyperbola counting (threshold $(4 - \rho)/(5 - 2\rho) \in \{13/14, 7/8\}$), Sturm-certified pole-free cylinder localization, and implicit $|g'''|$ algebraic branch bounds produces a Turing-computable transcendental $x \in F_{11}$ ($q\|qx\| > 1/13$, $L = 220, s = 93/100$, **zero external analytic inputs**) and $x \in F_7$ ($q\|qx\| > 1/9$, $L = 84, s = 22/25$, **Weil–Estermann only**) such that every transcendental real algebraic over $\mathbb{Q}(x)$ is absolutely normal — plus a single uniformly computable algebraically independent sequence in $F_M^{\mathbb{N}}$ realizing computable real closed fields of **every positive finite or countably infinite transcendence degree**. | `Paper proof` + `Finite certificate` (`External input`: Weil 1948 / Estermann 1961 for $M = 7$ ONLY) |
| **Three-state Lagrange-sharpening subshifts (`GF-70` B3)** | Forbidding the single word `(1, M, 1)` strictly beats $F_M$'s sharp limiting Lagrange infimum uniformly for all $q \ge 1$: computable plain normality on $F_{4, \neg(1,4,1)}$ ($q\|qx\| > 22/117 > 1/(4 + 2/\sqrt{5})$) and algebraic-function normality on $F_{7, \neg(1,7,1)}$ ($> 34/285$) and $F_{11, \neg(1,11,1)}$ ($> 50/621$). | `Paper proof` + `Finite certificate` |
| **Certified Hausdorff & multi-block barriers (`GF-63` F1.6–F1.7, `GF-70` B4)** | Certified zero-float transfer-operator upper bounds prove $\mathcal{H}^{3/4}(F_3) = 0$, $\mathcal{H}^{4/5}(F_4) = 0$, $\mathcal{H}^{7/8}(F_6) = 0$, and $\mathcal{H}^{13/14}(F_{10}) = 0$. Theorem F1.7 proves **$k$-block / $2m$-th moment large sieves have the EXACT same Frostman threshold** as two-block large sieves (no gain from $k > 2$ without Cantor-aware denominator counting). | `Paper proof` (zero external inputs) + `Finite certificate` |

*(Historical priority check note: as flagged in `GF-70` and `publication-ledger.md`, formal human MathSciNet/zbMATH comparison of computable constructions against Figueira–Nies 2015, Scheerer 2017–2019, and Becher–Heiber–Slaman remains a mandatory pre-release gate for Paper XVI.)*

---

## 3. Exact Missing Mathematical Input

To break past `M = 4` (linear) and `M = 7` (algebraic) toward `M = 2`, a computable proof MUST replace denominator-agnostic modular-hyperbola completion by an **explicitly computable** version of one of two known non-constructive Fourier-decay engines:

> **Route I — Effective Cantor-Aware Denominator Counting (Kaufman 1980 / Queffélec–Ramaré 2003):**
> Extract explicit, computable rational constants $(C, \eta, \xi_0)$ in the Cantor-aware double-sum estimate over continued-fraction denominators $q \in \mathcal{Q}_M(R)$:
> - For **$M = 3$ (linear)**, certify an effective Cantor-density exponent $\sigma > 1/2$ in Kaufman's denominator-pair bound ($\sum_{q_1, q_2 \in \mathcal{Q}_3(R)} \cdots$ beating the $s > 3/4$ completion floor down to $s > 2/3 < \dim_H(F_3)$).
> - For **$M = 2$ (linear)**, make Queffélec–Ramaré (2003)'s $2$-block / transfer-operator main term $R_1^{2s - 1} W_0$ (threshold $s > 1/2 < \dim_H(F_2) \approx 0.53128$) completely **effective** with explicit rational constants and a computable rational Gibbs/equilibrium measure approximation.
> - For **$M = 6$ (algebraic)**, certify a Cantor-aware tangent-strip saving $\kappa < 11/18$ (beating the per-$q$ completion floor $7/8 > \dim_H(F_6)$).
>
> **Route II — Effective Dolgopyat Spectral-Gap / Lasota–Yorke Bounds (Sahlsten–Stevens 2024 / Baker–Banaji 2025 / Algom–Rodriguez Hertz–Wang 2026):**
> Derive explicit computable constants $(C_0, \eta, \xi_0)$ — **uniform over algebraic branches** with bounded $|g''|, |g'''|$ (via `GF-70` B1's effective resultant localization) — for the twisted Gauss-map transfer operator $\|\mathcal{L}_{s + i\xi}^n\|_{C^1} \le C_0 |\xi|^{-\eta}$ on $F_M$ ($M \in \{2, 3, 6\}$). Because every existing Dolgopyat argument uses compactness/contradiction or ineffective UNI constants, **making the UNI cancellation angle and Lasota–Yorke contraction constants explicit rationals** is the exact missing step to unlock computable $M = 2$ simultaneously for BOTH linear and algebraic functions!

---

## 4. Explicit Countermodels & Dead Ends to Avoid

1. **Multi-block ($k \ge 3$) or $2m$-th moment large sieves WITHOUT Cantor-aware counting (`GF-63` Thm F1.7):** Hölder invariance proves the $k$-block / $2m$-th moment Frostman threshold is **identically equal** to the two-block threshold — adding more blocks buys zero cap reduction unless the denominator sum actively exploits the fractal sparsity of $\mathcal{Q}_M(R)$.
2. **Per-$q$ completion of tangent strips for nonlinear functions (`GF-63` Thm F1.6(a)):** Any per-$q$ modular completion using Kloosterman exponent $\rho = 1/2$ hits the exact wall $s^*_{\mathrm{tan}} = 7/8 > \dim_H(F_6)$ (certified $\mathcal{H}^{7/8}(F_6) = 0$); even an idealized zero-error completion $\rho = 0$ hits $s^*_{\mathrm{tan}} = 4/5 > \dim_H(F_4)$ (certified $\mathcal{H}^{4/5}(F_4) = 0$).
3. **Forbidding `44` does not improve $F_4$'s Lagrange constant (`GF-70` B3):** The periodic expansion $[0; \overline{4, 1}]$ avoids `44` completely while still attaining the exact bottom of $F_4$'s Markov/Lagrange spectrum; one must forbid `(1, M, 1)` (the three-state subshift) to gain a strict uniform margin.
4. **In-principle vs. practical computation (`GF-70` B4.2):** Naive execution of the $L^2$-potential leaf quadrature tree is doubly exponential in digit depth (illustrated by `GF-70` B4's 16-digit / 256-leaf finite prototype); practical fast digit extraction for badly approximable normal numbers is a separate complexity problem beyond Turing computability.

---

## 5. Exact Verification & Testbench Recipe

- **Zero-float exact Python testbench (AST-verified zero floats in all exact certificates):**
  ```bash
  python -B scripts/phase28_algebraic_normality.py     # 37/37 deterministic lines (M=11/7 algebraic, subshifts, 16-digit prototype, barriers)
  python -B scripts/phase27_constructive_modular.py    # 54,966 zero-float checks (M=13, M=11/7, M=4 zero-Kloosterman, H^s(F_M)=0 barriers)
  python -B scripts/phase26_constructive_spectra.py    # 39 exact transfer-operator certificate counters (GF-54 M=14/8)
  ```
- **Current Lean 4 status:** `NormalityChecker/ModularHyperbolaBijection.lean` (Phase 29 track) targets formalizing `GF-63`'s zero-Kloosterman bijection and transfer-operator monotonicity; Paper XVI v1.0 (`papers/16-computable-badly-approx-normality/`) currently consists entirely of `Paper proof` + `Finite certificate`.

---

## Governance Notice

This document is a public/internal research problem packet prepared within the `MathematicsResearch` repository. **No external researcher has been contacted, consulted, or asked to endorse this packet or any result cited herein.** All internal repository audits referenced above are cross-model AI reviews; **cross-model review is not independent human peer review.** Nothing in this packet alters any benchmark status in `docs/benchmarks/classical-constants.toml` (`BC-01`…`BC-50`).
