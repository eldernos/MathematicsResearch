# The Critical Fourier Envelope: Adversarial Audit of the Phase 94 Blind Boundary Proposal, Finite-Degree Bump Sharpness, and Early *BaseRange* Editorial Verdict

**Evidence status:** `Paper proof` with `Finite certificate` controls ([`verify.py`](verify.py), [`expected.txt`](expected.txt)); finite saturation $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$ and exact intermediate values of $\lambda_{-, R}(c, \varepsilon)$ remain **`Open`**. Cross-model review is not independent human peer review. Finite computations certify only the finite trigonometric identities, rational enclosures, and negative controls explicitly checked; infinite weak-$*$ limits, almost-sure normality, and asymptotic range rates rest exclusively on the analytical proofs below. No metric or singular-measure theorem here implies anything about any individual unmodified classical constant ($\pi, e, \ln 2, \ln 3, \sqrt{2}, \varphi, \zeta(3)$).

**Package:** Phase 95 Wave 1 · Package D ([`docs/phase95-dispatch.md`](../../../docs/phase95-dispatch.md) §§Common contract, D, I2) · **Base commit:** `2c0a8ce4ff286d6cd08ec084a0aa3211be2f35e0`.

---

## Early *BaseRange* Editorial Verdict

> **Direct Editorial Decision (`0` mandatory corrections, `0` release blockers):**
> The expanded *BaseRange* manuscript (`GF-663`, `GF-664`, [`GF-674`](../../phase94/Fourier/Lower/README.md), [`GF-675`](../../phase94/Fourier/Boundary/README.md), `BA-364`, and Figure 14 `fourier-decay-phase-diagram`) is **mathematically sound as-is and requires ZERO correction and ZERO publication hold**.
>
> 1. **All accepted Phase 94 theorems stand intact:**
>    - `GF-674` ([`Lower/README.md`](../../phase94/Fourier/Lower/README.md), [`Upper/README.md`](../../phase94/Fourier/Upper/README.md), kernel-verified lower core in `Phase94FourierLower.lean` and `Phase94FourierRange.lean`) proves that universal square-root-logarithmic decay $\forall A > 0,\ T_\mu(H) \le \exp(-A\sqrt{\log H})$ eventually (including all polynomial decay $T_\mu(H) \ll H^{-\sigma}$) forces $\lim_{N \to \infty} N^{-1}\log R_x(N, \varepsilon) = I(\varepsilon)$ $\mu$-a.e. simultaneously across all four ranges and all fixed $\varepsilon \in (0, 1)$, while existential decay $T_\mu(H) \le \exp(-c\sqrt{\log H})$ eventually for one $c > 0$ forces positive lower rates $\underline{\rho}_R(x, \varepsilon) > 0$ $\mu$-a.e.
>    - `GF-675` ([`Boundary/README.md`](../../phase94/Fourier/Boundary/README.md)) proves sharpness of both the exponent $1/2$ (via $\mu^{(\alpha)} \perp \mathrm{Leb}$ for all $\alpha \in (0, 1/2)$ with exact persistent separation $\liminf = 0 < \limsup = I(1/16)$) and the universal quantifier $\forall A > 0$ at exponent $1/2$ (via an explicit singular atomless $\mu$-a.s. absolutely normal measure $\mu \perp \mathrm{Leb}$ with eventual decay $c = \frac{5}{128\sqrt{2}} > \frac{1}{32\sqrt{2}}$ — global for $N_1 \ge 22{,}528$, and global with $c = \frac{1}{1250}$ for every admissible $N_1 \ge 512$ — satisfying $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) \le \frac{1}{256} < \frac{1}{128} < I(1/16)$ across all four ranges), and explicitly leaves the fixed-tolerance threshold constant $A_*(\varepsilon) \in [\frac{5}{128\sqrt{2}}, \infty]$ (including finiteness) `Open`.
>    - None of the seven minor notes `R1`–`R7` in [`reviews/phase94/A3-recheck.md`](../../../reviews/phase94/A3-recheck.md) affects any theorem statement, registry scope, or Figure 14 (only optional copy-level polish if the TeX text reproduced `Boundary/README.md` line 311's strict `<` at unit frequency $|h| = 1$, where $\widehat{\mu}(\pm 1) = 0$ already makes `<=` hold with equality $0 < 1 = \exp(0)$).
> 2. **Role of Package D:** Package D strengthens the lower bound on the fixed-tolerance saturation threshold from $c_{\mathrm{sat}, R}^-(1/16) \ge \frac{5}{128\sqrt{2}} \approx 0.02762$ to $c_{\mathrm{sat}, R}^-(\varepsilon) \ge \sqrt{I(\varepsilon)/\varepsilon}$ for **every** $\varepsilon \in (0, 1)$ (giving $c_{\mathrm{sat}, R}^-(1/16) \ge 4\sqrt{I(1/16)} > \frac{1}{2\sqrt{2}} \approx 0.35355$ via a pure finite-degree positive trigonometric bump construction as well as via the repaired blind `A0` construction, plus an unoptimized closed-form degree-$63$ rational witness at $c = \frac{1}{9} \approx 0.11111$), establishes the exact small-$c$ asymptotic $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon)/c^2 = \varepsilon$ and doubly-exponential large-$c$ approach to $I(\varepsilon)$ while confirming finiteness of $c_{\mathrm{sat}, R}^-(\varepsilon)$ remains genuinely `Open`, and certifies the repaired arbitrary subcritical gauge $T_\mu(H) = O(\exp(-\psi(H)\sqrt{\log H}))$ ($\psi \to 0$) with simultaneous zero lower rate across all $\varepsilon \in (0, 1)$. Per [`docs/phase95-dispatch.md`](../../../docs/phase95-dispatch.md) §§D and I2, these strengthenings are **optional later improvements / standalone Phase 95 material**, never a reason to hold or alter the accepted expanded *BaseRange* release.

---

## 1. Precise Definitions, Measure Classes, Saturation Thresholds, and Structural Properties (§D.1)

### 1.1 Discrepancies, All Four Base Ranges, and Notation Disambiguation

Identify the circle $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ canonically with $[0, 1)$ via $t \mapsto \{t\} := t - \lfloor t \rfloor$. For $x \in [0, 1)$, an integer radix $b \ge 2$, and $i \ge 0$, sample $y_i := \{b^i x\} \in [0, 1)$, adopting terminating expansions at $b$-adic rationals ($\{b^i(a/b^k)\} = 0$ for all $i \ge k$). At sample length $N \in \mathbb{N}_{\ge 1}$, extreme discrepancy $D_N(x; b)$ and star discrepancy $D_N^\star(x; b)$ over half-open intervals are

```math
D_N(x; b) := \sup_{0 \le u \le v \le 1} \left| \frac{1}{N}\#\big\{0 \le i < N : \{b^i x\} \in [u, v)\big\} - (v - u) \right|,
```

```math
D_N^\star(x; b) := \sup_{0 \le v \le 1} \left| \frac{1}{N}\#\big\{0 \le i < N : \{b^i x\} \in [0, v)\big\} - v \right|.
```

Passing at fixed tolerance $\varepsilon \in (0, 1)$ means $\le \varepsilon$ (equality passes); failing means $> \varepsilon$. All logarithms are natural ($\log = \ln$). For $\varepsilon \in (0, 1)$, the Bernoulli relative-entropy rate is

```math
I(\varepsilon) := \inf_{0 < p < 1 - \varepsilon} D_{\mathrm{KL}}(p + \varepsilon \,\|\, p),
\qquad
D_{\mathrm{KL}}(q \,\|\, p) := q\log\frac{q}{p} + (1 - q)\log\frac{1 - q}{1 - p}.
```

Define the four contiguous passing-base ranges taking values in $\mathbb{N}_{\ge 1} \cup \{\infty\}$ (with value $1$ when $b = 2$ fails and $\infty$ when all $b \ge 2$ pass):

| Range verbal name | Phase 94 / 95 canonical symbol | Star-superscript shorthand | Phase 93 Frontier / Resonance symbol | Formula |
| --- | --- | --- | --- | --- |
| Instantaneous extreme | $B_x(N, \varepsilon)$ | $B_x(N, \varepsilon)$ | $B_x(N, \varepsilon)$ | $\sup\{B \ge 1 : D_N(x; b) \le \varepsilon\ \forall\, 2 \le b \le B\}$ |
| Instantaneous star | $B_{\mathrm{star}, x}(N, \varepsilon)$ | $B_x^\star(N, \varepsilon)$ | $S_x(N, \varepsilon)$ / $B_x^{\mathrm{star}}(N, \varepsilon)$ | $\sup\{B \ge 1 : D_N^\star(x; b) \le \varepsilon\ \forall\, 2 \le b \le B\}$ |
| Persistent extreme | $P_x(N, \varepsilon)$ | $P_x(N, \varepsilon)$ | $B_x^*(N, \varepsilon)$ | $\inf_{M \ge N} B_x(M, \varepsilon)$ |
| Persistent star | $P_{\mathrm{star}, x}(N, \varepsilon)$ | $P_x^\star(N, \varepsilon)$ | $S_x^*(N, \varepsilon)$ / $B_x^{\mathrm{star}, *}(N, \varepsilon)$ | $\inf_{M \ge N} B_{\mathrm{star}, x}(M, \varepsilon)$ |

*(Disambiguation note:* Phase 93 used a superscript $*$ for persistence over $M \ge N$, whereas informal shorthand $(B, B^*, P, P^*)$ uses $*$ for star discrepancy `B_{\mathrm{star}}, P_{\mathrm{star}}`. Throughout this note we write $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ explicitly so that persistence and star discrepancy can never be confused.)* Pointwise everywhere on $[0, 1)$, for all $N \ge 1$ and $\varepsilon \in (0, 1)$:

```math
1 \le P_x(N, \varepsilon) \le B_x(N, \varepsilon) \le B_{\mathrm{star}, x}(N, \varepsilon),
\qquad
1 \le P_x(N, \varepsilon) \le P_{\mathrm{star}, x}(N, \varepsilon) \le B_{\mathrm{star}, x}(N, \varepsilon).
```

### 1.2 Pointwise Rates, Single-Law Essential Infima, and Class Infima $\lambda_{-, R}(c, \varepsilon)$

Because $D_N(x; b)$ and $D_N^\star(x; b)$ equal suprema over countable rational endpoints $u, v \in \mathbb{Q} \cap [0, 1]$ approached from below (keeping $0$ fixed so half-open membership $[u, v)$ is preserved at ties), $x \mapsto D_N(x; b)$ and $x \mapsto D_N^\star(x; b)$ are Borel measurable on $[0, 1)$. Consequently, for each $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ and $\varepsilon \in (0, 1)$, $\{x \in [0, 1) : R_x(N, \varepsilon) \ge B\}$ is a countable intersection of Borel sets, so $x \mapsto R_x(N, \varepsilon) \in \mathbb{N}_{\ge 1} \cup \{\infty\}$ and the **pointwise lower and upper exponential rates**

```math
\underline{\rho}_R(x, \varepsilon) := \liminf_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} \in [0, \infty],
\qquad
\overline{\rho}_R(x, \varepsilon) := \limsup_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} \in [0, \infty]
```

(with $\log \infty := \infty$) are Borel measurable functions $[0, 1) \to [0, \infty]$ satisfying $0 \le \underline{\rho}_P \le \min(\underline{\rho}_B, \underline{\rho}_{P_{\mathrm{star}}}) \le \max(\underline{\rho}_B, \underline{\rho}_{P_{\mathrm{star}}}) \le \underline{\rho}_{B_{\mathrm{star}}}$ pointwise.

For a Borel probability measure $\mu$ on $\mathbb{T}$ (identified with $[0, 1)$), write $e(t) := e^{2\pi i t}$, $\widehat{\mu}(h) := \int_{\mathbb{T}} e(-h x)\,d\mu(x)$ ($h \in \mathbb{Z}$), and for real $H \ge 1$

```math
T_\mu(H) := \sup_{\substack{h \in \mathbb{Z} \\ |h| \ge H}} \big|\widehat{\mu}(h)\big| \in [0, 1].
```

For a **single law** $\mu$, its $\mu$-essential infimum of the lower rate and $\mu$-essential supremum of the upper rate are

```math
\mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, \varepsilon)
:= \sup\Big\{t \in \mathbb{R} : \mu\big(\{x \in [0, 1) : \underline{\rho}_R(x, \varepsilon) < t\}\big) = 0\Big\} \in [0, \infty],
```

```math
\mathrm{ess\,sup}_\mu\, \overline{\rho}_R(\cdot, \varepsilon)
:= \inf\Big\{t \in \mathbb{R} : \mu\big(\{x \in [0, 1) : \overline{\rho}_R(x, \varepsilon) > t\}\big) = 0\Big\} \in [0, \infty].
```

For $c > 0$, define the **Big-$O$ critical-envelope class**

```math
\mathcal{M}_c^{\mathrm{O}} := \Big\{\text{Borel probabilities } \mu \text{ on } \mathbb{T} : T_\mu(H) = O\big(e^{-c\sqrt{\log H}}\big) \text{ as } H \to \infty\Big\}
= \Big\{\mu : \exists C_\mu < \infty,\ \forall H \ge 1,\ T_\mu(H) \le C_\mu e^{-c\sqrt{\log H}}\Big\}
```

(equivalence holds because $T_\mu(H) \le 1$ on $[1, H_0]$, so $C'_\mu = \max(C_\mu, e^{c\sqrt{\log H_0}})$ extends an eventual $H \ge H_0$ bound to all $H \ge 1$), and define for each range $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ the **best guaranteed lower exponential rate** and **worst possible upper exponential rate**:

```math
\lambda_{-, R}(c, \varepsilon) := \inf_{\mu \in \mathcal{M}_c^{\mathrm{O}}} \mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, \varepsilon),
\qquad
\lambda_{+, R}(c, \varepsilon) := \sup_{\mu \in \mathcal{M}_c^{\mathrm{O}}} \mathrm{ess\,sup}_\mu\, \overline{\rho}_R(\cdot, \varepsilon).
```

**Separation of single-law vs. class-infimum statements and range ordering:**
1. *Single law vs. class infimum:* A single law $\mu \in \mathcal{M}_c^{\mathrm{O}}$ need not be ergodic for any single radix (let alone across all radices), so $\underline{\rho}_R(x, \varepsilon)$ need not be $\mu$-a.e. constant. Saying $\lambda_{-, R}(c, \varepsilon) \ge \lambda$ means **every** $\mu \in \mathcal{M}_c^{\mathrm{O}}$ satisfies $\underline{\rho}_R(x, \varepsilon) \ge \lambda$ for $\mu$-a.e. $x$. Conversely, exhibiting **one** law $\mu \in \mathcal{M}_c^{\mathrm{O}}$ on which $\mu(\{x : \underline{\rho}_R(x, \varepsilon) \le \Lambda\}) > 0$ (and a fortiori when $\underline{\rho}_R(x, \varepsilon) \le \Lambda$ holds $\mu$-a.e. on a singular measure $\mu \perp \mathrm{Leb}$) proves $\mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, \varepsilon) \le \Lambda$ and hence $\lambda_{-, R}(c, \varepsilon) \le \Lambda$. Because $\mathrm{Leb} \in \mathcal{M}_c^{\mathrm{O}}$ for every $c > 0$ and $\underline{\rho}_R(x, \varepsilon) = \overline{\rho}_R(x, \varepsilon) = I(\varepsilon)$ for $\mathrm{Leb}$-a.e. $x$ (`GF-663`), one always has $\lambda_{-, R}(c, \varepsilon) \le I(\varepsilon) \le \lambda_{+, R}(c, \varepsilon)$. Knowing the value of $\lambda_{-, R}(c, \varepsilon)$ neither asserts that every $\mu \in \mathcal{M}_c^{\mathrm{O}}$ attains it nor asserts that the infimum over $\mu \in \mathcal{M}_c^{\mathrm{O}}$ is attained as a minimum.
2. *Non-identification of the four ranges:* Pointwise range dominance gives for every $c > 0$ and $\varepsilon \in (0, 1)$:
   ```math
   0 < \lambda_{-, P}(c, \varepsilon)
   \le \min\big(\lambda_{-, B}(c, \varepsilon),\, \lambda_{-, P_{\mathrm{star}}}(c, \varepsilon)\big)
   \le \max\big(\lambda_{-, B}(c, \varepsilon),\, \lambda_{-, P_{\mathrm{star}}}(c, \varepsilon)\big)
   \le \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)
   \le I(\varepsilon)
   ```
   (strict positivity $> 0$ from `GF-674` Corollary 2.1). Proving a lower bound for $P$ and an upper bound for $B_{\mathrm{star}}$ traps all four functions $\lambda_{-, R}(c, \varepsilon)$ inside the same interval, **without** implying that $\lambda_{-, P}(c, \varepsilon) = \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)$ at general intermediate $(c, \varepsilon)$.

### 1.3 Eventual Unit-Prefactor vs. Global Unit-Prefactor vs. Big-$O$ at the Same $c$

Alongside $\mathcal{M}_c^{\mathrm{O}}$, define at the **same** constant $c > 0$ the **eventual unit-prefactor class** and the **global unit-prefactor class**:

```math
\mathcal{M}_c^{\mathrm{ev}} := \Big\{\mu : \exists H_0 \ge 1,\ \forall H \ge H_0,\ T_\mu(H) \le e^{-c\sqrt{\log H}}\Big\},
\qquad
\mathcal{M}_c^{\mathrm{glob}} := \Big\{\mu : \forall h \in \mathbb{Z} \setminus \{0\},\ \big|\widehat{\mu}(h)\big| \le e^{-c\sqrt{\log |h|}}\Big\},
```

with corresponding infima $\lambda_{-, R}^{\mathrm{ev}}(c, \varepsilon)$ and $\lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon)$ (and suprema $\lambda_{+, R}^{\mathrm{ev}}(c, \varepsilon)$, $\lambda_{+, R}^{\mathrm{glob}}(c, \varepsilon)$).

**Proposition 1.1 (Strict class nesting vs. exact equality of class-infimum rates under Lebesgue dilution).** *Fix $c > 0$ and $\varepsilon \in (0, 1)$.*
1. **Strict nesting of measure classes at fixed $c$:** *$\mathcal{M}_c^{\mathrm{glob}} \subsetneq \mathcal{M}_c^{\mathrm{ev}} \subsetneq \mathcal{M}_c^{\mathrm{O}}$, while for every $0 < c_1 < c < c_2$, $\mathcal{M}_{c_2}^{\mathrm{O}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}} \subseteq \mathcal{M}_{c_1}^{\mathrm{ev}}$.*
2. **Exact equality of essential-infimum rate functions across all three classes:** *For each range $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*
   ```math
   \lambda_{-, R}(c, \varepsilon) = \lambda_{-, R}^{\mathrm{ev}}(c, \varepsilon) = \lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon)
   \qquad \text{and} \qquad
   \lambda_{+, R}(c, \varepsilon) = \lambda_{+, R}^{\mathrm{ev}}(c, \varepsilon) = \lambda_{+, R}^{\mathrm{glob}}(c, \varepsilon).
   ```
3. **Why single-law $\mu$-a.e. singular counterexamples still separate $\mathcal{M}_c^{\mathrm{glob}}$, $\mathcal{M}_c^{\mathrm{ev}}$, and $\mathcal{M}_c^{\mathrm{O}}$:** *Convex dilution with Lebesgue measure destroys mutual singularity ($\nu_\theta \not\perp \mathrm{Leb}$ for $\theta < 1$) and replaces $\mu$-almost-everywhere failure ($\mathrm{ess\,sup}_\mu\, \underline{\rho}_R \le \Lambda < I(\varepsilon)$) by failure only on a set of measure $\theta < 1$ ($\mathrm{ess\,sup}_{\nu_\theta}\, \underline{\rho}_R \ge I(\varepsilon)$). For genuine singular $\mu$-a.e. counterexamples ($\mu \perp \mathrm{Leb}$ with $\underline{\rho}_R(x, \varepsilon) \le \Lambda$ $\mu$-a.e.), belonging to $\mathcal{M}_c^{\mathrm{glob}}$ vs. $\mathcal{M}_c^{\mathrm{ev}}$ vs. $\mathcal{M}_c^{\mathrm{O}}$ is a genuine non-vacuous distinction (preserving `GF-675` Theorem 1.4(4)'s separation between global $c = 1/1250$ for all $N_1 \ge 512$ and eventual $c = 5/(128\sqrt{2})$, made global for $N_1 \ge 22{,}528$).*

*Proof.*
(1) Clearly $\mathcal{M}_c^{\mathrm{glob}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$. For $\mathcal{M}_c^{\mathrm{ev}} \setminus \mathcal{M}_c^{\mathrm{glob}}$, choose an integer $M > (1 - e^{-c\sqrt{\log 2}})^{-1}$ and set $d\mu_0(x) := F_M(2x)\,dx$, where $F_M$ is the degree-$M$ Fejér kernel; then $F_M(2x) \ge 0$, $\widehat{\mu_0}(0) = 1$, and $\widehat{\mu_0}(h) = 0$ for all $|h| > 2M$ (so $\mu_0 \in \mathcal{M}_c^{\mathrm{ev}}$ with $H_0 = 2M + 1$), while $\widehat{\mu_0}(2) = 1 - \frac{1}{M + 1} > e^{-c\sqrt{\log 2}}$ (so $\mu_0 \notin \mathcal{M}_c^{\mathrm{glob}}$). For $\mathcal{M}_c^{\mathrm{O}} \setminus \mathcal{M}_c^{\mathrm{ev}}$, put $M_k := 2^{k^4}$ and $a_k := 2 e^{-c\sqrt{\log M_k}} = 2 e^{-c\sqrt{\log 2}\,k^2}$; choosing $k_0 \ge 2$ so that $2\sum_{k = k_0}^\infty a_k < 1$, the smooth positive density $d\mu(x) := \big(1 + 2\sum_{k = k_0}^\infty a_k \cos(2\pi M_k x)\big)\,dx$ satisfies $T_\mu(H) \le 2 e^{-c\sqrt{\log H}}$ for all $H \ge 1$ ($\mu \in \mathcal{M}_c^{\mathrm{O}}$) while $T_\mu(M_k) = \widehat{\mu}(M_k) = 2 e^{-c\sqrt{\log M_k}} > e^{-c\sqrt{\log M_k}}$ for all $k \ge k_0$ ($\mu \notin \mathcal{M}_c^{\mathrm{ev}}$). The sandwich $\mathcal{M}_{c_2}^{\mathrm{O}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}} \subseteq \mathcal{M}_{c_1}^{\mathrm{ev}}$ for $c_1 < c < c_2$ follows from $C e^{-c_2\sqrt{\log H}} \le e^{-c\sqrt{\log H}}$ for $\log H \ge (\frac{\log^+ C}{c_2 - c})^2$.

(2) Since $\mathcal{M}_c^{\mathrm{glob}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$, we have $\lambda_{-, R}(c, \varepsilon) \le \lambda_{-, R}^{\mathrm{ev}}(c, \varepsilon) \le \lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon) \le I(\varepsilon)$ (the last inequality since $\mathrm{Leb} \in \mathcal{M}_c^{\mathrm{glob}}$). Conversely, let $\mu \in \mathcal{M}_c^{\mathrm{O}}$ be arbitrary. There exists $C \in [1, \infty)$ such that $|\widehat{\mu}(h)| \le C e^{-c\sqrt{\log |h|}}$ for all $h \in \mathbb{Z} \setminus \{0\}$. Set $\theta := C^{-1} \in (0, 1]$ and define the Borel probability measure $\nu_\theta := (1 - \theta)\mathrm{Leb} + \theta \mu$. For every $h \in \mathbb{Z} \setminus \{0\}$, $\widehat{\mathrm{Leb}}(h) = 0$, so

```math
\big|\widehat{\nu_\theta}(h)\big| = \theta \big|\widehat{\mu}(h)\big| \le C^{-1} \cdot C e^{-c\sqrt{\log |h|}} = e^{-c\sqrt{\log |h|}},
```

whence $\nu_\theta \in \mathcal{M}_c^{\mathrm{glob}}$. For every $t \le I(\varepsilon)$, $\mathrm{Leb}(\{\underline{\rho}_R < t\}) = 0$ by `GF-663`, so $\nu_\theta(\{\underline{\rho}_R < t\}) = \theta \mu(\{\underline{\rho}_R < t\})$; since $\theta > 0$, $\nu_\theta(\{\underline{\rho}_R < t\}) = 0 \iff \mu(\{\underline{\rho}_R < t\}) = 0$ for all $t \le I(\varepsilon)$. Thus $\mathrm{ess\,inf}_{\nu_\theta}\, \underline{\rho}_R(\cdot, \varepsilon) = \min\big(I(\varepsilon), \mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, \varepsilon)\big)$, and taking the infimum over $\mu \in \mathcal{M}_c^{\mathrm{O}}$ gives $\lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon) \le \min(I(\varepsilon), \lambda_{-, R}(c, \varepsilon)) = \lambda_{-, R}(c, \varepsilon)$. The identical proof using $\mathrm{Leb}(\{\overline{\rho}_R > t\}) = 0$ for all $t \ge I(\varepsilon)$ gives $\lambda_{+, R}^{\mathrm{glob}}(c, \varepsilon) = \lambda_{+, R}^{\mathrm{ev}}(c, \varepsilon) = \lambda_{+, R}(c, \varepsilon)$.

(3) Immediate because for $0 < \theta < 1$, $\nu_\theta$ assigns mass $1 - \theta > 0$ to $\{x : \underline{\rho}_R(x, \varepsilon) = I(\varepsilon)\}$. $\square$

### 1.4 Separate Saturation Thresholds for the Lower Rate vs. the Full Two-Sided Limit

Adopting the standard empty-set convention $\inf \varnothing := +\infty$, define for each range $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ and $\varepsilon \in (0, 1)$:

1. **Lower-rate saturation threshold:**
   ```math
   c_{\mathrm{sat}, R}^-(\varepsilon) := \inf\Big\{c > 0 : \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)\Big\} \in [0, \infty].
   ```
   By Proposition 1.1(2), $c_{\mathrm{sat}, R}^-(\varepsilon)$ is unchanged whether defined via $\mathcal{M}_c^{\mathrm{O}}$, $\mathcal{M}_c^{\mathrm{ev}}$, or $\mathcal{M}_c^{\mathrm{glob}}$; in particular, at $R = P$, $c_{\mathrm{sat}, P}^-(\varepsilon)$ coincides identically with the threshold $A_*(\varepsilon)$ defined in `GF-675` §3.2 (`Boundary/README.md` lines 641–647).
2. **Upper-rate saturation threshold:**
   ```math
   c_{\mathrm{sat}, R}^+(\varepsilon) := \inf\Big\{c > 0 : \lambda_{+, R}(c, \varepsilon) = I(\varepsilon)\Big\} \in [0, \infty].
   ```
3. **Full two-sided limit saturation threshold:**
   ```math
   c_{\mathrm{sat}, R}^{\mathrm{lim}}(\varepsilon) := \inf\Big\{c > 0 : \forall \mu \in \mathcal{M}_c^{\mathrm{O}},\ \lim_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} = I(\varepsilon)\ \text{for } \mu\text{-a.e. } x \in [0, 1)\Big\} \in [0, \infty].
   ```

Because $\lim_{N \to \infty} N^{-1}\log R_x(N, \varepsilon) = I(\varepsilon)$ holds $\mu$-a.e. if and only if both $\underline{\rho}_R(x, \varepsilon) \ge I(\varepsilon)$ $\mu$-a.e. and $\overline{\rho}_R(x, \varepsilon) \le I(\varepsilon)$ $\mu$-a.e., monotonicity in $c$ (§1.5) yields the exact relation

```math
c_{\mathrm{sat}, R}^{\mathrm{lim}}(\varepsilon) = \max\Big(c_{\mathrm{sat}, R}^-(\varepsilon),\, c_{\mathrm{sat}, R}^+(\varepsilon)\Big) \in [0, \infty].
```

These thresholds must not be conflated: `GF-675` and §§2–3 below produce singular measures with $\underline{\rho}_R < I(\varepsilon)$ (bounding $c_{\mathrm{sat}, R}^-(\varepsilon)$ and hence $c_{\mathrm{sat}, R}^{\mathrm{lim}}(\varepsilon)$ from below), whereas no measure in $\mathcal{M}_c^{\mathrm{O}}$ with $\overline{\rho}_R > I(\varepsilon)$ is known ($c_{\mathrm{sat}, R}^+(\varepsilon) \in [0, \infty]$ has no positive lower bound proved and no finite upper bound proved).

### 1.5 Monotonicity, Endpoints, and Continuity Without Assuming a Sharp Finite Transition

**Proposition 1.2 (Monotonicity, endpoint limits, and possible discontinuities).** *For every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*
1. **Monotonicity in $c$ and $\varepsilon$ (and non-automaticity of $c_{\mathrm{sat}, R}^-$ monotonicity):**
   - *For fixed $\varepsilon \in (0, 1)$, $0 < c_1 \le c_2 \implies \mathcal{M}_{c_2}^{\mathrm{O}} \subseteq \mathcal{M}_{c_1}^{\mathrm{O}} \implies 0 < \lambda_{-, R}(c_1, \varepsilon) \le \lambda_{-, R}(c_2, \varepsilon) \le I(\varepsilon)$ and $\lambda_{+, R}(c_1, \varepsilon) \ge \lambda_{+, R}(c_2, \varepsilon) \ge I(\varepsilon)$. Consequently $\{c > 0 : \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)\}$ is either empty ($c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$) or an upper ray $(c_{\mathrm{sat}, R}^-(\varepsilon), \infty)$ or $[c_{\mathrm{sat}, R}^-(\varepsilon), \infty)$.*
   - *For fixed $c > 0$, $0 < \varepsilon_1 \le \varepsilon_2 < 1 \implies R_x(N, \varepsilon_1) \le R_x(N, \varepsilon_2)$ pointwise $\implies \lambda_{-, R}(c, \varepsilon_1) \le \lambda_{-, R}(c, \varepsilon_2)$. However, because **both** $\lambda_{-, R}(c, \varepsilon)$ and the target $I(\varepsilon)$ are strictly increasing in $\varepsilon$, monotonicity of $\varepsilon \mapsto c_{\mathrm{sat}, R}^-(\varepsilon)$ is **not** automatic from monotonicity alone.*
2. **Endpoint behavior in $c$ and $\varepsilon$:**
   - *As $c \to \infty$ at fixed $\varepsilon \in (0, 1)$: by `GF-674` Theorem 2 (`Lower/README.md` §6) and `Upper/README.md` §5, for every $\eta > 0$ there exist finite constants $A_-(\varepsilon, \eta), A_+(\varepsilon, \eta) < \infty$ such that $c > A_-(\varepsilon, \eta) \implies \lambda_{-, P}(c, \varepsilon) \ge I(\varepsilon) - \eta$ and $c > A_+(\varepsilon, \eta) \implies \lambda_{+, B_{\mathrm{star}}}(c, \varepsilon) \le I(\varepsilon) + \eta$. Hence unconditionally*
     ```math
     \lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)
     \qquad \text{and} \qquad
     \lim_{c \to \infty} \lambda_{+, R}(c, \varepsilon) = I(\varepsilon).
     ```
     *Crucially, $\lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)$ is compatible **both** with finite saturation ($c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$) **and** with strictly sub-saturated asymptotic approach ($\lambda_{-, R}(c, \varepsilon) < I(\varepsilon)$ for all $c > 0$, $c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$).*
   - *As $c \downarrow 0$ at fixed $\varepsilon \in (0, 1)$: Theorems 2.1 and 2.2 / 3.4 below establish $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon) / c^2 = \varepsilon$, hence $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon) = 0$ (matching $c = 0$, where $\delta_0$ gives $R_0(N, \varepsilon) = 1$ and $\underline{\rho}_R(0, \varepsilon) = 0$).*
   - *As $\varepsilon \downarrow 0$ at fixed $c > 0$: $0 < \lambda_{-, R}(c, \varepsilon) \le I(\varepsilon) \le D_{\mathrm{KL}}(\frac{1+\varepsilon}{2} \,\|\, \frac{1-\varepsilon}{2}) = \varepsilon \log\frac{1+\varepsilon}{1-\varepsilon} \to 0$.*
   - *As $\varepsilon \uparrow 1$: for every $p \in (0, 1 - \varepsilon)$, $\frac{p + \varepsilon}{p} > \frac{1}{1 - \varepsilon}$, and setting $u := \frac{1 - p - \varepsilon}{1 - p} \in (0, 1)$ with $u \log u \ge -\frac{1}{e}$ gives*
     ```math
     I(\varepsilon) \ge \varepsilon \log\frac{1}{1 - \varepsilon} - \frac{1}{e} \longrightarrow +\infty \qquad (\varepsilon \uparrow 1).
     ```
     *Combined with $\lambda_{-, B_{\mathrm{star}}}(c, \varepsilon) \le c^2 \varepsilon < c^2$ (Theorem 3.4), every fixed finite $c > 0$ fails saturation once $\varepsilon$ is close to $1$, and $\lim_{\varepsilon \uparrow 1} c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$ across all four ranges.*
3. **Continuity and jump analysis:** *Because $c \mapsto \lambda_{-, R}(c, \varepsilon)$ is monotone on $(0, \infty)$ (and $\varepsilon \mapsto \lambda_{-, R}(c, \varepsilon)$ is monotone on $(0, 1)$), left and right limits exist everywhere and jump discontinuities form at most a countable set. Neither left-continuity nor right-continuity may be assumed without proof: as $c_n \uparrow c$, measures $\mu_n \in \mathcal{M}_{c_n}^{\mathrm{O}}$ need not have bounded prefactors $C_{\mu_n}$ (and $\mathrm{ess\,inf}_\mu\, \underline{\rho}_R$ is not weak-$*$ continuous), so even if $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$ the infimum need not be a minimum; as $c_n \downarrow c$, $\bigcap_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}} \supsetneq \mathcal{M}_c^{\mathrm{O}}$ (e.g. $T_\mu(H) \asymp e^{-c\sqrt{\log H}} \log\log H$ lies in $\bigcap_{c' < c} \mathcal{M}_{c'}^{\mathrm{O}} \setminus \mathcal{M}_c^{\mathrm{O}}$, while $e^{-c\sqrt{\log H}} / \log\log H$ lies in $\mathcal{M}_c^{\mathrm{O}} \setminus \bigcup_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}}$).* $\square$

---

## 2. Adversarial Reconstruction and Step-by-Step Audit of `reviews/phase94/A0-boundary-blind.md` (§D.2)

We audit every step of the blind problem-only proposal [`reviews/phase94/A0-boundary-blind.md`](../../../reviews/phase94/A0-boundary-blind.md) without treating any part of it as a registered premise, demanding explicit constants or demonstrably feasible recursive choices at every scale.

### 2.0 Master Audit Table of `A0-boundary-blind.md`

| `A0` Locator & Claim | Audit Verdict | Missing Detail / Bug Identified & Repair Supplied Here | Ranges Covered & Quantifiers |
| --- | --- | --- | --- |
| §1 Grid test $f_G = h_G * F_K$ & reduction to $Z_G(b^t x) \ge \nu n$ | **Survives after explicit degree repair** | `A0` omitted the Fejér degree $K(\eta)$ needed to ensure $f_G \ge \mathbf{1}_G - \eta$ right up to the half-open endpoints of $G$. **Repaired (§2.1):** extend the plateau of $h_G$ by $\eta/2$ on each side with $\eta = (\varepsilon - \kappa')/12$, $g = \lceil 12/(\varepsilon - \kappa') \rceil$ (verifying $|G| + 3\eta < 1$, no circle wrap-around), giving explicit $K = \lceil 144/(\varepsilon - \kappa')^2 \rceil$ and $L \le \frac{2}{\pi}(1 + \log K)$. | Reduction starts from $D_N(x; b) > \varepsilon$, hence controls extreme discrepancy $B$ (and $P$ via persistence). |
| §1 Lemmas 1.1–1.2 & Prop. 1.3 lacunary moment bound `(K)` | **Survives unconditionally** | Verified line-by-line (§2.1): parity split gives ratio $b^2 \ge 4 \ge 3$ for **all** $b \ge 2$; writing $Q(y) = Z_G(y)^{2m}$ in $y$ first makes $\widehat{Q}(0) = \int_0^1 Z_G(y)^{2m}\,dy$ exact **even when $2 \le b \le K$**, while every nonzero mode $\xi b^t$ ($\xi \ne 0$) has $\|\xi b^t\| \ge b^t$. | Valid $\forall \mu$, $\forall \varepsilon \in (0, 1)$, $\forall \kappa' \in (0, \varepsilon)$, $\forall N \ge N_0(\varepsilon, \kappa')$, $\forall b \ge 2$, $\forall m \ge 1$. |
| §2 Theorem A & small-$c$ lower half $\liminf_{c \downarrow 0} \lambda_-(c, \varepsilon)/c^2 \ge \varepsilon$ | **Survives unconditionally (made explicit in Thm 2.1)** | **Confirmed:** The matching lower bound **does** hold! With $A_*, B$ fixed by $(\varepsilon, \kappa')$ independently of $c$ and $\lambda = \theta c^2 \kappa'$ ($\theta \in (0, 1)$), $\ell(c) \to +\infty$, $\beta(c) = 6(\log B)/\ell(c) \to 0$, and $c\sqrt{\kappa'/\lambda} = \theta^{-1/2} > 1 + \beta(c)$ as $c \downarrow 0$. Theorem 2.1 gives an explicit closed-form all-$c$ bound $\Lambda_{\mathrm{low}}(c, \varepsilon) > 0$. | Covers **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ via $P$; $\forall \varepsilon \in (0, 1)$, $\forall \mu \in \mathcal{M}_c^{\mathrm{O}}$. |
| §3 Theorem B (above critical gauge & $c \ge c_0(\varepsilon, \delta)$) | **Survives after minor repairs; no finite saturation** | `A0` §3.1 used $1 + (e^s - 1)f_G \ge e^{s f_G}$ implicitly (justified by convexity of $u \mapsto e^{s u}$ on $0 \le f_G \le 1$ and $p + d < 1 - \eta$), omitted the $g^2$ grid-arc factor and countable rational $(\varepsilon, \lambda)$ squeezing, and took $\lambda_0$ at $c = 1$ (requiring $c_0(\varepsilon, \delta) \ge 1$). As $\delta \downarrow 0$, $c_0(\varepsilon, \delta) = \Omega_\varepsilon(\delta^{-1/2}) \to +\infty$. | Already superseded in Phase 94 by registered `GF-674` (with kernel-verified A1 lower core). |
| §4.1–4.2 Infinite-convolution bump $\varphi$, truncation $E_\beta$, & Lemma 4.1 | **Survives with explicit $L_\varphi(p)$ & tail bounds** | `A0` left $L_\varphi$ and tail onset implicit, even though $p_k = 1/(2k) \to 0$ in Choice `(Z)` makes $L_{\varphi_k}$ grow with $k$. **Repaired (§2.3):** proved $L_\varphi \le 1 + \frac{4\pi e^2}{3p}$ and $\sum_{\|h\| > H_0} \|\widehat{\varphi}(h)\| \le \frac{4e(1 + \gamma\sqrt{H_0})}{\gamma^2} e^{-\gamma\sqrt{H_0}}$ explicitly; verified $\|\beta^j - z^j\| \ge \|\beta - z\|\beta^{j-1}$ for **both** $0 < z < \beta$ and $z \ge \beta$, sharpening $Q = 10 m H_0^2$ to $5 m H_0^2$. | Valid at every stage $k \ge 3$ once $N_k \ge N_{k, \min}(k, p_k, \lambda_k)$. |
| §4.3 Product $F_k = F_{k-1} G_k$, `(S)`, $C^2$ tail, renormalization $\mu = \nu_0/\nu_0(\mathbb{T})$, & $(\log\|\xi\|)^{0.47}$ | **Needs two explicit repairs (both feasible)** | (1) `A0` used `(S)` across $[M_k/4, 2 U_k)$ and $[2 U_k, M_{k+1}/4)$ without listing $M_{k+1} > \max(8 U_k, e^{\lambda_k N_k})$ in Conditions 1–6; (2) `A0` wrote $+2r$ instead of $A_{k-1} r$ without noting Young's $\ell^\infty$–$\ell^1$ bound $\|\widehat{F_{k-1}} * E_k\|_\infty \le \widehat{F_{k-1}}(0) r < 2 r$. Both are **repaired explicitly (§2.3)**, and $(\log\|\xi\|)^{11/23} \gg (\log\|\xi\|)^{0.47}$ is verified. Infinite Fourier support + renormalization $\nu_0(\mathbb{T}) \in [47/48, 49/48]$ yield $\mu \in \mathcal{M}_c^{\mathrm{O}}$ (not exact polynomial stabilization $\widehat{Q_k}(0) = 1$; cf. §3). | Choice `(F)`: $\mu \in \mathcal{M}_c^{\mathrm{O}}$ for every $c < \sqrt{\lambda/\kappa}$ (hence $\mu \in \mathcal{M}_c^{\mathrm{ev}}$ for strictly smaller $c$). |
| §4.3–4.4 Choice `(F)`: $\lambda_-(c, \varepsilon) \le \min(c^2\varepsilon, I(\varepsilon))$, failure for $c < \sqrt{I(\varepsilon)/\varepsilon}$, $\lambda_-/c^2 \to \varepsilon$ | **Survives after repairs (also superseded cleanly by finite-degree §3)** | Portmanteau closed-set support inclusion $\mathrm{supp}(\mu) \subseteq \bigcap_{k \ge 3} E_k$ (using $[p_k/4, 3p_k/4] \subset (0, 3/8)$ bounded away from $0 \sim 1$) gives deterministic star failure $D_{N_k}^\star(x; \beta) \ge \kappa - p > \varepsilon_0$ on $\mathrm{supp}(\mu)$. Optimizing $(\kappa, p, \lambda)$ gives $\lambda_{-, R}(c, \varepsilon_0) \le \min(c^2\varepsilon_0, I(\varepsilon_0))$. (§3 below achieves the **same** optimal range using pure finite-degree polynomials in $\mathcal{M}_c^{\mathrm{glob}}$!) | Covers **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ via $B_{\mathrm{star}}$; $\forall \varepsilon_0 \in (0, 1)$, $\forall c > 0$. |
| §4.3–4.4 Choice `(Z)`: simultaneous zero lower rate $\forall \varepsilon \in (0, 1)$ under $O(e^{-\psi(H)\sqrt{\log H}})$ ($\psi \to 0$) | **Had a nontrivial gap in "(enlarge $\psi$)"; repaired unconditionally (Lemma 2.3, Thm 2.4)** | `A0` line 237 wrote *"we may assume $\psi(H)\sqrt{\log H}$ is nondecreasing (enlarge $\psi$)"* with zero proof, yet the supremum transfer $T_\mu(H) = \sup_{\|\xi\| \ge H} \|\widehat{\mu}(\xi)\|$ across later stages $k$ requires an envelope $\widetilde{\psi} \ge \psi$ that is **simultaneously** $\widetilde{\psi}(H) \to 0$, **nonincreasing** in $H$, **and** has $\widetilde{\psi}(H)\sqrt{\log H}$ **nondecreasing** in $H$! **Lemma 2.3 supplies an explicit one-line formula** proving this unconditionally; **Theorem 2.4** certifies simultaneous zero lower rate for all $\varepsilon \in (0, 1)$ on one $\mu$-full-measure set. | Single singular a.s. absolutely normal $\mu \perp \mathrm{Leb}$ covering **all $\varepsilon \in (0, 1)$ simultaneously** and **all four ranges**. |
| §5 Theorem D ($\limsup \ge I(\varepsilon)$ on `(F)` and `(Z)`) | **Survives after minor repairs; exact $\limsup = I(\varepsilon)$ still `Open`** | Minor missing factors ($K b^M$ vs. $b^M$ degree bound, $\frac{3}{2} g^2$ normalization/grid prefactor, verifying $A m/n \to 0 \le e^{-1}$ at $\ell = 1$ in Range 2, and rational squeezing via $\varepsilon$-independent Condition 6) are all verified (§2.4). `A0` leaves $\limsup \le I(\varepsilon)$ completely `Open` (`GF-675` Theorem 3.3 goes strictly further by proving exact persistent $\limsup = I(1/16)$ on $\mu^{(\alpha)}$ and restricted $\limsup = I(1/16)$ on $\mathcal{G}$). | Covers **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ via $P$; $\forall \varepsilon \in (0, 1)$ simultaneously. |

### 2.1 Explicit Reconstruction of `A0` §§1–2 and Proof of the Matching Small-$c$ Lower Bound

Fix $\varepsilon \in (0, 1)$ and $\kappa' \in (0, \varepsilon)$. Put

```math
\nu := \frac{\varepsilon - \kappa'}{2} > 0,
\qquad
\eta := \frac{\varepsilon - \kappa'}{12} > 0,
\qquad
g := \left\lceil \frac{12}{\varepsilon - \kappa'} \right\rceil \in \mathbb{N}_{\ge 13},
\qquad
K := \left\lceil \frac{1}{\eta^2} \right\rceil = \left\lceil \frac{144}{(\varepsilon - \kappa')^2} \right\rceil.
```

For each grid arc $G = [a, a + |G|) \pmod 1$ with $a \in g^{-1}\mathbb{Z}/\mathbb{Z}$ and $|G| \in \{g^{-1}, \dots, (g - 1)g^{-1}\}$ satisfying $|G| \le 1 - \varepsilon + \frac{2}{g}$, we have $|G| + 3\eta \le 1 - \varepsilon + \frac{\varepsilon - \kappa'}{6} + \frac{\varepsilon - \kappa'}{4} = 1 - \frac{7\varepsilon + 5\kappa'}{12} < 1$, so extending $G$ to the closed plateau $[a - \frac{\eta}{2}, a + |G| + \frac{\eta}{2}] \pmod 1$ and ramping linearly to $0$ over width $\eta$ on each side produces a non-wrapping trapezoid $h_G \in C(\mathbb{T})$ with $0 \le h_G \le 1$, $\int_{\mathbb{T}} h_G(x)\,dx = |G| + 2\eta$, and total variation $\mathrm{TV}(h_G) = 2$. Convolving with the degree-$K$ Fejér kernel $F_K(u) = \frac{1}{K + 1}\big|\sum_{r = 0}^K e(r u)\big|^2$ gives a real trigonometric polynomial $f_G := h_G * F_K$ of degree $\le K$ satisfying:
- $0 \le f_G(x) \le 1$ everywhere on $\mathbb{T}$, with mean $p_G := \widehat{f_G}(0) = |G| + 2\eta$;
- For every $x \in G$, shifts $|u| \le \frac{\eta}{2}$ keep $x - u$ inside the closed plateau where $h_G = 1$, while $F_K(u) \le \frac{1}{4(K + 1) u^2}$ gives $\int_{\eta/2 < |u| \le 1/2} F_K(u)\,du < \frac{1}{(K + 1)\eta} < \eta$, so $f_G(x) \ge 1 - \eta$ on $G$ (and hence $f_G(x) \ge \mathbf{1}_G(x) - \eta$ everywhere on $\mathbb{T}$);
- Integration by parts gives $|\widehat{f_G}(k)| \le |\widehat{h_G}(k)| \le \frac{\mathrm{TV}(h_G)}{2\pi |k|} = \frac{1}{\pi |k|}$ for $1 \le |k| \le K$, so
  ```math
  L(\varepsilon, \kappa') := \max_G \sum_{k \ne 0} \big|\widehat{f_G}(k)\big|
  \le \frac{2}{\pi} \sum_{k = 1}^K \frac{1}{k}
  \le \frac{2}{\pi}\big(1 + \log K\big) =: \overline{L}(\varepsilon, \kappa') < \infty.
  ```

Put $t := \lceil \kappa' N \rceil$ and $n := N - t$. Whenever $N \ge N_{\mathrm{red}}(\varepsilon, \kappa') := \max\big(\lceil \frac{2}{1 - \kappa'} \rceil + 2,\, \lceil \frac{1}{\kappa'(\varepsilon - \kappa')} \rceil\big)$, we have $n \ge \frac{1 - \kappa'}{2} N \ge 1$ and $N\kappa' - t(1 - \ell - \varepsilon + \kappa') \ge \kappa'(\varepsilon - \kappa') N - 1 \ge 0$ for every $\ell \in (0, 1 - \varepsilon)$. If $D_N(x; b) > \varepsilon$, circular arc complementation supplies an arc $A$ of length $\ell \in (0, 1 - \varepsilon)$ holding $> N(\ell + \varepsilon)$ samples, hence $> N(\ell + \varepsilon) - t \ge n(\ell + \varepsilon - \kappa')$ late samples $\{b^i x\}$ ($t \le i < N$). Outward rounding to a $g^{-1}$-grid arc $G \supseteq A$ ($|G| < \ell + \frac{2}{g}$) and setting $y := b^t x$ gives

```math
\sum_{j = 0}^{n - 1} f_G(b^j y)
> n(\ell + \varepsilon - \kappa' - \eta)
> n\left(|G| - \frac{2}{g} + \varepsilon - \kappa' - \eta\right)
= n\left(p_G + \varepsilon - \kappa' - 3\eta - \frac{2}{g}\right)
\ge n(p_G + \nu),
```

since $3\eta + \frac{2}{g} \le \frac{\varepsilon - \kappa'}{4} + \frac{\varepsilon - \kappa'}{6} < \frac{\varepsilon - \kappa'}{2} = \nu$. Thus $Z_G(y) := \sum_{j = 0}^{n - 1} (f_G(b^j y) - p_G) > \nu n$.

**Theorem 2.1 (Explicit lacunary moment inequality `(K)`, closed-form all-$c$ lower bound $\Lambda_{\mathrm{low}}(c, \varepsilon) > 0$, and exact small-$c$ lower asymptotic across all four ranges).**
1. **Moment inequality `(K)` without any large-base restriction:** *Put $A(\varepsilon, \kappa') := \frac{8 e \overline{L}(\varepsilon, \kappa')^2}{\nu^2}$ and $B(\varepsilon, \kappa') := \max\big(1, \frac{\overline{L}(\varepsilon, \kappa')}{\nu}\big)$. For every Borel probability measure $\mu$ on $\mathbb{T}$, every $N \ge N_{\mathrm{red}}(\varepsilon, \kappa')$, **every** integer radix $b \ge 2$, and every integer $m \ge 1$,*
   ```math
   \mu\big(\{x \in [0, 1) : D_N(x; b) > \varepsilon\}\big)
   \le g^2 \left[ \left(\frac{A(\varepsilon, \kappa')\, m}{n}\right)^m + B(\varepsilon, \kappa')^{2 m}\, T_\mu(b^t) \right].
   ```
2. **Explicit all-$c$ lower bound $\Lambda_{\mathrm{low}}(c, \varepsilon) > 0$:** *Put $A_*(\varepsilon, \kappa') := \frac{8 A(\varepsilon, \kappa')}{1 - \kappa'}$. For every $c > 0$ and every $\lambda > 0$ satisfying*
   ```math
   \ell := \log\frac{1}{A_*(\varepsilon, \kappa')\,\lambda} \ge 1,
   \qquad
   \beta := \frac{6 \log B(\varepsilon, \kappa')}{\ell},
   \qquad
   c\sqrt{\frac{\kappa'}{\lambda}} > 1 + \beta,
   ```
   *every $\mu \in \mathcal{M}_c^{\mathrm{O}}$ satisfies $P_x(N, \varepsilon) \ge \lfloor e^{\lambda N} \rfloor$ eventually for $\mu$-a.e. $x \in [0, 1)$. Consequently, setting $\Lambda_{\mathrm{low}}(c, \varepsilon) := \sup\{\lambda > 0 : \exists \kappa' \in (0, \varepsilon) \text{ satisfying the three inequalities above}\} > 0$, all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ satisfy $\lambda_{-, R}(c, \varepsilon) \ge \Lambda_{\mathrm{low}}(c, \varepsilon) > 0$ for all $c > 0$ and $\varepsilon \in (0, 1)$.*
3. **Matching small-$c$ lower asymptotic:** *For every fixed $\varepsilon \in (0, 1)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*
   ```math
   \liminf_{c \downarrow 0} \frac{\lambda_{-, R}(c, \varepsilon)}{c^2}
   \ge \liminf_{c \downarrow 0} \frac{\Lambda_{\mathrm{low}}(c, \varepsilon)}{c^2}
   \ge \varepsilon.
   ```

*Proof.*
(1) For any real cosine sum $S(y) = \sum_{j = 1}^J r_j \cos(2\pi n_j y + \varphi_j)$ with positive integers $n_{j + 1} \ge 3 n_j$ and $V := \sum_{j = 1}^J r_j^2 > 0$, convexity of $u \mapsto e^{a u}$ on $[-1, 1]$ gives $0 < e^{a\cos\theta} \le \cosh a + \sinh a \cdot \cos\theta$. Multiplying over $j = 1, \dots, J$ and integrating over $[0, 1)$ kills every nonempty signed frequency combination $\sum_{j \in I} \sigma_j n_j$ because $|\sum_{j \in I} \sigma_j n_j| \ge n_{\max I}(1 - \sum_{r \ge 1} 3^{-r}) > \frac{1}{2} n_{\max I} > 0$, leaving $\int_0^1 \cosh(s S(y))\,dy \le \prod_{j = 1}^J \cosh(s r_j) \le e^{s^2 V / 2}$. Using $S^{2m} \le \frac{(2m)!}{s^{2m}} \cosh(s S)$, $(2m)! \le (2m)^{2m}$, and $s^2 = \frac{2m}{V}$ yields $\int_0^1 S(y)^{2m}\,dy \le (2 e m V)^m$. Writing $f_G(t) - p_G = \sum_{h = 1}^K 2|\widehat{f_G}(h)| \cos(2\pi h t + \varphi_h)$ and splitting $0 \le j < n$ into even and odd parities (within each parity, frequencies $h b^{2r}$ or $h b^{2r + 1}$ have ratio $b^2 \ge 4 \ge 3$ for **every** $b \ge 2$, with $\le n$ terms) gives $\|Z_G\|_{L^{2m}(\mathrm{Leb})} \le \sum_{h = 1}^K 2 \cdot 2|\widehat{f_G}(h)|\sqrt{2 e m n} \le \sqrt{8 e \overline{L}^2 m n}$ by Minkowski's inequality, i.e. $\int_0^1 Z_G(y)^{2m}\,dy \le (8 e \overline{L}^2 m n)^m$. Now expand $Q(y) := Z_G(y)^{2m} = \widehat{Q}(0) + \sum_{\xi \in \mathbb{Z} \setminus \{0\}} \widehat{Q}(\xi) e(\xi y)$ as a trigonometric polynomial **in $y$ first**: its constant term is $\widehat{Q}(0) = \int_0^1 Z_G(y)^{2m}\,dy$ (requiring no $b > K$ condition!), its $\ell^1$ Fourier norm is $\le (\|\widehat{Z_G}\|_{\ell^1})^{2m} \le (n \overline{L})^{2m}$, and under $y = b^t x$ every $\xi \ne 0$ maps to $\xi b^t$ with $|\xi b^t| \ge b^t$. Integrating $Q(b^t x)$ against $\mu$, applying Markov's inequality at $(\nu n)^{2m}$, and taking a union over the $< g^2$ grid arcs yields (1).

(2) Fix $\mu \in \mathcal{M}_c^{\mathrm{O}}$ ($T_\mu(H) \le C_\mu e^{-c\sqrt{\log H}}$ for all $H \ge 1$) and admissible $(\kappa', \lambda)$. For $2 \le b \le \lfloor e^{\lambda N} \rfloor$, put $m := \lceil 3\log(b N)/\ell \rceil$. Once $N$ is large enough that $N \ge N_{\mathrm{red}}(\varepsilon, \kappa')$, $\log N \le \frac{1}{6}\lambda N$, and $\ell \le \frac{1}{6}\lambda N$, we have $n \ge \frac{1 - \kappa'}{2} N$ and $m \le \frac{4\lambda N}{\ell}$, so $\frac{A m}{n} \le \frac{A_* \lambda}{\ell} \le A_* \lambda = e^{-\ell}$ and $(\frac{A m}{n})^m \le e^{-\ell m} \le (b N)^{-3}$. Meanwhile $B^{2m} \le B^2 (b N)^\beta$ and, for $u := \log b \in [\log 2, \lambda N]$ and $\rho := c\sqrt{\kappa'/\lambda} > 1 + \beta$, we have both $c\sqrt{\kappa' N u} \ge \rho u$ (since $N \ge u/\lambda$) and $c\sqrt{\kappa' N u} \ge c\sqrt{\kappa' N \log 2}$ (since $u \ge \log 2$). Choosing $\tau := \frac{\rho - 1 - \beta}{2\rho} \in (0, 1)$ so $\gamma := (1 - \tau)\rho - \beta = \frac{\rho + 1 - \beta}{2} > 1$ gives

```math
B^{2m} T_\mu(b^t) \le C_\mu B^2 N^\beta \exp\Big({-}\tau c\sqrt{\kappa' N \log 2}\Big)\, b^{-\gamma}.
```

Summing over $2 \le b \le \lfloor e^{\lambda N} \rfloor$ and $N$ converges ($\sum_{N, b} (b N)^{-3} < \infty$ and $\sum_b b^{-\gamma} \sum_N N^\beta e^{-\tau c\sqrt{\kappa' \log 2}\,\sqrt{N}} < \infty$). By Borel–Cantelli, for $\mu$-a.e. $x$ there exists $N_*(x)$ such that every $M \ge N \ge N_*(x)$ and every $2 \le b \le \lfloor e^{\lambda N} \rfloor \le \lfloor e^{\lambda M} \rfloor$ passes $D_M(x; b) \le \varepsilon$, proving $P_x(N, \varepsilon) \ge \lfloor e^{\lambda N} \rfloor$.

(3) Fix $\kappa' \in (0, \varepsilon)$ and $\theta \in (0, 1)$. Since $A_*(\varepsilon, \kappa')$ and $B(\varepsilon, \kappa')$ are independent of $c$, setting $\lambda(c) := \theta c^2 \kappa'$ gives $\ell(c) = \log\frac{1}{A_* \theta \kappa' c^2} \to +\infty$ and $\beta(c) = \frac{6\log B}{\ell(c)} \to 0$ as $c \downarrow 0$, while $c\sqrt{\kappa'/\lambda(c)} = \theta^{-1/2} > 1$. Hence $\lambda(c)$ is admissible for all sufficiently small $c > 0$, proving $\liminf_{c \downarrow 0} \Lambda_{\mathrm{low}}(c, \varepsilon)/c^2 \ge \theta \kappa'$. Letting $\theta \uparrow 1$ and $\kappa' \uparrow \varepsilon$ gives $\ge \varepsilon$. $\square$

*(Why moments beat Chernoff products at small $c$:* In `GF-674` Corollary 2.1, splitting $[s, N)$ into blocks of length $\lceil T_0 \log(b N) \rceil$ requires $\rho T_0 > 5$ with $\rho < I(\varepsilon)$ bounded, so $D = 2(T_0 + 1)\log C + 5 > 5$ cannot approach $1$ as $c \downarrow 0$. In Theorem 2.1, $\ell = \log\frac{1}{A_* \lambda} \to +\infty$ as $\lambda \downarrow 0$, so moment order $m = \lceil 3\log(b N)/\ell \rceil = o(\log(b N))$ pays vanishing exponent $\beta = 6(\log B)/\ell \to 0$ and recovers the unit leading factor $1 \cdot \varepsilon c^2$. Conversely, $\ell \ge 1$ caps Theorem 2.1 at $\lambda \le (e A_*)^{-1} \ll I(\varepsilon)$, so reaching $I(\varepsilon)$ at large $c$ requires Chernoff products as in `GF-674` §6 and §4.1 below.)*

### 2.2 Audit of `A0` §3 (Above the Critical Gauge)

In `A0` §3.1, the Chernoff product $P(y) = \prod_{j < n}(1 + (e^s - 1) f_G(b^j y))$ with $s = \log\frac{(p_G + d)(1 - p_G)}{p_G(1 - p_G - d)} > 0$ is valid for smooth $[0, 1]$-valued $f_G$ because convexity of $u \mapsto e^{s u}$ on $[0, 1]$ gives the chord inequality $1 + (e^s - 1) f_G \ge \exp(s f_G)$ pointwise, while $|G| < 1 - \varepsilon + \frac{2}{g}$, $p_G = |G| + \eta$, and $d = \varepsilon - \kappa' - 2\eta - \frac{2}{g}$ satisfy $p_G + d < 1 - \kappa' - \eta < 1 - \eta$ (bounding $e^s \le \eta^{-2}$ uniformly across grid arcs). Restoring the omitted $g^2$ grid-arc factor, requiring $c_0(\varepsilon, \delta) \ge 1$ (since $\lambda_0$ was invoked from Theorem A at $c = 1$), and intersecting over rational $(\varepsilon, \lambda)$ completes `A0` Theorem B — a theorem already established end-to-end in registered `GF-674`. As $\delta = I(\varepsilon) - \lambda \downarrow 0$, `(1 - \kappa') I(d) > \lambda` forces $\kappa' = O_\varepsilon(\delta)$, so `A0`'s finite-$c$ condition $c\sqrt{\lambda_0 \kappa'} > \lambda + C_1$ diverges as $\Omega_\varepsilon(\delta^{-1/2}) \to +\infty$.

### 2.3 Reconstruction and Explicit Repair of `A0` §4 (Infinite-Convolution Bump Product)

We now audit every scale and constant of `A0` §§4.1–4.3 (`k \ge 3`, parameters $(p_k, \kappa_k, \lambda_k)$ with $0 < p_k < \frac{1}{2}$, $\kappa_k \in (0, 1)$, $\lambda_k > 0$, $c_k := \sqrt{\lambda_k / \kappa_k}$, $\Lambda := \max(1, \sup_{k \ge 3} \lambda_k)$):

1. **Infinite-convolution bump $\varphi_k$ with explicit $\ell^1$ and tail constants (§4.1):** Set $w_{k, j} := \frac{3 p_k}{\pi^2 j^2}$ ($j \ge 1$), so $\sum_{j = 1}^\infty w_{k, j} = \frac{p_k}{2}$, and let $\varphi_k$ be the density of $\frac{p_k}{2} + \sum_{j = 1}^\infty w_{k, j} U_j$ ($U_j$ i.i.d. $\mathrm{Unif}[-\frac{1}{2}, \frac{1}{2}]$). Because $0 < p_k < \frac{1}{2}$, its exact closed support is $\mathrm{supp}(\varphi_k) = [\frac{p_k}{4}, \frac{3 p_k}{4}] \subset (0, \frac{3}{8})$ (strictly away from $0 \sim 1$). With $\gamma_k := \sqrt{\frac{3 p_k}{\pi e}}$, every $1 \le j \le \gamma_k \sqrt{|h|}$ satisfies $\pi |h| w_{k, j} = \frac{3 p_k |h|}{\pi j^2} \ge e$, hence $\big|\frac{\sin(\pi h w_{k, j})}{\pi h w_{k, j}}\big| \le \frac{1}{e}$, proving $|\widehat{\varphi_k}(h)| \le \exp(1 - \gamma_k \sqrt{|h|})$ for all $h \in \mathbb{Z}$. Integral comparison with $\int_0^\infty e^{-\gamma_k \sqrt{u}}\,du = \frac{2}{\gamma_k^2}$ supplies the **explicit** $p_k$-dependent bounds (omitted in `A0`, and essential in Choice `(Z)` where $p_k = \frac{1}{2k} \to 0$):
   ```math
   L_{\varphi_k} := \sum_{h \in \mathbb{Z}} \big|\widehat{\varphi_k}(h)\big|
   \le 1 + \frac{4 e}{\gamma_k^2} = 1 + \frac{4 \pi e^2}{3 p_k},
   \qquad
   \sum_{|h| > H_0} \big|\widehat{\varphi_k}(h)\big|
   \le \frac{4 e (1 + \gamma_k \sqrt{H_0})}{\gamma_k^2} \exp\big({-}\gamma_k \sqrt{H_0}\big).
   ```
2. **Truncation $E_\beta$ and base-spreading Lemma 4.1 (§4.2):** Put $M_k := \lceil e^{\lambda_k N_k} \rceil$, $m_k := \lceil \kappa_k N_k \rceil \le N_k - 1$ (once $N_k \ge \frac{2}{1 - \kappa_k}$), and $H_{0, k} := N_k^6$. For $\beta \in [M_k, 2 M_k) \cap \mathbb{Z}$, set $g_\beta(x) := \prod_{i = 1}^{m_k} \varphi_k(\beta^i x)$ (omitting $i = 0$) and $G_k := M_k^{-1}\sum_{\beta = M_k}^{2 M_k - 1} g_\beta$. Splitting $\widehat{g_\beta} = S_\beta + E_\beta$ at $\max_i |h_i| \le H_{0, k}$ vs. $> H_{0, k}$ gives
   ```math
   \|E_k\|_{\ell^1} \le \max_\beta \|E_\beta\|_{\ell^1}
   \le m_k L_{\varphi_k}^{m_k - 1} \frac{4 e(1 + \gamma_k N_k^3)}{\gamma_k^2} \exp(-\gamma_k N_k^3)
   \le \exp\big({-}N_k^{5/2}\big) =: r_k
   ```
   for all $N_k \ge N_{k, \mathrm{tail}}(p_k)$ (since $\gamma_k N_k^3$ dominates $N_k^{5/2} + N_k \log L_{\varphi_k}$ at fixed $k$). Once $M_k > 4 H_{0, k} + 1$, every $\beta \ge M_k > 2 H_{0, k} + 1$ has **injective** digit map $[-H_{0, k}, H_{0, k}]^{m_k} \ni h \mapsto \sum_{i = 1}^{m_k} h_i \beta^i$, so $S_\beta(0) = 1$ and $|S_\beta(\xi)| \le 1$ (each $\xi$ receives at most one tuple $h$). If $\xi \ne 0$ has top nonzero digit $a = h_j$ at $j \in \{1, \dots, m_k\}$, then $|\xi - a \beta^j| \le H_{0, k} \frac{\beta^j - \beta}{\beta - 1} < \frac{4}{3} H_{0, k} \beta^{j - 1} < 2 H_{0, k} \beta^{j - 1} < \frac{1}{2} |a| \beta^j$, forcing $\frac{M_k}{2} \le \frac{\beta^j}{2} < |\xi| < 2 H_{0, k} (2 M_k)^{m_k} =: U_k$ and $\mathrm{sgn}(a) = \mathrm{sgn}(\xi)$ ($\xi / a =: z^j > 0$ with $z > 0$). Because $\sum_{r = 0}^{j - 1} \beta^{j - 1 - r} z^r \ge \beta^{j - 1}$ holds for **both** $0 < z < \beta$ (the $r = 0$ term alone is $\beta^{j - 1}$ and the remaining terms are positive) **and** $z \ge \beta$, $|\beta^j - z^j| \ge |\beta - z| \beta^{j - 1}$ gives $|\beta - z| \le 2 H_{0, k}$ ($\le 4 H_{0, k} + 1 \le 5 H_{0, k}$ bases per $(j, a)$, hence $\le 5 m_k H_{0, k}^2 \le 10 m_k H_{0, k}^2 =: Q_k$ bases across $m_k$ indices $j$ and $H_{0, k}$ sign-matched values of $a$). Thus $\widehat{G_k} = \delta_0 + P_k + E_k$ with $\mathrm{supp}(P_k) \subseteq \{\xi : \frac{1}{2} M_k \le |\xi| \le U_k\}$ and $\|P_k\|_{\ell^\infty} \le \frac{Q_k}{M_k}$.
3. **Repaired recursive stage conditions, Young's $\ell^\infty$–$\ell^1$ bound, and weak-$*$ convergence (§4.3):** Set $F_2 \equiv 1$ and $F_k := F_{k - 1} G_k \in C^\infty(\mathbb{T})$ ($F_k \ge 0$), $A_k := \|\widehat{F_k}\|_{\ell^1} < \infty$, and $\rho_k(R) := \sum_{|\zeta| \ge R} |\widehat{F_k}(\zeta)|$. Given $F_{k - 1}$, choose $N_k$ large enough to satisfy `A0`'s Conditions 1–6 **together with the explicitly added band-ordering and stabilization condition (7)**:
   - **(1)–(6):** $N_k \ge \max\big(N_{k, \mathrm{tail}}(p_k), \frac{2}{1 - \kappa_k}, \lambda_k^{-24}\big)$ and $M_k > 4 H_{0, k} + 1$; $\frac{Q_k A_{k - 1}}{M_k} + 2 r_k \le \min\big(4^{-k}, e^{-\lambda_k N_k(1 - 1/k)}\big)$; $\rho_{k - 1}(\frac{1}{4} M_k) \le \frac{1}{Q_k M_k}$ (implying $|\widehat{F_{k - 1}}(\zeta)| \le \frac{1}{M_k}$ for $|\zeta| \ge \frac{1}{4} M_k$); $\rho_{k - 1}(U_k) \le e^{-3 \Lambda N_k^2}$ (feasible because $F_{k - 1} \in C^\infty(\mathbb{T})$ satisfies $\rho_{k - 1}(R) = O_d(R^{-d})$ for $d = \lceil \frac{4\Lambda}{\kappa_k \lambda_k} \rceil + 2$); $|\widehat{F_{k - 1}}(\xi)| \le |\xi|^{-1}$ for $|\xi| \ge 2 U_k$ and $\|F_k''\|_\infty \le e^{3 \Lambda N_k^2}$ (since $\log \|F_k''\|_\infty = 2\kappa_k \lambda_k N_k^2 + O_k(N_k)$ with $2\kappa_k \lambda_k < 2\Lambda < 3\Lambda$); $\log A_{k - 1} \le N_k^{1/6}$.
   - **(7) Explicit inter-stage band separation (omitted from `A0`'s numbered list):** $M_k \ge \max\big(16,\, 8 U_{k - 1} + 4,\, e^{\lambda_{k - 1} N_{k - 1}}\big)$ (for $k \ge 4$, with $M_3 \ge 16$) and $2 r_k \le M_k^{-2}$ (since $N_k^{5/2} \gg 2\lambda_k N_k$).

   **Justification of $+2 r_k$ without an $A_{k - 1}$ factor:** By induction on $j = 3, \dots, k - 1$, $|\widehat{F_j}(0) - \widehat{F_{j - 1}}(0)| \le 4^{-j}$ implies $\widehat{F_{k - 1}}(0) \le 1 + \sum_{j = 3}^{k - 1} 4^{-j} < \frac{49}{48} < 2$. Because $F_{k - 1}(x) \ge 0$ everywhere on $\mathbb{T}$, $\|\widehat{F_{k - 1}}\|_{\ell^\infty} = \widehat{F_{k - 1}}(0) < 2$, so Young's $\ell^\infty$–$\ell^1$ convolution inequality gives $\|\widehat{F_{k - 1}} * E_k\|_{\ell^\infty} \le \|\widehat{F_{k - 1}}\|_{\ell^\infty} \|E_k\|_{\ell^1} \le 2 r_k$, while $\|\widehat{F_{k - 1}} * P_k\|_{\ell^\infty} \le A_{k - 1} \frac{Q_k}{M_k}$. Thus $\|\widehat{F_k} - \widehat{F_{k - 1}}\|_{\ell^\infty} \le 4^{-k}$, so $(F_k\,dx)_{k \ge 2}$ converges weak-$*$ to a positive Borel measure $\nu_0$ of total mass $\nu_0(\mathbb{T}) = \widehat{\nu_0}(0) \in [1 - \frac{1}{48}, 1 + \frac{1}{48}] = [\frac{47}{48}, \frac{49}{48}] \subset [\frac{2}{3}, \frac{4}{3}]$, and $\mu := \nu_0 / \nu_0(\mathbb{T})$ is a Borel probability measure on $\mathbb{T}$.

   With Condition (7), the bands $[\frac{1}{4} M_k, 2 U_k)$ and $[2 U_k, \frac{1}{4} M_{k + 1})$ partition $[\frac{1}{4} M_3, \infty)$:
   - For $|\xi| < \frac{1}{4} M_k$, every $f \in \mathrm{supp}(P_k)$ has $|\xi - f| \ge \frac{1}{2} M_k - \frac{1}{4} M_k = \frac{1}{4} M_k$, so $|\widehat{F_k}(\xi) - \widehat{F_{k - 1}}(\xi)| \le \frac{Q_k}{M_k}\rho_{k - 1}(\frac{1}{4} M_k) + 2 r_k \le \frac{2}{M_k^2}$, summing over $j \ge k + 1$ (since $M_{j + 1} > 8 U_j > 2 M_j$) to $|\widehat{\nu_0}(\xi) - \widehat{F_k}(\xi)| \le \frac{4}{M_{k + 1}^2}$.
   - On $[\frac{1}{4} M_k, 2 U_k)$, Condition (7) ensures $\frac{4}{M_{k + 1}^2} \le 4 e^{-\lambda_k N_k(1 - 1/k)}$, giving $|\widehat{\nu_0}(\xi)| \le 6 e^{-\lambda_k N_k(1 - 1/k)} \le 6 \exp(-a_k c_k \sqrt{\log |\xi|})$ with $a_k = \frac{k - 1}{k + 1} \ge \frac{1}{2}$ (once $\log(2 U_k) \le \kappa_k \lambda_k N_k^2(1 + \frac{1}{k})$).
   - On $[2 U_k, \frac{1}{4} M_{k + 1})$, twice integrating by parts gives $|\widehat{F_k}(\xi)| \le \frac{\|F_k''\|_\infty}{4\pi^2 |\xi|^2} < \frac{1}{|\xi|}$ for $|\xi| > e^{3\Lambda N_k^2}$, while Conditions (4)–(5) and $2 r_k \le e^{-3\Lambda N_k^2}$ give $|\widehat{F_k}(\xi)| \le \frac{3}{|\xi|}$ for $2 U_k \le |\xi| \le e^{3\Lambda N_k^2}$; adding $\frac{4}{M_{k + 1}^2} < \frac{1}{|\xi|}$ gives $|\widehat{\nu_0}(\xi)| \le \frac{4}{|\xi|} \le 4 \exp(-a_k c_k \sqrt{\log |\xi|})$.
   - Globally across $k \ge 3$, $\lambda_k \ge N_k^{-1/24}$ and $\kappa_k < 1$ give $c_k = \sqrt{\lambda_k / \kappa_k} > \sqrt{\lambda_k} \ge N_k^{-1/48}$ and $\log |\xi| \ge \log(\frac{1}{4} M_k) \ge \frac{1}{2} N_k^{23/24}$, so $a_k c_k \sqrt{\log |\xi|} \ge 2^{-47/46} (\log |\xi|)^{11/23}$ ($\frac{11}{23} \approx 0.47826 > 0.47$), yielding $|\widehat{\mu}(\xi)| \le C' \exp(-(\log |\xi|)^{11/23})$ for all $|\xi| \ge 2$ and hence $\mu$-a.s. absolute normality by `GF-675` Theorem 1.5 (and atomlessness from $\widehat{\mu}(\xi) \to 0$).

### 2.4 Audit of Choice `(F)`, Regularized Repair of Choice `(Z)`, and Upper-Rate Separation

**Theorem 2.2 (Audit of `A0` Choice `(F)` and exact small-$c$ asymptotic).** *Fix $\varepsilon_0 \in (0, 1)$. For every $p \in (0, \frac{1 - \varepsilon_0}{2})$, $\kappa \in (\varepsilon_0 + p, 1)$, and $\lambda > 0$, the repaired §2.3 construction with constant stage parameters $(p_k, \kappa_k, \lambda_k) = (p, \kappa, \lambda)$ produces an atomless singular probability measure $\mu$ ($\mu$-a.s. absolutely normal, and $\mu \perp \mathrm{Leb}$ whenever $\lambda < I(\varepsilon_0)$) such that $\mu \in \mathcal{M}_c^{\mathrm{O}}$ (and $\mu \in \mathcal{M}_c^{\mathrm{ev}}$) for **every** $c < \sqrt{\lambda / \kappa}$, while **every** $x \in \mathrm{supp}(\mu)$ satisfies $\underline{\rho}_R(x, \varepsilon_0) \le \lambda$ across **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$. Consequently:*
1. *For every $c > 0$, every $\varepsilon \in (0, 1)$, and every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$, $\lambda_{-, R}(c, \varepsilon) \le \min\big(c^2 \varepsilon, I(\varepsilon)\big)$.*
2. *For every $\varepsilon \in (0, 1)$ and every $c < \sqrt{I(\varepsilon) / \varepsilon}$, there exists a singular $\mu$-a.s. absolutely normal measure $\mu \in \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$ failing the Lebesgue lower law across all four ranges, so $c_{\mathrm{sat}, R}^-(\varepsilon) \ge \sqrt{I(\varepsilon) / \varepsilon}$.*
3. *Combining (1) with Theorem 2.1(3) establishes the exact small-$c$ asymptotic across **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ and every $\varepsilon \in (0, 1)$:*
   ```math
   \lim_{c \downarrow 0} \frac{\lambda_{-, R}(c, \varepsilon)}{c^2} = \varepsilon.
   ```

*Proof.* Because $[\frac{p}{4}, \frac{3p}{4}] \subset (0, \frac{3}{8})$ is compact and bounded away from $0 \sim 1$, $E_k := \bigcup_{\beta = M_k}^{2 M_k - 1} \bigcap_{i = 1}^{m_k} \{x \in \mathbb{T} : \{\beta^i x\} \in [\frac{p}{4}, \frac{3p}{4}]\}$ is closed in $\mathbb{T}$, and $G_k \equiv 0$ on the open set $U_k^{\mathrm{open}} := \mathbb{T} \setminus E_k$. Hence $F_n \equiv 0$ on $U_k^{\mathrm{open}}$ for all $n \ge k$, and Portmanteau's theorem gives $\nu_0(U_k^{\mathrm{open}}) \le \liminf_{n \to \infty} \int_{U_k^{\mathrm{open}}} F_n\,dx = 0$, so $\mathrm{supp}(\mu) \subseteq \bigcap_{k = 3}^\infty E_k$. For every $x \in \mathrm{supp}(\mu)$ and $k \ge 3$, some $\beta_k \in [M_k, 2 M_k)$ places all $m_k = \lceil \kappa N_k \rceil \le N_k - 1$ samples $\{\beta_k^i x\}$ ($1 \le i \le m_k$) in $[\frac{p}{4}, \frac{3p}{4}] \subset [0, p)$, giving strict star failure $D_{N_k}^\star(x; \beta_k) \ge \frac{m_k}{N_k} - p \ge \kappa - p > \varepsilon_0$, hence $1 \le P_x(N_k, \varepsilon_0) \le R_x(N_k, \varepsilon_0) \le B_{\mathrm{star}, x}(N_k, \varepsilon_0) < 2 M_k$ and $\underline{\rho}_R(x, \varepsilon_0) \le \lambda$. Since $a_k = \frac{k - 1}{k + 1} \to 1$, $\frac{98}{47} \exp(-a_k \sqrt{\lambda / \kappa}\,\sqrt{\log |\xi|}) \le \exp(-c\sqrt{\log |\xi|})$ eventually for every $c < \sqrt{\lambda / \kappa}$. Letting $p \downarrow 0$, $\kappa \downarrow \varepsilon$, and $\lambda \downarrow c^2 \varepsilon$ (choosing $\lambda < I(\varepsilon)$ when $c^2 \varepsilon < I(\varepsilon)$) yields (1)–(3). $\square$

We now repair `A0`'s unproved two-word step *"(enlarge $\psi$)"* in Choice `(Z)`.

**Lemma 2.3 (Explicit bi-monotone envelope regularization for arbitrary $\psi(H) \to 0$).** *Let $\psi : [e, \infty) \to [0, \infty)$ be any function satisfying $\lim_{H \to \infty} \psi(H) = 0$. Put $g_0(s) := \sup_{u \ge s} \psi(e^{u^2})$ and $h(s) := \max\big(g_0(s), s^{-1/2}\big)$ for $s \ge 1$, and define for $H \ge e$ ($s := \sqrt{\log H} \ge 1$):*

```math
\widetilde{\psi}(H) := \widetilde{g}\big(\sqrt{\log H}\big),
\qquad
\widetilde{g}(s) := \frac{1}{s} \sup_{1 \le u \le s} u\, h(u).
```

*Then simultaneously: (i) $\widetilde{\psi}(H) \ge \max\big(\psi(H), (\log H)^{-1/4}\big) > 0$ for all $H \ge e$; (ii) $H \mapsto \widetilde{\psi}(H)$ is **nonincreasing** on $[e, \infty)$; (iii) $H \mapsto \widetilde{\psi}(H)\sqrt{\log H}$ is **nondecreasing** on $[e, \infty)$; and (iv) $\lim_{H \to \infty} \widetilde{\psi}(H) = 0$.*

*Proof.* Taking $u = s$ gives $\widetilde{g}(s) \ge h(s) \ge g_0(s) \ge \psi(e^{s^2})$, proving (i), while $s \widetilde{g}(s) = \sup_{1 \le u \le s} u h(u)$ is nondecreasing in $s$, proving (iii). Since $g_0$ and $u^{-1/2}$ are nonincreasing with limit $0$, $h$ is nonincreasing with $\lim_{u \to \infty} h(u) = 0$. For $1 \le s_1 < s_2$, $\frac{u}{s_2} h(u) < \frac{u}{s_1} h(u) \le \widetilde{g}(s_1)$ on $[1, s_1]$ and $\frac{u}{s_2} h(u) \le 1 \cdot h(s_1) \le \widetilde{g}(s_1)$ on $[s_1, s_2]$, so $\widetilde{g}(s_2) \le \widetilde{g}(s_1)$, proving (ii). Given $\eta > 0$, choose $U_\eta \ge 1$ with $h(u) \le \frac{\eta}{2}$ for all $u \ge U_\eta$ and set $M_\eta := \sup_{1 \le u \le U_\eta} u h(u) \le U_\eta h(1) < \infty$; for $s \ge \max(U_\eta, 2 M_\eta / \eta)$, $\widetilde{g}(s) \le \max(\frac{M_\eta}{s}, \frac{\eta}{2}) = \frac{\eta}{2} < \eta$, proving (iv). $\square$

**Theorem 2.4 (Audit of `A0` Choice `(Z)` — simultaneous zero lower rate for all $\varepsilon \in (0, 1)$ under arbitrary subcritical gauges — and `A0` Theorem D).** *Let $\psi : [e, \infty) \to [0, \infty)$ satisfy $\lim_{H \to \infty} \psi(H) = 0$. In §2.3 set $(p_k, \kappa_k, \lambda_k) := (\frac{1}{2k}, 1 - \frac{1}{k}, \frac{1}{k})$ for $k \ge 3$ ($c_k = (k - 1)^{-1/2}$), regularize $\psi$ to $\widetilde{\psi}$ via Lemma 2.3, and at each stage $k \ge 3$ additionally require $\widetilde{\psi}(\frac{1}{4} M_k) \le \frac{1}{2} c_k$ (feasible since $\widetilde{\psi}(H) \to 0$). Then $\mu$ is an atomless singular probability measure ($\mu \perp \mathrm{Leb}$) with $T_\mu(H) = O\big(\exp(-\psi(H)\sqrt{\log H})\big)$ such that on a **single** Borel set $\Omega \subseteq [0, 1)$ of $\mu$-measure $1$, every $x \in \Omega$ is **normal in every integer base $b \ge 2$** and simultaneously satisfies for **every** real $\varepsilon \in (0, 1)$ and **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*

```math
\liminf_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} = 0 < I(\varepsilon) \le \limsup_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N}.
```

*Proof.* For any $H \ge \frac{1}{4} M_3$ and any integer $\xi$ with $|\xi| \ge H$, let $k \ge 3$ satisfy $\frac{1}{4} M_k \le |\xi| < \frac{1}{4} M_{k + 1}$. Since $k \ge 3 \implies a_k = \frac{k - 1}{k + 1} \ge \frac{1}{2}$ and $\widetilde{\psi}$ is nonincreasing (Lemma 2.3(ii)), $a_k c_k \ge \frac{1}{2} c_k \ge \widetilde{\psi}(\frac{1}{4} M_k) \ge \widetilde{\psi}(|\xi|)$. Because $t \mapsto \widetilde{\psi}(t)\sqrt{\log t}$ is nondecreasing (Lemma 2.3(iii)) and $|\xi| \ge H$, we obtain

```math
\big|\widehat{\mu}(\xi)\big| \le \frac{48}{47} \cdot 6 \exp\big({-}a_k c_k \sqrt{\log |\xi|}\big)
\le 7 \exp\big({-}\widetilde{\psi}(|\xi|)\sqrt{\log |\xi|}\big)
\le 7 \exp\big({-}\widetilde{\psi}(H)\sqrt{\log H}\big)
\le 7 \exp\big({-}\psi(H)\sqrt{\log H}\big),
```

proving $T_\mu(H) = O(\exp(-\psi(H)\sqrt{\log H}))$. On the single deterministic set $\mathrm{supp}(\mu) \subseteq \bigcap_{k = 3}^\infty E_k$ ($\mu(\mathrm{supp}(\mu)) = 1$), for **every** $\varepsilon \in (0, 1)$ simultaneously, once $k > \frac{3}{2(1 - \varepsilon)}$ we have $\kappa_k - p_k = 1 - \frac{3}{2k} > \varepsilon$, so $1 \le R_x(N_k, \varepsilon) < 2 M_k = 2\lceil e^{N_k / k} \rceil$ and $0 \le N_k^{-1}\log R_x(N_k, \varepsilon) < \frac{1}{k} + \frac{\log 4}{N_k} \to 0$. Finally, for the upper-rate bound $\overline{\rho}_P(x, \varepsilon) \ge I(\varepsilon)$ (`A0` §5 Theorem D), fixing rational $(\varepsilon, \lambda')$ with $0 < \lambda' < I(\varepsilon)$ and $N_* := \lceil N_{k + 1}^{1/3} \rceil$: for $N_* \le M \le N_*^{5/4}$ and $K < b \le e^{\lambda' N_*}$, the §2.2 Chernoff product has degree $\le K b^M \le K \exp(\lambda' N_*^{9/4}) < \frac{1}{4} M_{k + 1}$ for large $k$, costing $\le \frac{48}{47} g^2(A_k e^{-M I(d)} + 4 e^{C_1 M} M_{k + 1}^{-2})$ with $A_k \le e^{N_{k+1}^{1/6}} \le e^{\sqrt{N_*}}$, summable over $b, M, k$; for $M > N_*^{5/4}$, Theorem 2.1(1) at $\kappa' = \frac{\varepsilon}{2}$ and $m = \lceil 3\log(b M) \rceil$ (valid since $\frac{A m}{n} = O(M^{-1/5}) \le e^{-1}$ eventually) together with $|\widehat{\mu}(\xi)| \le C' \exp(-(\log |\xi|)^{11/23})$ yields $O(N_*^{-5/2})$ after summing $\sum_{b \ge 2} b^{-3} < \infty$ and $M > N_*^{5/4}$. Intersecting $\Omega_{\mathrm{norm}} \cap \mathrm{supp}(\mu)$ with these full-measure sets across all rational $(\varepsilon, \lambda')$ gives $\Omega$ (and $\mu \perp \mathrm{Leb}$). $\square$

---

## 3. Independent Finite-Degree Trigonometric Bump Construction Starting at Index $1$ (§D.3)

### 3.1 Overcoming Trigonometric Leakage Without Infinite Fourier Tails or Renormalization

Remark §7.5 of `A0-boundary-blind.md` abandoned finite-degree trigonometric polynomials on the ground that *"Trigonometric-polynomial bumps leak outside the interval, so the bad event is no longer exact on the support."* While finite-degree bumps indeed cannot force deterministic support inclusion inside $[0, p)$, pairing a **strictly positive normalized finite-degree Fejér bump** $B(t) > 0$ ($\widehat{B}(0) = 1$, degree $d$) on positions $I_j := \{1, 2, \dots, m_j\}$ ($m_j = \lceil \kappa N_j \rceil$, first occupied power $1$) with a **finite-degree trigonometric minorant** $\psi(t) \le \mathbf{1}_{[0, p)}(t) + \eta_0$ (degree $d_0$) and `GF-675`'s **exact multi-stage tilted-variance + continuous-penalty** method completely eliminates infinite Fourier tails ($E_k \equiv 0$), preserves exact unit mass ($\widehat{P_j}(0) = \widehat{Q_m}(0) = 1$, zero renormalization), stabilizes low frequencies in finitely many stages ($\widehat{\mu}(h) = 0$ identically for $1 \le |h| < \frac{1}{2} H_1$), and recovers the **entire** optimal range $c < \sqrt{I(\varepsilon) / \varepsilon}$ in the **global unit-prefactor class** $\mathcal{M}_c^{\mathrm{glob}}$!

### 3.2 Spectrum, Frequency Spreading, and Early-Stage Spectral Separation at First Occupied Power $1$

Let $B(t) = \sum_{|h| \le d} \widehat{B}(h) e(h t)$ and $\psi(t) = \sum_{|h| \le d_0} \widehat{\psi}(h) e(h t)$ be real trigonometric polynomials on $\mathbb{T}$ of degrees $d \ge 1$ and $d_0 \ge 1$, with $B(t) > 0$ everywhere on $\mathbb{T}$, $\widehat{B}(0) = 1$ (so $|\widehat{B}(h)| \le 1$ for all $h$), tilted mean $\mu_* := \int_0^1 \psi(t) B(t)\,dt$, and tilted variance $\sigma_*^2 := \int_0^1 (\psi(t) - \mu_*)^2 B(t)\,dt$. Fix $\kappa \in (\varepsilon, 1)$ and $\lambda \in (0, I(\varepsilon))$. For integers $N_j \ge \frac{2}{1 - \kappa}$, put

```math
m_j := \lceil \kappa N_j \rceil \le N_j - 1,
\qquad
I_j := \{1, 2, \dots, m_j\},
\qquad
H_j := \lceil \exp(\lambda N_j) \rceil,
\qquad
D_j := (2 H_j)^{m_j + 1},
```

and define for $b \in [H_j, 2 H_j) \cap \mathbb{Z}$:

```math
P_{j, b}(x) := \prod_{i = 1}^{m_j} B(b^i x) > 0,
\qquad
P_j(x) := \frac{1}{H_j} \sum_{b = H_j}^{2 H_j - 1} P_{j, b}(x) > 0,
\qquad
A_{j, b}(x) := \frac{1}{m_j} \sum_{i = 1}^{m_j} \psi(b^i x).
```

**Lemma 3.1 (Exact spectrum, degree-$d$ frequency spreading, and early-stage separation when first power is $1$).** *Assume $H_j \ge 4 d_0 + 2 d + 2$ ($j \ge 1$).*
1. **Exact support $[H_j, D_j)$ and single-stage tilted moments:** *Put $d_{\mathrm{tot}} := 2 d_0 + d$, so $b \ge H_j \ge 2 d_{\mathrm{tot}} + 2 > 2 d + 1$. For every $b \in [H_j, 2 H_j)$, the signed-digit map $[-d_{\mathrm{tot}}, d_{\mathrm{tot}}]^{I_j} \ni h \mapsto \sum_{i = 1}^{m_j} h_i b^i \in \mathbb{Z}$ is injective, yielding $\widehat{P_{j, b}}(0) = \widehat{P_j}(0) = 1$, $\int_0^1 A_{j, b}(x) P_{j, b}(x)\,dx = \mu_*$, $\int_0^1 (A_{j, b}(x) - \mu_*)^2 P_{j, b}(x)\,dx = \frac{\sigma_*^2}{m_j}$, and for both $P_{j, b}$ and $R_{j, b}(x) := (A_{j, b}(x) - \mu_*)^2 P_{j, b}(x)$:*
   ```math
   \mathrm{supp}\big(\widehat{P_{j, b}}\big) \setminus \{0\},\ \mathrm{supp}\big(\widehat{R_{j, b}}\big) \setminus \{0\}
   \subseteq \big\{\xi \in \mathbb{Z} : H_j \le |\xi| < D_j\big\}.
   ```
2. **Degree-$d$ frequency-spreading bound:** *For every $\xi \in \mathbb{Z} \setminus \{0\}$,*
   ```math
   \big|\widehat{P_j}(\xi)\big| \le \frac{2 d^2 m_j}{H_j}.
   ```
   *(Necessity of summing over $a \in \{1, \dots, d\}$ when $d \ge 2$:* Unlike degree $d = 1$ in `GF-675` Theorem 1.3(2) where at most $2$ bases in $[H_j, 2 H_j)$ can hit $\xi$ at a fixed top exponent $r$, at $d = 2, H_1 = 14, r = 2$ the frequency $\xi = 420 = 2 \cdot 14^2 + 2 \cdot 14 = 2 \cdot 15^2 - 2 \cdot 15 = 1 \cdot 20^2 + 1 \cdot 20 = 1 \cdot 21^2 - 1 \cdot 21$ is hit by **$4$ distinct bases** $\{14, 15, 20, 21\} \subset [14, 28)$ — two with top digit $a = 2$ and two with top digit $a = 1$, certified in `verify.py`.)*
3. **Early-stage spectral separation at first occupied power $1$ (quadratic vs. geometric stage spacing):** *Because the first occupied power in $I_j = \{1, \dots, m_j\}$ is $1$ (rather than $s_j = \frac{1}{16} N_j$ as in `GF-675`), stage $j$'s minimum nonzero frequency is $H_j \asymp e^{\lambda N_j}$ (linear in $N_j$ in the log-frequency exponent) whereas stage $(j - 1)$'s maximum frequency is $\asymp D_{j - 1} = (2 H_{j - 1})^{m_{j - 1} + 1} = e^{(\lambda \kappa + o(1)) N_{j - 1}^2}$ (quadratic in $N_{j - 1}$). Consequently:*
   - *Geometric growth $N_j = C N_{j - 1}$ **fails** spectral separation once $N_{j - 1}$ is large ($\lambda C N_{j - 1} \ll \lambda \kappa N_{j - 1}^2$), and including index $i = 0$ fails for **every** spacing because $b^0 = 1$ leaves undiluted shared modes $|\xi| \in \{1, \dots, d\}$ (`verify.py` negative controls).*
   - *Imposing the recursive separation condition $H_j > 10\big(1 + \sum_{k < j} D_k\big)$ ($j \ge 1$, requiring quadratic stage growth $N_j \gg \kappa N_{j - 1}^2$) simultaneously guarantees **exact disjoint-shell stabilization** ($\mathcal{S}_j := [\frac{1}{2} H_j, 2 D_j]$ pairwise disjoint, $\widehat{Q_M}(h) = \widehat{Q_{j - 1}}(h)$ for $|h| \le \frac{1}{2} H_j$ and all $M \ge j - 1$, $\int_0^1 R_{j, b}(x)\prod_{1 \le k \le M, k \ne j} P_k(x)\,dx = \frac{\sigma_*^2}{m_j}$) **and** forces $\sum_{k < j} m_k = O(\kappa N_{j - 1}) = O(\sqrt{\kappa N_j}) = o(N_j)$, so the earlier-stage $\ell^1$-norm inflation $\|\widehat{Q_{j - 1}}\|_{\ell^1} \le \|\widehat{B}\|_{\ell^1}^{\sum_{k < j} m_k} = e^{o(N_j)}$ automatically costs **zero** fixed fraction of $\lambda N_j$!*

*Proof.*
(1) Injectivity of $[-d_{\mathrm{tot}}, d_{\mathrm{tot}}]^{I_j} \ni h \mapsto \sum_{i = 1}^{m_j} h_i b^i$ follows from `GF-675` Lemma 1.2(1) since $b \ge 2 d_{\mathrm{tot}} + 2 > 2 d_{\mathrm{tot}} + 1$, giving the exact constant terms $1$, $\mu_*$, and $\frac{\sigma_*^2}{m_j}$. For $h \in [-d_{\mathrm{tot}}, d_{\mathrm{tot}}]^{I_j} \setminus \{0\}$ with top nonzero index $r \in \{1, \dots, m_j\}$ ($1 \le |h_r| \le d_{\mathrm{tot}}$), if $r = 1$ then $|\xi| = |h_1| b \ge b \ge H_j$; if $r \ge 2$, then $|\xi| \ge b^r - d_{\mathrm{tot}} \frac{b^r - b}{b - 1} = \frac{(b - 1 - d_{\mathrm{tot}}) b^r + d_{\mathrm{tot}} b}{b - 1} > \frac{1}{2} b^2 > b \ge H_j$ because $b \ge 2 d_{\mathrm{tot}} + 2$. Upper bound: $|\xi| \le d_{\mathrm{tot}} \frac{(2 H_j - 1)^{m_j + 1} - (2 H_j - 1)}{2 H_j - 2} < D_j$ since $2 H_j - 2 \ge 4 d_{\mathrm{tot}} + 2 > d_{\mathrm{tot}}$.

(2) For $\xi \ne 0$ and $b \in [H_j, 2 H_j)$ with $\widehat{P_{j, b}}(\xi) \ne 0$, let $r \in \{1, \dots, m_j\}$ and $a = h_r \in [-d, d] \setminus \{0\}$ be the unique top index and top digit. Since $b - 1 > 4 d$, $|\xi - a b^r| < \frac{d}{b - 1} b^r < \frac{1}{4}|a| b^r$, so $\mathrm{sgn}(a) = \mathrm{sgn}(\xi)$ ($d$ possible values of $a$). For fixed $(r, a)$, if $r = 1$ then $b = \xi / a$ ($1$ base); if $r \ge 2$ and $H_j \le b_1 < b_2 < 2 H_j$ share $(r, a)$, then $|a|(b_2 - b_1)(b_2^{r - 1} + b_1^{r - 1}) \le |a|(b_2^r - b_1^r) < d(\frac{b_2}{b_2 - 1} b_2^{r - 1} + \frac{b_1}{b_1 - 1} b_1^{r - 1}) \le \frac{6}{5} d (b_2^{r - 1} + b_1^{r - 1})$ (as $b_s \ge 6$), so $b_2 - b_1 \le \lfloor \frac{6}{5} d \rfloor < 2 d$, allowing at most $2 d$ bases per $(r, a)$. Since $|\widehat{P_{j, b}}(\xi)| \le 1$, averaging over $H_j$ bases gives $|\widehat{P_j}(\xi)| \le \frac{2 d^2 m_j}{H_j}$.

(3) With $H_j > 10(1 + \sum_{k < j} D_k)$, every frequency in $\mathrm{supp}(\widehat{Q_{j - 1}})$ has modulus $\le \sum_{k < j} D_k < \frac{1}{10} H_j$, and for $r > j$ every frequency of $Q_{j - 1} R_{j, b} \prod_{k = j + 1}^{r - 1} P_k$ has modulus $\le \sum_{k < r} D_k < \frac{1}{10} H_r$ (even cleaner than `GF-675` Lemma 2.2 because $\mathrm{supp}(\widehat{R_{j, b}}) \subset (-D_j, D_j)$!). Thus `GF-675` Theorem 1.4(1)–(3) and Lemma 2.2 transfer verbatim, giving $|\widehat{\mu}(h)| \le \|\widehat{B}\|_{\ell^1}^{\sum_{k < j} m_k} \frac{2 d^2 m_j}{H_j} = e^{-\lambda N_j + o(N_j)}$ on $\mathcal{S}_j$ against $\log(2 D_j) = (\lambda \kappa + o(1)) N_j^2$. $\square$

### 3.3 Concrete Closed-Form Degree-$63$ Gain Over $\frac{5}{128\sqrt{2}}$ at $\varepsilon = \frac{1}{16}$ Before Optimizing

Before taking any asymptotic limit in $(p, d, \kappa, \lambda)$, we exhibit an explicit single-pair rational degree-$63$ construction at $\varepsilon = \frac{1}{16}$ with **zero leakage** ($\eta_0 = 0$) that beats `GF-675`'s $c = \frac{5}{128\sqrt{2}} \approx 0.02762$ by **more than a factor of $4$** globally on $\mathbb{Z} \setminus \{0\}$.

**Proposition 3.3 (Unoptimized zero-leakage degree-$63$ global counterexample with $c = \frac{1}{9} > 4 \cdot \frac{5}{128\sqrt{2}}$ at $\varepsilon = \frac{1}{16}$).** *Put $p := \frac{1}{8}$, $t_0 := \frac{1}{16}$, $d = d_0 := 63$, $\kappa := \frac{11}{32}$, and $\lambda := \frac{3}{512} < \frac{1}{128} < I(\frac{1}{16})$, and define on $\mathbb{T}$:*

```math
B_{63}(t) := \frac{63}{64} F_{63}\left(t - \frac{1}{16}\right) + \frac{1}{64} \ge \frac{1}{64} > 0,
\qquad
\psi_{63}(t) := \frac{F_{63}(t - 1/16) - 1}{63}.
```

*Then:*
1. **Zero-leakage pointwise minorant and exact rational moments:** *$\psi_{63}(t) \le \mathbf{1}_{[0, 1/8)}(t)$ holds pointwise for **every** $t \in [0, 1)$, $\|\widehat{B_{63}}\|_{\ell^1(\mathbb{Z})} = \frac{4033}{64} < 64$, and*
   ```math
   \mu_* = \int_0^1 \psi_{63}(t) B_{63}(t)\,dt = \frac{2667}{4096} > \frac{3}{5},
   \qquad
   \sigma_*^2 = \int_0^1 \big(\psi_{63}(t) - \mu_*\big)^2 B_{63}(t)\,dt = \frac{361{,}724{,}203}{3{,}170{,}893{,}824} < \frac{1}{4}.
   ```
2. **Global unit-prefactor decay with $c = \frac{1}{9}$ and four-range failure:** *For any sequence $(N_j)_{j \ge 1}$ of multiples of $32$ with $N_1 \ge 32{,}768 = 2^{15}$, $H_j > 10(1 + \sum_{k < j} D_k)$, and $(\log 64)\sum_{k < j} m_k \le \frac{1}{32}\lambda N_j$, the weak-$*$ limit $\mu = \lim_{M \to \infty} (\prod_{k = 1}^M P_k)\,dx$ is an atomless singular probability measure ($\mu \perp \mathrm{Leb}$, $\mu$-a.s. absolutely normal) satisfying **globally** for all $h \in \mathbb{Z} \setminus \{0\}$:*
   ```math
   \big|\widehat{\mu}(h)\big| \le \exp\left({-}\frac{1}{9}\sqrt{\log |h|}\right),
   \qquad
   \left(\frac{1/9}{5/(128\sqrt{2})}\right)^2 = \frac{32{,}768}{2025} > 16 \implies \frac{1}{9} > 4 \cdot \frac{5}{128\sqrt{2}},
   ```
   *while for $\mu$-a.e. $x \in [0, 1)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$, $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) \le \frac{3}{512} < I(\frac{1}{16})$.*

*Proof.*
(1) For $t \in [0, \frac{1}{8})$, $F_{63}(t - \frac{1}{16}) \le F_{63}(0) = 64 \implies \psi_{63}(t) \le 1 = \mathbf{1}_{[0, 1/8)}(t)$. For $t \in [\frac{1}{8}, 1)$, $z := \|t - \frac{1}{16}\|_{\mathbb{T}} \in [\frac{1}{16}, \frac{1}{2}]$; by Jordan's concavity inequality $\sin(\pi z) > 2 z \ge \frac{1}{8}$ on $[\frac{1}{16}, \frac{1}{2})$ (and $\sin\frac{\pi}{2} = 1 > \frac{1}{8}$), $0 \le F_{63}(z) = \frac{\sin^2(64\pi z)}{64\sin^2(\pi z)} < \frac{1}{64 \cdot (1/64)} = 1$, so $\psi_{63}(t) < 0 = \mathbf{1}_{[0, 1/8)}(t)$. Since $\widehat{\psi_{63}}(0) = 0$, Parseval's identity gives $\mu_* = \frac{63}{64}\cdot\frac{1}{63}(\int_0^1 F_{63}^2 - 1) = \frac{1}{64}\cdot 2\sum_{r = 1}^{63} (\frac{r}{64})^2 = \frac{63 \cdot 64 \cdot 127}{3 \cdot 64^3} = \frac{2667}{4096} > \frac{3}{5}$, and dual exact arithmetic in `verify.py` certifies $\sigma_*^2 = \frac{361{,}724{,}203}{3{,}170{,}893{,}824}$.

(2) At $N_j \ge 32{,}768$, $H_j = \lceil e^{3 N_j / 512} \rceil \ge \lceil e^{192} \rceil > 380 = 4(63) + 2(63) + 2$, so Lemma 3.1 applies with $m_j = \frac{11}{32} N_j \in \mathbb{N}$. For $|h| \in \mathcal{S}_j$, $|\widehat{\mu}(h)| \le 64^{\sum_{k < j} m_k} \cdot \frac{2 \cdot 63^2 \cdot \frac{11}{32} N_j}{H_j} < 2729 N_j \exp(-\frac{31}{32}\lambda N_j)$, while $\log |h| \le \log(2 D_j) < \frac{33}{16384} N_j^2 + \frac{179}{512} N_j + 2$. At $N_1 = 32{,}768$, $\frac{31}{32}\lambda N_1 - \log(2729 N_1) > 167$ and $167^2 = 27{,}889 > \frac{2{,}174{,}146}{81} > \frac{1}{81}\log(2 D_1)$ (certified in `verify.py`), and the difference $\frac{93}{16384} N - \log(2729 N) - \frac{1}{9}\sqrt{\frac{33}{16384} N^2 + \frac{179}{512} N + 2}$ is strictly increasing for $N \ge 32{,}768$ because $\frac{93}{16384} - \frac{1}{32768} > \frac{\sqrt{33}}{9 \cdot 128} + \frac{179}{9 \cdot 512 \sqrt{33}}$, while $\widehat{\mu}(h) = 0$ outside $\bigcup_{j \ge 1} \mathcal{S}_j$ (including $1 \le |h| < \frac{1}{2} H_1$). Finally, applying the continuous penalty $F_j(x) := (\mu_* - \max_{H_j \le b < 2 H_j} A_{j, b}(x))_+^2$ as in `GF-675` Theorem 2.4 gives $\mu(A_{j, b_j(x)}(x) \le \frac{3}{5}\ \forall b) \le (\mu_* - \frac{3}{5})^{-2} \frac{\sigma_*^2}{m_j}$ (summable over $j$); whenever $A_{j, b_j(x)}(x) > \frac{3}{5}$, $\psi_{63} \le \mathbf{1}_{[0, 1/8)}$ implies $D_{N_j}^\star(x; b_j(x)) \ge \frac{m_j}{N_j} A_{j, b_j(x)}(x) - \frac{1}{8} > \frac{11}{32}\cdot\frac{3}{5} - \frac{1}{8} = \frac{13}{160} > \frac{1}{16}$, forcing $1 \le R_x(N_j, 1/16) < 2 H_j$. $\square$

### 3.4 General Flat-Top Finite-Degree Bump Reaching Every $c < \sqrt{I(\varepsilon) / \varepsilon}$

**Theorem 3.4 (Finite-degree global unit-prefactor counterexamples for all $\varepsilon \in (0, 1)$ and all $c < \sqrt{I(\varepsilon) / \varepsilon}$).** *Fix any $\varepsilon \in (0, 1)$ and any $c \in \big(0, \sqrt{I(\varepsilon) / \varepsilon}\big)$. Choose $\kappa \in (\varepsilon, 1)$ and $\lambda \in (c^2 \kappa, I(\varepsilon))$ (nonempty since $c^2 \varepsilon < I(\varepsilon)$). Then there exist finite-degree trigonometric polynomials $(B, \psi)$ with $B > 0$ and $\widehat{B}(0) = 1$, and a quadratically separated sequence $(N_j)_{j \ge 1}$, such that $\mu = \lim_{M \to \infty} (\prod_{k = 1}^M P_k)\,dx$ is an atomless singular probability measure ($\mu \perp \mathrm{Leb}$, $\mu$-a.s. absolutely normal) belonging to the **global unit-prefactor class** $\mathcal{M}_c^{\mathrm{glob}}$ ($|\widehat{\mu}(h)| \le e^{-c\sqrt{\log |h|}}$ for all $h \in \mathbb{Z} \setminus \{0\}$) and satisfying for $\mu$-a.e. $x \in [0, 1)$ and **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*

```math
\liminf_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} \le \lambda < I(\varepsilon).
```

*In particular, at $\varepsilon = \frac{1}{16}$, $c_{\mathrm{sat}, R}^-(1/16) \ge 4\sqrt{I(1/16)} > \frac{1}{2\sqrt{2}} > \frac{64}{5} \cdot \frac{5}{128\sqrt{2}} = 12.8 \cdot c_{\mathrm{GF\text{-}675}}$.*

*Proof.* Put $\Delta := \kappa - \varepsilon > 0$, choose arc width $p \in (0, \min(\frac{1}{2}, \frac{\Delta}{2}))$ (so $\kappa - p \ge \varepsilon + \frac{\Delta}{2}$), and set $\eta_0 := \frac{\Delta}{16} \in (0, \frac{1}{16})$. Let $g_{\mathrm{in}} \in C(\mathbb{T})$ be the inner trapezoid supported on $[\frac{p}{8}, \frac{7p}{8}] \subset [0, p)$, equal to $1$ on $[\frac{p}{4}, \frac{3p}{4}]$ and linear on $[\frac{p}{8}, \frac{p}{4}]$ and $[\frac{3p}{4}, \frac{7p}{8}]$. Choose degree $d = d_0 := \lceil \frac{4}{p \eta_0} \rceil$, and define $\psi := g_{\mathrm{in}} * F_{d_0}$ and $B(t) := (1 - \eta_0) F_d(t - \frac{p}{2}) + \eta_0 \ge \eta_0 > 0$. Because $\int_{|z| \ge p/8} F_d(z)\,dz < \frac{4}{(d + 1) p} \le \eta_0$, we have:
- $0 \le \psi(t) \le \mathbf{1}_{[0, p)}(t) + \eta_0$ for all $t \in [0, 1)$, and $\psi(t) \ge 1 - \eta_0$ on $[\frac{3p}{8}, \frac{5p}{8}]$ ($\|t - \frac{p}{2}\|_{\mathbb{T}} \le \frac{p}{8}$);
- $\mu_* = \int_0^1 \psi(t) B(t)\,dt \ge (1 - \eta_0)^2 \int_{|z| \le p/8} F_d(z)\,dz > (1 - \eta_0)^3 > 1 - 3\eta_0$, and $\sigma_*^2 \le 1$.

Since $c < \sqrt{\lambda / \kappa}$, choose $\theta \in (0, \frac{1}{4})$ so that $(1 - 2\theta)\sqrt{\frac{\lambda}{\kappa}} > c$. Choose $N_1$ large enough that $H_1 \ge 4 d_0 + 2 d + 2$, $\log(2 d^2 m_1) \le \theta \lambda N_1$, and $\log(2 D_j) \le (1 + \theta)^2 \lambda \kappa N_j^2$ for all $N_j \ge N_1$, and choose $N_j$ ($j \ge 2$) recursively with $N_j \ge 2^j$, $H_j > 10(1 + \sum_{k < j} D_k)$, and $(\log \|\widehat{B}\|_{\ell^1})\sum_{k < j} m_k \le \theta \lambda N_j$. By Lemma 3.1, on every shell $\mathcal{S}_j$,

```math
\big|\widehat{\mu}(h)\big|
\le \exp\Big({-}(1 - 2\theta)\lambda N_j\Big)
\le \exp\left({-}\frac{1 - 2\theta}{1 + \theta}\sqrt{\frac{\lambda}{\kappa}}\,\sqrt{\log |h|}\right)
\le \exp\big({-}c\sqrt{\log |h|}\big)
```

(reducing $\theta$ so $\frac{1 - 2\theta}{1 + \theta}\sqrt{\frac{\lambda}{\kappa}} \ge c$), while $\widehat{\mu}(h) = 0$ outside $\bigcup_{j \ge 1} \mathcal{S}_j$, so $\mu \in \mathcal{M}_c^{\mathrm{glob}}$. By the continuous penalty $F_j(x) = (\mu_* - \max_{H_j \le b < 2 H_j} A_{j, b}(x))_+^2$, $\mu(\max_b A_{j, b} \le \mu_* - \eta_0) \le (\eta_0^2 m_j)^{-1}$ is summable, so for $\mu$-a.e. $x$ and all large $j$, some $b_j(x) \in [H_j, 2 H_j)$ satisfies $A_{j, b_j(x)}(x) > \mu_* - \eta_0 > 1 - 4\eta_0$. Using $\mathbf{1}_{[0, p)} \ge \psi - \eta_0$ on $1 \le i \le m_j \le N_j - 1$ gives

```math
D_{N_j}^\star\big(x; b_j(x)\big)
\ge \frac{m_j}{N_j}(1 - 5\eta_0) - p
> \kappa - 5\eta_0 - p
\ge \varepsilon + \frac{\Delta}{2} - \frac{5\Delta}{16}
= \varepsilon + \frac{3\Delta}{16} > \varepsilon,
```

forcing $1 \le R_x(N_j, \varepsilon) < 2 H_j$ across all four ranges and $\mu \perp \mathrm{Leb}$. $\square$

### 3.5 Real Cost of the A1 Lower Bound as the Target Rate Approaches $I(\varepsilon) - \eta$

**Proposition 3.5 (Divergence of single-cut A1 sufficient constants as $\eta \downarrow 0$ and non-implication of finite saturation).** *Fix $\varepsilon \in (0, 1)$ and target lower rate $\lambda = I(\varepsilon) - \eta \in (0, I(\varepsilon))$ with $\eta \downarrow 0$.*
1. *In both `GF-674` Theorem 2 (`Lower/README.md` §§3, 6) and `A0` Theorem B (§3.1), discarding $s = \lfloor \delta N \rfloor$ initial samples while retaining $(1 - \delta) I(d) > (1 - \delta)\rho > \lambda = I(\varepsilon) - \eta$ forces $1 - \delta > 1 - \frac{\eta}{I(\varepsilon)}$, i.e. **$\delta < \frac{\eta}{I(\varepsilon)}$** (and $\varepsilon - d < \frac{\varepsilon}{I(\varepsilon)}\eta$ by convexity of $I$ with $I(0) = 0$, $g > \frac{2 I(\varepsilon)}{\varepsilon}\eta^{-1}$, Fejér degree $K = \Omega_\varepsilon(\eta^{-2})$, and $\|\widehat{Q_J}\|_{\ell^1} = \Omega_\varepsilon(\log(1/\eta))$).*
2. *Because the single-cut lowest-digit frequency bound $|\xi| \ge b^s$ tests the block coefficient budget against $T_\mu(b^s)$ at $\log b \le \lambda N$, even dropping $C^m \ge 1$ entirely requires $c\sqrt{s\log b} \ge u \approx \lambda N$, forcing*
   ```math
   c_{\mathrm{suff}}^{\mathrm{single\text{-}cut}}(\varepsilon, I(\varepsilon) - \eta)
   \ge \sqrt{\frac{\lambda}{\delta}}
   > \frac{I(\varepsilon)\sqrt{1 - \eta / I(\varepsilon)}}{\sqrt{\eta}}
   = \Omega_\varepsilon\big(\eta^{-1/2}\big) \longrightarrow +\infty \qquad (\eta \downarrow 0),
   ```
   *with the actual `GF-674` §6 formula $A = L(2(T_0 + 1)\log C + 5)$ growing as $\Theta_\varepsilon(\eta^{-1/2}\log(1/\eta))$ (and `GF-674` A2's upper-rate constant for $I(\varepsilon) + \eta$ growing as $\Omega_\varepsilon(\eta^{-3/2})$).*
3. *Consequently, supplying a finite sufficient constant $c_{\mathrm{suff}}(\varepsilon, I(\varepsilon) - \eta) < \infty$ for each fixed $\eta > 0$ with $\lim_{\eta \downarrow 0} c_{\mathrm{suff}}(\varepsilon, I(\varepsilon) - \eta) = +\infty$ proves $\lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)$, and **does not** prove $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$.* $\square$

---

## 4. Bounded Pass on Multiscale Blocking & Coefficient Cancellation, Proved Inequalities vs. Residual Gap, and Preserved `GF-675` Scope (§D.4)

Following §D.4, we execute one bounded pass testing whether multiscale row blocking (on the lower-bound side) or coefficient cancellation / subset blocking (on the counterexample side) changes the permitted parameter range.

### 4.1 Highest-Occupied-Index Row Blocking and Doubly-Exponential Large-$c$ Convergence

Why did Proposition 3.5(2) lose $\delta^{-1/2} = \Omega_\varepsilon(\eta^{-1/2})$? Because bounding $|\xi| \ge b^{i_{\min}} \ge b^{s_1}$ by the **lowest** occupied index $i_{\min} \ge s_1$ charged the **entire** block $\ell^1$ norm $C^{N - s_1}$ against the **smallest** frequency $b^{s_1}$. Partitioning rows instead by their **highest** occupied index $r = \max\{s_1 \le i < N : h_i \ne 0\}$ eliminates $\delta^{-1/2}$ completely!

**Theorem 4.1 (Highest-occupied-index row-blocking inequality and doubly-exponential convergence $I(\varepsilon) - \lambda_{-, R}(c, \varepsilon) \le B_1(\varepsilon)\exp(-\exp(b_1(\varepsilon) c))$).**
1. **Exact $i_{\max}$-partitioned block integral bound:** *Let $Q(z) = \sum_{|u| \le K} \widehat{Q}(u) e(u z)$ satisfy $Q(z) > 0$, $\widehat{Q}(0) < e^{-\rho}$ ($\rho > 0$), and $C := \|\widehat{Q}\|_{\ell^1(\mathbb{Z})}$. For **every** integer $b \ge 2 K + 1$, every $1 \le s_1 < N$, and every Borel probability measure $\mu$ on $\mathbb{T}$,*
   ```math
   \int_{\mathbb{T}} \prod_{i = s_1}^{N - 1} Q(b^i x)\,d\mu(x)
   \le e^{-\rho(N - s_1)} + \sum_{r = s_1}^{N - 1} e^{-\rho(N - 1 - r)}\, C^{r - s_1 + 1}\, T_\mu\left(\frac{1}{2} b^r\right).
   ```
2. **Uniform boundary-arc tilt capping and $O_\varepsilon(\log\log(1/\eta))$ sufficient constant:** *Fix $\varepsilon \in (0, 1)$. For $\eta \in (0, \eta_0(\varepsilon))$ and $\lambda = I(\varepsilon) - \eta$, capping the Chernoff tilt $t \le T_{\max}^*(\varepsilon) < \infty$ on extreme grid lengths $p \le p_{\min}(\varepsilon)$ and $1 - d - q_{\min}(\varepsilon) \le p < 1 - d$ (using $-\log(1 - \varepsilon) > I(\varepsilon)$ strictly from `GF-675` Lemma 0.1) keeps the majorants $Q_J$ of `GF-674` Lemma 3 uniformly bounded in $\ell^1$ Fourier norm by $C(\varepsilon, \eta) := \max_J \|\widehat{Q_J}\|_{\ell^1(\mathbb{Z})} \le C_0(\varepsilon)\log(e^2 / \eta)$. Combining Theorem 2.1(2) at $c = 1$ (handling $2 \le b \le \lfloor e^{\lambda_0(\varepsilon) N} \rfloor$) with part (1) on $e^{\lambda_0(\varepsilon) N} < b \le e^{\lambda N}$ proves that $\lambda_{-, P}(c, \varepsilon) \ge I(\varepsilon) - \eta$ holds whenever $c \ge 1$ and*
   ```math
   c \ge \frac{\sqrt{2}}{\sqrt{\lambda_0(\varepsilon)}}\Big(I(\varepsilon) + \log C_0(\varepsilon) + \log\log\frac{e^2}{\eta}\Big).
   ```
   *Inverting in $\eta$ yields constants $c_1(\varepsilon), B_1(\varepsilon), b_1(\varepsilon) > 0$ such that for all $c \ge c_1(\varepsilon)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*
   ```math
   I(\varepsilon) - \lambda_{-, R}(c, \varepsilon) \le B_1(\varepsilon) \exp\Big({-}\exp\big(b_1(\varepsilon) c\big)\Big).
   ```

*Proof.*
(1) Expand $\prod_{i = s_1}^{N - 1} Q(b^i x)$ over $h \in [-K, K]^{[s_1, N)}$. The zero row $h = 0$ integrates to $\widehat{Q}(0)^{N - s_1} < e^{-\rho(N - s_1)}$. Every nonzero row $h \ne 0$ has a unique maximum nonzero coordinate $r := \max\{s_1 \le i < N : h_i \ne 0\}$ ($h_r \ne 0$, $h_{r + 1} = \dots = h_{N - 1} = 0$). Since $b \ge 2 K + 1$, its frequency $\xi = h_r b^r + \sum_{i = s_1}^{r - 1} h_i b^i$ satisfies $|\xi| \ge b^r - K \frac{b^r - b^{s_1}}{b - 1} > (1 - \frac{K}{2 K}) b^r = \frac{1}{2} b^r$, so $|\widehat{\mu}(-\xi)| \le T_\mu(\frac{1}{2} b^r)$. By distributivity, summing $\prod_{i = s_1}^{N - 1} |\widehat{Q}(h_i)|$ over all rows with $\max\{i : h_i \ne 0\} = r$ equals $C^{r - s_1} (C - \widehat{Q}(0)) \widehat{Q}(0)^{N - 1 - r} \le e^{-\rho(N - 1 - r)} C^{r - s_1 + 1}$ (verified identically in `verify.py`), giving (1).

(2) Let $p_* \in (0, 1 - \varepsilon)$ attain $I(\varepsilon) = D_{\mathrm{KL}}(p_* + \varepsilon \,\|\, p_*)$. For $0 < d < \varepsilon$, $I(d) \le D_{\mathrm{KL}}(p_* + d \,\|\, p_*)$ gives $I(\varepsilon) - I(d) \le M'(\varepsilon)(\varepsilon - d)$ where $M'(\varepsilon) := \log\frac{(p_* + \varepsilon)(1 - p_*)}{p_*(1 - p_* - \varepsilon)} < \infty$. Choosing $\varepsilon - d := \frac{\eta}{4 M'(\varepsilon)}$, $\rho := I(\varepsilon) - \frac{3\eta}{8} < I(d)$, $\delta := \min(\frac{\varepsilon - d}{2}, \frac{\eta}{4 I(\varepsilon)})$, and $g := \lceil \frac{4}{\varepsilon - \delta - d} \rceil$ gives $a_0 := (1 - \delta)\rho - \lambda \ge \frac{3\eta}{8} > 0$. On extreme grid arcs, fixing $t_1(\varepsilon) := \frac{2(I(\varepsilon) + 1)}{\varepsilon}$ for $p \le p_{\min}(\varepsilon) := \frac{1}{2}(e^{1/2} - 1)e^{-t_1(\varepsilon)}$ gives $e^{-t_1(p + d)}(1 - p + p e^{t_1}) < e^{-I(\varepsilon) - 1/2}$ for $d \ge \frac{\varepsilon}{2}$, and similarly $-\log(1 - \varepsilon) > I(\varepsilon)$ caps the tilt at $t_2(\varepsilon) < \infty$ for $1 - p - d \le q_{\min}(\varepsilon)$, while interior arcs $p \in (p_{\min}(\varepsilon), 1 - d - q_{\min}(\varepsilon))$ have $t_*(p, d) \le \log\frac{1}{p_{\min}(\varepsilon) q_{\min}(\varepsilon)} < \infty$. Thus $w = a(e^t - 1) \le W_{\max}^*(\varepsilon) < \infty$ uniformly in $\eta$, and Fejér degree $k = \Theta_\varepsilon(\eta^{-2})$ with $|\widehat{\mathbf{1}_{J^+}}(h)| \le \frac{1}{\pi |h|}$ yields $\|\widehat{Q_J}\|_{\ell^1} \le 1 + W_{\max}^*(\varepsilon)(2 + \frac{2}{\pi}(1 + \log k)) \le C_0(\varepsilon)\log(e^2/\eta)$.

Now let $\mu \in \mathcal{M}_c^{\mathrm{O}}$ ($c \ge 1$, so $\mu \in \mathcal{M}_1^{\mathrm{O}}$). By Theorem 2.1(2) at $c = 1$, fix $\lambda_0(\varepsilon) \in (0, \frac{1}{2} I(\varepsilon))$ so all $2 \le b \le \lfloor e^{\lambda_0 N} \rfloor$ pass eventually $\mu$-a.e. For $e^{\lambda_0 N} < b \le e^{\lambda N}$ ($u := \log b \in (\lambda_0 N, \lambda N]$, $b > 2 K + 1$ for large $N$) and $s_1 := \lfloor \delta N \rfloor \le \delta N$, $\log(\frac{1}{2} b^r) = r u - \log 2 \ge \frac{1}{2} r u$ for all $r \ge s_1$ once $N$ is large. Since $u \le \lambda N = ((1 - \delta)\rho - a_0) N \le \rho N - \rho s_1 - a_0 N$, we have $u - \rho(N - r) \le -a_0 N + \rho(r - s_1)$, and $0 \le r - s_1 < r < \sqrt{r N}$ for $1 \le s_1 \le r < N$. Hence whenever $\frac{c\sqrt{\lambda_0(\varepsilon)}}{\sqrt{2}} \ge I(\varepsilon) + \log C(\varepsilon, \eta) > \rho + \log C(\varepsilon, \eta)$, every $b \in (e^{\lambda_0 N}, e^{\lambda N}]$ and $r \in [s_1, N - 1]$ satisfy

```math
b \cdot e^{-\rho(N - 1 - r)}\, C^{r - s_1 + 1}\, T_\mu\left(\frac{1}{2} b^r\right)
\le C_\mu e^\rho C \exp\left({-}a_0 N + \sqrt{r N}\left(\rho + \log C - \frac{c\sqrt{\lambda_0}}{\sqrt{2}}\right)\right)
\le C_\mu e^\rho C\, e^{-a_0 N}.
```

Summing $\sum_{e^{\lambda_0 N} < b \le e^{\lambda N}} b^{-1} \le 1 + \lambda N$, $N$ values of $r$, and $g^2$ grid arcs gives $O(g^2 N^2 e^{-a_0 N})$, summable over $N$. $\square$

### 4.2 Why Neither Majorant Optimization Nor Single-Stage Cancellation Changes the Permitted Threshold Range

1. **Proposition 4.2 (Wiener-algebra $\ell^1(\mathbb{Z})$ barrier for polynomial indicator majorants):** *Let $J \subset \mathbb{T}$ be any arc with $0 < |J| < 1$, fix $t > 0$ and $q \in (0, 1)$, and put $g_J(z) := \exp(t(\mathbf{1}_J(z) - q)) = a + w \mathbf{1}_J(z)$ ($w = e^{-t q}(e^t - 1) > 0$). For **every** sequence of trigonometric polynomials $(Q_n)_{n \ge 1}$ satisfying $Q_n(z) \ge g_J(z)$ a.e. and $\int_{\mathbb{T}} (Q_n - g_J)\,dz = \eta_n \to 0$, one has $\lim_{n \to \infty} \|\widehat{Q_n}\|_{\ell^1(\mathbb{Z})} = +\infty$.*
   *Proof.* Since $Q_n \ge g_J$ a.e., $|\widehat{Q_n}(h) - \widehat{g_J}(h)| \le \|Q_n - g_J\|_{L^1(\mathbb{T})} = \eta_n \to 0$ for every $h \in \mathbb{Z}$. By Fatou's lemma on $\mathbb{Z}$, $\liminf_{n \to \infty} \|\widehat{Q_n}\|_{\ell^1(\mathbb{Z})} \ge \sum_{h \in \mathbb{Z}} |\widehat{g_J}(h)| = +\infty$ (if $\widehat{g_J} \in \ell^1(\mathbb{Z})$, Fourier inversion would identify $g_J$ a.e. with a continuous function on $\mathbb{T}$, contradicting its jump of height $w > 0$ at both endpoints of $J$). $\square$
   *(Consequence:* Even replacing Fejér smoothing by Beurling–Selberg or arbitrary extremal majorants cannot keep $\log C(\varepsilon, \eta)$ bounded as $\eta \downarrow 0$, so Theorem 4.1's $c_{\mathrm{suff}}(\varepsilon, I(\varepsilon) - \eta) \to +\infty$ cannot reach $\eta = 0$ via $\ell^1$ triangle-inequality row bounds.)*

2. **Proposition 4.3 (Single-stage positive Riesz subset & base-reweighting limit):** *Consider any single-stage convex combination $P_j(x) = \sum_{b = H_j}^{2 H_j - 1} \theta_b \prod_{i \in S_j} B(b^i x)$ ($\theta_b \ge 0$, $\sum_b \theta_b = 1$, $B \ge 0$, $\widehat{B}(0) = 1$, exact degree $d_B := \deg(B) \ge 1$ so $\widehat{B}(d_B) \ne 0$) modifying an arbitrary subset $S_j \subseteq \{1, \dots, N_j - 1\}$ of size $m_j = |S_j| \ge 2$ ($i_* := \max S_j \ge 2$, $H_j = \lceil e^{\lambda N_j} \rceil \ge 4 d_B + 2$).*
   - *Every position $i \in \{i_* + 1, \dots, N_j - 1\}$ above $i_*$ satisfies $\int_0^1 \mathbf{1}_{[0, p)}(b^i x) P_{j, b}(x)\,dx = p$ by digit orthogonality above $i_*$; even if all $m_j$ modified positions in $S_j$ fall in $[0, p)$ while the remaining unmodified positions contribute their unbiased fraction $p$, the expected excess in $[0, p)$ is at most $\frac{m_j \cdot 1 + (N_j - m_j)p}{N_j} - p = \frac{m_j}{N_j}(1 - p) < \frac{m_j}{N_j}$, forcing $\liminf \frac{i_*}{N_j} \ge \liminf \frac{m_j}{N_j} > \varepsilon$.*
   - *Evaluating $\widehat{P_j}$ along the maximum-digit top-power frequencies $\xi_b := d_B b^{i_*}$ ($H_j \le b < 2 H_j$), every smaller base $4 \le b' \le b - 1$ satisfies*
     ```math
     \max \mathrm{supp}\big(\widehat{P_{j, b'}}\big)
     \le d_B \sum_{i = 1}^{i_*} (b')^i
     < d_B \frac{(b - 1)^{i_* + 1}}{b - 2}
     \le d_B b^{i_*} \cdot \frac{(b - 1)^3}{b^2(b - 2)}
     = d_B b^{i_*}\left(1 - \frac{b^2 - 3 b + 1}{b^2(b - 2)}\right)
     < \xi_b,
     ```
     *so $\widehat{P_{j, b'}}(\xi_b) = 0$ for all $b' < b$! Hence the $H_j \times H_j$ transfer matrix $M_{b, b'} := \widehat{P_{j, b'}}(\xi_b)$ is **upper triangular with constant nonzero diagonal $\widehat{B}(d_B) \ne 0$**: $\widehat{P_j}(\xi_b) = \widehat{B}(d_B)\theta_b + \sum_{b' > b} M_{b, b'} \theta_{b'}$ cannot vanish across $b \in [H_j, 2 H_j)$, and whenever $\widehat{B}(h) \ge 0$ for all $|h| \le d_B$ (e.g. centered Fejér bumps), picking $b_*$ with $\theta_{b_*} \ge \frac{1}{H_j}$ gives $\widehat{P_j}(\xi_{b_*}) \ge \frac{\widehat{B}(d_B)}{H_j} \asymp e^{-\lambda N_j}$ directly against $\log \xi_{b_*} \ge \lambda \varepsilon N_j^2$, i.e. $c \le \sqrt{\lambda / \varepsilon} < \sqrt{I(\varepsilon) / \varepsilon}$.*

In accordance with §D.4, **no new parameter range beyond $c < \sqrt{I(\varepsilon) / \varepsilon}$ emerges on the counterexample side and finite saturation remains unproved on the lower-bound side, so we stop here without inferring any unproved exact threshold constant**.

### 4.3 Summary of Proved Inequalities, Exact Residual Gaps, and Preserved `GF-675` Scope

For every fixed tolerance $\varepsilon \in (0, 1)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:

1. **Proved two-sided bracket on $\lambda_{-, R}(c, \varepsilon) = \lambda_{-, R}^{\mathrm{ev}}(c, \varepsilon) = \lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon)$:**
   ```math
   0 < \max\Big(\Lambda_{\mathrm{low}}(c, \varepsilon),\ \Lambda_{\mathrm{high}}(c, \varepsilon)\Big)
   \le \lambda_{-, P}(c, \varepsilon)
   \le \lambda_{-, R}(c, \varepsilon)
   \le \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)
   \le \min\big(c^2 \varepsilon,\ I(\varepsilon)\big),
   ```
   where $\Lambda_{\mathrm{low}}(c, \varepsilon) > 0$ is Theorem 2.1(2)'s explicit closed-form all-$c$ lower bound and $\Lambda_{\mathrm{high}}(c, \varepsilon) \ge I(\varepsilon) - B_1(\varepsilon)\exp(-\exp(b_1(\varepsilon) c))$ (for $c \ge c_1(\varepsilon)$) is Theorem 4.1(2)'s highest-occupied-index row-blocking bound, with **exact** small-$c$ and large-$c$ asymptotics:
   ```math
   \lim_{c \downarrow 0} \frac{\lambda_{-, R}(c, \varepsilon)}{c^2} = \varepsilon,
   \qquad
   \lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon).
   ```
2. **Proved bracket and exact residual gap on the lower-rate saturation threshold $c_{\mathrm{sat}, R}^-(\varepsilon)$ (and full-limit threshold $c_{\mathrm{sat}, R}^{\mathrm{lim}}(\varepsilon) \ge c_{\mathrm{sat}, R}^-(\varepsilon)$):**
   ```math
   \sqrt{\frac{I(\varepsilon)}{\varepsilon}} \le c_{\mathrm{sat}, R}^-(\varepsilon) \le +\infty
   \qquad
   \left(\text{at } \varepsilon = \frac{1}{16}:\ \frac{1}{2\sqrt{2}} < 4\sqrt{I(1/16)} \le c_{\mathrm{sat}, R}^-\left(\frac{1}{16}\right) \le +\infty\right),
   ```
   with $\lim_{\varepsilon \uparrow 1} c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$. **Exact residual `Open` gap:**
   - Whether $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$ (finite saturation) or $c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$, and if finite, where $c_{\mathrm{sat}, R}^-(\varepsilon)$ lies in $[\sqrt{I(\varepsilon)/\varepsilon}, \infty)$ and whether it is attained as a minimum;
   - The exact values of $\lambda_{-, R}(c, \varepsilon)$ at finite $c > 0$ inside the open gap $(\max(\Lambda_{\mathrm{low}}, \Lambda_{\mathrm{high}}), \min(c^2\varepsilon, I(\varepsilon)))$, and whether $\lambda_{-, P}(c, \varepsilon) = \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)$ there;
   - Whether $c_{\mathrm{sat}, R}^+(\varepsilon)$ is zero, finite positive, or $+\infty$ (and full-sequence instantaneous upper rates inside active frequency shells).
3. **Preservation of `GF-675` and nearest-prior-work map:**
   - Registered [`GF-675`](../../phase94/Fourier/Boundary/README.md) (`BA-364`) is preserved intact: its degree-$1$ cosine construction ($c = \frac{5}{128\sqrt{2}}$ eventual / global for $N_1 \ge 22{,}528$; $c = \frac{1}{1250}$ global for all $N_1 \ge 512$) and its subcritical $\alpha \in (0, 1/2)$ persistent separation theorem ($\liminf = 0 < \limsup = I(1/16)$ across all $N \in \mathbb{N}$ for $P, P_{\mathrm{star}}$, and restricted $\limsup = I(1/16)$ on $\mathcal{G}$ across all four ranges) remain valid without modification.
   - Theorem 3.4 extends single-law $\mu$-a.e. singular counterexamples in $\mathcal{M}_c^{\mathrm{glob}}$ all the way to $c < \sqrt{I(\varepsilon)/\varepsilon}$ for every $\varepsilon \in (0, 1)$, while Theorem 2.4 certifies `A0`'s arbitrary subcritical gauge $T_\mu(H) = O(\exp(-\psi(H)\sqrt{\log H}))$ ($\psi \to 0$) simultaneously across all $\varepsilon \in (0, 1)$.

---

## 5. Exact Zero-Float Verification, Negative Controls, and Isolated Replay

[`verify.py`](verify.py) (standard library only; pure `int` and `fractions.Fraction`) enforces at the AST and byte levels over its own source file: **zero CR bytes**, **zero `float` or `complex` literals or constructor names**, **zero `/` or `/=` division nodes**, and **zero `assert` statements**.

1. **Dual-method finite-bump and multi-stage checks:**
   - *Entropy & threshold enclosures:* Brackets $10^7 \cdot I(1/16) \in (78192, 78193)$, $-\log(15/16) > I(1/16) > \frac{1}{128} > \frac{3}{512} > \frac{1}{256}$, `GF-675` $c_{\mathrm{GF\text{-}675}}^2 = \frac{25}{32768}$, Proposition 3.3's degree-$63$ constant $c_{\mathrm{deg63}}^2 = \frac{1}{81} < \frac{3}{176}$ ($\frac{c_{\mathrm{deg63}}^2}{c_{\mathrm{GF\text{-}675}}^2} = \frac{32768}{2025} > 16$, global onset $N_1 = 32{,}768$), Theorem 3.4's $16 I(1/16) > \frac{1}{8} > \frac{819}{5} c_{\mathrm{GF\text{-}675}}^2$, and $I(\varepsilon)/\varepsilon$ growth through $\varepsilon = \frac{15}{16}$ ($c_{\mathrm{sat}}^-(15/16) > \sqrt{2} > 1$).
   - *Fejér/Dirichlet positivity & degree-$63$ zero-leakage witness:* Verifies $\frac{1}{d + 1}|\sum_{r = 0}^d e(r z)|^2 = F_d(z)$ across $d \in \{1, 2, 4, 7, 15, 63\}$, Machin rational $\pi$ enclosure + Taylor lower bound $\sin^2(\pi/16) > \frac{1}{27} > \frac{1}{64}$ certifying $F_{63}(z) < 1$ on $[\frac{1}{16}, \frac{1}{2}]$, pointwise minorant $\psi_{63}(k/16) \le \mathbf{1}_{[0, 1/8)}(k/16)$ across all $16$ sixteenth-nodes in $\mathbb{Q}[z]/(z^8 + 1)$, $\|\widehat{B_{63}}\|_{\ell^1} = \frac{4033}{64}$, $\mu_* = \frac{2667}{4096}$, and $\sigma_*^2 = \frac{361{,}724{,}203}{3{,}170{,}893{,}824}$ identically by **Method 1** (cyclotomic Fourier convolution in $\mathbb{Q}[z]/(z^8 + 1)$) and **Method 2** ($256$-node spatial quadrature modulo the Lucas-certified $147$-bit Pierpoint prime $p_{\mathrm{big}} = 3^{77}\cdot 2^{24} + 1$).
   - *First-occupied-power $i = 1$ two-stage product & spreading:* Verifies support $[14, 612]$ at Stage 1 ($H_1 = 14, m_1 = 2, d = d_0 = 2$), the $4$-base collision $\{14, 15, 20, 21\} \subset [14, 28)$ at $\xi = 420$ ($\sup_{\xi \ne 0} |\widehat{P_1}(\xi)| = \frac{20}{567} \le \frac{8}{7}$), exact stabilization across $|h| \le 900$ when Stage 2 uses $H_2 = 1900 > 1836$ ($1209$ nonzero modes), and exact coupled tilted variances $\frac{421}{2916}$ (Stage 1) and $\frac{421}{1458}$ (Stage 2, cross-checked by $16{,}384$-node quadrature modulo Lucas-certified $p_{\mathrm{fast}} = 998{,}244{,}353$).
   - *Gap brackets, highest-index blocking, and `A0` controls:* Verifies $\Lambda_{\mathrm{low}}(c, 1/16) / (c^2/16) = \frac{114}{125} > \frac{9}{10}$ at small $c$, $0 < \Lambda_{\mathrm{low}}(1/4, 1/16) < \min(\frac{1}{256}, I(1/16))$, exact identity of Theorem 4.1(1)'s $i_{\max}$ row partition ($\frac{2187}{5000} < \frac{81}{16}$ at $r = s_1$), Lemma 2.3's bi-monotone $\widetilde{\psi}$ regularization on a jumping $36$-point profile, monotone divergence of $c_{\mathrm{suff}}(1/16, I(1/16) - 2^{-k})$ ($c_{\mathrm{suff}}^2 > 16{,}000$ at $k = 28$), and `A0` Lemmas 1.2 & 4.1.
2. **Fourteen active negative-control rejections (`negative_controls_rejected=14`):**
   - `7` AST source-guard rejections (float literal, imaginary literal, `/`, `/=`, `assert`, `float` name, `complex` name);
   - `non-positive bump rejected` (un-squared Dirichlet kernel $D_3(1/4) = -1 < 0$);
   - `invalid arc width rejected` ($p = \frac{5}{16}$ leaving $\kappa \tau_0 - p < \frac{1}{16}$);
   - `underestimated frequency degree rejected` (omitting degree factor $d = 2$ in Stage 1 frequency support);
   - `underseparated power-one stage rejected` (geometric $H_2 = 28 < 1836$ corrupting Stage 1 tilted variance when first occupied power is $1$);
   - `shared index zero mode rejected` (including $i = 0$ leaving undiluted mode $|\xi| = 1$);
   - `unproved saturation claim rejected` (claiming bounded $c_{\mathrm{suff}}$ as $\eta \downarrow 0$);
   - `unexpected CLI arguments` (malformed CLI flags), plus nonzero exit on corrupted `--check` reference bytes.

### Isolated Replay Instructions

Copy [`verify.py`](verify.py) and [`expected.txt`](expected.txt) into an empty scratch directory and run:

```sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
```

Every run exits with code `0`, empty `stderr`, and pure-LF `stdout` byte-identical to [`expected.txt`](expected.txt).
