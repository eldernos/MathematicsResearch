# Phase 27 Stage 0.2 — Independent Deep Mathematical Audit 5 (`GF-49`)

- **Audited target:** `GF-49` — Optimal Toeplitz Determinant-Rate Characterization $a_*$ and Kleene-Recursion Non-Effectivity Theorem (Phase 26 Track A: `A2`, `A3`, `A3.4`, `A4`, `A6`).
- **Primary files audited:**
  - `notes/phase26/toeplitz-determinants-and-uniformity.md` (§0, §2 `A2` & `A2.6`, §3 `A3` & `A3.4`, §4 `A4`, §6 `A6`, §10–§11)
  - `scripts/phase26_toeplitz_uniformity.py` (executed directly on Windows; full AST and exact-arithmetic audit)
  - `docs/registry/GF.toml` (`GF-49` entry, lines 872–897)
- **Cross-referenced for external inputs and consistency:** `docs/registry/AC.toml` (`AC-11`), `notes/phase17/limitations-and-undecidability.md`, `NormalityChecker/ToeplitzDeterminants.lean` (declaration-name presence check), and `notes/phase26/reviews/track-a-review.md` (read for context; all proofs and checks below were independently reconstructed).
- **Disclaimer:** **Cross-model review is not independent human peer review.** This report is an independent machine audit and cannot replace refereeing by human specialists in uniform distribution, harmonic analysis, and computability theory, nor does it alter any benchmark status in `BC-01`…`BC-50`.

---

## Verdict: **VALIDATED WITH REFINEMENTS**

| Severity | Count |
| --- | ---: |
| **Critical** | 0 |
| **Major** | 0 |
| **Minor** | 7 |

Every core theorem in `GF-49` (§2 `A2` & `A2.6`, §3 `A3` & `A3.4`, §4 `A4`, §6 `A6`) survived independent adversarial reconstruction with **zero mathematical gaps**. In particular:

1. **Self-contained constant-density Szegő–Kolmogorov–Krein transfer (§2):** Lemma 2.2 ($\mu_{ac} = a(\mu)\lambda$ for arbitrary, not necessarily ergodic, $T_b$-invariant probability measures $\mu$), Lemma 2.3 ($h$-independence of $(M_h)_*\mu$ for all $h \in \mathbb{Z}\setminus\{0\}$, including $|h| > 1$, $h < 0$, and $\gcd(h, b) > 1$), Proposition 2.4 (the self-contained outer-function proof), Theorem 2.1, Lemma 2.5 (atom-safe open-interior transfer), Lemma 2.6, and Proposition 2.7 ($a(\mu) = \mu(\mathcal{N}_b)$ without ergodic decomposition or Birkhoff's theorem) are all mathematically airtight.
2. **Optimal-rate identity and separation (§3.1–§3.3):** Theorem 3.1 (exact equality $\sup_{r(N)\to\infty,\,1\le r(N)\le N} \liminf_N (\det G_{N,r(N)}(h))^{1/r(N)} = a_*$, attainment by diagonal extraction, optimality of every slower schedule tending to $\infty$, fixed-$m$ $\lambda_{\min}$ identity, and $h$-independence) and Proposition 3.2 (biased Bernoulli $p \in (0,1)\setminus\{\frac12\}$, explicit bound $D(\mu_p) < 1$ with value $8/9$ at $p = 1/3$, and exact dyadic enclosure $D(\mu_{1/3}) \in [0.239065, 0.247017]$) are completely sound.
3. **Borel complexity, `AC-11` transfer, and Kleene-recursion diagonalization (§3.4):** Proposition 3.4 (Ki–Linton $\boldsymbol{\Pi}^0_3$-completeness and `AC-11`'s base-$2 \to b \ge 2$ transfer via $C_b$ and $L_b$), Proposition 3.5, and Proposition 3.6 (the Kleene Recursion Theorem diagonalization on de Bruijn cycles) are completely sound as stated. In auditing Proposition 3.6, we additionally identified an explicit uniformly computable schedule $A_{\rm norm}(e, N)$ that **is** optimal on every *normal* digit-oracle program $e$ (while staying bounded on non-normal programs, thus triggering Item 1 of Proposition 3.6); this confirms that Proposition 3.6's exact quantifier wording (line 483) is sharp and motivates tightening the summary table wording in row `A3.4` (**m1**).
4. **Controls, sharpness, regularization, and fixed-dimension theorems (§4, §6):** Propositions 4.1 & 4.3, Theorem 4.2, and Theorems 6.1–6.4 (with Corollary 6.2.1) are mathematically sound.
5. **Companion script & registry:** `python -B scripts/phase26_toeplitz_uniformity.py` exited with code `0` on Windows (6.9 s), matching every count in the note and `GF-49` (**77,250 total**: **77,052 `[exact]`** with AST-verified zero floating-point literals/calls/divisions + **198 `[finite]`**). All 11 Lean declarations listed in `GF-49` are present in `NormalityChecker/ToeplitzDeterminants.lean` (1,810 lines).

All 7 findings below are non-blocking **Minor** refinements to summary quantifiers, hypotheses, exposition, and registry metadata.

---

## Classified Findings

### Critical Findings

None (`0`).

### Major Findings

None (`0`).

### Minor Findings

#### m1 — Summary quantifier precision in Table row `A3.4` vs. Proposition 3.6 (sharpness boundary via $A_{\rm norm}$)
- **Location:** `notes/phase26/toeplitz-determinants-and-uniformity.md:26` (compare with lines 477–483).
- **Observation:** Proposition 3.6 itself is stated with exact quantifiers (line 483): *"an algorithm that maps **every digit-oracle program** to a total schedule tending to $\infty$ fails to be optimal on some program of a normal number."* By contrast, Results-at-a-glance row `A3.4` (line 26) abbreviates this to *"a Kleene-recursion-theorem diagonalization of the de Bruijn construction defeats every candidate algorithm on a normal number"*.
- **Why this distinction matters:** On the restricted subclass of **normal** digit-oracle programs alone, a uniformly computable optimal schedule **does exist**! Specifically, for any digit-oracle program $e$ and $N \ge 1$, let $M = \lceil \log_b(4N) \rceil$, form the exact rational truncations $\hat t_n = \sum_{j=0}^{M-1} \varphi_e(n+j) b^{-j-1}$ ($0 \le n < N$, satisfying $0 \le t_n - \hat t_n \le b^{-M} \le \frac{1}{4N}$), compute their exact rational extreme discrepancy $\hat D_N$, and put $\tilde D_N(e) := \hat D_N + \frac{1}{2N} \in [D_N(x_e; b), D_N(x_e; b) + \frac{1}{N}]$. Define the total computable function
  $$A_{\rm norm}(e, N) := \min\Bigl(N,\ 1 + \Bigl\lfloor \frac{1}{4\pi\sqrt{\tilde D_N(e)}} \Bigr\rfloor\Bigr).$$
  For **every** digit-oracle program $e$ whose real $x_e$ is normal in base $b$, $D_N(x_e; b) \to 0 \implies \tilde D_N(e) \to 0 \implies A_{\rm norm}(e, N) \to \infty$ and $\pi(A_{\rm norm}(e, N) - 1) D_N(x_e; b) \le \frac14 \sqrt{\tilde D_N(e)} \to 0$, so $(\det G_{N, A_{\rm norm}(e, N)}(1))^{1/A_{\rm norm}(e, N)} \to 1 = a_*(x_e)$ by Corollary 5.4. On Proposition 3.6's fixed point $e^*$, $A_{\rm norm}$ does not contradict Proposition 3.6: stage 1 never terminates, $x_{e^*}$ is periodic ($\beta_1^\infty$, non-normal), and $A_{\rm norm}(e^*, \cdot)$ stays bounded, falling cleanly into Item 1 of Proposition 3.6 rather than Item 2.
- **Recommended refinement:** Tighten line 26 to *"defeats every candidate algorithm (on a normal number whenever the algorithm maps every digit-oracle program to a total schedule tending to $\infty$)"*, and consider adding a two-sentence remark after Proposition 3.6 noting $A_{\rm norm}$ to show that requiring $r_e(N) \to \infty$ on all digit-oracle programs is genuinely essential for a normal-number counterexample.

#### m2 — Implicit probability-measure hypothesis in Lemma 2.2(2)–(3) and $d_0(\rho)$ convention in §0
- **Location:** `notes/phase26/toeplitz-determinants-and-uniformity.md:52, 272–273`.
- **Issue:** Lemma 2.2(3) (line 273) states *"If $\mu$ is $T_b$-invariant, then $\mu_{ac} = a(\mu)\lambda$ with $a(\mu) = \mu_{ac}(\mathbb{T}) \in [0, 1]$"*, omitting the word *probability* (unlike Proposition 2.7 line 379, which explicitly writes *"every $T_b$-invariant probability measure $\mu$"*). For a general finite positive $T_b$-invariant measure (e.g. $2\lambda$), $a(\mu) \in [0, \mu(\mathbb{T})]$. Similarly, §0 line 52 states *"with $d_0 = 1$"* for orbit vectors, whereas Proposition 2.4 applies to arbitrary finite positive measures $\rho$ where $d_0(\rho) = \rho(\mathbb{T})$ (Proposition 2.4's proof never assumes $d_0(\rho) = 1$, so there is no gap).
- **Recommended refinement:** Add *"probability measure"* to Lemma 2.2(2)–(3), and add *"($d_0(\rho) = \rho(\mathbb{T})$ for a general finite positive measure $\rho$)"* in §0 line 52.

#### m3 — Omitted $P_k \ge 3$ threshold in Proposition 3.5's final inequality
- **Location:** `notes/phase26/toeplitz-determinants-and-uniformity.md:469`.
- **Issue:** Line 469 writes $\bigl((4\pi^2 + 1) 4^{-P_k}\bigr)^{(r - P_k)/r} \le \bigl((4\pi^2 + 1) 4^{-P_k}\bigr)^{1/2}$. Because $(r - P_k)/r \ge 1/2$, this step requires the base $(4\pi^2 + 1)4^{-P_k} \le 1$, which holds once $P_k \ge 3$ (since $4\pi^2 + 1 \approx 40.48 \in (4^2, 4^3)$, i.e. all $k \ge 2$ for $b = 2$ and all $k \ge 1$ for $b \ge 3$). Proposition 3.6 (line 493) explicitly notes *"once $P_k \ge 3$"*; Proposition 3.5 omits it (harmless for the $k \to \infty$ limit, but slightly imprecise at $b = 2, k = 1$).
- **Recommended refinement:** Add *"for $P_k \ge 3$"* (or *"for $k \ge 2$"*) on line 469.

#### m4 — Two minor proof-exposition completions in §6 (Theorem 6.1 for $r > N$; Theorem 6.2(2) at $\delta = 1/2$ and $1 - \sigma = 1/4$)
- **Location:** `notes/phase26/toeplitz-determinants-and-uniformity.md:701–703, 721, 730`.
- **Issue:**
  1. Theorem 6.1 (line 701) states the supremum over $r(N) \to \infty$ without imposing $r(N) \le N$, and line 703 says *"repeat the proof of Theorem 3.1"*. Because $G_{N,r}^{(t)} = T_r((1-t)\nu_N + t\lambda)$ is strictly positive definite even for $r > N$, Corollary 1.5(2) for the orbit matrix alone should be briefly noted to extend to $T_r(\rho_N)$ via the unitary shift $f(\theta) \mapsto e(\theta)f(\theta)$ in $L^2(\rho_N)$, so $(\det G_{N,r}^{(t)})^{1/r} \le (\det G_{N,m}^{(t)})^{1/m}$ holds for all $1 \le m \le r$ (including $r > N$).
  2. In Theorem 6.2(2) (line 730), at the boundary $\delta = 1/2$ one has $\cos(\pi(\delta + \varepsilon')) < 0$ for $\varepsilon' > 0$. Writing $\mu_N(A)\cos\theta - (1 - \mu_N(A)) = \mu_N(A)(1 + \cos\theta) - 1$ (using $1 + \cos\theta \ge 0$) makes substituting $\mu_N(A) \ge 1 - \delta - \varepsilon'$ valid uniformly including $\delta = 1/2$. Likewise, on line 721 at $1 - \sigma = 1/4$, if $|S_{N_i}(1)| \uparrow 3/4$ strictly from below, taking $\ell = 1/2$ in Item 1 yields $D^+ \ge 1 - \frac12 - \frac14 = \frac14 = 1 - \frac32((1-\sigma)/2)^{1/3}$.
- **Recommended refinement:** Add one clarifying phrase to each of lines 703 and 730.

#### m5 — Registry `inputs` attribution precision in `GF-49`
- **Location:** `docs/registry/GF.toml:894`.
- **Issue:** Line 894 writes `"Ki–Linton (1994) and AC-11 (for Π^0_3-completeness)"` and `"Helson–Lowdenslager (1958) (for multilevel/time-shift upper-direction classification)"`. More precisely:
  - Ki–Linton (1994) establishes Borel $\boldsymbol{\Pi}^0_3$-completeness (Prop. 3.4(2)), whereas `AC-11` establishes non-computability, non-c.e., and non-co-c.e. recognition on digit-oracle codes (Prop. 3.4(3)), not $\Pi^0_3$-completeness.
  - Helson–Lowdenslager (1958) is cited for the multilevel Toeplitz upper bound (Prop. 1.7(3)), whereas general Szegő–Kolmogorov–Krein (Theorem S) is used for the time-shift positive rate (Prop. 1.8(5)).
  - Base-$b$ Champernowne normality (used in Prop. 4.3 and the $b \ge 2$ transfer of `AC-11`) and Marcovecchio (2009) (used for the $\ln 2$ comparison in §6.2/§7.3) appear in note §10 (lines 945, 952) and could be mirrored in `inputs` for full parity.
- **Recommended refinement:** Separate the attributions for Ki–Linton (1994), `AC-11`, Helson–Lowdenslager (1958), and Theorem S in `docs/registry/GF.toml:894`.

#### m6 — Minor notational and computability-uniformity polishes (Prop. 2.4, Prop. 3.4(2), Prop. 4.3)
- **Location:** `notes/phase26/toeplitz-determinants-and-uniformity.md:313, 454, 527`; `docs/registry/GF.toml:878`.
- **Details:**
  - *Prop. 2.4 (line 313):* $F(0)$ denotes the value of the holomorphic extension at the origin of $\mathbb{D}$ (i.e. $\hat F(0)$), whereas $F$ is simultaneously written as a function on $\mathbb{T}$. Standard in Hardy-space proofs, though distinguishing $F_{\mathbb{D}}(0)$ avoids any collision with $F(t)|_{t=0}$.
  - *Prop. 3.4(2) (line 454) and `GF-49` (line 878):* Boldface $\boldsymbol{\Pi}^0_3$ is standard for the Borel hierarchy, distinguishing it visually from the lightface arithmetical class $\Pi^0_3$ on line 457.
  - *Prop. 4.3 (line 527):* For every *individual* computable $\alpha \in (0, 1)$, $z_k = \lfloor k\alpha/(1-\alpha) \rfloor$ is indeed computable (non-uniformly by cases: $\alpha \in \mathbb{Q}$ vs. $\alpha \notin \mathbb{Q}$, since $k\alpha/(1-\alpha) \notin \mathbb{Z}$ for irrational $\alpha$ and $k \ge 1$). If uniform computability in a Cauchy name of $\alpha$ is ever needed in a manuscript version, using rational $1/k$-approximations $r_k$ to $\alpha$ avoids the integer discontinuity of $\lfloor\cdot\rfloor$.

#### m7 — Track A note disclaimer predates Track H1 Lean formalization
- **Location:** `notes/phase26/toeplitz-determinants-and-uniformity.md:7`.
- **Issue:** Line 7 states *"No result in this note is `Kernel-verified`; §1.6 gives uncompiled Lean 4 statements for Track H."* Subsequently, Track H1 formalized the finite-dimensional foundations in `NormalityChecker/ToeplitzDeterminants.lean` (registered in `GF-49` as `status = "lean+paper"`). There is no overclaim (the asymptotic results in §§2–3, 5–7 remain `Paper proof`), only a chronological sync note to update if the Track A note is maintained as the master reference for `GF-49`.

---

## Line-by-Line Independent Audit of §§2–3 (and §§4, 6)

### Section 2 (`A2` & `A2.6`): Determinant-to-Uniformity Transfer (lines 255–389)

- **Theorem 2.1 statement (lines 257–265):** Verified. Since $\det G_{N,r} = 0$ for $r > N$ (Proposition 1.6), $\liminf (\det G_{N,r(N)}(h))^{1/r(N)} \ge c > 0$ automatically forces $r(N) \le N$ for all sufficiently large $N$.
- **Lemma 2.2 (lines 269–283) — non-ergodic subtlety check:**
  - *Item 1 (line 277):* Verified. On $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $T_b(t) = bt \bmod 1$ is continuous, $T_b(t_n) = t_{n+1}$, and $\|(T_b)_*\mu_N - \mu_N\|_{TV} = \frac1N \|\delta_{t_N} - \delta_{t_0}\|_{TV} \le 2/N$, so every weak-$*$ limit $\mu \in C_b(x)$ satisfies $(T_b)_*\mu = \mu$.
  - *Item 2 (lines 278–280):* Verified for **arbitrary (not necessarily ergodic)** $T_b$-invariant $\mu$. For $\mu_{ac}$, $\lambda(E) = 0 \implies \lambda(T_b^{-1}E) = \lambda(E) = 0 \implies ((T_b)_*\mu_{ac})(E) = 0$, so $(T_b)_*\mu_{ac} \ll \lambda$. For $\mu_s$ concentrated on a Borel $\lambda$-null set $Z$, on each half-open arc $I_j = [j/b, (j+1)/b)$ the restriction $T_b|_{I_j} : I_j \to [0, 1)$ is an affine bijection $t \mapsto bt - j$ whose inverse $y \mapsto (y+j)/b$ is continuous; hence $T_b(Z \cap I_j)$ is **genuinely Borel** (not merely analytic) with $\lambda(T_b(Z \cap I_j)) = b\lambda(Z \cap I_j)$, giving $T_b(Z)$ Borel and $\lambda(T_b(Z)) \le b\lambda(Z) = 0$. Since $T_b^{-1}(\mathbb{T} \setminus T_b(Z)) \subseteq \mathbb{T} \setminus Z$, $(T_b)_*\mu_s$ is concentrated on $T_b(Z)$, hence $(T_b)_*\mu_s \perp \lambda$. Uniqueness of the Lebesgue decomposition yields $(T_b)_*\mu_{ac} = \mu_{ac}$ and $(T_b)_*\mu_s = \mu_s$.
  - *Item 3 (line 281):* Verified for **arbitrary (not necessarily ergodic)** $T_b$-invariant probability measures $\mu$ (see **m2** for stating "probability"). Writing $\mu_{ac} = w\,d\lambda$ with $w \in L^1(\lambda)$, invariance gives $\widehat{\mu_{ac}}(k) = \int e(-kbt)\,d\mu_{ac} = \widehat{\mu_{ac}}(bk) = \widehat{\mu_{ac}}(b^j k)$ for all $j \ge 0$. For $k \ne 0$, $|b^j k| \to \infty$ (as $b \ge 2$), so Riemann–Lebesgue forces $\widehat{\mu_{ac}}(k) = 0$. Fourier uniqueness on $\mathbb{T}$ (via Stone–Weierstrass and Riesz representation) gives $\mu_{ac} = \widehat{\mu_{ac}}(0)\lambda = a(\mu)\lambda$. Ergodicity of $\mu$ is never needed because $\lambda$ itself is ergodic (indeed mixing) for $T_b$.
- **Lemma 2.3 (lines 285–295) — adversarial check for $|h| > 1$, $h < 0$, and $\gcd(h, b) > 1$:**
  - Verified in full generality for EVERY $h \in \mathbb{Z} \setminus \{0\}$.
  - Three independent ingredients combine:
    1. $(M_h)_*\lambda = \lambda$ for all $h \ne 0$ (immediate via $\widehat{(M_h)_*\lambda}(k) = \int e(-kht)\,d\lambda = \mathbf{1}_{kh=0} = \mathbf{1}_{k=0}$, or via $M_{|h|}^{-1}(E) = \bigcup_{j<|h|} (E+j)/|h|$ plus reflection invariance for $h < 0$).
    2. $(M_h)_*\mu_s \perp \lambda$ for all $h \ne 0$: $M_h$ is $|h|$-to-1 and piecewise affine with slope $h$, so for any Borel $\lambda$-null $Z$ carrying $\mu_s$, $M_h(Z)$ is a finite union of Borel affine images (composed with reflection when $h < 0$) and satisfies $\lambda(M_h(Z)) \le |h|\lambda(Z) = 0$; $M_h$ cannot convert singular mass into absolutely continuous mass, even when $\gcd(h, b) > 1$ (e.g. a base-4 Cantor measure on digits $\{0, 2\}$ pushed forward by $M_2$ stays supported on a dimension-$1/2$ null set).
    3. Crucially, for a *non*-$T_b$-invariant measure $\mu$, the Szegő rate $\exp\int\log w\,d\lambda$ is **not** $M_h$-invariant (e.g. $w_\mu = 2\mathbf{1}_{[0,1/2)}$ has Szegő rate $0$ at $h=1$ vs. $1$ at $h=2$, since $w_\nu(\theta) = \frac12(w_\mu(\theta/2) + w_\mu((\theta+1)/2)) \equiv 1$). Here $T_b$-invariance of $\mu$ forces $w_\mu \equiv a(\mu)$ to be constant a.e. (Lemma 2.2(3)), so the averaging formula $w_\nu(\theta) = \frac{1}{|h|}\sum_{j=0}^{|h|-1} w_\mu((\pm\theta+j)/|h|)$ preserves the constant value $a(\mu)$ identically. (Cross-check: this also aligns with Wall's theorem that $x \in \mathcal{N}_b \iff hx \in \mathcal{N}_b$ for all nonzero integers $h$.)
- **Proposition 2.4 (lines 299–318) — self-contained constant-density Szegő–Kolmogorov–Krein:**
  - *Item 1 (line 306):* $T_m(\rho) = a I_m + T_m(\rho_s) \succeq a I_m$ gives $D_m(\rho)^{1/m} \ge a$, and Parseval gives $\int |p|^2\,d\rho \ge a \int |p|^2\,d\lambda \ge a$ for monic $p$, so $d_m(\rho) \ge a$. Exact.
  - *Item 2 (lines 308–317):* Checked every analytic step:
    - Inner regularity of finite Borel $\rho_s$ on compact metric $\mathbb{T}$ yields compact $K$ with $\lambda(K) = 0$ and $\rho_s(\mathbb{T} \setminus K) < \varepsilon$; outer regularity of $\lambda$ yields open $U \supseteq K$ with $\lambda(U) < \varepsilon/M$; smooth Urysohn gives $\varphi \in C^\infty(\mathbb{T})$, $0 \le \varphi \le 1$, $\varphi|_K = 1$, $\operatorname{supp}\varphi \subset U$, hence $\int \varphi\,d\lambda < \varepsilon/M$.
    - Setting $u = -M\varphi \in C^\infty(\mathbb{T}, \mathbb{R})$ and $\widehat{\tilde u}(k) = -i\,\mathrm{sgn}(k)\hat u(k)$: rapid decay ensures $\tilde u \in C^\infty(\mathbb{T})$; conjugate symmetry $\widehat{\tilde u}(-k) = i\,\mathrm{sgn}(k)\overline{\hat u(k)} = \overline{\widehat{\tilde u}(k)}$ and $\widehat{\tilde u}(0) = 0$ verify that $\tilde u$ is **real-valued**.
    - $G = u + i\tilde u$ satisfies $\hat G(k) = (1 + \mathrm{sgn}(k))\hat u(k)$, vanishing for $k < 0$ with $\hat G(0) = \hat u(0) = -M\int\varphi\,d\lambda$ and $\sum_{k \ge 0} |\hat G(k)| < \infty$, hence extends holomorphically to $\mathbb{D}$ and continuously to $\overline{\mathbb{D}}$.
    - $F = e^G \in C^\infty(\mathbb{T})$ extends to $F_{\mathbb{D}} = e^{G_{\mathbb{D}}}$ on $\overline{\mathbb{D}}$; Cauchy's theorem (via $r \uparrow 1$ or uniformly convergent power series $\sum G_{\mathbb{D}}^n/n!$) gives $\hat F(k) = 0$ for $k < 0$ and $\hat F(0) = F_{\mathbb{D}}(0) = e^{\hat u(0)} > e^{-\varepsilon} > 0$ (see **m6**). Since $\tilde u$ is real, $|F| = e^u = e^{-M\varphi} \le 1$ everywhere and $= e^{-M}$ on $K$.
    - Uniform convergence $P_n \to F$ yields polynomials $q_n = P_n/\hat F(0)$ with $q_n(0) = 1$ satisfying $\lim_n \int |q_n|^2\,d\rho \le e^{2\varepsilon}(a + e^{-2M}\rho_s(\mathbb{T}) + \varepsilon)$.
    - For $m \ge \deg q_n$, $p(z) = z^m \overline{q_n(1/\bar z)}$ is monic of degree $m$ with $|p| = |q_n|$ on $\partial\mathbb{D}$, so $d_m(\rho) \le \int |q_n|^2\,d\rho$ for all $m \ge n$. Letting $M \to \infty$ then $\varepsilon \to 0^+$ gives $\limsup d_m(\rho) \le a$, hence $d_m(\rho) \to a$.
    - Cesàro step for $D_m(\rho)^{1/m} = (\prod_{j<m} d_j(\rho))^{1/m}$: verified across all three regimes ($a > 0$; $a = 0$ with $d_j > 0$ via $\log d_j \to -\infty$ or AM–GM; and $a = 0$ with some $d_{j_0} = 0$, where $D_m = 0$ for $m > j_0$). **Completely airtight.**
- **Proof of Theorem 2.1 (lines 330–340):** Both the monotone-root proof (via Corollary 1.5(2)) and the Hadamard–Fischer variant (line 340, including the $D_m(\nu) = 0$ contradiction using $\lfloor r/m \rfloor / r \ge 1/(2m)$ for $r \ge m$) are completely rigorous.
- **Lemma 2.5 (lines 344–360):** Verified, including the grid-arc boundary check in item 2: for $J = [u, u+\ell)$ with $2/K < \ell < 1$, $a = \lceil Ku \rceil$ and $b' = \lfloor K(u+\ell) \rfloor$ satisfy $1 \le b' - a \le K - 1$ and $(b' - a)/K \ge \ell - 2/K$, while $\ell \le 2/K$ and $\ell = 1$ hold trivially. The open-interior argument cleanly avoids boundary atoms at $b$-adic rationals.
- **Lemma 2.6 (lines 364–375):** Verified, including connectedness of $C_b(x)$ in $\mathcal{P}(\mathbb{T})$ from $W_1(\mu_{N+1}, \mu_N) \le \frac12 \|\mu_{N+1} - \mu_N\|_{TV} \le 1/(N+1) \to 0$.
- **Proposition 2.7 (`A2.6`, lines 379–388):** Verified. $\mathcal{N}_b$ is Borel ($\boldsymbol{\Pi}^0_3$), $T_b^{-1}\mathcal{N}_b = \mathcal{N}_b$ **as an exact set equality** (from $A_N f(T_b t) = \frac{N+1}{N} A_{N+1} f(t) - \frac1N f(t)$), and $\lambda(\mathcal{N}_b) = 1$ (Borel). Hence $\mu' = \mu|_{\mathcal{N}_b}$ satisfies $\mu'(T_b^{-1}E) = \mu(T_b^{-1}(E \cap \mathcal{N}_b)) = \mu'(E)$, Bounded Convergence gives $\int f\,d\mu' = \lim \int_{\mathcal{N}_b} A_N f\,d\mu' = \mu(\mathcal{N}_b)\int f\,d\lambda$ for all $f \in C(\mathbb{T})$, and $\mu|_{\mathbb{T}\setminus\mathcal{N}_b} \perp \lambda$. Uniqueness of Lebesgue decomposition gives $a(\mu) = \mu(\mathcal{N}_b)$ without invoking Birkhoff's theorem or ergodic decomposition.

### Section 3 (`A3` & `A3.4`): Optimal Rate, Separation, and Non-Effectivity (lines 392–498)

- **Theorem 3.1 (lines 396–413):**
  - *Upper bound ($\le$):* Direct from Theorem 2.1 when $c > 0$, trivial when $c = 0$.
  - *Item 3 (fixed $m \ge 1$):* Continuity of $\rho \mapsto \lambda_{\min}(T_m((M_h)_*\rho))$ on compact $\mathcal{P}(\mathbb{T})$ gives $\liminf_N \lambda_{\min}(G_{N,m}(h)) = \min_{\mu \in C_b(x)} \lambda_{\min}(T_m((M_h)_*\mu)) \ge a_*$ (via Lemma 2.3 and Prop. 2.4(1)). Note the careful distinction between $\min$ here (continuous functional) and $\inf$ in $a_* = \inf_{\mu \in C_b(x)} a(\mu)$ (since $a(\mu) = \inf_m D_m(\mu)^{1/m}$ is upper semicontinuous, not lower semicontinuous).
  - *Diagonal selection (attainment, item 1):* $N_1 = 1$ is valid because $G_{N,1} = (1)$ has $\lambda_{\min} = 1 \ge a_* - 1$. Making $N_m$ nondecreasing and setting $r(N) = \max\{m \le N : N_m \le N\}$ yields $1 \le r(N) \le N$, $r(N) \to \infty$, and $N \ge N_{r(N)}$ for all $N \ge 1$. Since $G_{N,r(N)}$ is PSD, $(\det G_{N,r(N)})^{1/r(N)} \ge \lambda_{\min}(G_{N,r(N)}) \ge a_* - 1/r(N) \to a_*$ (valid even when $a_* = 0$, since $\lambda_{\min} \ge 0$).
  - *Item 2 (every slower schedule tending to $\infty$):* For $1 \le r'(N) \le r_{\rm opt}(N)$ with $r'(N) \to \infty$, Corollary 1.5(2) gives $(\det G_{N,r'(N)})^{1/r'(N)} \ge (\det G_{N,r_{\rm opt}(N)})^{1/r_{\rm opt}(N)}$, so $\liminf \ge a_*$, matching the upper bound $\le a_*$.
  - *Item 4 ($h$-independence):* Direct from Lemma 2.3.
- **Proposition 3.2 (lines 417–441) — biased Bernoulli separation:**
  - Verified all parts: $C_2(x) = \{\mu_p\}$ for $\mu_p$-a.e. $x$ (Birkhoff on a countable dense subset of $C(\mathbb{T})$); $a_* = \mu_p(\mathcal{N}_2) = 0$ (SLLN + Prop. 2.7); full limit $\lim_N (\det G_{N,r(N)}(h))^{1/r(N)} = 0$ for every $r(N) \to \infty$ (using $C_2(x) = \{\mu_p\}$ singleton, so $(\det G_{N,m})^{1/m} \to D_m(\nu)^{1/m}$ along all $N$); positive word frequencies (atomless $\mu_p$); and $D_N \to D(\mu_p)$ (Pólya's theorem).
  - Checked all four cases of the explicit bound $D(\mu_p) \le \max(2(1-q)^k, 1 - q^k, 2^{1-k}) < 1$ (noting $2(1-q) > 1$ forces $k \ge 2$, hence $2^{1-k} \le 1/2 < 1$, and $q < 1/2$ forces $1 - 2^{-k} < 1 - q^k$). For $p = 1/3$, $k = 2$ gives $\max(8/9, 8/9, 1/2) = 8/9$.
  - Verified the exact level-$K$ enclosure $D_{\rm grid} \le D(\mu_p) \le D_{\rm grid} + \max_j m_j + 2^{-K}$ (from $R(t_j) - 2^{-K} \le R(t) \le R(t_j) + m_j$ on $[t_j, t_{j+1}]$ and $R(1) = R(0) = 0$). Independently recomputed at $K = 12, p = 1/3$: $D_{\rm grid} = \frac{520393063}{2176782336} = 0.23906527\ldots \ge 0.239065$ and $D_{\rm up} = \frac{67212715}{272097792} = 0.24701676\ldots \le 0.247017$, matching lines 429–430 exactly.
- **§3.3 (lines 443–447):** Verified; $\varepsilon_1 \equiv 0$ guarantees $\{m \le N : \varepsilon_j(N) \le 1/j\ \forall j \le m\}$ is always nonempty.
- **Proposition 3.4 (lines 451–457):**
  - *Item 1:* Finite prefix edits differ by $z b^{-m}$, leaving $\{b^n x\}$ identical for $n \ge m$, hence preserving $C_b(x)$ and $a_*$.
  - *Item 2:* $a_*(x) = 1 \iff C_b(x) = \{\lambda\} \iff x \in \mathcal{N}_b + \mathbb{Z}$, which is Borel $\boldsymbol{\Pi}^0_3$-complete for every $b \ge 2$ by Ki–Linton (1994, *Fund. Math.* 144, Thm. 1) (see **m6**).
  - *Item 3 (`AC-11` transfer to $b \ge 2$):* Verified. Base-$b$ Champernowne $C_b$ (primitive-recursive digit oracle, base-$b$ normal, infinitely many non-$(b-1)$ digits) and $L_b = \sum_{k \ge 1} b^{-k!}$ (primitive-recursive digit oracle, $L_b \in K_b$ by Thm. 7.4, canonical digits) give forward and reverse halting switches reducing $\overline{K}$ and $K$ to $\{e \in \mathrm{DO} : a_*(x_e) = 1\}$ via finite-edit invariance of $C_b(x)$. Line 457's explanation of why a uniformly computable optimal schedule yields a $\Pi^0_3$ condition (and therefore does not contradict `AC-11`) is completely accurate.
- **Proposition 3.5 (lines 459–474):**
  - Verified de Bruijn existence and uniform computability in $k$, distance $|t_n - y^{(i)}| \le b^{-s_k}$ for $N_{k-1} \le n \le N_k - s_k$, monic degree-$j$ polynomial bound $|p(e(t))| \le 2^{P_k - 1}\cdot 2\pi \operatorname{dist}(t, \{y^{(i)}\}) \le 2^{P_k}\cdot 2\pi \operatorname{dist}(t, \{y^{(i)}\})$, residual bound $d_j(\mu_{N_k}) \le 4^{P_k}(4\pi^2 b^{-2s_k} + (N_{k-1} + s_k)/N_k) \le (4\pi^2 + 1)4^{-P_k}$ (using $s_k = 2P_k$, $b \ge 2 \implies b^{-2s_k} \le 16^{-P_k}$, and $N_k \ge 16^{P_k}(N_{k-1} + s_k)$), and root decay $\le ((4\pi^2 + 1)4^{-P_k})^{1/2} \to 0$ once $P_k \ge 3$ (see **m3**).
  - Verified normality error bound $O_L(1) + O(\sum_{j<k} P_j + kL + \min(P_k, N - N_{k-1})) = o(N)$ since $N > N_{k-1} \ge 16^{P_{k-1}}$ and $P_k = b P_{k-1}$.
- **Proposition 3.6 (lines 477–497) — deep computability & analytic audit:**
  - *Totality of $p(e, n)$ under arbitrary partiality of $A$:* At step $t \ge 1$ of stage $k$, the generator emits one digit of $\beta_k^\infty \subset \{0, \dots, b-1\}^\mathbb{N}$ and runs only $t$ bounded steps of each $A(e, M)$ for $M \in [T_k, T_k + t]$. Because $A$ is a fixed partial computable function, each step-bounded simulation terminates in finite time even if $A(e, M)\uparrow$; and stage transitions occur only after emitting at least $T_k - N_{k-1} \ge 16^{P_k} s_k \ge 1024$ digits (and computing finite $\beta_{k+1}, T_{k+1}$). Even if some stage never ends, digits continue to be emitted indefinitely as $\beta_k^\infty$. Hence $p : \mathbb{N}^2 \to \{0, \dots, b-1\}$ is unconditionally **total computable**.
  - *s-m-n and Kleene's Recursion Theorem:* For any acceptable numbering $(\varphi_e)$, s-m-n yields total computable $g$ with $\varphi_{g(e)} = p(e, \cdot)$, and Kleene's Second Recursion Theorem gives $e^*$ with $\varphi_{e^*} = \varphi_{g(e^*)} = p(e^*, \cdot)$. Thus $e^*$ is a total digit-oracle program. (This also covers algorithms outputting a *code* $F(e)$ for a schedule, by taking $A(e, N) = \varphi_{F(e)}(N)$.)
  - *Partiality / non-growth handling:* If $A(e^*, \cdot)$ is partial (diverging on *any* $M$) or fails to tend to $\infty$, Item 1 holds immediately.
  - *Stage termination when Item 1 fails:* If $A(e^*, \cdot)$ is total and tends to $\infty$, then inductively for each finite $N_{k-1}$ there is $M \ge T_k$ with $A(e^*, M) \ge 2P_k$, halting in some $t_0$ steps; at step $t \le \max(t_0, M - T_k)$, stage $k$ must terminate with finite $M_k \ge T_k$ and finite $N_k = \max(L, M_k)$, giving $M_1 < M_2 < \cdots \to \infty$.
  - *Normality of $x_{e^*}$ despite incomplete final cycles:* Every completed stage $j \ge L$ has length $D_j = N_j - N_{j-1} = q_j P_j + r_j$ ($0 \le r_j < P_j$, $q_j \ge 2$). The first $q_j - 1$ full periods contain $(q_j - 1) P_j b^{-L}$ occurrences of $w$ exactly (since $L \le j < b^j = P_j$, none spills past stage $j$), and the remaining $P_j + r_j < 2P_j$ positions contribute error $\le 2P_j$. Summing over $L \le j < k$ gives error $\le 4 P_{k-1}$, and the partial stage $k$ up to $N \in (N_{k-1}, N_k]$ contributes error $\le 2 P_k$. Dividing by $N > N_{k-1} \ge 16^{P_{k-1}}$ gives $o(1)$ for every word $w$ of length $L$. Moreover, every stage emits digit $0$, so the base-$b$ expansion of $x_{e^*}$ is canonical (never trailing $(b-1)^\infty$), whence $D_N(x_{e^*}; b) \to 0$ and $a_*(x_{e^*}) = 1$.
  - *Determinant collapse at $N = M_k$ (both subcases $N_k = M_k$ and $N_k > M_k$):* Since $N_{k-1} < T_k \le M_k \le N_k$, every position $n \in [N_{k-1}, M_k - 1]$ with $n \le N_k - s_k$ has at least $s_k$ digits of $\beta_k^\infty$ starting at $n$, matching a rotation $y^{(i)}$ to within $b^{-s_k}$. Bad positions in $\{0, \dots, M_k - 1\}$ number at most $N_{k-1} + (s_k - 1) < N_{k-1} + s_k$ when $N_k = M_k$, and *even fewer* when $N_k > M_k$ (since $\beta_k^\infty$ extends past $M_k$). Thus $d_j(\mu_{M_k}) \le (4\pi^2 + 1) 4^{-P_k}$ for $j \ge P_k$. With $r = A(e^*, M_k) \ge 2P_k$: if $r > M_k$ then $\det G_{M_k, r}(1) = 0$; if $2P_k \le r \le M_k$ and $P_k \ge 3$, $(\det G_{M_k, r}(1))^{1/r} \le ((4\pi^2 + 1)4^{-P_k})^{1/2} \to 0$.
  - *Independent numerical sanity check:* Tested concrete de Bruijn prefixes with arbitrary earlier prefix $N_{\rm prev} = 7$ and incomplete final cycles across $(b, k) \in \{(2, 2), (2, 3), (3, 2)\}$ in both $N_k = M_k$ and $N_k > M_k$ subcases; $d_{P_k}(\mu_{M_k}) \le \int |p|^2\,d\mu_{M_k} \le 4^{P_k}(4\pi^2 b^{-2s_k} + (N_{\rm prev} + s_k)/M_k)$ held cleanly in every case.

### Sections 4 (`A4`) and 6 (`A6`): Controls, Sharpness, Regularization, and Fixed-Dimension Positivity

- **Proposition 4.1 (lines 505–513):** Exact eigen-decomposition and polynomial-identity extension to arbitrary commutative rings; sandwich $(1-\alpha)^r \le \det \le r(1-\alpha)^{r-1}$ for $\alpha \in [0, 1]$ verified.
- **Theorem 4.2 & Proposition 4.3 (lines 517–534):** Verified. Theorem 4.2(3)'s one-sided condition $\lim_{\varepsilon \to 0^+} \limsup_N \mu_N((1-\varepsilon, 1)) = 0$ cleanly yields $f_{(b-1)^L}(N) \to c b^{-L}$ via Portmanteau on $(1 - b^{-L}, 1)$ and $[1 - b^{-L}, 1 - \varepsilon]$, and Proposition 4.3's Champernowne–zero-run witnesses $y_\alpha$ satisfy both $\mu_N \Rightarrow \mu_\alpha$ along all $N$ (via cylinder convergence and uniform step-function approximation in $C(\mathbb{T})$) and the one-sided condition (see **m6** regarding uniformity in $\alpha$).
- **Theorem 6.1 (lines 698–710):** Affine limit $t + (1-t)a(\mu)$, optimal rate $t + (1-t)a_*$ (see **m4** for the $r > N$ monotone-root remark), and $1/t$-Lipschitz stability via matrix Hölder $|\operatorname{tr}(C(s)^{-1}(A-B))| \le (r/t)\|A-B\|_{\rm op}$ verified.
- **Theorem 6.2 & Corollary 6.2.1 (lines 713–749):** Verified $1 - \cos(\pi\ell) \ge 4\ell^2$ on $[0, 1/2]$ via inflection of $f''$, Markov cube-root converse $D_N \ge 1 - \frac32((1-|S_N(1)|)/2)^{1/3}$ for $1 - |S_N(1)| \le 1/4$, direct bound $|S| \ge (1-\delta)\cos(\pi\delta) - \delta \ge 1 - 2\delta - 5\delta^2$ on $[0, 1/2]$ (see **m4**), quadratic inverse $\delta_\sigma \in [0, (\sqrt{6}-1)/5] \subset [0, 1/2]$, exact $\ln 2$ thresholds $0.99979995$ and $1 - \frac{16}{27}\cdot 10^{-12}$, and the base-3 two-fixed-point counterexample $0\,1\,00\,11\cdots$ ($C_3(x) = \{\frac12(\delta_0 + \delta_{1/2})\}$, $\mathrm{Re}\,S_N(2) \to 1$, $D_N \to \frac12$).
- **Theorem 6.3 (lines 752–761):** Verified; $T_b$-invariance on a finite support $F$ forces $T_b|_F$ to be a bijection, decomposing $\mu$ into a convex combination of uniform periodic-orbit measures with $< m$ total points.
- **Theorem 6.4 (lines 765–777):** Verified; Fejér pointwise lower bound $F_r * \mu_N \ge \gamma$, tail bound $\int_{\delta \le |u| \le 1/2} F_r(u)\,du \le \frac{1}{2r}(\frac1\delta - 2) < \frac{1}{2r\delta}$ using $\sin(\pi u) \ge 2u$ on $[0, 1/2]$, and optimization at $\delta = (4\gamma r)^{-1/2}$ giving $D_N \le 1 - \gamma + 2\sqrt{\gamma/r}$ are all exact.

---

## Script Execution, Exactness, and Registry Check

1. **Command executed on Windows:**
   ```text
   python -B scripts/phase26_toeplitz_uniformity.py
   ```
   - **Exit code:** `0` (`6.9 s`).
   - **Exact count match against `notes/phase26/toeplitz-determinants-and-uniformity.md` (lines 3, 963–971) and `docs/registry/GF.toml` (`GF-49`, line 879):**
     - `A1 Gram determinant inequalities`: `5,230` `[exact]`
     - `A4 exact controls`: `1,747` `[exact]`
     - `A5 Koksma constant and Toeplitz norm bounds`: `31,642` `[exact]`
     - `A6 weak positivity certificates`: `16,234` `[exact]`
     - `A7 Cauchy-Binet, arithmetic and countermodels`: `22,199` `[exact]`
     - **Total `[exact]`:** **`77,052`**
     - **`[finite]` (isolated in `finite_section`):** **`198`**
     - **Grand total:** **`77,250`**
2. **Independent AST and division audit (lines 1–982 of `scripts/phase26_toeplitz_uniformity.py`):**
   - Zero `float`/`complex` literals, zero references to `float`, `complex`, `math`, or `cmath`.
   - All 34 `/` operations in lines 1–982 act on `Fraction` or `QI` operands; zero `int / int` floating-point divisions occur in any `[exact]` section.
3. **Registry check (`docs/registry/GF.toml`, `GF-49`, lines 872–897):**
   - All 11 Lean declaration names in `GF-49`'s `lean = [...]` list were confirmed present in `NormalityChecker/ToeplitzDeterminants.lean` (1,810 lines).
   - Evidence labels and benchmark stability (`D^+(ln 2; 2) < 1` remains `Open`, zero changes to `BC-01`…`BC-50`) are strictly maintained. See **m5** for minor `inputs` wording refinements.

---

*Cross-model review is not independent human peer review.*
