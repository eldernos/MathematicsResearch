# The Critical Fourier Envelope: Adversarial Audit of the Phase 94 Blind Boundary Proposal, Finite-Degree Bump Sharpness, and Early *BaseRange* Editorial Verdict

**Evidence status:** `Paper proof` with `Finite certificate` controls ([`verify.py`](verify.py), [`expected.txt`](expected.txt)); finite saturation $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$ and exact intermediate values of $\lambda_{-, R}(c, \varepsilon)$ remain **`Open`**. Cross-model review is not independent human peer review. Finite computations certify only the finite trigonometric identities, rational enclosures, and negative controls explicitly checked; infinite weak-$*$ limits, almost-sure normality, and asymptotic range rates rest exclusively on the analytical proofs below. No metric or singular-measure theorem here implies anything about any individual unmodified classical constant ($\pi, e, \ln 2, \ln 3, \sqrt{2}, \varphi, \zeta(3)$).

**Package:** Phase 95 · Package D ([`docs/phase95-dispatch.md`](../../../docs/phase95-dispatch.md) §§Common contract, D, I2; Wave 3 repair of [`reviews/phase95/D-review.md`](../../../reviews/phase95/D-review.md)) · **Wave 1 base:** `2c0a8ce4ff286d6cd08ec084a0aa3211be2f35e0` · **Wave 3 repair base:** `9ae4b4999c843a36a96771cb50a38c127c847c12`.

---

## Early *BaseRange* Editorial Verdict

> **Direct Editorial Decision (`0` mandatory changes to registered Phase 94 mathematical conclusions, `0` D-driven release holds; `1` non-visual Figure 14 accessibility alt-text correction noted for Phase 95 integration):**
>
> 1. **All accepted Phase 94 mathematical theorems stand intact (`0` mathematical corrections, `0` release holds):**
>    - `GF-674` ([`Lower/README.md`](../../phase94/Fourier/Lower/README.md), [`Upper/README.md`](../../phase94/Fourier/Upper/README.md), kernel-verified lower core in `Phase94FourierLower.lean` and `Phase94FourierRange.lean`) proves that universal square-root-logarithmic decay $\forall A > 0,\ T_\mu(H) \le \exp(-A\sqrt{\log H})$ eventually (including all polynomial decay $T_\mu(H) \ll H^{-\sigma}$) forces $\lim_{N \to \infty} N^{-1}\log R_x(N, \varepsilon) = I(\varepsilon)$ $\mu$-a.e. simultaneously across all four ranges and all fixed $\varepsilon \in (0, 1)$, while existential decay $T_\mu(H) \le \exp(-c\sqrt{\log H})$ eventually for one $c > 0$ forces positive lower rates $\underline{\rho}_R(x, \varepsilon) > 0$ $\mu$-a.e. (`GF-663` supplies the fixed-tolerance Lebesgue law; `GF-664` concerns selected computable points, which Package D neither uses nor alters.)
>    - `GF-675` ([`Boundary/README.md`](../../phase94/Fourier/Boundary/README.md), `BA-364`) proves sharpness of both the exponent $1/2$ (via $\mu^{(\alpha)} \perp \mathrm{Leb}$ for all $\alpha \in (0, 1/2)$ with exact persistent separation $\liminf = 0 < \limsup = I(1/16)$) and the universal quantifier $\forall A > 0$ at exponent $1/2$ (via an explicit singular atomless $\mu$-a.s. absolutely normal measure $\mu \perp \mathrm{Leb}$ with eventual decay $c = \frac{5}{128\sqrt{2}} > \frac{1}{32\sqrt{2}}$ — global for $N_1 \ge 22{,}528$, and global with $c = \frac{1}{1250}$ for every admissible $N_1 \ge 512$ — satisfying $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) \le \frac{1}{256} < \frac{1}{128} < I(1/16)$ across all four ranges), and explicitly leaves the fixed-tolerance threshold infimum $A_*(1/16) \in [\frac{5}{128\sqrt{2}}, \infty]$ (and $A_*(\varepsilon) \in [0, \infty]$ for general $\varepsilon \in (0, 1)$, including finiteness) `Open`.
>    - The original `A3` window objections remain closed with qualifications `R1`–`R7` of [`reviews/phase94/A3-recheck.md`](../../../reviews/phase94/A3-recheck.md) retained. If any external manuscript copy reproduces `Boundary/README.md` lines 308–312, use a weak inequality $\le$ when comparing the two exponential envelopes $\exp(-\frac{5}{128\sqrt{2}}\sqrt{\log |h|})$ and $\exp(-\frac{1}{32\sqrt{2}}\sqrt{\log |h|})$ at unit frequency $|h| = 1$ (where both exponentials equal $1$, while the Fourier coefficient itself vanishes, $\widehat{\mu}(\pm 1) = 0$).
> 2. **Figure 14 accessibility `alt`-text correction for Phase 95 integration (`I`):**
>    - All 54 CSV records of Figure 14 (`fourier-decay-phase-diagram`, plotting the 27-record, 17-hit $N = 8$ subset) match the `GF-678` transcript (`27` hits, `27` censored, `3{,}258` comparisons), and Figure 14's **visible labels, legend, and caption** accurately state that **universal $\forall A > 0$** at $\beta = 1/2$ gives the proved exact law $I(\varepsilon)$.
>    - However, the non-visual accessibility description `META["alt"]` in [`scripts/figures/fig_fourier_decay_threshold.py`](../../../scripts/figures/fig_fourier_decay_threshold.py) lines 56–57 (propagated to line 3 `<desc>` of both generated light/dark SVGs) says *"beta above 1/2 and large A at beta = 1/2 are shaded aqua for the proved exact base-range law I(eps)"*. Because whether a single large finite $A$ at $\beta = 1/2$ suffices at fixed tolerance ($A_*(\varepsilon) < \infty$) is **precisely the unresolved `Open` question**, Phase 95 integration (`I`) should replace `"large A at beta = 1/2"` by `"universal forall A > 0 at beta = 1/2"` at source in `scripts/figures/fig_fourier_decay_threshold.py` and regenerate both SVGs via `scripts/figures/build.py` before reusing that alt text.
> 3. **Scope boundary and role of Package D:** Per [`reviews/phase94/Publication.md`](../../../reviews/phase94/Publication.md) lines 12–17, the expanded TeX manuscript resides outside Git; this verdict audits the registered Phase 94 mathematical dependencies and in-repo figure assets (not unseen external TeX/PDF files or external priority). Package D strengthens the lower bound on the fixed-tolerance saturation threshold from $c_{\mathrm{sat}, R}^-(1/16) \ge \frac{5}{128\sqrt{2}} \approx 0.02762$ to $c_{\mathrm{sat}, R}^-(\varepsilon) \ge \sqrt{I(\varepsilon)/\varepsilon}$ for **every** $\varepsilon \in (0, 1)$ (giving $c_{\mathrm{sat}, R}^-(1/16) \ge 4\sqrt{I(1/16)} > \frac{1}{2\sqrt{2}} = 12.8 \cdot \frac{5}{128\sqrt{2}} \approx 0.35355$ via both a pure finite-degree positive trigonometric bump construction in $\mathcal{M}_c^{\mathrm{glob}}$ and the repaired `A0` construction, plus an unoptimized zero-leakage degree-$63$ global witness at $c = \frac{1}{9} \approx 0.11111$), establishes $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon)/c^2 = \varepsilon$ and doubly-exponential large-$c$ approach to $I(\varepsilon)$ while keeping finiteness of $c_{\mathrm{sat}, R}^-(\varepsilon)$ `Open`, and certifies the tail-regularized arbitrary subcritical gauge $T_\mu(H) = O(\exp(-\psi(H)\sqrt{\log H}))$ ($\psi \to 0$) with simultaneous zero lower rate across all $\varepsilon \in (0, 1)$. Per [`docs/phase95-dispatch.md`](../../../docs/phase95-dispatch.md) §§D and I2, these new Phase 95 results remain standalone Phase 95 material separate from the accepted Phase 94 edition.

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

(with $\log \infty := \infty$) are Borel measurable functions $[0, 1) \to [0, \infty]$. Note moreover that each instantaneous range and its persistent counterpart have **identical pointwise lower rates** everywhere on $[0, 1)$: if $B_x(M, \varepsilon) \ge e^{a M}$ for all $M \ge N_0$ with $a \ge 0$, then $P_x(N, \varepsilon) = \inf_{M \ge N} B_x(M, \varepsilon) \ge e^{a N}$ for all $N \ge N_0$, while $P_x \le B_x$ gives the reverse inequality (and identically for $P_{\mathrm{star}}$ and $B_{\mathrm{star}}$), so

```math
0 \le \underline{\rho}_P(x, \varepsilon) = \underline{\rho}_B(x, \varepsilon)
\le \underline{\rho}_{P_{\mathrm{star}}}(x, \varepsilon) = \underline{\rho}_{B_{\mathrm{star}}}(x, \varepsilon)
\qquad (\forall x \in [0, 1),\ \forall \varepsilon \in (0, 1)),
```

leaving only the **extreme vs. star** comparison ($\underline{\rho}_P \le \underline{\rho}_{B_{\mathrm{star}}}$) potentially strict for lower rates (whereas upper rates satisfy $\overline{\rho}_P \le \min(\overline{\rho}_B, \overline{\rho}_{P_{\mathrm{star}}}) \le \max(\overline{\rho}_B, \overline{\rho}_{P_{\mathrm{star}}}) \le \overline{\rho}_{B_{\mathrm{star}}}$ without automatic persistent-instantaneous equality).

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
2. *Range ordering:* Pointwise lower-rate dominance gives for every $c > 0$ and $\varepsilon \in (0, 1)$:
   ```math
   0 < \lambda_{-, P}(c, \varepsilon) = \lambda_{-, B}(c, \varepsilon)
   \le \lambda_{-, P_{\mathrm{star}}}(c, \varepsilon) = \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)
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
3. **Why single-law $\mu$-a.e. singular counterexamples still separate $\mathcal{M}_c^{\mathrm{glob}}$, $\mathcal{M}_c^{\mathrm{ev}}$, and $\mathcal{M}_c^{\mathrm{O}}$:** *For $0 < \theta < 1$, convex dilution $\nu_\theta = (1 - \theta)\mathrm{Leb} + \theta \mu$ destroys mutual singularity ($\nu_\theta \not\perp \mathrm{Leb}$) and, when $\mu \perp \mathrm{Leb}$ has $\underline{\rho}_R(x, \varepsilon) \le \Lambda < I(\varepsilon)$ $\mu$-a.e., reduces the bad set $\{x : \underline{\rho}_R(x, \varepsilon) < I(\varepsilon)\}$ from full mass $1$ to $\nu_\theta$-mass **exactly $\theta \in (0, 1)$** (leaving mass $1 - \theta > 0$ at $I(\varepsilon)$, so $\mathrm{ess\,sup}_{\nu_\theta}\, \underline{\rho}_R \ge I(\varepsilon)$). For genuine singular $\mu$-a.e. counterexamples ($\mu \perp \mathrm{Leb}$ with $\underline{\rho}_R(x, \varepsilon) \le \Lambda$ $\mu$-a.e.), belonging to $\mathcal{M}_c^{\mathrm{glob}}$ vs. $\mathcal{M}_c^{\mathrm{ev}}$ vs. $\mathcal{M}_c^{\mathrm{O}}$ is a genuine non-vacuous distinction (preserving `GF-675` Theorem 1.4(4)'s separation between global $c = 1/1250$ for all $N_1 \ge 512$ and eventual $c = 5/(128\sqrt{2})$, made global for $N_1 \ge 22{,}528$).*

*Proof.*
(1) Clearly $\mathcal{M}_c^{\mathrm{glob}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$. For $\mathcal{M}_c^{\mathrm{ev}} \setminus \mathcal{M}_c^{\mathrm{glob}}$, choose an integer $M > (1 - e^{-c\sqrt{\log 2}})^{-1}$ and set $d\mu_0(x) := F_M(2x)\,dx$, where $F_M$ is the degree-$M$ Fejér kernel; then $F_M(2x) \ge 0$, $\widehat{\mu_0}(0) = 1$, and $\widehat{\mu_0}(h) = 0$ for all $|h| > 2M$ (so $\mu_0 \in \mathcal{M}_c^{\mathrm{ev}}$ with $H_0 = 2M + 1$), while $\widehat{\mu_0}(2) = 1 - \frac{1}{M + 1} > e^{-c\sqrt{\log 2}}$ (so $\mu_0 \notin \mathcal{M}_c^{\mathrm{glob}}$). For $\mathcal{M}_c^{\mathrm{O}} \setminus \mathcal{M}_c^{\mathrm{ev}}$, put $M_k := 2^{k^4}$ and $a_k := 2 e^{-c\sqrt{\log M_k}} = 2 e^{-c\sqrt{\log 2}\,k^2}$; choosing $k_0 \ge 2$ so that $2\sum_{k = k_0}^\infty a_k < 1$, the uniformly convergent **continuous** positive density $d\mu(x) := \big(1 + 2\sum_{k = k_0}^\infty a_k \cos(2\pi M_k x)\big)\,dx$ (not $C^1$, as $M_k a_k \to \infty$) satisfies $T_\mu(H) \le 2 e^{-c\sqrt{\log H}}$ for all $H \ge 1$ because for $1 \le H \le M_{k_0}$ one has $T_\mu(H) = a_{k_0} \le 2 e^{-c\sqrt{\log H}}$ and for $M_k < H \le M_{k + 1}$ ($k \ge k_0$) the next occupied frequency $M_{k + 1} \ge H$ gives $T_\mu(H) = a_{k + 1} = 2 e^{-c\sqrt{\log M_{k + 1}}} \le 2 e^{-c\sqrt{\log H}}$ ($\mu \in \mathcal{M}_c^{\mathrm{O}}$), while $T_\mu(M_k) = \widehat{\mu}(M_k) = 2 e^{-c\sqrt{\log M_k}} > e^{-c\sqrt{\log M_k}}$ for infinitely many $k \ge k_0$ ($\mu \notin \mathcal{M}_c^{\mathrm{ev}}$). The sandwich $\mathcal{M}_{c_2}^{\mathrm{O}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}} \subseteq \mathcal{M}_{c_1}^{\mathrm{ev}}$ for $c_1 < c < c_2$ follows by absorbing any fixed prefactor into the strict gap $c_2 - c > 0$ for $\log H \ge (\frac{\log^+ C}{c_2 - c})^2$.

(2) Since $\mathcal{M}_c^{\mathrm{glob}} \subseteq \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$ and $\mathrm{Leb} \in \mathcal{M}_c^{\mathrm{glob}}$, we have $\lambda_{-, R}(c, \varepsilon) \le \lambda_{-, R}^{\mathrm{ev}}(c, \varepsilon) \le \lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon) \le I(\varepsilon)$ and $\lambda_{+, R}(c, \varepsilon) \ge \lambda_{+, R}^{\mathrm{ev}}(c, \varepsilon) \ge \lambda_{+, R}^{\mathrm{glob}}(c, \varepsilon) \ge I(\varepsilon)$. Conversely, let $\mu \in \mathcal{M}_c^{\mathrm{O}}$ be arbitrary. Choose **$C \in (1, \infty)$ strictly** (replacing any bound $\le 1$ by $2$) such that $|\widehat{\mu}(h)| \le C e^{-c\sqrt{\log |h|}}$ for all $h \in \mathbb{Z} \setminus \{0\}$. Set $\theta := C^{-1} \in (0, 1)$ strictly and define the Borel probability measure $\nu_\theta := (1 - \theta)\mathrm{Leb} + \theta \mu$. For every $h \in \mathbb{Z} \setminus \{0\}$ (including unit modes $|h| = 1$ and both signs), $\widehat{\mathrm{Leb}}(h) = 0$, so

```math
\big|\widehat{\nu_\theta}(h)\big| = \theta \big|\widehat{\mu}(h)\big| \le C^{-1} \cdot C e^{-c\sqrt{\log |h|}} = e^{-c\sqrt{\log |h|}},
```

whence $\nu_\theta \in \mathcal{M}_c^{\mathrm{glob}}$. Because $0 < \theta < 1$ strictly, a Borel set $E \subseteq [0, 1)$ is $\nu_\theta$-null if and only if $\mathrm{Leb}(E) = 0$ and $\mu(E) = 0$. Since $\underline{\rho}_R = \overline{\rho}_R = I(\varepsilon)$ $\mathrm{Leb}$-a.e. (`GF-663`), this gives unconditionally $\mathrm{ess\,inf}_{\nu_\theta}\, \underline{\rho}_R(\cdot, \varepsilon) = \min\big(I(\varepsilon), \mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, \varepsilon)\big)$ and $\mathrm{ess\,sup}_{\nu_\theta}\, \overline{\rho}_R(\cdot, \varepsilon) = \max\big(I(\varepsilon), \mathrm{ess\,sup}_\mu\, \overline{\rho}_R(\cdot, \varepsilon)\big)$ (neither identity would hold at $\theta = 1$ without prior bounds on $\mu$). Taking class extrema over $\mu \in \mathcal{M}_c^{\mathrm{O}}$ and using $\lambda_{-, R}(c, \varepsilon) \le I(\varepsilon) \le \lambda_{+, R}(c, \varepsilon)$ yields $\lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon) \le \min(I(\varepsilon), \lambda_{-, R}(c, \varepsilon)) = \lambda_{-, R}(c, \varepsilon)$ and $\lambda_{+, R}^{\mathrm{glob}}(c, \varepsilon) \ge \max(I(\varepsilon), \lambda_{+, R}(c, \varepsilon)) = \lambda_{+, R}(c, \varepsilon)$.

(3) When $0 < \theta < 1$ and $\mu(\{\underline{\rho}_R \le \Lambda\}) = 1$ with $\Lambda < I(\varepsilon)$, $\mathrm{Leb}(\{\underline{\rho}_R < I(\varepsilon)\}) = 0$ gives $\nu_\theta(\{\underline{\rho}_R < I(\varepsilon)\}) = \theta \in (0, 1)$ and $\nu_\theta(\{\underline{\rho}_R = I(\varepsilon)\}) = 1 - \theta > 0$. $\square$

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

Because $\lim_{N \to \infty} N^{-1}\log R_x(N, \varepsilon) = I(\varepsilon)$ holds $\mu$-a.e. if and only if both $\underline{\rho}_R(x, \varepsilon) \ge I(\varepsilon)$ $\mu$-a.e. and $\overline{\rho}_R(x, \varepsilon) \le I(\varepsilon)$ $\mu$-a.e. (and equality $\lambda_{-, R}(c, \varepsilon) = I(\varepsilon)$ or $\lambda_{+, R}(c, \varepsilon) = I(\varepsilon)$ is equivalent to the universal $\mu$-a.e. lower or upper inequality across $\mu \in \mathcal{M}_c^{\mathrm{O}}$), intersecting their upper rays (§1.5) yields the exact relation (including when either ray is empty)

```math
c_{\mathrm{sat}, R}^{\mathrm{lim}}(\varepsilon) = \max\Big(c_{\mathrm{sat}, R}^-(\varepsilon),\, c_{\mathrm{sat}, R}^+(\varepsilon)\Big) \in [0, \infty].
```

These thresholds must not be conflated: `GF-675` and §§2–3 below produce singular measures with $\underline{\rho}_R < I(\varepsilon)$ (bounding $c_{\mathrm{sat}, R}^-(\varepsilon)$ and hence $c_{\mathrm{sat}, R}^{\mathrm{lim}}(\varepsilon)$ from below), whereas no measure in $\mathcal{M}_c^{\mathrm{O}}$ with $\overline{\rho}_R > I(\varepsilon)$ is known ($c_{\mathrm{sat}, R}^+(\varepsilon) \in [0, \infty]$ has no positive lower bound proved and no finite upper bound proved).

### 1.5 Monotonicity, Endpoints, and Continuity Without Assuming a Sharp Finite Transition

**Proposition 1.2 (Monotonicity, endpoint limits, and possible discontinuities).** *For every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*
1. **Monotonicity in $c$ and $\varepsilon$ (and non-automaticity of $c_{\mathrm{sat}, R}^-$ monotonicity):**
   - *For fixed $\varepsilon \in (0, 1)$, $0 < c_1 \le c_2 \implies \mathcal{M}_{c_2}^{\mathrm{O}} \subseteq \mathcal{M}_{c_1}^{\mathrm{O}} \implies 0 < \lambda_{-, R}(c_1, \varepsilon) \le \lambda_{-, R}(c_2, \varepsilon) \le I(\varepsilon)$ and $\lambda_{+, R}(c_1, \varepsilon) \ge \lambda_{+, R}(c_2, \varepsilon) \ge I(\varepsilon)$. Consequently $\{c > 0 : \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)\}$ is either empty ($c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$) or an upper ray $(c_{\mathrm{sat}, R}^-(\varepsilon), \infty)$ or $[c_{\mathrm{sat}, R}^-(\varepsilon), \infty)$.*
   - *For fixed $c > 0$, $0 < \varepsilon_1 \le \varepsilon_2 < 1 \implies R_x(N, \varepsilon_1) \le R_x(N, \varepsilon_2)$ pointwise $\implies \lambda_{-, R}(c, \varepsilon_1) \le \lambda_{-, R}(c, \varepsilon_2)$ (weakly increasing / nondecreasing). Because $\varepsilon \mapsto \lambda_{-, R}(c, \varepsilon)$ is nondecreasing while the target $\varepsilon \mapsto I(\varepsilon)$ is strictly increasing, monotonicity of $\varepsilon \mapsto c_{\mathrm{sat}, R}^-(\varepsilon)$ is **not** automatic from monotonicity alone.*
2. **Endpoint behavior in $c$ and $\varepsilon$:**
   - *As $c \to \infty$ at fixed $\varepsilon \in (0, 1)$: by `GF-674` Theorem 2 (`Lower/README.md` lines 284–296) and `Upper/README.md` lines 199–205 (absorbing Big-$O$ prefactors into a slightly smaller decay constant), for every $\eta > 0$ there exist finite constants $A_-(\varepsilon, \eta), A_+(\varepsilon, \eta) < \infty$ such that $c > A_-(\varepsilon, \eta) \implies \lambda_{-, P}(c, \varepsilon) \ge I(\varepsilon) - \eta$ and $c > A_+(\varepsilon, \eta) \implies \lambda_{+, B_{\mathrm{star}}}(c, \varepsilon) \le I(\varepsilon) + \eta$. Hence unconditionally*
     ```math
     \lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)
     \qquad \text{and} \qquad
     \lim_{c \to \infty} \lambda_{+, R}(c, \varepsilon) = I(\varepsilon).
     ```
     *Crucially, $\lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)$ is compatible **both** with finite saturation ($c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$) **and** with strictly sub-saturated asymptotic approach ($\lambda_{-, R}(c, \varepsilon) < I(\varepsilon)$ for all $c > 0$, $c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$).*
   - *As $c \downarrow 0$ at fixed $\varepsilon \in (0, 1)$: Theorems 2.1 and 2.2 / 3.4 below establish $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon) / c^2 = \varepsilon$, hence $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon) = 0$ (matching $c = 0$, where $\delta_0$ gives $R_0(N, \varepsilon) = 1$ and $\underline{\rho}_R(0, \varepsilon) = 0$).*
   - *As $\varepsilon \downarrow 0$ at fixed $c > 0$: $0 < \lambda_{-, R}(c, \varepsilon) \le I(\varepsilon) \le D_{\mathrm{KL}}(\frac{1+\varepsilon}{2} \,\|\, \frac{1-\varepsilon}{2}) = \varepsilon \log\frac{1+\varepsilon}{1-\varepsilon} \to 0$.*
   - *As $\varepsilon \uparrow 1$: for every $p \in (0, 1 - \varepsilon)$, $\frac{p + \varepsilon}{p} > \frac{1}{1 - \varepsilon}$, and setting $u := \frac{1 - p - \varepsilon}{1 - p} \in (0, 1)$ with $(1 - p) u \log u \ge -\frac{1 - p}{e} > -\frac{1}{e}$ gives*
     ```math
     I(\varepsilon) \ge \varepsilon \log\frac{1}{1 - \varepsilon} - \frac{1}{e} \longrightarrow +\infty \qquad (\varepsilon \uparrow 1).
     ```
     *Combined with $\lambda_{-, B_{\mathrm{star}}}(c, \varepsilon) \le c^2 \varepsilon < c^2$ (Theorem 3.4), every fixed finite $c > 0$ fails saturation once $\varepsilon$ is close to $1$, and $\lim_{\varepsilon \uparrow 1} c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$ across all four ranges.*
3. **Continuity, jump analysis, and strict class-limit inclusions:** *Because $c \mapsto \lambda_{-, R}(c, \varepsilon)$ is monotone on $(0, \infty)$ (and $\varepsilon \mapsto \lambda_{-, R}(c, \varepsilon)$ is monotone on $(0, 1)$), one-sided limits exist everywhere and jump discontinuities form at most a countable set. Neither left-continuity, right-continuity, nor endpoint attainment may be assumed without proof. Indeed, for $c' > c$ one has $\mathcal{M}_{c'}^{\mathrm{O}} \subseteq \mathcal{M}_c^{\mathrm{O}}$, whereas for $0 < c' < c$ one has $\mathcal{M}_c^{\mathrm{O}} \subseteq \mathcal{M}_{c'}^{\mathrm{O}}$, and all class inclusions at $c$ are strict:*
   ```math
   \bigcap_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}}
   \subsetneq \bigcup_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}}
   \subsetneq \mathcal{M}_c^{\mathrm{O}}
   \subsetneq \bigcap_{0 < c' < c} \mathcal{M}_{c'}^{\mathrm{O}}.
   ```
   *Specifically, with $M_k := 2^{k^4}$ ($\sqrt{\log M_k} = k^2\sqrt{\log 2}$):*
   - *For the **right limit** ($c' \downarrow c$), the increasing union $\bigcup_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}}$ is **strictly smaller** than $\mathcal{M}_c^{\mathrm{O}}$, witnessed by Proposition 1.1(1)'s continuous sparse density $d\mu_1(x) = (1 + 2\sum_{k \ge k_0} a_k \cos(2\pi M_k x))\,dx$ with $a_k = 2 e^{-c\sqrt{\log M_k}}$ ($\mu_1 \in \mathcal{M}_c^{\mathrm{O}}$, yet $T_{\mu_1}(M_k) e^{c'\sqrt{\log M_k}} = 2 e^{(c' - c)k^2\sqrt{\log 2}} \to \infty$ for every $c' > c$, so $\mu_1 \notin \bigcup_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}}$; similarly the same construction at $2c$ lies in $\bigcup_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}} \setminus \bigcap_{c' > c} \mathcal{M}_{c'}^{\mathrm{O}}$).*
   - *For the **left limit** ($c' \uparrow c$), the decreasing intersection $\bigcap_{0 < c' < c} \mathcal{M}_{c'}^{\mathrm{O}}$ is **strictly larger** than $\mathcal{M}_c^{\mathrm{O}}$, witnessed by multiplying the sparse coefficients by $k$ and choosing $k_1 \ge 2$ with $2\sum_{k \ge k_1} k e^{-c\sqrt{\log M_k}} < 1$: the continuous positive density $d\mu_2(x) := (1 + 2\sum_{k \ge k_1} k e^{-c\sqrt{\log M_k}}\cos(2\pi M_k x))\,dx$ satisfies $\widehat{\mu_2}(M_k) e^{c\sqrt{\log M_k}} = k \to \infty$ ($\mu_2 \notin \mathcal{M}_c^{\mathrm{O}}$), while for every $0 < c' < c$ and $M_k < H \le M_{k + 1}$ ($k \ge k_1$), $T_{\mu_2}(H) \le (\sup_{j \ge 1} j e^{-(c - c')j^2\sqrt{\log 2}}) e^{-c'\sqrt{\log M_{k + 1}}} \le C(c, c') e^{-c'\sqrt{\log H}}$ ($\mu_2 \in \bigcap_{0 < c' < c} \mathcal{M}_{c'}^{\mathrm{O}}$). Moreover, $\mathrm{ess\,inf}_\mu\, \underline{\rho}_R$ is not weak-$*$ continuous, so even if $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$, attainment at the threshold is open.* $\square$

---

## 2. Adversarial Reconstruction and Step-by-Step Audit of `reviews/phase94/A0-boundary-blind.md` (§D.2)

We audit every step of the blind problem-only proposal [`reviews/phase94/A0-boundary-blind.md`](../../../reviews/phase94/A0-boundary-blind.md) without treating any part of it as a registered premise, demanding explicit constants or demonstrably feasible recursive choices at every scale.

### 2.0 Master Audit Table of `A0-boundary-blind.md`

| `A0` Locator & Claim | Audit Verdict | Missing Detail / Bug Identified & Repair Supplied Here | Ranges Covered & Quantifiers |
| --- | --- | --- | --- |
| §1 Grid test $f_G = h_G * F_K$ & reduction to $Z_G(b^t x) \ge \nu n$ | **Survives (explicit degree supplied)** | `A0:25` already used a continuous trapezoid equal to $1$ on $G$ (for which uniform Fejér approximation suffices for existentially large $K$). **Explicit variant (§2.1):** extending the plateau by $\eta/2$ on each side with $\eta = (\varepsilon - \kappa')/12$, $g = \lceil 12/(\varepsilon - \kappa') \rceil$ (`|G| + 3\eta < 1`, crossing $0 \sim 1$ allowed without self-overlap) gives closed-form degree $K = \lceil 144/(\varepsilon - \kappa')^2 \rceil$ and $\overline{L} = \frac{2}{\pi}(1 + \log K)$. | Reduction starts from $D_N(x; b) > \varepsilon$, hence controls extreme discrepancy $B$ (and $P$ via persistence). |
| §1 Lemmas 1.1–1.2 & Prop. 1.3 lacunary moment bound `(K)` | **Survives unconditionally** | Verified line-by-line (§2.1), adding `A0:39`'s omitted positivity hypothesis $n_1 \ge 1$ and trivial $V = 0$ case: parity split gives ratio $b^2 \ge 4 \ge 3$ for **all** $b \ge 2$; expanding $Q(y) = Z_G(y)^{2m}$ in $y$ first makes $\widehat{Q}(0) = \int_0^1 Z_G(y)^{2m}\,dy$ exact **even when $2 \le b \le K$**, while every nonzero mode $\xi b^t$ ($\xi \ne 0$) has $\|\xi b^t\| \ge b^t$. | Valid $\forall \mu$, $\forall \varepsilon \in (0, 1)$, $\forall \kappa' \in (0, \varepsilon)$, $\forall N \ge N_{\mathrm{red}}(\varepsilon, \kappa')$, $\forall b \ge 2$, $\forall m \ge 1$. |
| §2 Theorem A & small-$c$ lower half $\liminf_{c \downarrow 0} \lambda_-(c, \varepsilon)/c^2 \ge \varepsilon$ | **Survives unconditionally (made explicit in Thm 2.1)** | **Confirmed:** With $A_*, B$ fixed by $(\varepsilon, \kappa')$ independently of $c$ and $\lambda = \theta c^2 \kappa'$ ($\theta \in (0, 1)$), $\ell(c) \to +\infty$, $\beta(c) = 6(\log B)/\ell(c) \to 0$, and $c\sqrt{\kappa'/\lambda} = \theta^{-1/2} > 1 + \beta(c)$ as $c \downarrow 0$. Theorem 2.1 gives an explicit all-$c$ lower bound $\Lambda_{\mathrm{low}}(c, \varepsilon) > 0$. | Covers **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ via $P$; $\forall \varepsilon \in (0, 1)$, $\forall \mu \in \mathcal{M}_c^{\mathrm{O}}$. |
| §3 Theorem B (above critical gauge & $c \ge c_0(\varepsilon, \delta)$) | **Survives after minor repairs; no finite saturation** | `A0:104` independently chooses $g$ large and taper $\eta$ small (so $d \uparrow \varepsilon$), uses convexity $1 + (e^s - 1)f_G \ge e^{s f_G}$ on $0 \le f_G \le 1$, needs the $g^2$ grid factor, rational $(\varepsilon, \lambda)$ squeezing, $c_0(\varepsilon, \delta) \ge 1$, and Big-$O$ prefactor absorption by strict slack in `A0:117` (`GF-674` A1/A2 already prove both halves). As $\delta \downarrow 0$, $c_0(\varepsilon, \delta) = \Omega_\varepsilon(\delta^{-1/2}) \to +\infty$. | Already superseded in Phase 94 by registered `GF-674` (with kernel-verified A1 lower core). |
| §4.1–4.2 Infinite-convolution bump $\varphi$, truncation $E_\beta$, & Lemma 4.1 | **Survives with explicit $L_\varphi(p)$ & tail bounds** | `A0` left $L_\varphi$ and tail onset implicit, even though $p_k = 1/(2k) \to 0$ in Choice `(Z)` makes $L_{\varphi_k}$ grow with $k$. **Repaired (§2.3):** proved $L_\varphi \le 1 + \frac{4\pi e^2}{3p}$ and $\sum_{\|h\| > H_0} \|\widehat{\varphi}(h)\| \le \frac{4e(1 + \gamma\sqrt{H_0})}{\gamma^2} e^{-\gamma\sqrt{H_0}}$ explicitly; verified $\|\beta^j - z^j\| \ge \|\beta - z\|\beta^{j-1}$ for **both** $0 < z < \beta$ and $z \ge \beta$, sharpening $Q = 10 m H_0^2$ to $5 m H_0^2$. | Valid at every stage $k \ge 3$ once $N_k \ge N_{k, \min}(k, p_k, \lambda_k)$. |
| §4.3 Product $F_k = F_{k-1} G_k$, `(S)`, $C^2$ tail, renormalization $\mu = \nu_0/\nu_0(\mathbb{T})$, & $(\log\|\xi\|)^{0.47}$ | **Survives after explicit stage-condition repairs** | Added explicit inter-stage separation $M_{k+1} \ge \max(16, 8 U_k + 4, e^{\lambda_k N_k})$, $2 r_k \le \min(M_k^{-2}, e^{-3\Lambda N_k^2})$, and $c_k^2 \le \log(2 U_k) \le (1 + 1/k)\kappa_k \lambda_k N_k^2$, plus Young's $\ell^\infty$–$\ell^1$ bound $\|\widehat{F_{k-1}} * E_k\|_\infty \le \widehat{F_{k-1}}(0) r_k < 2 r_k$ and global decay $C' \exp(-2^{-47/46}(\log\|\xi\|)^{11/23}) \le C'' \exp(-(\log\|\xi\|)^{0.47})$. | Choice `(F)`: $\mu \in \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$ for every $c < \sqrt{\lambda/\kappa}$. |
| §4.3–4.4 Choice `(F)`: $\lambda_-(c, \varepsilon) \le \min(c^2\varepsilon, I(\varepsilon))$, failure for $c < \sqrt{I(\varepsilon)/\varepsilon}$, $\lambda_-/c^2 \to \varepsilon$ | **Survives (`\lambda < I(\varepsilon_0)` required for singularity!)** | Deterministic support bound $\underline{\rho}_R \le \lambda$ on $\mathrm{supp}(\mu)$ holds for **all** $\lambda > 0$, and **`A0:205`'s condition $\lambda < I(\varepsilon_0)$ makes $\mu \perp \mathrm{Leb}$** (whereas unrestricted singularity for all $\lambda > 0$ is **false**: for $\lambda > \kappa\log L_\varphi$, Proposition 2.2a proves $\mu \ll \mathrm{Leb}$ has an $L^2$ density!). For $c^2\varepsilon \ge I(\varepsilon)$ use $\mathrm{Leb}$ directly. | Covers **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ via $B_{\mathrm{star}}$; $\forall \varepsilon_0 \in (0, 1)$, $\forall c > 0$. |
| §4.3–4.4 Choice `(Z)`: simultaneous zero lower rate $\forall \varepsilon \in (0, 1)$ under $O(e^{-\psi(H)\sqrt{\log H}})$ ($\psi \to 0$) | **Had a domain/regularization gap at `A0:189`; repaired on tail `[H_0, \infty)` (Lemma 2.3, Thm 2.4)** | `A0` line 189 wrote *"we may assume $\psi(H)\sqrt{\log H}$ is nondecreasing (enlarge $\psi$)"* without proof, and arbitrary finite $\psi(H) \to 0$ on $[e, \infty)$ can have an unbounded initial pole (e.g. $(H - e)^{-1}\mathbf{1}_{(e, e+1)}(H)$) admitting no finite nonincreasing majorant on $[e, \infty)$. **Lemma 2.3** regularizes on $[H_0, \infty)$ ($H_0 = e^{s_0^2}$ with $\psi \le 1$ on $[H_0, \infty)$), and **Theorem 2.4** ($\frac{1}{4} M_3 \ge H_0$) certifies simultaneous zero lower rate for all $\varepsilon \in (0, 1)$. | Single singular a.s. absolutely normal $\mu \perp \mathrm{Leb}$ covering **all $\varepsilon \in (0, 1)$ simultaneously** and **all four ranges**. |
| §5 Theorem D ($\limsup \ge I(\varepsilon)$ on both `(F)` and `(Z)`) | **Survives after minor repairs; exact $\limsup = I(\varepsilon)$ still `Open`** | Applies to **both** `(F)` and `(Z)` using **zero** initial cut $t = 0$ (`A0:215`), a fresh grid with $I(d) > \lambda'$, small bases $b \le K$ covered by normality, degree $K b^M = o(M_{k+1})$, Range 2 `(K)` bound $O(N_*^{-5/2})$, geometric growth of $N_k$ from Condition (7), and countable rational $(\varepsilon, \lambda')$ intersection (§2.4). Matching upper bound $\limsup \le I(\varepsilon)$ remains `Open` for `(F)` and `(Z)`. | Covers **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ via $P$; $\forall \varepsilon \in (0, 1)$ simultaneously. |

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

*(Note:* `A0:25` used a continuous trapezoid equal to $1$ on $G$ with ramps of width $\eta$, for which uniform Fejér approximation works at existentially large $K$; extending the plateau by $\eta/2$ as below gives a direct closed-form $K$.)* For each grid arc $G = [a, a + |G|) \pmod 1$ with $a \in g^{-1}\mathbb{Z}/\mathbb{Z}$ and $|G| \in \{g^{-1}, \dots, (g - 1)g^{-1}\}$ satisfying $|G| \le 1 - \varepsilon + \frac{2}{g}$, we have $|G| + 3\eta \le 1 - \varepsilon + \frac{\varepsilon - \kappa'}{6} + \frac{\varepsilon - \kappa'}{4} = 1 - \frac{7\varepsilon + 5\kappa'}{12} < 1$, so extending $G$ on $\mathbb{T}$ to the closed plateau $[a - \frac{\eta}{2}, a + |G| + \frac{\eta}{2}] \pmod 1$ and ramping linearly to $0$ over width $\eta$ on each side (its support $[a - \frac{3\eta}{2}, a + |G| + \frac{3\eta}{2}] \pmod 1$ may cross the coordinate cut $0 \sim 1$ but never overlaps itself since $|G| + 3\eta < 1$) produces a continuous $h_G \in C(\mathbb{T})$ with $0 \le h_G \le 1$, $\int_{\mathbb{T}} h_G(x)\,dx = |G| + 2\eta$, and total variation $\mathrm{TV}(h_G) = 2$. Convolving with the degree-$K$ Fejér kernel $F_K(u) = \frac{1}{K + 1}\big|\sum_{r = 0}^K e(r u)\big|^2$ gives a real trigonometric polynomial $f_G := h_G * F_K$ of degree $\le K$ satisfying:
- $0 \le f_G(x) \le 1$ everywhere on $\mathbb{T}$, with mean $p_G := \widehat{f_G}(0) = |G| + 2\eta$;
- For every $x \in G$, shifts $|u| \le \frac{\eta}{2}$ keep $x - u$ inside the closed plateau where $h_G = 1$, while $F_K(u) \le \frac{1}{4(K + 1) u^2}$ gives $\int_{\eta/2 < |u| \le 1/2} F_K(u)\,du < \frac{1}{(K + 1)\eta} < \eta$, so $f_G(x) \ge 1 - \eta$ on $G$ (and hence $f_G(x) \ge \mathbf{1}_G(x) - \eta$ everywhere on $\mathbb{T}$);
- Integration by parts gives $|\widehat{f_G}(k)| \le |\widehat{h_G}(k)| \le \frac{\mathrm{TV}(h_G)}{2\pi |k|} = \frac{1}{\pi |k|}$ for $1 \le |k| \le K$, so
  ```math
  L(\varepsilon, \kappa') := \max_G \sum_{k \ne 0} \big|\widehat{f_G}(k)\big|
  \le \frac{2}{\pi} \sum_{k = 1}^K \frac{1}{k}
  \le \frac{2}{\pi}\big(1 + \log K\big) =: \overline{L}(\varepsilon, \kappa') < \infty.
  ```

Put $t := \lceil \kappa' N \rceil$ and $n := N - t$. Whenever $N \ge N_{\mathrm{red}}(\varepsilon, \kappa') := \max\big(\lceil \frac{2}{1 - \kappa'} \rceil + 2,\, \lceil \frac{1}{\kappa'(\varepsilon - \kappa')} \rceil\big)$, we have $n \ge \frac{1 - \kappa'}{2} N \ge 1$ and $N\kappa' - t(1 - \ell - \varepsilon + \kappa') \ge \kappa'(\varepsilon - \kappa') N - 1 \ge 0$ for every $\ell \in (0, 1 - \varepsilon)$ (covering the ceiling rounding unit in $t$). If $D_N(x; b) > \varepsilon$, circular arc complementation supplies an arc $A$ of length $\ell \in (0, 1 - \varepsilon)$ holding $> N(\ell + \varepsilon)$ samples, hence $> N(\ell + \varepsilon) - t \ge n(\ell + \varepsilon - \kappa')$ late samples $\{b^i x\}$ ($t \le i < N$). Outward rounding to a $g^{-1}$-grid arc $G \supseteq A$ ($|G| < \ell + \frac{2}{g}$) and setting $y := b^t x$ gives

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
(1) Let $S(y) = \sum_{j = 1}^J r_j \cos(2\pi n_j y + \varphi_j)$ be any real cosine sum with **positive** integers $1 \le n_1$ and $n_{j + 1} \ge 3 n_j$, and put $V := \sum_{j = 1}^J r_j^2 \ge 0$. If $V = 0$ then $S \equiv 0$ and $\int_0^1 S(y)^{2m}\,dy = 0 \le (2 e m V)^m$ trivially; for $V > 0$, convexity of $u \mapsto e^{a u}$ on $[-1, 1]$ gives $0 < e^{a\cos\theta} \le \cosh a + \sinh a \cdot \cos\theta$. Multiplying over $j = 1, \dots, J$ and integrating over $[0, 1)$ kills every nonempty signed frequency combination $\sum_{j \in I} \sigma_j n_j$ because $|\sum_{j \in I} \sigma_j n_j| \ge n_{\max I}\big(1 - \sum_{r = 1}^{J - 1} 3^{-r}\big) = \frac{1 + 3^{-(J - 1)}}{2} n_{\max I} > \frac{1}{2} n_{\max I} > 0$, leaving $\int_0^1 \cosh(s S(y))\,dy \le \prod_{j = 1}^J \cosh(s r_j) \le e^{s^2 V / 2}$. Using $S^{2m} \le \frac{(2m)!}{s^{2m}} \cosh(s S)$, $(2m)! \le (2m)^{2m}$, and $s^2 = \frac{2m}{V}$ yields $\int_0^1 S(y)^{2m}\,dy \le (2 e m V)^m$. Writing $f_G(t) - p_G = \sum_{h = 1}^K 2|\widehat{f_G}(h)| \cos(2\pi h t + \varphi_h)$ and splitting $0 \le j < n$ into even and odd parities (within each parity, positive frequencies $h b^{2r}$ or $h b^{2r + 1}$ have ratio $b^2 \ge 4 \ge 3$ for **every** $b \ge 2$, with $\le n$ terms) gives $\|Z_G\|_{L^{2m}(\mathrm{Leb})} \le \sum_{h = 1}^K 2 \cdot 2|\widehat{f_G}(h)|\sqrt{2 e m n} \le 2 \overline{L}\sqrt{2 e m n}$ by Minkowski's inequality, i.e. $\int_0^1 Z_G(y)^{2m}\,dy \le (8 e \overline{L}^2 m n)^m$. Now expand $Q(y) := Z_G(y)^{2m} = \widehat{Q}(0) + \sum_{\xi \in \mathbb{Z} \setminus \{0\}} \widehat{Q}(\xi) e(\xi y)$ as a trigonometric polynomial **in $y$ first**: its constant term is $\widehat{Q}(0) = \int_0^1 Z_G(y)^{2m}\,dy$ (including all internal frequency collisions in the Lebesgue integral, with no $b > K$ condition needed), its $\ell^1$ Fourier norm is $\le (\|\widehat{Z_G}\|_{\ell^1})^{2m} \le (n \overline{L})^{2m}$, and under $y = b^t x$ every $\xi \ne 0$ maps to $\xi b^t$ with $|\xi b^t| \ge b^t$. Integrating $Q(b^t x)$ against $\mu$, applying Markov's inequality at $(\nu n)^{2m}$, and taking a union over the $< g^2$ grid arcs yields (1).

(2) Fix $\mu \in \mathcal{M}_c^{\mathrm{O}}$ ($T_\mu(H) \le C_\mu e^{-c\sqrt{\log H}}$ for all $H \ge 1$) and admissible $(\kappa', \lambda)$. For $2 \le b \le \lfloor e^{\lambda N} \rfloor$, put $m := \lceil 3\log(b N)/\ell \rceil$. Once $N$ is large enough that $N \ge N_{\mathrm{red}}(\varepsilon, \kappa')$, $\log N \le \frac{1}{6}\lambda N$, and $\ell \le \frac{1}{6}\lambda N$, we have $n \ge \frac{1 - \kappa'}{2} N$ and $m \le \frac{4\lambda N}{\ell}$, so $\frac{A m}{n} \le \frac{A_* \lambda}{\ell} \le A_* \lambda = e^{-\ell}$ and $(\frac{A m}{n})^m \le e^{-\ell m} \le (b N)^{-3}$. Meanwhile $B^{2m} \le B^2 (b N)^\beta$ (paying at most one extra $B^2$ for the ceiling in $m$) and, for $u := \log b \in [\log 2, \lambda N]$ and $\rho := c\sqrt{\kappa'/\lambda} > 1 + \beta$, we have both $c\sqrt{\kappa' N u} \ge \rho u$ (since $N \ge u/\lambda$) and $c\sqrt{\kappa' N u} \ge c\sqrt{\kappa' N \log 2}$ (since $u \ge \log 2$). Choosing $\tau := \frac{\rho - 1 - \beta}{2\rho} \in (0, 1)$ so $\gamma := (1 - \tau)\rho - \beta = \frac{\rho + 1 - \beta}{2} > 1$ gives

```math
B^{2m} T_\mu(b^t) \le C_\mu B^2 N^\beta \exp\Big({-}\tau c\sqrt{\kappa' N \log 2}\Big)\, b^{-\gamma}.
```

Summing over $2 \le b \le \lfloor e^{\lambda N} \rfloor$ and $N$ converges ($\sum_{N, b} (b N)^{-3} < \infty$ and $\sum_b b^{-\gamma} \sum_N N^\beta e^{-\tau c\sqrt{\kappa' \log 2}\,\sqrt{N}} < \infty$). By Borel–Cantelli, for $\mu$-a.e. $x$ there exists $N_*(x)$ such that every $M \ge N \ge N_*(x)$ and every $2 \le b \le \lfloor e^{\lambda N} \rfloor \le \lfloor e^{\lambda M} \rfloor$ passes $D_M(x; b) \le \varepsilon$, proving $P_x(N, \varepsilon) \ge \lfloor e^{\lambda N} \rfloor$.

(3) Fix $\kappa' \in (0, \varepsilon)$ and $\theta \in (0, 1)$. Since $A_*(\varepsilon, \kappa')$ and $B(\varepsilon, \kappa')$ are independent of $c$, setting $\lambda(c) := \theta c^2 \kappa'$ gives $\ell(c) = \log\frac{1}{A_* \theta \kappa' c^2} \to +\infty$ and $\beta(c) = \frac{6\log B}{\ell(c)} \to 0$ as $c \downarrow 0$, while $c\sqrt{\kappa'/\lambda(c)} = \theta^{-1/2} > 1$. Taking $c \downarrow 0$ first gives $\liminf_{c \downarrow 0} \Lambda_{\mathrm{low}}(c, \varepsilon)/c^2 \ge \theta \kappa'$, and taking the suprema over $\theta \in (0, 1)$ and $\kappa' \in (0, \varepsilon)$ gives $\ge \varepsilon$. $\square$

*(Why moments beat Chernoff products at small $c$, and why an explicit analytic upper cap holds at moderate $c$:* In `GF-674` Corollary 2.1, splitting $[s, N)$ into blocks of length $\lceil T_0 \log(b N) \rceil$ requires $\rho T_0 > 5$ with $\rho < I(\varepsilon)$ bounded, so $D = 2(T_0 + 1)\log C + 5 > 5$ cannot approach $1$ as $c \downarrow 0$. In Theorem 2.1, for fixed $(\kappa', \lambda)$ the moment-order ratio $m / \log(b N)$ tends to $3 / \ell$ as $b N \to \infty$, and in the subsequent small-rate limit $\lambda \downarrow 0$ ($\ell = \log\frac{1}{A_* \lambda} \to +\infty$) this ratio $3 / \ell \to 0$ makes $\beta = 6(\log B)/\ell \to 0$ and recovers the unit leading factor $1 \cdot \varepsilon c^2$. Conversely, $\ell \ge 1$ imposes the uniform analytic cap $\lambda \le \big(e A_*(\varepsilon, \kappa')\big)^{-1} \ll I(\varepsilon)$ across all $\kappa' \in (0, \varepsilon)$, so reaching $I(\varepsilon)$ at large $c$ requires Chernoff products as in `GF-674` §6 and §4.1 below.)*

### 2.2 Audit of `A0` §3 (Above the Critical Gauge)

In `A0` §3.1 (`A0:104`), one chooses $\kappa' > 0$ small and **independently** chooses grid denominator $g$ large and taper width $\eta > 0$ small so that `A0:25`'s trapezoid mean $p_G = |G| + \eta$ and displacement $d = \varepsilon - \kappa' - 2\eta - \frac{2}{g}$ (or, for §2.1's extended-plateau trapezoid with independently chosen small $\eta_{\mathrm{ext}} > 0$ and large $g$, mean $p_G = |G| + 2\eta_{\mathrm{ext}}$ and displacement $d = \varepsilon - \kappa' - 3\eta_{\mathrm{ext}} - \frac{2}{g}$) satisfy $d \uparrow \varepsilon$ and $(1 - \kappa') I(d) > \lambda$. The Chernoff product $P(y) = \prod_{j < n}(1 + (e^s - 1) f_G(b^j y))$ with $s = \log\frac{(p_G + d)(1 - p_G)}{p_G(1 - p_G - d)} > 0$ is valid for $[0, 1]$-valued $f_G$ because convexity of $u \mapsto e^{s u}$ on $[0, 1]$ gives the chord inequality $1 + (e^s - 1) f_G \ge \exp(s f_G)$ pointwise, while $p_G + d < 1 - \kappa' - \eta < 1 - \eta$ bounds $e^s \le \eta^{-2}$ uniformly across retained grid arcs. Restoring the omitted $g^2$ grid-arc factor, requiring $c_0(\varepsilon, \delta) \ge 1$ (since $\lambda_0$ was invoked from Theorem A at $c = 1$), absorbing the Big-$O$ prefactor $C_\mu$ by strict exponent slack in `A0:117` (where `GF-674` A2 independently supplies the upper half), and intersecting over rational $(\varepsilon, \lambda)$ completes `A0` Theorem B — already established end-to-end in registered `GF-674`. As $\delta = I(\varepsilon) - \lambda \downarrow 0$, $(1 - \kappa') I(d) > \lambda$ forces $\kappa' = O_\varepsilon(\delta)$, so `A0`'s finite-$c$ condition $c\sqrt{\lambda_0 \kappa'} > \lambda + C_1$ diverges as $\Omega_\varepsilon(\delta^{-1/2}) \to +\infty$.

### 2.3 Reconstruction and Explicit Repair of `A0` §4 (Infinite-Convolution Bump Product)

We now audit every scale and constant of `A0` §§4.1–4.3 ($k \ge 3$, parameters $(p_k, \kappa_k, \lambda_k)$ with $0 < p_k < \frac{1}{2}$, $\kappa_k \in (0, 1)$, $\lambda_k > 0$, $c_k := \sqrt{\lambda_k / \kappa_k}$, $\Lambda := \max(1, \sup_{k \ge 3} \lambda_k)$):

1. **Infinite-convolution bump $\varphi_k$ with explicit $\ell^1$ and tail constants (§4.1):** Set $w_{k, j} := \frac{3 p_k}{\pi^2 j^2}$ ($j \ge 1$), so $\sum_{j = 1}^\infty w_{k, j} = \frac{p_k}{2}$, and let $\varphi_k$ be the density of $\frac{p_k}{2} + \sum_{j = 1}^\infty w_{k, j} U_j$ ($U_j$ i.i.d. $\mathrm{Unif}[-\frac{1}{2}, \frac{1}{2}]$). Because $0 < p_k < \frac{1}{2}$, absolute convergence and positive probability of approximating any finite coordinate prescription with uniformly small tail give exact closed support $\mathrm{supp}(\varphi_k) = [\frac{p_k}{4}, \frac{3 p_k}{4}] \subset (0, \frac{3}{8})$ (strictly away from $0 \sim 1$). With $\gamma_k := \sqrt{\frac{3 p_k}{\pi e}}$, the first $\lfloor \gamma_k \sqrt{|h|} \rfloor$ sinc factors satisfy $\pi |h| w_{k, j} = \frac{3 p_k |h|}{\pi j^2} \ge e$ and hence $\big|\frac{\sin(\pi h w_{k, j})}{\pi h w_{k, j}}\big| \le \frac{1}{e}$, proving smoothness and $|\widehat{\varphi_k}(h)| \le \exp(1 - \gamma_k \sqrt{|h|})$ for all $h \in \mathbb{Z}$. Integral comparison of the decreasing tail supplies the **explicit** $p_k$-dependent bounds (omitted in `A0`, and essential in Choice `(Z)` where $p_k = \frac{1}{2k} \to 0$):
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
   for all $N_k \ge N_{k, \mathrm{tail}}(p_k)$ (since $\gamma_k N_k^3$ dominates $N_k^{5/2} + N_k \log L_{\varphi_k}$ at fixed $k$). Once $M_k > 4 H_{0, k} + 1$, every $\beta \ge M_k > 2 H_{0, k} + 1$ has **injective** digit map $[-H_{0, k}, H_{0, k}]^{m_k} \ni h \mapsto \sum_{i = 1}^{m_k} h_i \beta^i$, so $S_\beta(0) = 1$ and $|S_\beta(\xi)| \le 1$ (each $\xi$ receives at most one tuple $h$). If $\xi \ne 0$ has top nonzero digit $a = h_j$ at $j \in \{1, \dots, m_k\}$, then $|\xi - a \beta^j| \le H_{0, k} \frac{\beta^j - \beta}{\beta - 1} < \frac{4}{3} H_{0, k} \beta^{j - 1} < 2 H_{0, k} \beta^{j - 1} < \frac{1}{2} |a| \beta^j$, forcing $\frac{M_k}{2} \le \frac{\beta^j}{2} < |\xi| < 2 H_{0, k} (2 M_k)^{m_k} =: U_k$ and $\mathrm{sgn}(a) = \mathrm{sgn}(\xi)$ ($\xi / a =: z^j > 0$ with $z > 0$). Because $\sum_{r = 0}^{j - 1} \beta^{j - 1 - r} z^r \ge \beta^{j - 1}$ holds for **both** $0 < z < \beta$ (the $r = 0$ term alone is $\beta^{j - 1}$ and the remaining terms are positive) **and** $z \ge \beta$, $|\beta^j - z^j| \ge |\beta - z| \beta^{j - 1}$ gives $|\beta - z| \le 2 H_{0, k}$ ($\le 4 H_{0, k} + 1 \le 5 H_{0, k}$ bases per $(j, a)$, hence $\le 5 m_k H_{0, k}^2 \le 10 m_k H_{0, k}^2 =: Q_k$ bases across $m_k$ indices $j$ and $H_{0, k}$ sign-matched values of $a$). Thus $\widehat{G_k} = \delta_0 + P_k + E_k$ with $\mathrm{supp}(P_k) \subseteq \{\xi : \frac{1}{2} M_k \le |\xi| \le U_k\}$, $\|P_k\|_{\ell^\infty} \le \frac{Q_k}{M_k}$, and $\|P_k\|_{\ell^1} \le L_{\varphi_k}^{m_k}$.
3. **Repaired recursive stage conditions, Young's $\ell^\infty$–$\ell^1$ bound, and weak-$*$ convergence (§4.3):** Set $F_2 \equiv 1$ and $F_k := F_{k - 1} G_k \in C^\infty(\mathbb{T})$ ($F_k \ge 0$), $A_k := \|\widehat{F_k}\|_{\ell^1} < \infty$, and $\rho_k(R) := \sum_{|\zeta| \ge R} |\widehat{F_k}(\zeta)|$. Given $F_{k - 1}$, choose $N_k$ large enough to satisfy `A0`'s Conditions 1–6 **together with the explicitly added band-ordering and scale conditions (7)**:
   - **(1)–(6):** $N_k \ge \max\big(N_{k, \mathrm{tail}}(p_k), \frac{2}{1 - \kappa_k}, \lambda_k^{-24}\big)$, $M_k > 4 H_{0, k} + 1$, and $\log(\frac{1}{4} M_k) \ge \frac{1}{2} N_k^{23/24}$; $\frac{Q_k A_{k - 1}}{M_k} + 2 r_k \le \min\big(4^{-k}, e^{-\lambda_k N_k(1 - 1/k)}\big)$; $\rho_{k - 1}(\frac{1}{4} M_k) \le \frac{1}{Q_k M_k}$ (implying $|\widehat{F_{k - 1}}(\zeta)| \le \frac{1}{M_k}$ for $|\zeta| \ge \frac{1}{4} M_k$); $\rho_{k - 1}(U_k) \le e^{-3 \Lambda N_k^2}$ (feasible since $F_{k - 1} \in C^\infty(\mathbb{T})$ decays faster than every fixed power); $|\widehat{F_{k - 1}}(\xi)| \le |\xi|^{-1}$ for $|\xi| \ge 2 U_k$ and $\|F_k''\|_\infty \le e^{3 \Lambda N_k^2}$ (feasible because Leibniz's rule and bounded derivatives of $\varphi_k$ give the upper bound $\|F_k''\|_\infty \le \exp(2\kappa_k \lambda_k N_k^2 + O_k(N_k))$ with $2\kappa_k \lambda_k < 2\Lambda < 3\Lambda$); $\log A_{k - 1} \le N_k^{1/6}$.
   - **(7) Explicit inter-stage band separation and stage-band log bounds:** $M_k \ge \max\big(16,\, 8 U_{k - 1} + 4,\, e^{\lambda_{k - 1} N_{k - 1}}\big)$ (for $k \ge 4$, with $M_3 \ge 16$), $2 r_k \le \min\big(M_k^{-2},\, e^{-3\Lambda N_k^2}\big)$ (since $N_k^{5/2} \gg \Lambda N_k^2$), and $c_k^2 \le \log(2 U_k) \le \big(1 + \frac{1}{k}\big)\kappa_k \lambda_k N_k^2$ (both feasible for fixed stage parameters $(p_k, \kappa_k, \lambda_k)$ since $\log(2 U_k) = \kappa_k \lambda_k N_k^2 + O_k(N_k \log N_k)$).

   **Justification of $+2 r_k$ without an $A_{k - 1}$ factor:** By induction on $j = 3, \dots, k - 1$, $|\widehat{F_j}(0) - \widehat{F_{j - 1}}(0)| \le 4^{-j}$ implies $\widehat{F_{k - 1}}(0) \le 1 + \sum_{j = 3}^{k - 1} 4^{-j} < \frac{49}{48} < 2$. Because $F_{k - 1}(x) \ge 0$ everywhere on $\mathbb{T}$, $\|\widehat{F_{k - 1}}\|_{\ell^\infty} = \widehat{F_{k - 1}}(0) < 2$, so Young's $\ell^\infty$–$\ell^1$ convolution inequality gives $\|\widehat{F_{k - 1}} * E_k\|_{\ell^\infty} \le \|\widehat{F_{k - 1}}\|_{\ell^\infty} \|E_k\|_{\ell^1} \le 2 r_k$, while $\|\widehat{F_{k - 1}} * P_k\|_{\ell^\infty} \le A_{k - 1} \frac{Q_k}{M_k}$. Thus $\|\widehat{F_k} - \widehat{F_{k - 1}}\|_{\ell^\infty} \le 4^{-k}$, so $(F_k\,dx)_{k \ge 2}$ converges weak-$*$ to a positive Borel measure $\nu_0$ of total mass $\nu_0(\mathbb{T}) = \widehat{\nu_0}(0) \in [1 - \frac{1}{48}, 1 + \frac{1}{48}] = [\frac{47}{48}, \frac{49}{48}] \subset [\frac{2}{3}, \frac{4}{3}]$, and $\mu := \nu_0 / \nu_0(\mathbb{T})$ is a Borel probability measure on $\mathbb{T}$.

   With Condition (7), the bands $[\frac{1}{4} M_k, 2 U_k)$ and $[2 U_k, \frac{1}{4} M_{k + 1})$ partition $[\frac{1}{4} M_3, \infty)$:
   - For $|\xi| < \frac{1}{4} M_k$, every $f \in \mathrm{supp}(P_k)$ has $|\xi - f| \ge \frac{1}{2} M_k - \frac{1}{4} M_k = \frac{1}{4} M_k$, so $|\widehat{F_k}(\xi) - \widehat{F_{k - 1}}(\xi)| \le \frac{Q_k}{M_k}\rho_{k - 1}(\frac{1}{4} M_k) + 2 r_k \le \frac{2}{M_k^2}$, summing over $j \ge k + 1$ (since $M_{j + 1} > 8 U_j > 2 M_j$) to $|\widehat{\nu_0}(\xi) - \widehat{F_k}(\xi)| \le \frac{4}{M_{k + 1}^2}$.
   - On $[\frac{1}{4} M_k, 2 U_k)$, Condition (7) ensures $\frac{4}{M_{k + 1}^2} \le 4 e^{-\lambda_k N_k(1 - 1/k)}$ and $\log(2 U_k) \le (1 + \frac{1}{k})\kappa_k \lambda_k N_k^2$, giving $|\widehat{\nu_0}(\xi)| \le 6 e^{-\lambda_k N_k(1 - 1/k)} \le 6 \exp(-a_k c_k \sqrt{\log |\xi|})$ with $a_k = \frac{k - 1}{k + 1} \ge \frac{1}{2}$ (since $\frac{1 - 1/k}{\sqrt{1 + 1/k}} \ge \frac{1 - 1/k}{1 + 1/k} = a_k$).
   - On $[2 U_k, \frac{1}{4} M_{k + 1})$, twice integrating by parts gives $|\widehat{F_k}(\xi)| \le \frac{\|F_k''\|_\infty}{4\pi^2 |\xi|^2} < \frac{1}{|\xi|}$ for $|\xi| > e^{3\Lambda N_k^2}$, while Conditions (4)–(5) and $2 r_k \le e^{-3\Lambda N_k^2}$ give $|\widehat{F_k}(\xi)| \le \frac{3}{|\xi|}$ for $2 U_k \le |\xi| \le e^{3\Lambda N_k^2}$; adding $\frac{4}{M_{k + 1}^2} < \frac{1}{|\xi|}$ and using $\sqrt{\log |\xi|} \ge \sqrt{\log(2 U_k)} \ge c_k > a_k c_k$ (Condition 7) gives $|\widehat{\nu_0}(\xi)| \le \frac{4}{|\xi|} \le 4 \exp(-a_k c_k \sqrt{\log |\xi|})$.
   - Globally across $k \ge 3$, $\lambda_k \ge N_k^{-1/24}$, $\kappa_k < 1$, and $\log |\xi| \ge \log(\frac{1}{4} M_k) \ge \frac{1}{2} N_k^{23/24}$ give $N_k \le (2\log |\xi|)^{24/23}$ and hence $a_k c_k \sqrt{\log |\xi|} \ge \frac{1}{2} N_k^{-1/48}\sqrt{\log |\xi|} \ge 2^{-47/46} (\log |\xi|)^{11/23}$ ($\frac{11}{23} \approx 0.47826 > 0.47$). Retaining the positive inside coefficient $2^{-47/46} > 0$ yields $|\widehat{\mu}(\xi)| \le C' \exp\big({-}2^{-47/46}(\log |\xi|)^{11/23}\big) \le C'' \exp\big({-}(\log |\xi|)^{0.47}\big)$ for all $|\xi| \ge 2$, proving $\mu$-a.s. absolute normality by `GF-675` Theorem 1.5 and atomlessness from $\widehat{\mu}(\xi) \to 0$.

### 2.4 Audit of Choice `(F)` (and Refutation of Unrestricted Singularity), Tail-Regularized Repair of Choice `(Z)`, and Upper-Rate Separation

**Theorem 2.2 (Audit of `A0` Choice `(F)`, singularity for $\lambda < I(\varepsilon_0)$, and exact small-$c$ asymptotic).** *Fix $\varepsilon_0 \in (0, 1)$. For every $p \in (0, \frac{1 - \varepsilon_0}{2})$, $\kappa \in (\varepsilon_0 + p, 1)$, and $\lambda > 0$, the repaired §2.3 construction with constant stage parameters $(p_k, \kappa_k, \lambda_k) = (p, \kappa, \lambda)$ produces an atomless Borel probability measure $\mu$ ($\mu$-a.s. absolutely normal) such that $\mu \in \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$ for **every** $c < \sqrt{\lambda / \kappa}$, **every** $x \in \mathrm{supp}(\mu)$ satisfies $\underline{\rho}_R(x, \varepsilon_0) \le \lambda$ across **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$, and $\mu$-a.e. $x$ simultaneously satisfies $\overline{\rho}_R(x, \varepsilon) \ge I(\varepsilon)$ across all real $\varepsilon \in (0, 1)$ and all four ranges. Moreover, **whenever $\lambda < I(\varepsilon_0)$**, $\mu$ is mutually singular with respect to Lebesgue measure ($\mu \perp \mathrm{Leb}$). Consequently:*
1. *For every $c > 0$, every $\varepsilon \in (0, 1)$, and every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$, $\lambda_{-, R}(c, \varepsilon) \le \min\big(c^2 \varepsilon, I(\varepsilon)\big)$.*
2. *For every $\varepsilon \in (0, 1)$ and every $c < \sqrt{I(\varepsilon) / \varepsilon}$, there exists a singular $\mu$-a.s. absolutely normal measure $\mu \in \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$ ($\mu \perp \mathrm{Leb}$) failing the Lebesgue lower law across all four ranges, so $c_{\mathrm{sat}, R}^-(\varepsilon) \ge \sqrt{I(\varepsilon) / \varepsilon}$.*
3. *Combining (1) with Theorem 2.1(3) establishes the exact small-$c$ asymptotic across **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ and every $\varepsilon \in (0, 1)$:*
   ```math
   \lim_{c \downarrow 0} \frac{\lambda_{-, R}(c, \varepsilon)}{c^2} = \varepsilon.
   ```

*Proof.* Because $[\frac{p}{4}, \frac{3p}{4}] \subset (0, \frac{3}{8})$ is compact and bounded away from $0 \sim 1$, $E_k := \bigcup_{\beta = M_k}^{2 M_k - 1} \bigcap_{i = 1}^{m_k} \{x \in \mathbb{T} : \{\beta^i x\} \in [\frac{p}{4}, \frac{3p}{4}]\}$ is closed in $\mathbb{T}$, and $G_k \equiv 0$ on the open complement $U_k^{\mathrm{open}} := \mathbb{T} \setminus E_k$. Hence $F_n \equiv 0$ on $U_k^{\mathrm{open}}$ for all $n \ge k$, and Portmanteau's theorem gives $\nu_0(U_k^{\mathrm{open}}) \le \liminf_{n \to \infty} \int_{U_k^{\mathrm{open}}} F_n\,dx = 0$, so $\mathrm{supp}(\mu) \subseteq \bigcap_{k = 3}^\infty E_k$. For every $x \in \mathrm{supp}(\mu)$ and $k \ge 3$, some $\beta_k \in [M_k, 2 M_k)$ places all $m_k = \lceil \kappa N_k \rceil \le N_k - 1$ samples $\{\beta_k^i x\}$ ($1 \le i \le m_k$) in $[\frac{p}{4}, \frac{3p}{4}] \subset [0, p)$, giving strict star failure $D_{N_k}^\star(x; \beta_k) \ge \frac{m_k}{N_k} - p \ge \kappa - p > \varepsilon_0$, hence $1 \le P_x(N_k, \varepsilon_0) \le R_x(N_k, \varepsilon_0) \le B_{\mathrm{star}, x}(N_k, \varepsilon_0) < 2 M_k$ and $\underline{\rho}_R(x, \varepsilon_0) \le \lambda$. When $\lambda < I(\varepsilon_0)$, $\mathrm{supp}(\mu) \subseteq \{x : \underline{\rho}_R(x, \varepsilon_0) \le \lambda < I(\varepsilon_0)\}$ is disjoint from the Lebesgue-full set $\{x : \underline{\rho}_R(x, \varepsilon_0) = I(\varepsilon_0)\}$ (`GF-663`), proving $\mu \perp \mathrm{Leb}$. Since $\nu_0(\mathbb{T}) \ge \frac{47}{48}$ and $a_k = \frac{k - 1}{k + 1} \to 1$, $|\widehat{\mu}(\xi)| \le 6 \cdot \frac{48}{47} \exp(-a_k \sqrt{\lambda / \kappa}\,\sqrt{\log |\xi|}) < 7 \exp(-a_k \sqrt{\lambda / \kappa}\,\sqrt{\log |\xi|}) \le \exp(-c\sqrt{\log |\xi|})$ eventually for every $c < \sqrt{\lambda / \kappa}$, so $\mu \in \mathcal{M}_c^{\mathrm{ev}} \subseteq \mathcal{M}_c^{\mathrm{O}}$. For (1) and (2), when $c^2 \varepsilon < I(\varepsilon)$ let $p \downarrow 0$, $\kappa \downarrow \varepsilon$, and $\lambda \in (c^2 \kappa, I(\varepsilon))$ decrease to $c^2 \varepsilon$ (giving $\mu \perp \mathrm{Leb}$ in (2) and $\lambda_{-, R}(c, \varepsilon) \le c^2 \varepsilon$); when $c^2 \varepsilon \ge I(\varepsilon)$, use $\mathrm{Leb} \in \mathcal{M}_c^{\mathrm{glob}} \subseteq \mathcal{M}_c^{\mathrm{O}}$ directly to obtain $\lambda_{-, R}(c, \varepsilon) \le I(\varepsilon)$. The simultaneous upper-rate bound $\overline{\rho}_R(x, \varepsilon) \ge I(\varepsilon)$ is proved identically for `(F)` and `(Z)` at the end of Theorem 2.4 below. $\square$

**Proposition 2.2a (Counterexample to unrestricted singularity when $\lambda > \kappa \log L_\varphi$).** *`A0:205`'s restriction $\lambda < I(\varepsilon_0)$ for singularity in Choice `(F)` cannot be dropped to arbitrary $\lambda > 0$. Fix any admissible $p \in (0, \frac{1 - \varepsilon_0}{2})$ and $\kappa \in (\varepsilon_0 + p, 1)$, and choose $\lambda > \kappa \log L_\varphi$ (for example $\varepsilon_0 = p = \frac{1}{8}$, $\kappa = \frac{1}{2}$, $\lambda = 10$, where §2.3(1) gives $L_\varphi \le 1 + \frac{32\pi e^2}{3} < 250$ and $\kappa \log L_\varphi < 3 < 10$, certified in [`verify.py`](verify.py)). Then in §2.3, summing absolute tuple weights before averaging gives $\|P_k\|_{\ell^1(\mathbb{Z})} \le L_\varphi^{m_k}$, so Parseval's identity and $\|P_k\|_{\ell^\infty} \le \frac{Q_k}{M_k}$ yield*

```math
\|G_k - 1\|_{L^2(\mathbb{T})} \le \sqrt{\frac{Q_k}{M_k}\, L_\varphi^{m_k}} + r_k,
\qquad
\|F_k - F_{k - 1}\|_{L^2(\mathbb{T})} \le \|F_{k - 1}\|_{L^\infty(\mathbb{T})}\, \|G_k - 1\|_{L^2(\mathbb{T})} \le e^{N_k^{1/6}}\|G_k - 1\|_{L^2(\mathbb{T})}.
```

*Because $Q_k = 10 m_k N_k^{12} = O(N_k^{13})$, $M_k \ge e^{\lambda N_k}$, $m_k \le \kappa N_k + 1$, and $\lambda > \kappa \log L_\varphi$, the right-hand side decays **exponentially** in $N_k$. Condition (7) forces at least geometric growth of $N_k$, making $\sum_{k = 3}^\infty \|F_k - F_{k - 1}\|_{L^2(\mathbb{T})} < \infty$. Hence $(F_k)_{k \ge 2}$ converges in $L^2(\mathbb{T})$ to a nonnegative density $F_\infty \in L^2(\mathbb{T})$ of integral $\nu_0(\mathbb{T}) \in [\frac{47}{48}, \frac{49}{48}] > 0$, so $\mu = \frac{F_\infty(x)}{\nu_0(\mathbb{T})}\,dx \ll \mathrm{Leb}$ is **absolutely continuous** with an $L^2$ density of unit mass (not singular).* $\square$

We now repair `A0:189`'s unproved step *"(enlarge $\psi$)"* in Choice `(Z)` on an explicit bounded tail $[H_0, \infty)$. *(Why a tail onset $H_0 = e^{s_0^2} \ge e$ is mandatory:* A finite-valued function $\psi : [e, \infty) \to [0, \infty)$ with $\lim_{H \to \infty} \psi(H) = 0$ can have an unbounded spike near $e$, such as $\psi(H) := \frac{1}{H - e}$ on $e < H < e + 1$ and $0$ at $e$ and on $[e + 1, \infty)$; then $\sup_{H \ge e} \psi(H) = +\infty$, so **no** finite nonincreasing majorant of $\psi$ exists on all of $[e, \infty)$, and starting a running supremum at $s = 1$ makes every value $+\infty$. Starting at $s_0 \ge 1$ where $\psi(e^{u^2}) \le 1$ for all $u \ge s_0$ resolves both initial poles and arbitrarily late spikes.)*

**Lemma 2.3 (Explicit tail bi-monotone envelope regularization for arbitrary $\psi(H) \to 0$).** *Let $\psi : [e, \infty) \to [0, \infty)$ be any finite-valued function satisfying $\lim_{H \to \infty} \psi(H) = 0$. Choose $s_0 \ge 1$ such that $\psi(e^{u^2}) \le 1$ for all $u \ge s_0$, set $H_0 := e^{s_0^2} \ge e$, put $g_0(s) := \sup_{u \ge s} \psi(e^{u^2}) \in [0, 1]$ and $h(s) := \max\big(g_0(s), s^{-1/2}\big) \in (0, 1]$ for $s \ge s_0$, and define on $[H_0, \infty)$ ($s := \sqrt{\log H} \ge s_0$):*

```math
\widetilde{\psi}(H) := \widetilde{g}\big(\sqrt{\log H}\big),
\qquad
\widetilde{g}(s) := \frac{1}{s} \sup_{s_0 \le u \le s} u\, h(u) \qquad (s \ge s_0).
```

*Then simultaneously on $[H_0, \infty)$: (i) $0 < \max\big(\psi(H), (\log H)^{-1/4}\big) \le \widetilde{\psi}(H) \le 1 < \infty$ for all $H \ge H_0$; (ii) $H \mapsto \widetilde{\psi}(H)$ is **nonincreasing** on $[H_0, \infty)$; (iii) $H \mapsto \widetilde{\psi}(H)\sqrt{\log H}$ is **nondecreasing** on $[H_0, \infty)$; and (iv) $\lim_{H \to \infty} \widetilde{\psi}(H) = 0$.*

*Proof.* For $s \ge s_0$, $0 < h(u) \le 1$ on $[s_0, s]$ gives $\widetilde{g}(s) \le 1 < \infty$, while taking $u = s \in [s_0, s]$ gives $\widetilde{g}(s) \ge h(s) = \max(g_0(s), s^{-1/2}) \ge \max(\psi(e^{s^2}), s^{-1/2})$, proving (i). Next, $s \widetilde{g}(s) = \sup_{s_0 \le u \le s} u h(u)$ has an increasing domain $[s_0, s]$, proving (iii). Since $g_0$ and $u^{-1/2}$ are finite and nonincreasing on $[s_0, \infty)$ with limit $0$, $h$ is nonincreasing on $[s_0, \infty)$ with $\lim_{u \to \infty} h(u) = 0$. For $s_0 \le s_1 < s_2$, splitting $[s_0, s_2] = [s_0, s_1] \cup [s_1, s_2]$ bounds $\frac{u}{s_2} h(u) = \frac{s_1}{s_2} \cdot \frac{u}{s_1} h(u) \le \frac{s_1}{s_2} \widetilde{g}(s_1) < \widetilde{g}(s_1)$ on $[s_0, s_1]$ and $\frac{u}{s_2} h(u) \le 1 \cdot h(s_1) \le \widetilde{g}(s_1)$ on $[s_1, s_2]$, so $\widetilde{g}(s_2) \le \widetilde{g}(s_1)$, proving (ii). Finally, for any fixed $U \ge s_0$ and every $s \ge U$, splitting $[s_0, s] = [s_0, U] \cup [U, s]$ gives $\widetilde{g}(s) \le \max\big(\frac{U h(s_0)}{s},\, h(U)\big)$; letting $s \to \infty$ at fixed $U$ gives $\limsup_{s \to \infty} \widetilde{g}(s) \le h(U)$ (since $h(s_0) \le 1$), and sending $U \to \infty$ yields $\lim_{s \to \infty} \widetilde{g}(s) = 0$, proving (iv). $\square$

**Theorem 2.4 (Audit of `A0` Choice `(Z)` — simultaneous zero lower rate for all $\varepsilon \in (0, 1)$ under arbitrary subcritical gauges — and `A0` Theorem D for both `(F)` and `(Z)`).** *Let $\psi : [e, \infty) \to [0, \infty)$ be any finite-valued function satisfying $\lim_{H \to \infty} \psi(H) = 0$, and let $\widetilde{\psi} : [H_0, \infty) \to (0, 1]$ ($H_0 = e^{s_0^2}$) be its tail regularization from Lemma 2.3. In §2.3 set $(p_k, \kappa_k, \lambda_k) := (\frac{1}{2k}, 1 - \frac{1}{k}, \frac{1}{k})$ for $k \ge 3$ ($c_k = (k - 1)^{-1/2}$), require **$\frac{1}{4} M_3 \ge H_0 = e^{s_0^2}$** at $k = 3$, and at every stage $k \ge 3$ require $\widetilde{\psi}(\frac{1}{4} M_k) \le \frac{1}{2} c_k$ (both feasible since $H_0 < \infty$ is fixed and $\lim_{H \to \infty} \widetilde{\psi}(H) = 0$). Then $\mu$ is an atomless singular probability measure ($\mu \perp \mathrm{Leb}$) with $T_\mu(H) = O\big(\exp(-\psi(H)\sqrt{\log H})\big)$ as $H \to \infty$ such that on a **single** Borel set $\Omega \subseteq [0, 1)$ of $\mu$-measure $1$, every $x \in \Omega$ is **normal in every integer base $b \ge 2$** and simultaneously satisfies for **every** real $\varepsilon \in (0, 1)$ and **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*

```math
\liminf_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} = 0 < I(\varepsilon) \le \limsup_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N}.
```

*Proof.* For any $H \ge \frac{1}{4} M_3 \ge H_0$ and any integer $\xi$ with $|\xi| \ge H \ge H_0$, let $k \ge 3$ satisfy $\frac{1}{4} M_k \le |\xi| < \frac{1}{4} M_{k + 1}$. Since $k \ge 3 \implies a_k = \frac{k - 1}{k + 1} \ge \frac{1}{2}$ and $\widetilde{\psi}$ is nonincreasing on $[H_0, \infty)$ (Lemma 2.3(ii)), $a_k c_k \ge \frac{1}{2} c_k \ge \widetilde{\psi}(\frac{1}{4} M_k) \ge \widetilde{\psi}(|\xi|)$. Because $t \mapsto \widetilde{\psi}(t)\sqrt{\log t}$ is nondecreasing on $[H_0, \infty)$ (Lemma 2.3(iii)) and $|\xi| \ge H \ge H_0$, we obtain

```math
\big|\widehat{\mu}(\xi)\big| \le \frac{48}{47} \cdot 6 \exp\big({-}a_k c_k \sqrt{\log |\xi|}\big)
\le 7 \exp\big({-}\widetilde{\psi}(|\xi|)\sqrt{\log |\xi|}\big)
\le 7 \exp\big({-}\widetilde{\psi}(H)\sqrt{\log H}\big)
\le 7 \exp\big({-}\psi(H)\sqrt{\log H}\big),
```

proving $T_\mu(H) \le 7 \exp(-\psi(H)\sqrt{\log H})$ for all $H \ge \frac{1}{4} M_3$ and hence $T_\mu(H) = O(\exp(-\psi(H)\sqrt{\log H}))$. On the single deterministic closed set $\mathrm{supp}(\mu) \subseteq \bigcap_{k = 3}^\infty E_k$ ($\mu(\mathrm{supp}(\mu)) = 1$, requiring no uncountable intersection), for **every** $\varepsilon \in (0, 1)$ simultaneously, once $k > \frac{3}{2(1 - \varepsilon)}$ we have $\kappa_k - p_k = 1 - \frac{3}{2k} > \varepsilon$, so $1 \le R_x(N_k, \varepsilon) < 2 M_k = 2\lceil e^{N_k / k} \rceil$ and $0 \le N_k^{-1}\log R_x(N_k, \varepsilon) < \frac{1}{k} + \frac{\log 4}{N_k} \to 0$ (separating $\mathrm{supp}(\mu)$ from the Lebesgue law at any single tolerance and proving $\mu \perp \mathrm{Leb}$).

Finally, we verify `A0` §5 Theorem D ($\overline{\rho}_P(x, \varepsilon) \ge I(\varepsilon)$ $\mu$-a.e. simultaneously across all $\varepsilon \in (0, 1)$) by the **same** argument for **both** Choice `(F)` (Theorem 2.2) and Choice `(Z)`:
- Fix rational $(\varepsilon, \lambda') \in (\mathbb{Q} \cap (0, 1))^2$ with $0 < \lambda' < I(\varepsilon)$, and set $N_* := \lceil N_{k + 1}^{1/3} \rceil$. Choose a fresh grid ($g$ large, taper $\eta > 0$ small) with **zero** initial cut ($t = 0$, $\kappa' = 0$, as in `A0:215`; a positive cut would give $n I(d)$ in place of $M I(d)$) so that $d := \varepsilon - 2\eta - \frac{2}{g}$ satisfies $I(d) > \lambda'$, and let $K$ be its Fejér degree. Finitely many small bases $2 \le b \le K$ pass $D_M(x; b) \le \varepsilon$ eventually on $\Omega_{\mathrm{norm}}$ by absolute normality.
- *Range 1 ($N_* \le M \le N_*^{5/4}$, $K < b \le \lfloor e^{\lambda' N_*} \rfloor$):* The §2.2 Chernoff product (with $t = 0$ and length $M$) has log degree $\le \log K + M \log b = O(N_*^{9/4}) = o(N_{k + 1}^{23/24}) \le \log(\frac{1}{4} M_{k + 1})$ for large $k$. By low-frequency stabilization `(S)` ($|\widehat{\nu_0}(\xi) - \widehat{F_k}(\xi)| \le 4 M_{k + 1}^{-2}$) and $\|F_k\|_\infty \le A_k \le e^{N_{k + 1}^{1/6}} \le e^{\sqrt{N_*}}$ (Condition 6), summing over $K < b \le e^{\lambda' N_*}$ and $N_* \le M \le N_*^{5/4}$ pays $O\big(e^{\sqrt{N_*} - (I(d) - \lambda')N_*}\big)$ from the Lebesgue term and $O\big(N_*^{5/4} e^{(\lambda' + C_1) N_*^{5/4}} M_{k + 1}^{-2}\big)$ from `(S)`.
- *Range 2 ($M > N_*^{5/4}$, $2 \le b \le \lfloor e^{\lambda' N_*} \rfloor$):* Apply Theorem 2.1(1) `(K)` at $\kappa' = \frac{\varepsilon}{2}$ and $m = \lceil 3\log(b M) \rceil$ ($\ell = 1$, valid for large $k$ since $\log b = O(M^{4/5}) \implies \frac{A m}{n} \to 0 \le e^{-1}$). The first term of `(K)` is $\le (b M)^{-3}$; for the second, $B^{2m} \le B^2(b M)^{6\log B}$ while $T_\mu(b^t) \le C'' \exp(-(\frac{\varepsilon}{2} M \log b)^{0.47})$ with $(M \log b)^{0.47} / \log b \gg M^{0.046}$ (as $\log b = O(M^{4/5})$) and $(M \log b)^{0.47} \gg \log M$, making $B^{2m} T_\mu(b^t) = O((b M)^{-3})$ and summing over $b \ge 2$ and $M > N_*^{5/4}$ to $O(N_*^{-5/2})$.
- Because Condition (7) ($M_{k + 1} > 8 U_k$) forces at least geometric growth of $N_k$ (and hence of $N_*$) in both `(F)` and `(Z)`, both range sums converge over $k \ge 3$. Intersecting $\Omega_{\mathrm{norm}} \cap \mathrm{supp}(\mu)$ with these countable rational-$(\varepsilon, \lambda')$ full-measure events and using continuity of $I$ proves $\overline{\rho}_P(x, \varepsilon) \ge I(\varepsilon)$ across all real $\varepsilon \in (0, 1)$ and all four ranges (while neither `(F)` nor `(Z)` gains a matching upper bound $\overline{\rho}_R \le I(\varepsilon)$ from this argument). $\square$

---

## 3. Independent Finite-Degree Trigonometric Bump Construction Starting at Index $1$ (§D.3)

### 3.1 Overcoming Trigonometric Leakage Without Infinite Fourier Tails or Renormalization

Remark §7.5 of `A0-boundary-blind.md` abandoned finite-degree trigonometric polynomials on the ground that *"Trigonometric-polynomial bumps leak outside the interval, so the bad event is no longer exact on the support."* While finite-degree bumps indeed cannot force deterministic support inclusion inside $[0, p)$, pairing a **strictly positive normalized finite-degree Fejér bump** $B(t) > 0$ ($\widehat{B}(0) = 1$, degree $d$) on positions $I_j := \{1, 2, \dots, m_j\}$ ($m_j = \lceil \kappa N_j \rceil$, first occupied power $1$) with a **finite-degree trigonometric minorant** $\psi(t) \le \mathbf{1}_{[0, p)}(t) + \eta_0$ (degree $d_0$) and `GF-675`'s **exact multi-stage tilted-variance + continuous-penalty** method completely eliminates infinite Fourier tails ($E_k \equiv 0$), preserves exact unit mass ($\widehat{P_j}(0) = \widehat{Q_m}(0) = 1$, zero renormalization), stabilizes low frequencies in finitely many stages ($\widehat{\mu}(h) = 0$ identically for $1 \le |h| < \frac{1}{2} H_1$), and recovers the **entire** optimal range $c < \sqrt{I(\varepsilon) / \varepsilon}$ in the **global unit-prefactor class** $\mathcal{M}_c^{\mathrm{glob}}$.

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

**Lemma 3.1 (Support enclosure, degree-$d$ frequency spreading, and early-stage separation when first power is $1$).** *Assume $H_j \ge 4 d_0 + 2 d + 2$ ($j \ge 1$).*
1. **Support enclosure $[H_j, D_j)$ and single-stage tilted moments:** *Put $d_{\mathrm{tot}} := 2 d_0 + d$, so $b \ge H_j \ge 2 d_{\mathrm{tot}} + 2 > 2 d + 1$. For every $b \in [H_j, 2 H_j)$, the signed-digit map $[-d_{\mathrm{tot}}, d_{\mathrm{tot}}]^{I_j} \ni h \mapsto \sum_{i = 1}^{m_j} h_i b^i \in \mathbb{Z}$ is injective, yielding $\widehat{P_{j, b}}(0) = \widehat{P_j}(0) = 1$, $\int_0^1 A_{j, b}(x) P_{j, b}(x)\,dx = \mu_*$, $\int_0^1 (A_{j, b}(x) - \mu_*)^2 P_{j, b}(x)\,dx = \frac{\sigma_*^2}{m_j}$, and the nonzero support bounds for $P_{j, b}$ and $R_{j, b}(x) := (A_{j, b}(x) - \mu_*)^2 P_{j, b}(x)$:*
   ```math
   \mathrm{supp}\big(\widehat{P_{j, b}}\big) \setminus \{0\},\ \mathrm{supp}\big(\widehat{R_{j, b}}\big) \setminus \{0\}
   \subseteq \big\{\xi \in \mathbb{Z} : H_j \le |\xi| < D_j\big\}
   ```
   *(for instance, if $B(t) = 1 + \frac{1}{2}\cos(4\pi t)$ the minimum nonzero frequency is $2 H_j \ge H_j$, while the maximum of $\widehat{P_j}$ is at most $\frac{d}{2 H_j - 2} D_j = o(D_j)$ for fixed $d$).*
2. **Degree-$d$ frequency-spreading bound:** *For every $\xi \in \mathbb{Z} \setminus \{0\}$,*
   ```math
   \big|\widehat{P_j}(\xi)\big| \le \frac{2 d^2 m_j}{H_j}.
   ```
   *(Necessity of summing over $a \in \{1, \dots, d\}$ when $d \ge 2$:* Unlike degree $d = 1$ in `GF-675` Theorem 1.3(2) where at most $2$ bases in $[H_j, 2 H_j)$ can hit $\xi$ at a fixed top exponent $r$, at $d = 2, H_1 = 14, r = 2$ the frequency $\xi = 420 = 2 \cdot 14^2 + 2 \cdot 14 = 2 \cdot 15^2 - 2 \cdot 15 = 1 \cdot 20^2 + 1 \cdot 20 = 1 \cdot 21^2 - 1 \cdot 21$ is hit by **$4$ distinct bases** $\{14, 15, 20, 21\} \subset [14, 28)$ — two with top digit $a = 2$ and two with top digit $a = 1$, certified in [`verify.py`](verify.py).)*
3. **Early-stage spectral separation at first occupied power $1$ (quadratic vs. geometric stage spacing):** *Because the first occupied power in $I_j = \{1, \dots, m_j\}$ is $1$ (rather than $s_j = \frac{1}{16} N_j$ as in `GF-675`), for fixed $\deg(B) = d \ge 1$ ($\widehat{B}(d) \ne 0$) stage $j$'s minimum nonzero log-frequency is $\lambda N_j + O_d(1)$ (linear in $N_j$) whereas stage $(j - 1)$'s maximum nonzero log-frequency is $(\lambda \kappa + o(1)) N_{j - 1}^2$ (quadratic in $N_{j - 1}$). Consequently:*
   - *Geometric growth $N_j = C N_{j - 1}$ **fails the disjoint-shell separation condition** $H_j > 10(1 + \sum_{k < j} D_k)$ (and even log-support ordering) once $N_{j - 1}$ is large ($\lambda C N_{j - 1} \ll \lambda \kappa N_{j - 1}^2$; overlap of support enclosures alone does not prove an actual mode collision for every spacing, while [`verify.py`](verify.py) certifies actual mass and normalized-variance corruption at $H_2 = 28 < 1836$), and including index $i = 0$ fails for **every** spacing because $b^0 = 1$ leaves at least the highest bump harmonic $|\xi| = d$ shared undiluted across all bases (`verify.py` negative controls).*
   - *Imposing the recursive separation condition $H_j > 10\big(1 + \sum_{k < j} D_k\big)$ ($j \ge 1$, which forces $\lambda N_j \ge (\lambda \kappa + o(1)) N_{j - 1}^2$) simultaneously guarantees **exact disjoint-shell stabilization** ($\mathcal{S}_j := [\frac{1}{2} H_j, 2 D_j]$ pairwise disjoint, $\widehat{Q_M}(h) = \widehat{Q_{j - 1}}(h)$ for $|h| \le \frac{1}{2} H_j$ and all $M \ge j - 1$, unit mass $\widehat{Q_M}(0) = 1$, unique weak-$*$ limit $\mu$, and $\int_0^1 R_{j, b}(x)\prod_{1 \le k \le M, k \ne j} P_k(x)\,dx = \frac{\sigma_*^2}{m_j}$) **and** forces $\sum_{k < j} m_k = O(\kappa N_{j - 1}) = o(N_j)$, so $\|\widehat{Q_{j - 1}}\|_{\ell^1} \le \|\widehat{B}\|_{\ell^1}^{\sum_{k < j} m_k} = e^{o(N_j)}$ costs **zero** fixed fraction of $\lambda N_j$.*

*Proof.*
(1) Injectivity of $[-d_{\mathrm{tot}}, d_{\mathrm{tot}}]^{I_j} \ni h \mapsto \sum_{i = 1}^{m_j} h_i b^i$ follows from lowest-digit divisibility (`GF-675` Lemma 1.2(1)) since $b \ge 2 d_{\mathrm{tot}} + 2 > 2 d_{\mathrm{tot}} + 1$, giving the only constant term as the zero tuple and hence exact integrals $1$, $\mu_*$, and $\frac{\sigma_*^2}{m_j}$. For $h \in [-d_{\mathrm{tot}}, d_{\mathrm{tot}}]^{I_j} \setminus \{0\}$ with top nonzero index $r \in \{1, \dots, m_j\}$ ($1 \le |h_r| \le d_{\mathrm{tot}}$), if $r = 1$ then $|\xi| = |h_1| b \ge b \ge H_j$; if $r \ge 2$, then $|\xi| \ge b^r - d_{\mathrm{tot}} \frac{b^r - b}{b - 1} = \frac{(b - 1 - d_{\mathrm{tot}}) b^r + d_{\mathrm{tot}} b}{b - 1} > \frac{1}{2} b^2 > b \ge H_j$ because $b \ge 2 d_{\mathrm{tot}} + 2$. Upper bound: $|\xi| \le d_{\mathrm{tot}} \frac{(2 H_j - 1)^{m_j + 1} - (2 H_j - 1)}{2 H_j - 2} < D_j$ since $2 H_j - 2 \ge 4 d_{\mathrm{tot}} + 2 > d_{\mathrm{tot}}$.

(2) For $\xi \ne 0$ and $b \in [H_j, 2 H_j)$ with $\widehat{P_{j, b}}(\xi) \ne 0$, let $r \in \{1, \dots, m_j\}$ and $a = h_r \in [-d, d] \setminus \{0\}$ be the unique top index and top digit. Since $b - 1 \ge 4 d_0 + 2 d + 1 > 2 d$, $|\xi - a b^r| < \frac{d}{b - 1} b^r < \frac{1}{2}|a| b^r$, so $\mathrm{sgn}(a) = \mathrm{sgn}(\xi)$ ($d$ possible values of $a$). For fixed $(r, a)$, if $r = 1$ then $b = \xi / a$ ($1$ base); if $r \ge 2$ and $H_j \le b_1 < b_2 < 2 H_j$ share $(r, a)$, then $|a|(b_2 - b_1)(b_2^{r - 1} + b_1^{r - 1}) \le |a|(b_2^r - b_1^r) < d(\frac{b_2}{b_2 - 1} b_2^{r - 1} + \frac{b_1}{b_1 - 1} b_1^{r - 1}) \le \frac{6}{5} d (b_2^{r - 1} + b_1^{r - 1})$ (as $b_s \ge 8 \ge 6$), so $b_2 - b_1 \le \lfloor \frac{6}{5} d \rfloor < 2 d$, allowing at most $2 d$ bases per $(r, a)$. Since $|\widehat{P_{j, b}}(\xi)| \le 1$, averaging over $H_j$ bases gives $|\widehat{P_j}(\xi)| \le \frac{2 d^2 m_j}{H_j}$.

(3) With $H_j > 10(1 + \sum_{k < j} D_k)$, every frequency in $\mathrm{supp}(\widehat{Q_{j - 1}})$ has modulus $\le \sum_{k < j} D_k < \frac{1}{10} H_j$, and for $r > j$ every frequency of $Q_{j - 1} R_{j, b} \prod_{k = j + 1}^{r - 1} P_k$ has modulus $\le \sum_{k < r} D_k < \frac{1}{10} H_r$ (since $\mathrm{supp}(\widehat{R_{j, b}}) \subset (-D_j, D_j)$). Although shifted bumps $B$ have complex phased Fourier coefficients (so `GF-675`'s coefficient nonnegativity and exact norm formula $\|\widehat{P_k}\|_{\ell^1} = P_k(0)$ do not apply verbatim), the support, unit-mass, stabilization, matched-variance, and shell convolution estimates of `GF-675` Theorem 1.4(1)–(3) and Lemma 2.2 transfer directly **using absolute values and $\ell^1$ submultiplicativity** $\|\widehat{Q_{j - 1}}\|_{\ell^1(\mathbb{Z})} \le \prod_{k < j} \|\widehat{P_k}\|_{\ell^1(\mathbb{Z})} \le \|\widehat{B}\|_{\ell^1(\mathbb{Z})}^{\sum_{k < j} m_k}$, giving $|\widehat{\mu}(h)| \le \|\widehat{B}\|_{\ell^1}^{\sum_{k < j} m_k} \frac{2 d^2 m_j}{H_j} = e^{-\lambda N_j + o(N_j)}$ on $\mathcal{S}_j$ against $\log(2 D_j) = (\lambda \kappa + o(1)) N_j^2$. $\square$

### 3.3 Concrete Closed-Form Degree-$63$ Gain Over $\frac{5}{128\sqrt{2}}$ at $\varepsilon = \frac{1}{16}$ Before Optimizing

Before taking any asymptotic limit in $(p, d, \kappa, \lambda)$, we exhibit an explicit single-pair rational degree-$63$ construction at $\varepsilon = \frac{1}{16}$ with **zero leakage** ($\eta_0 = 0$) that beats `GF-675`'s $c = \frac{5}{128\sqrt{2}} \approx 0.02762$ by **more than a factor of $4$** globally on $\mathbb{Z} \setminus \{0\}$.

**Proposition 3.3 (Unoptimized zero-leakage degree-$63$ global counterexample with $c = \frac{1}{9} > 4 \cdot \frac{5}{128\sqrt{2}}$ at $\varepsilon = \frac{1}{16}$).** *Put $p := \frac{1}{8}$, $t_0 := \frac{1}{16}$, $d = d_0 := 63$, $\kappa := \frac{11}{32}$, and $\lambda := \frac{3}{512} < \frac{1}{128} < I(\frac{1}{16})$, and define on $\mathbb{T}$:*

```math
B_{63}(t) := \frac{63}{64} F_{63}\left(t - \frac{1}{16}\right) + \frac{1}{64} \ge \frac{1}{64} > 0,
\qquad
\psi_{63}(t) := \frac{F_{63}(t - 1/16) - 1}{63}.
```

*Then:*
1. **Zero-leakage pointwise minorant and exact rational moments:** *$\psi_{63}(t) \le \mathbf{1}_{[0, 1/8)}(t)$ holds pointwise for **every** $t \in [0, 1)$, $\|\widehat{B_{63}}\|_{\ell^1(\mathbb{Z})} = 1 + \frac{63^2}{64} = \frac{4033}{64} < 64$, and*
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
(1) For $t \in [0, \frac{1}{8})$, $F_{63}(t - \frac{1}{16}) \le F_{63}(0) = 64$ (attaining $1$ for $\psi_{63}$ at the peak $t = \frac{1}{16}$) gives $\psi_{63}(t) \le 1 = \mathbf{1}_{[0, 1/8)}(t)$. For $t \in [\frac{1}{8}, 1)$, $z := \|t - \frac{1}{16}\|_{\mathbb{T}} \in [\frac{1}{16}, \frac{1}{2}]$; by concavity $\sin(\pi z) \ge 2 z \ge \frac{1}{8}$ on $[\frac{1}{16}, \frac{1}{2}]$ (with strict inequality $\sin(\pi/16) > \frac{195}{1000} > \frac{1}{8}$ at the endpoint $z = \frac{1}{16}$), $0 \le F_{63}(z) = \frac{\sin^2(64\pi z)}{64\sin^2(\pi z)} < \frac{1}{64 \cdot (1/64)} = 1$, so $\psi_{63}(t) < 0 = \mathbf{1}_{[0, 1/8)}(t)$. Since $\widehat{\psi_{63}}(0) = 0$, Parseval's identity gives $\mu_* = \frac{63}{64}\cdot\frac{1}{63}(\int_0^1 F_{63}^2 - 1) = \frac{1}{64}\cdot 2\sum_{r = 1}^{63} (\frac{r}{64})^2 = \frac{63 \cdot 64 \cdot 127}{3 \cdot 64^3} = \frac{2667}{4096} > \frac{3}{5}$, and dual exact arithmetic in [`verify.py`](verify.py) certifies $\sigma_*^2 = \frac{361{,}724{,}203}{3{,}170{,}893{,}824}$.

(2) At $N_j \ge 32{,}768$, $H_j = \lceil e^{3 N_j / 512} \rceil \ge \lceil e^{192} \rceil > 380 = 4(63) + 2(63) + 2$, so Lemma 3.1 applies with $m_j = \frac{11}{32} N_j \in \mathbb{N}$. For $|h| \in \mathcal{S}_j$, $|\widehat{\mu}(h)| \le 64^{\sum_{k < j} m_k} \cdot \frac{2 \cdot 63^2 \cdot \frac{11}{32} N_j}{H_j} < 2729 N_j \exp(-\frac{31}{32}\lambda N_j)$, while $\log(2 H_j) < \lambda N_j + 1$ gives $\log |h| \le \log(2 D_j) < \frac{33}{16384} N_j^2 + \frac{179}{512} N_j + 2$. Dividing the desired exponent comparison $\frac{93}{16384} N - \log(2729 N) > \frac{1}{9}\sqrt{\frac{33}{16384} N^2 + \frac{179}{512} N + 2}$ by $N > 0$, the left-hand side $\frac{93}{16384} - \frac{\log(2729 N)}{N}$ strictly increases for $N \ge 32{,}768$ while the right-hand side $\frac{1}{9}\sqrt{\frac{33}{16384} + \frac{179}{512 N} + \frac{2}{N^2}}$ strictly decreases; at $N_1 = 32{,}768$, the unscaled left side exceeds $167$ and $167^2 \cdot 81 = 2{,}259{,}009 > 2{,}174{,}146 = \frac{33}{16384} N_1^2 + \frac{179}{512} N_1 + 2$ (certified in [`verify.py`](verify.py)), certifying all $N_j \ge 32{,}768$. Meanwhile $\widehat{\mu}(h) = 0$ for every **nonzero** $h \in \mathbb{Z} \setminus \{0\}$ with $|h| \notin \bigcup_{j \ge 1} \mathcal{S}_j$ (including $1 \le |h| < \frac{1}{2} H_1$), proving $\mu \in \mathcal{M}_{1/9}^{\mathrm{glob}}$. Finally, bounding the continuous penalty $F_j(x) := (\mu_* - \max_{H_j \le b < 2 H_j} A_{j, b}(x))_+^2 \le \frac{1}{H_j}\sum_{b = H_j}^{2 H_j - 1} (A_{j, b}(x) - \mu_*)^2$, opening the average before integrating against $Q_M\,dx$, and taking the weak-$*$ limit $M \to \infty$ at fixed $j$ gives $\mu\big(\{x : \max_{H_j \le b < 2 H_j} A_{j, b}(x) \le \frac{3}{5}\}\big) \le (\mu_* - \frac{3}{5})^{-2} \frac{\sigma_*^2}{m_j}$ (summable over $j$). Hence for $\mu$-a.e. $x$ and all large $j$, some $b_j(x) \in [H_j, 2 H_j)$ satisfies $A_{j, b_j(x)}(x) > \frac{3}{5}$, forcing $D_{N_j}^\star(x; b_j(x)) \ge \frac{m_j}{N_j} A_{j, b_j(x)}(x) - \frac{1}{8} > \frac{11}{32}\cdot\frac{3}{5} - \frac{1}{8} = \frac{13}{160} > \frac{1}{16}$ and $1 \le R_x(N_j, 1/16) < 2 H_j$. $\square$

### 3.4 General Flat-Top Finite-Degree Bump Reaching Every $c < \sqrt{I(\varepsilon) / \varepsilon}$

**Theorem 3.4 (Finite-degree global unit-prefactor counterexamples for all $\varepsilon \in (0, 1)$ and all $c < \sqrt{I(\varepsilon) / \varepsilon}$).** *Fix any $\varepsilon \in (0, 1)$ and any $c \in \big(0, \sqrt{I(\varepsilon) / \varepsilon}\big)$. Choose $\kappa \in \big(\varepsilon,\, \min(1, \frac{I(\varepsilon)}{c^2})\big)$ and then $\lambda \in (c^2 \kappa, I(\varepsilon))$ (both intervals nonempty since $c^2 \varepsilon < I(\varepsilon)$). Then there exist finite-degree trigonometric polynomials $(B, \psi)$ with $B > 0$ and $\widehat{B}(0) = 1$, and a quadratically separated sequence $(N_j)_{j \ge 1}$, such that $\mu = \lim_{M \to \infty} (\prod_{k = 1}^M P_k)\,dx$ is an atomless singular probability measure ($\mu \perp \mathrm{Leb}$, $\mu$-a.s. absolutely normal) belonging to the **global unit-prefactor class** $\mathcal{M}_c^{\mathrm{glob}}$ ($|\widehat{\mu}(h)| \le e^{-c\sqrt{\log |h|}}$ for all $h \in \mathbb{Z} \setminus \{0\}$) and satisfying for $\mu$-a.e. $x \in [0, 1)$ and **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*

```math
\liminf_{N \to \infty} \frac{\log R_x(N, \varepsilon)}{N} \le \lambda < I(\varepsilon).
```

*In particular, at $\varepsilon = \frac{1}{16}$, $c_{\mathrm{sat}, R}^-(1/16) \ge 4\sqrt{I(1/16)} > \frac{1}{2\sqrt{2}} = \frac{64}{5} \cdot \frac{5}{128\sqrt{2}} = 12.8 \cdot c_{\mathrm{GF\text{-}675}}$.*

*Proof.* Put $\Delta := \kappa - \varepsilon > 0$, choose arc width $p \in (0, \min(\frac{1}{2}, \frac{\Delta}{2}))$ (so $\kappa - p \ge \varepsilon + \frac{\Delta}{2}$), and set $\eta_0 := \frac{\Delta}{16} \in (0, \frac{1}{16})$. Let $g_{\mathrm{in}} \in C(\mathbb{T})$ be the inner trapezoid supported on $[\frac{p}{8}, \frac{7p}{8}] \subset [0, p)$, equal to $1$ on $[\frac{p}{4}, \frac{3p}{4}]$ and linear on $[\frac{p}{8}, \frac{p}{4}]$ and $[\frac{3p}{4}, \frac{7p}{8}]$. Choose degree $d = d_0 := \lceil \frac{4}{p \eta_0} \rceil$, and define $\psi := g_{\mathrm{in}} * F_{d_0}$ and $B(t) := (1 - \eta_0) F_d(t - \frac{p}{2}) + \eta_0 \ge \eta_0 > 0$. Because $\int_{|z| \ge p/8} F_d(z)\,dz < \frac{4}{(d + 1) p} \le \eta_0$, we have:
- $0 \le \psi(t) \le \mathbf{1}_{[0, p)}(t) + \eta_0$ for all $t \in [0, 1)$, and $\psi(t) \ge 1 - \eta_0$ on $[\frac{3p}{8}, \frac{5p}{8}]$ ($\|t - \frac{p}{2}\|_{\mathbb{T}} \le \frac{p}{8}$);
- $\mu_* = \int_0^1 \psi(t) B(t)\,dt \ge (1 - \eta_0)^2 \int_{|z| \le p/8} F_d(z)\,dz > (1 - \eta_0)^3 > 1 - 3\eta_0$, and $\sigma_*^2 \le 1$.

Because $c < \sqrt{\lambda / \kappa}$, **first** fix $\theta \in (0, \frac{1}{4})$ small enough that $\frac{1 - 2\theta}{1 + \theta}\sqrt{\frac{\lambda}{\kappa}} \ge c$. **Only after fixing $(d, d_0, \kappa, \lambda, \theta)$**, choose $(N_j)_{j \ge 1}$ recursively so that for **every** $j \ge 1$: $N_j \ge \max(2^j, \frac{2}{1 - \kappa})$, $H_j \ge 4 d_0 + 2 d + 2$, $\log(2 d^2 m_j) \le \theta \lambda N_j$, $\log(2 D_j) \le (1 + \theta)^2 \lambda \kappa N_j^2$, $H_j > 10(1 + \sum_{k < j} D_k)$, and $(\log \|\widehat{B}\|_{\ell^1})\sum_{k < j} m_k \le \theta \lambda N_j$. By Lemma 3.1, on every shell $\mathcal{S}_j$,

```math
\big|\widehat{\mu}(h)\big|
\le \exp\Big({-}(1 - 2\theta)\lambda N_j\Big)
\le \exp\left({-}\frac{1 - 2\theta}{1 + \theta}\sqrt{\frac{\lambda}{\kappa}}\,\sqrt{\log |h|}\right)
\le \exp\big({-}c\sqrt{\log |h|}\big),
```

while $\widehat{\mu}(h) = 0$ for every **nonzero** $h \in \mathbb{Z} \setminus \{0\}$ with $|h| \notin \bigcup_{j \ge 1} \mathcal{S}_j$, so $\mu \in \mathcal{M}_c^{\mathrm{glob}}$. By the continuous penalty $F_j(x) = (\mu_* - \max_{H_j \le b < 2 H_j} A_{j, b}(x))_+^2$, $\mu(\{x : \max_b A_{j, b}(x) \le \mu_* - \eta_0\}) \le (\eta_0^2 m_j)^{-1}$ is summable, so for $\mu$-a.e. $x$ and all large $j$, some $b_j(x) \in [H_j, 2 H_j)$ satisfies $A_{j, b_j(x)}(x) > \mu_* - \eta_0 > 1 - 4\eta_0$. Using $\mathbf{1}_{[0, p)} \ge \psi - \eta_0$ on $1 \le i \le m_j \le N_j - 1$ gives

```math
D_{N_j}^\star\big(x; b_j(x)\big)
\ge \frac{m_j}{N_j}(1 - 5\eta_0) - p
> \kappa - 5\eta_0 - p
\ge \varepsilon + \frac{\Delta}{2} - \frac{5\Delta}{16}
= \varepsilon + \frac{3\Delta}{16} > \varepsilon,
```

forcing $1 \le R_x(N_j, \varepsilon) < 2 H_j$ across all four ranges and $\mu \perp \mathrm{Leb}$. *(Note:* Taking $\kappa \downarrow \varepsilon$ and $\lambda \downarrow c^2 \varepsilon$ jointly when $c^2 \varepsilon < I(\varepsilon)$, together with $\mathrm{Leb} \in \mathcal{M}_c^{\mathrm{glob}}$ when $c^2 \varepsilon \ge I(\varepsilon)$ and Theorem 2.1, gives an independent pure finite-degree proof of $\lambda_{-, R}(c, \varepsilon) \le \min(c^2 \varepsilon, I(\varepsilon))$, $\lim_{c \downarrow 0} \lambda_{-, R}(c, \varepsilon)/c^2 = \varepsilon$, and $c_{\mathrm{sat}, R}^-(\varepsilon) \ge \sqrt{I(\varepsilon)/\varepsilon}$ without any appeal to §2.3 or endpoint attainment.)* $\square$

### 3.5 Real Cost of the `GF-674` Lower and Upper Bounds Near $I(\varepsilon)$

**Proposition 3.5 (Divergence of single-cut `GF-674` sufficient constants as $\eta \downarrow 0$ and non-implication of finite saturation).** *Fix $\varepsilon \in (0, 1)$ and let $\eta \downarrow 0$.*
1. **Single-cut lower-rate parameter restrictions at $\lambda = I(\varepsilon) - \eta$:** *In both `GF-674` Theorem 2 (`Lower/README.md` §§3, 6) and `A0` Theorem B (§3.1), discarding $s = \lfloor \delta N \rfloor$ initial samples while retaining $(1 - \delta) I(d) > (1 - \delta)\rho > \lambda = I(\varepsilon) - \eta$ with $\rho < I(d) < I(\varepsilon)$ forces $1 - \delta > 1 - \frac{\eta}{I(\varepsilon)}$, i.e. **$\delta < \frac{\eta}{I(\varepsilon)}$**. By convexity of $I$ with $I(0) = 0$ ($I(d) \le \frac{I(\varepsilon)}{\varepsilon} d$), $I(d) > I(\varepsilon) - \eta$ also forces $\varepsilon - d < \frac{\varepsilon}{I(\varepsilon)}\eta$ and $g > \frac{2}{\varepsilon - d} > \frac{2 I(\varepsilon)}{\varepsilon}\eta^{-1}$. For near-minimizing grid arcs ($|p_J - p_*(\varepsilon)| \le \frac{1}{g} = O_\varepsilon(\eta)$, where $D_{\mathrm{KL}}(p_J + d \,\|\, p_J) - I(d) = O_\varepsilon(\eta^2)$ leaves excess mean slack $\Delta_J = O_\varepsilon(\eta)$), Proposition 4.2(2) forces $\max_J \|\widehat{Q_J}\|_{\ell^1} \to +\infty$ for any majorants and `A1` Lemma 3's Fejér majorants require worst-arc degree $K = \Omega_\varepsilon(\eta^{-2})$ and $\max_J \|\widehat{Q_J}\|_{\ell^1} = \Omega_\varepsilon(\log(1/\eta))$ (whereas non-minimizing arcs bounded away from $p_*(\varepsilon)$ have fixed slack and admit bounded-degree majorants).*
2. **$\Omega_\varepsilon(\eta^{-1/2})$ lower bound on the single-cut lowest-digit estimate (and `GF-674` A1 / A2 tuning costs):**
   - *Because `A1` Lemma 4's lowest-digit bound $|\xi| \ge b^s$ charges the block budget against $T_\mu(b^s)$ at $\log b \le \lambda N$, even paying only the shell base count (dropping $C^m \ge 1$) requires $c\sqrt{\delta \lambda} \ge \lambda$ in the large-$N$ limit (`A1:296` requires factor $5$, $c \ge 5\sqrt{\lambda / \delta}$), restricting that single-cut estimate to*
     ```math
     c_{\mathrm{suff}}^{\mathrm{single\text{-}cut}}(\varepsilon, I(\varepsilon) - \eta)
     \ge \sqrt{\frac{\lambda}{\delta}}
     > \frac{I(\varepsilon)\sqrt{1 - \eta / I(\varepsilon)}}{\sqrt{\eta}}
     = \Omega_\varepsilon\big(\eta^{-1/2}\big) \longrightarrow +\infty \qquad (\eta \downarrow 0).
     ```
     *Under the explicit tuning $\varepsilon - d \asymp_\varepsilon \eta$, $\delta \asymp_\varepsilon \eta$, fixed $T_0 = \frac{6}{I(\varepsilon/2)}$, common degree $K = \lceil A_0(\varepsilon)/\eta^2 \rceil$, and `A1` Lemma 3's $C = 2 K + 1$ (or §4.1's $C \asymp_\varepsilon \log(1/\eta)$), `GF-674` §6's formula $A = L(2(T_0 + 1)\log C + 5)$ grows as $\Theta_\varepsilon(\eta^{-1/2}\log(1/\eta))$ (`A1` itself also permits smaller $\delta$ or larger $K, C$, which only increase $A$).*
   - *On the upper-rate side (`GF-674` A2, `Upper/README.md` §§2, 5) at target $\lambda = I(\varepsilon) + \eta$: $I(\tau - p) \le D_{\mathrm{KL}}(\tau \,\|\, p) < I(\varepsilon) + \eta$ and convexity of $I$ give $\tau - p - \varepsilon = O_\varepsilon(\eta)$, so `A2:63–71` forces both $\sigma < \tau - p - \varepsilon = O_\varepsilon(\eta)$ and $\delta \le 1 - \frac{p + \varepsilon}{\tau - \sigma} = O_\varepsilon(\eta)$. For leakage parameter $v \in (0, \sigma)$, $2 I(\varepsilon) < (1 - \delta) D_{\mathrm{KL}}(\sigma \,\|\, v) < \sigma \log(1 / v)$ forces $\log K \ge \log\frac{1}{2\rho v} = \Omega_\varepsilon(\eta^{-1})$, and substituting into `A2:205` ($A\sqrt{\delta\lambda} > 2\log(6K) + 4\lambda$) yields $A_{\mathrm{suff}}^{\mathrm{A2}}(\varepsilon, I(\varepsilon) + \eta) = \Omega_\varepsilon(\eta^{-3/2}) \to +\infty$.*
3. *Consequently, supplying a finite sufficient constant $c_{\mathrm{suff}}(\varepsilon, I(\varepsilon) - \eta) < \infty$ for each fixed $\eta > 0$ with $\lim_{\eta \downarrow 0} c_{\mathrm{suff}}(\varepsilon, I(\varepsilon) - \eta) = +\infty$ proves $\lim_{c \to \infty} \lambda_{-, R}(c, \varepsilon) = I(\varepsilon)$, and **does not** prove $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$.* $\square$

---

## 4. Bounded Pass on Multiscale Blocking & Coefficient Cancellation, Proved Inequalities vs. Residual Gap, and Preserved `GF-675` Scope (§D.4)

Following §D.4, we execute one bounded pass testing whether multiscale row blocking (on the lower-bound side) or coefficient cancellation / subset blocking (on the counterexample side) changes the permitted parameter range.

### 4.1 Highest-Occupied-Index Row Blocking and Doubly-Exponential Large-$c$ Convergence

Why did Proposition 3.5(2) lose $\delta^{-1/2} = \Omega_\varepsilon(\eta^{-1/2})$? Because bounding $|\xi| \ge b^{i_{\min}} \ge b^{s_1}$ by the **lowest** occupied index $i_{\min} \ge s_1$ charged the **entire** block $\ell^1$ norm $C^{N - s_1}$ against the **smallest** frequency $b^{s_1}$. Partitioning rows instead by their **highest** occupied index $r = \max\{s_1 \le i < N : h_i \ne 0\}$ eliminates $\delta^{-1/2}$ completely.

**Theorem 4.1 (Highest-occupied-index row-blocking inequality and doubly-exponential convergence $I(\varepsilon) - \lambda_{-, R}(c, \varepsilon) \le e^2 \exp(-\exp(b_1(\varepsilon) c))$).**
1. **Exact $i_{\max}$-partitioned block integral bound:** *Let $Q(z) = \sum_{|u| \le K} \widehat{Q}(u) e(u z)$ satisfy $Q(z) > 0$, $\widehat{Q}(0) < e^{-\rho}$ ($\rho > 0$), and $C := \|\widehat{Q}\|_{\ell^1(\mathbb{Z})}$. For **every** integer $b \ge 2 K + 1$, every $1 \le s_1 < N$, and every Borel probability measure $\mu$ on $\mathbb{T}$,*
   ```math
   \int_{\mathbb{T}} \prod_{i = s_1}^{N - 1} Q(b^i x)\,d\mu(x)
   \le e^{-\rho(N - s_1)} + \sum_{r = s_1}^{N - 1} e^{-\rho(N - 1 - r)}\, C^{r - s_1 + 1}\, T_\mu\left(\frac{1}{2} b^r\right).
   ```
2. **Supporting-plane entropy slack, uniform boundary-arc tilt capping, and $O_\varepsilon(\log\log(1/\eta))$ sufficient constant:** *Fix $\varepsilon \in (0, 1)$. For $\eta \in (0, \eta_0(\varepsilon)]$ and $\lambda = I(\varepsilon) - \eta$, capping the Chernoff tilt by fixed constants $t_1(\varepsilon), t_2(\varepsilon) < \infty$ on extreme grid lengths $p \le p_{\min}(\varepsilon)$ and $1 - d - q_{\min}(\varepsilon) \le p < 1 - d$ keeps the smoothed majorants $Q_J$ of `GF-674` Lemma 3 uniformly bounded in $\ell^1$ Fourier norm by $1 \le C(\varepsilon, \eta) := \max_J \|\widehat{Q_J}\|_{\ell^1(\mathbb{Z})} \le C_0(\varepsilon)\log(e^2 / \eta)$. Combining Theorem 2.1(2) at $c = 1$ (fixing $\lambda_0(\varepsilon) > 0$ independently of $\eta$ for $2 \le b \le \lfloor e^{\lambda_0(\varepsilon) N} \rfloor$) with part (1) on $e^{\lambda_0(\varepsilon) N} < b \le \lfloor e^{\lambda N} \rfloor$ proves that $\lambda_{-, P}(c, \varepsilon) \ge I(\varepsilon) - \eta$ holds whenever $c \ge 1$ and*
   ```math
   c \ge \frac{\sqrt{2}}{\sqrt{\lambda_0(\varepsilon)}}\Big(I(\varepsilon) + \log C_0(\varepsilon) + \log\log\frac{e^2}{\eta}\Big).
   ```
   *Choosing $0 < b_1(\varepsilon) < \sqrt{\lambda_0(\varepsilon)/2}$ and $\eta(c) = e^2 \exp(-\exp(b_1(\varepsilon) c))$ yields an onset $c_1(\varepsilon) \ge 1$ such that for all $c \ge c_1(\varepsilon)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*
   ```math
   I(\varepsilon) - \lambda_{-, R}(c, \varepsilon) \le e^2 \exp\Big({-}\exp\big(b_1(\varepsilon) c\big)\Big).
   ```

*Proof.*
(1) Expand $\prod_{i = s_1}^{N - 1} Q(b^i x)$ over $h \in [-K, K]^{[s_1, N)}$. The zero row $h = 0$ is separate and integrates to $\widehat{Q}(0)^{N - s_1} < e^{-\rho(N - s_1)}$. Every nonzero row $h \ne 0$ has a unique maximum nonzero coordinate $r := \max\{s_1 \le i < N : h_i \ne 0\}$ ($h_r \ne 0$, $h_{r + 1} = \dots = h_{N - 1} = 0$). Even at $b = 2 K + 1$, its frequency $\xi = h_r b^r + \sum_{i = s_1}^{r - 1} h_i b^i$ satisfies $|\xi| \ge b^r - K \frac{b^r - b^{s_1}}{b - 1} > (1 - \frac{K}{2 K}) b^r = \frac{1}{2} b^r$, so $|\widehat{\mu}(-\xi)| \le T_\mu(\frac{1}{2} b^r)$. By distributivity, the absolute row weight at fixed top $r$ is $C^{r - s_1} (C - \widehat{Q}(0)) \widehat{Q}(0)^{N - 1 - r} \le e^{-\rho(N - 1 - r)} C^{r - s_1 + 1}$ (requiring no row injectivity beyond exclusion of $h = 0$; verified identically in [`verify.py`](verify.py)), giving (1).

(2) Consider $F(p, u) := D_{\mathrm{KL}}(p + u \,\|\, p)$ on the convex open set $\{(p, u) : p > 0, u > 0, p + u < 1\}$. By `GF-674` (`Lower/README.md` line 50), $F$ is jointly convex, and by `GF-675` Lemma 0.1 (`Boundary/README.md` line 125), $I(\varepsilon) = \inf_{0 < p < 1 - \varepsilon} F(p, \varepsilon)$ is attained at an interior point $p_* = p_*(\varepsilon) \in (0, 1 - \varepsilon)$ where $\partial_p F(p_*, \varepsilon) = 0$ and $\partial_u F(p_*, \varepsilon) = \log\frac{(p_* + \varepsilon)(1 - p_*)}{p_*(1 - p_* - \varepsilon)} =: M'(\varepsilon) \in (0, \infty)$. Applying the supporting plane of $F$ at $(p_*, \varepsilon)$ ($\nabla F(p_*, \varepsilon) = (0, M'(\varepsilon))$) gives, for **every** $d \in (0, \varepsilon)$ and **every** feasible $p \in (0, 1 - d)$,

```math
F(p, d) \ge I(\varepsilon) + M'(\varepsilon)(d - \varepsilon),
\qquad \text{hence} \qquad
I(d) = \inf_{0 < p < 1 - d} F(p, d) \ge I(\varepsilon) - M'(\varepsilon)(\varepsilon - d).
```

*(Note:* Subtracting $I(d) \le F(p_*, d)$ from $I(\varepsilon) = F(p_*, \varepsilon)$ would yield the opposite inequality and cannot prove this lower bound on $I(d)$.)* Set $\varepsilon - d := \frac{\eta}{4 M'(\varepsilon)}$ (so $I(d) \ge I(\varepsilon) - \frac{\eta}{4}$), $\rho := I(\varepsilon) - \frac{3\eta}{8} < I(d)$, $\delta := \min(\frac{\varepsilon - d}{2}, \frac{\eta}{4 I(\varepsilon)})$, and $g := \lceil \frac{4}{\varepsilon - \delta - d} \rceil$, giving $a_0 := (1 - \delta)\rho - \lambda \ge \frac{5\eta}{8} - \frac{\eta}{4} = \frac{3\eta}{8} > 0$.

Next, check the three arc-length regimes for $m(p, d, t) := e^{-t(p + d)}(1 - p + p e^t)$ ($d \in [\frac{\varepsilon}{2}, \varepsilon)$):
- *Left boundary $0 < p \le p_{\min}(\varepsilon)$:* With $t_1(\varepsilon) := \frac{2(I(\varepsilon) + 1)}{\varepsilon}$ and $p_{\min}(\varepsilon) := \min(\frac{\varepsilon}{4}, \frac{e^{1/2} - 1}{e^{t_1(\varepsilon)} - 1}) > 0$, we have $t_1(p + d) > t_1 d \ge I(\varepsilon) + 1$ and $1 + p(e^{t_1} - 1) \le e^{1/2}$, so $m(p, d, t_1) < e^{-I(\varepsilon) - 1/2}$.
- *Right boundary $0 < 1 - p - d \le q_{\min}(\varepsilon)$:* At $(p, d) = (1 - \varepsilon, \varepsilon)$ ($p + d = 1$), $m(1 - \varepsilon, \varepsilon, t) = 1 - \varepsilon + \varepsilon e^{-t} \to 1 - \varepsilon < e^{-I(\varepsilon)}$ strictly as $t \to \infty$ (`Boundary/README.md` line 125). Setting $\gamma_2(\varepsilon) := \frac{1}{2}(e^{-I(\varepsilon)} - (1 - \varepsilon)) > 0$ and $t_2(\varepsilon) := \log(\varepsilon / \gamma_2(\varepsilon)) < \infty$ gives $m(1 - \varepsilon, \varepsilon, t_2) = e^{-I(\varepsilon)} - \gamma_2(\varepsilon)$; continuity of $(p, d) \mapsto m(p, d, t_2(\varepsilon))$ supplies $q_{\min}(\varepsilon) \in (0, \frac{\varepsilon}{4})$ and $\delta_d(\varepsilon) \in (0, \frac{\varepsilon}{2})$ such that $m(p, d, t_2(\varepsilon)) \le e^{-I(\varepsilon)} - \frac{1}{2}\gamma_2(\varepsilon)$ whenever $0 < 1 - p - d \le q_{\min}(\varepsilon)$ and $\varepsilon - d \le \delta_d(\varepsilon)$.
- *Interior $p_{\min}(\varepsilon) < p < 1 - d - q_{\min}(\varepsilon)$:* The optimal tilt $t_*(p, d) = \log\frac{(p + d)(1 - p)}{p(1 - p - d)} < \log\frac{1}{p_{\min}(\varepsilon) q_{\min}(\varepsilon)}$ gives $m(p, d, t_*) = e^{-D_{\mathrm{KL}}(p + d \,\|\, p)} \le e^{-I(d)} \le e^{-I(\varepsilon) + \eta/4}$.

Thus for $\eta \in (0, \eta_0(\varepsilon)]$ ($\eta_0(\varepsilon) := \min(1, \frac{1}{2} I(\varepsilon), 4 M'(\varepsilon)\delta_d(\varepsilon), 4(1 - e^{-1/2}), 4 e^{I(\varepsilon)}\gamma_2(\varepsilon))$), every retained grid arc $J$ has bounded weight $0 < w_J = e^{-t_J(p_J + d)}(e^{t_J} - 1) \le W_{\max}^*(\varepsilon) < \infty$, $1 - p_J > d \ge \frac{\varepsilon}{2}$, and uniform pre-smoothing mean margin $e^{-\rho} - m(p_J, d, t_J) \ge c_{\mathrm{marg}}(\varepsilon)\eta$ ($c_{\mathrm{marg}}(\varepsilon) := \frac{1}{8} e^{-I(\varepsilon)} > 0$). Taking `A1` Lemma 3's extension width $v := a_1(\varepsilon)\eta$ (with small fixed $a_1(\varepsilon) > 0$ so $2v < d \le 1 - p_J$) and common Fejér degree $K := \lceil A_1(\varepsilon)/\eta^2 \rceil$ (with large fixed $A_1(\varepsilon) > 0$) keeps $w_J(2v + \frac{1}{2(K + 1)v}) < c_{\mathrm{marg}}(\varepsilon)\eta$, giving $\widehat{Q_J}(0) < e^{-\rho}$. Domination $Q_J(z_0) \ge e^{t_J(1 - q_J)} > 1$ for $z_0 \in J$ gives $C(\varepsilon, \eta) := \max_J \|\widehat{Q_J}\|_{\ell^1} \ge 1$, while $|\widehat{\mathbf{1}_{J^+}}(h)| \le \frac{1}{\pi |h|}$ gives $C(\varepsilon, \eta) \le 1 + \frac{2 W_{\max}^*(\varepsilon)}{\pi}(1 + \log K) \le C_0(\varepsilon)\log(e^2 / \eta)$.

Now let $\mu \in \mathcal{M}_c^{\mathrm{O}}$ with $c \ge 1$ (so $\mu \in \mathcal{M}_1^{\mathrm{O}}$). Fix $\lambda_0(\varepsilon) \in (0, \frac{1}{2} I(\varepsilon))$ **independently of $\eta$** by Theorem 2.1(2) at $c = 1$, handling $2 \le b \le \lfloor e^{\lambda_0(\varepsilon) N} \rfloor$ eventually $\mu$-a.e. For $e^{\lambda_0(\varepsilon) N} < b \le \lfloor e^{\lambda N} \rfloor$ ($u := \log b > \lambda_0(\varepsilon) N$, $b \ge 2 K + 1$ and $\log(\frac{1}{2} b^r) \ge \frac{1}{2} r u > \frac{1}{2}\lambda_0(\varepsilon) r N$ for large $N$ and $s_1 = \lfloor \delta N \rfloor \le r < N$), the zero rows in part (1) cost $\le g^2 e^{\lambda N - \rho(N - s_1)} \le g^2 e^{-a_0 N}$. For nonzero rows, $u \le \lambda N \le \rho N - \rho s_1 - a_0 N$ gives $u - \rho(N - r) \le -a_0 N + \rho(r - s_1)$, and $r - s_1 \le \sqrt{r N}$ gives, whenever $\frac{c\sqrt{\lambda_0(\varepsilon)}}{\sqrt{2}} \ge I(\varepsilon) + \log C_0(\varepsilon) + \log\log\frac{e^2}{\eta} > \rho + \log C$,

```math
b \cdot e^{-\rho(N - 1 - r)}\, C^{r - s_1 + 1}\, T_\mu\left(\frac{1}{2} b^r\right)
\le C_\mu e^\rho C \exp\left({-}a_0 N + (\rho + \log C)(r - s_1) - c\sqrt{\frac{\lambda_0(\varepsilon) r N}{2}}\right)
\le C_\mu e^\rho C\, e^{-a_0 N}.
```

Summing $\sum_{e^{\lambda_0 N} < b \le e^{\lambda N}} b^{-1} \le 1 + \lambda N$, $N$ top positions $r$, and $< g^2$ grid arcs costs $O_{\varepsilon, \eta, \mu}(N^2 e^{-a_0 N})$, summable over $N$, and persistence follows as in Theorem 2.1(2). Finally, fix $b_1(\varepsilon) := \frac{1}{2}\sqrt{\lambda_0(\varepsilon)/2} \in (0, \sqrt{\lambda_0(\varepsilon)/2})$ and set $\eta(c) := e^2 \exp(-\exp(b_1(\varepsilon) c))$; for $c \ge c_1(\varepsilon) \ge 1$ large enough that $\eta(c_1(\varepsilon)) \le \eta_0(\varepsilon)$ and $b_1(\varepsilon) c_1(\varepsilon) \ge I(\varepsilon) + \log C_0(\varepsilon)$, the log-log condition holds and yields $I(\varepsilon) - \lambda_{-, R}(c, \varepsilon) \le \eta(c)$ (proving rapid approach as $c \to \infty$, without finite saturation since $\eta(c) > 0$ for every finite $c$). $\square$

### 4.2 Method-Specific Barriers on Majorant Optimization and Single-Tilt Positive Riesz Stages

1. **Proposition 4.2 (Wiener-algebra $\ell^1(\mathbb{Z})$ barrier for polynomial indicator majorants on fixed and refining grids):**
   - *(Fixed arc and tilt):* *Let $J \subset \mathbb{T}$ be any arc with $0 < |J| < 1$, fix $t > 0$ and $q \in (0, 1)$, and put $g_J(z) := \exp(t(\mathbf{1}_J(z) - q)) = a + w \mathbf{1}_J(z)$ ($w = e^{-t q}(e^t - 1) > 0$). For **every** sequence of trigonometric polynomials $(Q_n)_{n \ge 1}$ satisfying $Q_n(z) \ge g_J(z)$ a.e. and $\int_{\mathbb{T}} (Q_n - g_J)\,dz = \eta_n \to 0$, one has $\lim_{n \to \infty} \|\widehat{Q_n}\|_{\ell^1(\mathbb{Z})} = +\infty$.*
   - *(Refining grid as $\eta_n \downarrow 0$):* *In `GF-674` Lemma 3 / Theorem 4.1(2), as $\eta_n \downarrow 0$ ($d_n \uparrow \varepsilon$, $\rho_n \uparrow I(\varepsilon)$, grid denominator $g_n \to \infty$), any choice of trigonometric majorants $Q_{n, J} \ge \exp(t_{n, J}(\mathbf{1}_J - (|J| + d_n)))$ a.e. with $\widehat{Q_{n, J}}(0) < e^{-\rho_n}$ satisfies $\lim_{n \to \infty} \max_J \|\widehat{Q_{n, J}}\|_{\ell^1(\mathbb{Z})} = +\infty$.*

   *Proof.* For a fixed arc, $Q_n \ge g_J$ a.e. turns mean error into $L^1$ convergence $\|Q_n - g_J\|_{L^1(\mathbb{T})} = \eta_n \to 0$, so $\widehat{Q_n}(h) \to \widehat{g_J}(h)$ for every $h \in \mathbb{Z}$; by Fatou's lemma on counting measure, $\liminf_{n \to \infty} \|\widehat{Q_n}\|_{\ell^1(\mathbb{Z})} \ge \sum_{h \in \mathbb{Z}} |\widehat{g_J}(h)| = +\infty$ (otherwise $\widehat{g_J} \in \ell^1(\mathbb{Z})$ would supply a continuous Fourier representative of $g_J$ with incompatible one-sided limits at the endpoints of $J$). For the refining grid, take the grid arcs starting at $0$, $J_n := [0, p_n)$ with $p_n := \lfloor g_n p_*(\varepsilon) \rfloor / g_n \to p_*(\varepsilon) \in (0, 1 - \varepsilon)$ (the interior minimizer of $I(\varepsilon)$). Then $q_n = p_n + d_n \to p_* + \varepsilon$, the optimal tilt $t_n = \log\frac{q_n(1 - p_n)}{p_n(1 - q_n)}$ tends to $M'(\varepsilon) > 0$, both $\int_{\mathbb{T}} g_{J_n}\,dz = e^{-D_{\mathrm{KL}}(q_n \,\|\, p_n)}$ and the cap $e^{-\rho_n}$ tend to $e^{-I(\varepsilon)}$, and $g_{J_n} \to g_*(z) := \exp(M'(\varepsilon)(\mathbf{1}_{[0, p_*)}(z) - (p_* + \varepsilon)))$ in $L^1(\mathbb{T})$. Hence $\|Q_{n, J_n} - g_*\|_{L^1(\mathbb{T})} \le \int_{\mathbb{T}} (Q_{n, J_n} - g_{J_n})\,dz + \|g_{J_n} - g_*\|_{L^1(\mathbb{T})} \to 0$, and the same Fatou argument against the fixed jump $g_*$ gives $\|\widehat{Q_{n, J_n}}\|_{\ell^1(\mathbb{Z})} \to +\infty$. *(Scope:* This rules out a bounded maximum $\ell^1$ norm $C(\varepsilon, \eta) = O_\varepsilon(1)$ in single-coordinate pointwise-majorant triangle-inequality schemes; it proves no lower bound on actual signed $\mu$-integrals/covariances and no general impossibility against finite saturation.)* $\square$

2. **Proposition 4.3 (Restricted single-tilt expected-excess subset & base-reweighting barrier for positive Riesz stages):** *Consider single-base products $P_{j, b}(x) := \prod_{i \in S_j} B(b^i x)$ and convex combinations $P_j(x) := \sum_{b = H_j}^{2 H_j - 1} \theta_b P_{j, b}(x)$ ($\theta_b \ge 0$, $\sum_b \theta_b = 1$, $B \ge 0$, $\widehat{B}(0) = 1$, exact degree $d_B := \deg(B) \ge 1$ so $\widehat{B}(d_B) \ne 0$) modifying an arbitrary subset $S_j \subseteq \{1, \dots, N_j - 1\}$ with top index $i_* := \max S_j \ge 2$ and $H_j := \lceil e^{\lambda N_j} \rceil \ge 4 d_B + 2$ ($\lambda > 0$).*
   1. **Necessary top index under matched single-tilt expected excess (and counterexamples to dropping the excess hypothesis or assuming hole unbiasedness):** *Because $\deg(P_{j, b}) \le d_B \sum_{r = 1}^{i_*} b^r < b^{i_* + 1}$, every position $i \in \{i_* + 1, \dots, N_j - 1\}$ **strictly above $i_*$** is orthogonal to $P_{j, b} - 1$ ($\int_0^1 \mathbf{1}_{[0, p)}(b^i x) P_{j, b}(x)\,dx = p$ for every $p \in (0, 1)$). Bounding all $i_* + 1$ positions $0 \le i \le i_*$ (both $S_j$ and any unmodified holes below $i_*$) pointwise by $1$ yields, for every $p \in (0, 1)$ and $b \in [H_j, 2 H_j)$,*
      ```math
      \int_0^1 \left(\frac{1}{N_j}\sum_{i = 0}^{N_j - 1} \mathbf{1}_{[0, p)}(b^i x) - p\right) P_{j, b}(x)\,dx
      \le \frac{(i_* + 1)\cdot 1 + (N_j - 1 - i_*)\,p}{N_j} - p
      = \frac{(i_* + 1)(1 - p)}{N_j}.
      ```
      *Consequently, if at fixed $p \in (0, 1)$ some $b \in [H_j, 2 H_j)$ achieves **matched single-tilt expected excess** strictly above $\varepsilon$, then necessarily **$\frac{i_* + 1}{N_j} > \frac{\varepsilon}{1 - p} > \varepsilon$**.*
      *(Explicit scope caveats and counterexamples, certified in [`verify.py`](verify.py)):*
      - *Without an expected-excess hypothesis, taking $S_j = \{1, 2\}$ for all large $N_j$ and any fixed $B$ gives $i_* / N_j = |S_j| / N_j = 2 / N_j \to 0$.*
      - *Unmodified "holes" $i \in \{0, \dots, i_*\} \setminus S_j$ below $i_*$ are **not** unbiased under $P_{j, b}(x)\,dx$: for $B(t) = 1 + \cos(2\pi t)$, $S = \{1, 2\}$, $p = \frac{1}{4}$, and any allowed $b \equiv 1 \pmod 4$ ($b \ge 6$, e.g. $b = 9$), integrating over $[0, 1/4)$ kills the even cross modes $b^2 \pm b$ and gives unmodified index-zero probability $\int_0^{1/4} P_{j, b}(x)\,dx = \frac{1}{4} + \frac{1}{2\pi}\big(\frac{1}{b} + \frac{1}{b^2}\big) > \frac{1}{4}$. Thus a lower bound on $|S_j| / N_j$ itself requires separate control of holes below $i_*$, and single-tilt expected excess is a method-specific condition distinct from an almost-sure event for $\max_{H_j \le b < 2 H_j} D_{N_j}^\star(x; b) > \varepsilon$.*
   2. **Upper-triangular non-cancellation and coefficient lower bound under nonnegative $\widehat{B}$:** *Along the maximum-digit top-power frequencies $\xi_b := d_B b^{i_*}$ ($H_j \le b < 2 H_j$), every smaller base $4 \le b' \le b - 1$ satisfies ($i_* \ge 2$)*
      ```math
      \max \mathrm{supp}\big(\widehat{P_{j, b'}}\big)
      \le d_B \sum_{i = 1}^{i_*} (b')^i
      < d_B \frac{(b - 1)^{i_* + 1}}{b - 2}
      \le d_B b^{i_*} \cdot \frac{(b - 1)^3}{b^2(b - 2)}
      = d_B b^{i_*}\left(1 - \frac{b^2 - 3 b + 1}{b^2(b - 2)}\right)
      < \xi_b,
      ```
      *so $\widehat{P_{j, b'}}(\xi_b) = 0$ for all $b' < b$, while signed-digit injectivity at $b \ge 4 d_B + 2$ leaves only the top-digit tuple on the diagonal ($M_{b, b} = \widehat{B}(d_B) \ne 0$). Hence the $H_j \times H_j$ transfer matrix $M_{b, b'} := \widehat{P_{j, b'}}(\xi_b)$ is invertible upper triangular, making simultaneous exact cancellation $\widehat{P_j}(\xi_b) = 0$ ($\forall b \in [H_j, 2 H_j)$) impossible for any base weights $(\theta_b)$. Invertibility alone yields no uniform quantitative bound when $\widehat{B}$ has phased/signed coefficients; however, when $B$ is fixed with **nonnegative** Fourier coefficients $\widehat{B}(h) \ge 0$ ($\forall |h| \le d_B$, so $\widehat{B}(d_B) > 0$ and $M_{b, b'} \ge 0$), choosing $b_* \in [H_j, 2 H_j)$ with $\theta_{b_*} \ge \frac{1}{H_j}$ gives $\widehat{P_j}(\xi_{b_*}) \ge \frac{\widehat{B}(d_B)}{H_j}$. If moreover $i_{*, j} / N_j \ge \varepsilon - o(1)$ as $N_j \to \infty$ (as forced by part 1) and this stage lower bound is either tested against a stage-uniform envelope or preserved in the limiting product $\mu = \lim_{M \to \infty}(\prod_{k = 1}^M P_k)\,dx$ (for which nonnegative $\widehat{B} \ge 0$ and separated stages $H_k > 10(1 + \sum_{r < k} D_r)$ suffice, since $\widehat{\mu}(\xi_{b_*}) \ge \widehat{Q_{j - 1}}(0)\widehat{P_j}(\xi_{b_*}) \ge \frac{\widehat{B}(d_B)}{H_j}$), then $\log \xi_{b_*} \ge (\varepsilon - o(1))\lambda N_j^2$ forces any decay exponent $T_\mu(H) = O(e^{-c\sqrt{\log H}})$ to satisfy $c \le \sqrt{\lambda / \varepsilon}$ — and strictly $c < \sqrt{I(\varepsilon) / \varepsilon}$ whenever $\lambda < I(\varepsilon)$.* $\square$

In accordance with §D.4, **no new parameter range beyond $c < \sqrt{I(\varepsilon) / \varepsilon}$ emerges on the counterexample side and finite saturation remains unproved on the lower-bound side, so we stop here without inferring any unproved exact threshold constant**.

### 4.3 Summary of Proved Inequalities, Exact Residual Gaps, and Preserved `GF-675` Scope

For every fixed tolerance $\varepsilon \in (0, 1)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:

1. **Proved two-sided bracket on $\lambda_{-, R}(c, \varepsilon) = \lambda_{-, R}^{\mathrm{ev}}(c, \varepsilon) = \lambda_{-, R}^{\mathrm{glob}}(c, \varepsilon)$:** *Define $\Lambda_{\mathrm{high}}(c, \varepsilon) := \max\big(0,\, I(\varepsilon) - e^2 \exp(-\exp(b_1(\varepsilon) c))\big)$ for $c \ge c_1(\varepsilon)$ and $\Lambda_{\mathrm{high}}(c, \varepsilon) := 0$ below its onset $0 < c < c_1(\varepsilon)$. Then for every $c > 0$:*
   ```math
   0 < \max\Big(\Lambda_{\mathrm{low}}(c, \varepsilon),\ \Lambda_{\mathrm{high}}(c, \varepsilon)\Big)
   \le \lambda_{-, P}(c, \varepsilon) = \lambda_{-, B}(c, \varepsilon)
   \le \lambda_{-, P_{\mathrm{star}}}(c, \varepsilon) = \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)
   \le \min\big(c^2 \varepsilon,\ I(\varepsilon)\big),
   ```
   *where $\Lambda_{\mathrm{low}}(c, \varepsilon) > 0$ is Theorem 2.1(2)'s explicit all-$c$ lower bound and $\Lambda_{\mathrm{high}}(c, \varepsilon)$ is Theorem 4.1(2)'s highest-occupied-index row-blocking bound, with **exact** small-$c$ and large-$c$ asymptotics:*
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
   *with $\lim_{\varepsilon \uparrow 1} c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$.* **Exact residual `Open` gap:**
   - Whether $c_{\mathrm{sat}, R}^-(\varepsilon) < \infty$ (finite saturation) or $c_{\mathrm{sat}, R}^-(\varepsilon) = +\infty$, and if finite, where $c_{\mathrm{sat}, R}^-(\varepsilon)$ lies in $[\sqrt{I(\varepsilon)/\varepsilon}, \infty)$ and whether it is attained as a minimum;
   - The exact values of $\lambda_{-, R}(c, \varepsilon)$ at finite $c > 0$ inside the open gap $(\max(\Lambda_{\mathrm{low}}, \Lambda_{\mathrm{high}}), \min(c^2\varepsilon, I(\varepsilon)))$, and whether $\lambda_{-, P}(c, \varepsilon) = \lambda_{-, B_{\mathrm{star}}}(c, \varepsilon)$ there;
   - Whether $c_{\mathrm{sat}, R}^+(\varepsilon)$ is zero, finite positive, or $+\infty$ (and full-sequence instantaneous upper rates inside active frequency shells).
3. **Preservation of `GF-675` and nearest-prior-work map:**
   - Registered [`GF-675`](../../phase94/Fourier/Boundary/README.md) (`BA-364`) is preserved intact: its degree-$1$ cosine construction ($c = \frac{5}{128\sqrt{2}}$ eventual / global for $N_1 \ge 22{,}528$; $c = \frac{1}{1250}$ global for all $N_1 \ge 512$) and its subcritical $\alpha \in (0, 1/2)$ persistent separation theorem ($\liminf = 0 < \limsup = I(1/16)$ across all $N \in \mathbb{N}$ for $P, P_{\mathrm{star}}$, and restricted $\limsup = I(1/16)$ on $\mathcal{G}$ across all four ranges) remain valid without modification.
   - Theorem 3.4 extends single-law $\mu$-a.e. singular counterexamples in $\mathcal{M}_c^{\mathrm{glob}}$ all the way to $c < \sqrt{I(\varepsilon)/\varepsilon}$ for every $\varepsilon \in (0, 1)$, while Theorem 2.4 certifies `A0`'s tail-regularized arbitrary subcritical gauge $T_\mu(H) = O(\exp(-\psi(H)\sqrt{\log H}))$ ($\psi \to 0$) simultaneously across all $\varepsilon \in (0, 1)$.

---

## 5. Exact Zero-Float Verification, Scoped Finite Controls, and Isolated Replay

[`verify.py`](verify.py) (standard library only; pure `int` and `fractions.Fraction`) enforces at the AST and byte levels over its own source file: **zero CR bytes**, **zero `float` or `complex` literals or constructor names**, **zero `/` or `/=` division nodes**, and **zero `assert` statements**. All checks below certify only the explicitly enumerated finite inputs and rational inequalities; no finite check proves an infinite limit or refutes finite saturation.

1. **Dual-method finite-bump, multi-stage, and blocker-example checks:**
   - *Entropy & threshold enclosures:* Brackets $10^7 \cdot I(1/16) \in (78192, 78193)$, $-\log(15/16) > I(1/16) > \frac{1}{128} > \frac{3}{512} > \frac{1}{256}$, `GF-675` $c_{\mathrm{GF\text{-}675}}^2 = \frac{25}{32768}$, Proposition 3.3's degree-$63$ constant $c_{\mathrm{deg63}}^2 = \frac{1}{81} < \frac{3}{176}$ ($\frac{c_{\mathrm{deg63}}^2}{c_{\mathrm{GF\text{-}675}}^2} = \frac{32768}{2025} > 16$ and integer-square onset $81 \cdot 167^2 = 2{,}259{,}009 > 2{,}174{,}146$ at $N_1 = 32{,}768$), Theorem 3.4's exact equality $(\frac{64}{5})^2 c_{\mathrm{GF\text{-}675}}^2 = \frac{1}{8} < 16 I(1/16)$ ($\frac{16 I(1/16)}{c_{\mathrm{GF\text{-}675}}^2} > \frac{4096}{25} = 163.84 > \frac{819}{5}$), **disjoint successively increasing interval enclosures** (`current_lo > prev_hi`) for **both** $I(\varepsilon)$ and $I(\varepsilon)/\varepsilon$ across the $6$-point tolerance grid $\{\frac{1}{16}, \frac{1}{8}, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, \frac{15}{16}\}$, and elementary lower bound $\frac{15}{16}\log 16 - \frac{1}{e} > 2$ at $\varepsilon = \frac{15}{16}$.
   - *Fejér/Dirichlet positivity & degree-$63$ zero-leakage witness:* Verifies $\frac{1}{d + 1}|\sum_{r = 0}^d e(r z)|^2 = F_d(z)$ across $d \in \{1, 2, 4, 7, 15, 63\}$, Machin rational $\pi$ enclosure + Taylor lower bound $\sin^2(\pi/16) > \frac{1}{27} > \frac{1}{64}$ certifying $F_{63}(z) < 1$ on $[\frac{1}{16}, \frac{1}{2}]$, pointwise minorant $\psi_{63}(k/16) \le \mathbf{1}_{[0, 1/8)}(k/16)$ across all $16$ cyclotomic sixteenth-nodes $t = k/16$ ($k = 0, \dots, 15$) in $\mathbb{Q}[z]/(z^8 + 1)$, $\|\widehat{B_{63}}\|_{\ell^1} = 1 + \frac{63^2}{64} = \frac{4033}{64}$ by exact Fourier coefficient summation, and unit mass $1$, tilted mean $\mu_* = \frac{2667}{4096}$, and tilted variance $\sigma_*^2 = \frac{361{,}724{,}203}{3{,}170{,}893{,}824}$ identically by **Method 1** (cyclotomic Fourier convolution in $\mathbb{Q}[z]/(z^8 + 1)$) and **Method 2** ($256$-node spatial quadrature modulo the Lucas-certified $147$-bit Pierpoint prime $p_{\mathrm{big}} = 3^{77}\cdot 2^{24} + 1$).
   - *First-occupied-power $i = 1$ two-stage product & full-dyadic spreading:* In the two-stage product $Q_2 = P_1 P_2$, each stage averages over **$4$ bases** ($b_1 \in \{14, 15, 16, 17\}$ with $m_1 = 2$, support $[14, 612]$; $b_2 \in \{1900, 1901, 1902, 1903\}$ with $m_2 = 1$), producing $1209$ total dictionary keys (**$1$ DC mode $h = 0$ plus $1208$ nonzero modes**), exact stabilization across $|h| \le 900$, and exact non-short-circuiting coupled moments (total mass $1$, matched probe mass $1$, mean $\frac{10}{27}$, raw second moments $\frac{821}{2916}$ at probe $15$ and $\frac{23}{54}$ at probes $1900, 1901$, variances $\frac{421}{2916}$ and $\frac{421}{1458}$, cross-checked on $16{,}384$ grid nodes modulo Lucas-certified $p_{\mathrm{fast}} = 998{,}244{,}353$). Independently, on the **full first dyadic shell** $b \in \{14, \dots, 27\}$ ($14$ bases, $m_1 = 2$, maximum nonzero mode $1512$), verifies the $4$-base collision $\{14, 15, 20, 21\}$ at $\xi = 420$ and $\sup_{\xi \ne 0} |\widehat{P_{1, \mathrm{dyad}}}(\xi)| = \frac{20}{567} \le \frac{8}{7}$.
   - *Trials vs. supremum caps, $C = \frac{3}{2}$ row blocking, tail regularization, single-cut budget grid, and B1–B3 witnesses:*
     - Separates **feasible trials** from **supremum bounds**: at $c = 2^{-3000}$, certifies feasible trial ratio $\frac{\lambda_{\mathrm{trial}}}{c^2/16} = \frac{114}{125} > \frac{9}{10}$ **and** strict-slack upward perturbation $\frac{\lambda_{\mathrm{pert}}}{c^2/16} = \frac{2853}{3125} > \frac{114}{125}$ at the same $\kappa' = \frac{3}{50}$ (proving $\frac{\Lambda_{\mathrm{low}}(2^{-3000}, 1/16)}{c^2/16} > \frac{114}{125}$ strictly rather than equality); at $c = \frac{1}{4}$, certifies feasible lower trial $10^{-18}$ **and** the uniform-in-$\kappa'$ analytic upper cap $\Lambda_{\mathrm{low}}(\frac{1}{4}, \frac{1}{16}) \le \sup_{0 < \kappa' < 1/16} \big(e A_*(\frac{1}{16}, \kappa')\big)^{-1} < \min(\frac{1}{256}, I(\frac{1}{16}))$.
     - Certifies Theorem 4.1(1)'s exact $i_{\max}$ row-partition identity across all $625$ rows on $K = 2, b = 6, s_1 = 1, N = 5$ with $C = \|\widehat{Q}\|_{\ell^1} = \frac{3}{2}$ and $\widehat{Q}(0) = \frac{9}{10}$ ($\frac{2187}{5000} < (\frac{3}{2})^4 = \frac{81}{16}$ at $r = s_1$).
     - Certifies Lemma 2.3's tail regularization on $s \in \{4, \dots, 36\}$ ($33$ tail points) in the presence of both an initial spike $1000 > 1$ on $1 \le s < s_0 = 4$ and late spikes on the tail, verifying all four properties (including the $s^{-1/2}$ floor $s \widetilde{g}(s)^2 \ge 1$) by **both** the exact squared representation $(u h(u))^2 = \max(u^2 g_0(u)^2, u)$ and the upper floor proxy $1 / \lfloor \sqrt{u} \rfloor$.
     - Certifies strict increase of the explicit single-cut budget lower bound $\lambda / \delta$ across the $6$ tested slacks $\eta = 2^{-k}$ ($k \in \{8, 12, 16, 20, 24, 28\}$, exceeding $16{,}000$ at $k = 28$), `A0` Lemmas 1.2 ($27$ triples) and 4.1 ($384$ placements), Proposition 2.2a's $L^2$-density exponent $\lambda - \kappa\log L_\varphi > 7 > 0$ at $\varepsilon_0 = p = \frac{1}{8}, \kappa = \frac{1}{2}, \lambda = 10$, and Proposition 4.3's unmodified index-zero bias $\frac{1}{4} + \frac{5}{81\pi} > \frac{1}{4}$ at $B(t) = 1 + \cos(2\pi t), S = \{1, 2\}, p = \frac{1}{4}, b = 9$.
2. **Eighteen active negative-control rejections (`negative_controls_rejected=18`):**
   - `7` AST source-guard rejections (float literal, imaginary literal, `/`, `/=`, `assert`, `float` name, `complex` name);
   - `non-positive bump rejected` (un-squared Dirichlet kernel $D_3(1/4) = -1 < 0$);
   - `invalid arc width rejected` ($p = \frac{5}{16}$ leaving $\kappa \tau_0 - p < \frac{1}{16}$);
   - `underestimated frequency degree rejected` (omitting degree factor $d = 2$ in Stage 1 frequency support);
   - `underseparated power-one mass rejected` (geometric $H_2 = 28 < 1836$ corrupting total mass to $\frac{83}{81} \ne 1$ and probe-$15$ matched mass to $\frac{85}{81} \ne 1$);
   - `underseparated power-one normalized variance rejected` (geometric $H_2 = 28 < 1836$ corrupting probe-$15$ normalized mean to $\frac{911}{2295}$, raw second moment to $\frac{2231}{7344}$, and normalized variance to $\frac{12321989}{84272400} \ne \frac{421}{2916}$);
   - `shared index zero mode rejected` (including $i = 0$ leaving shared bump harmonics $|\xi| \in \{1, 2\}$ undiluted);
   - `capped single-cut budget rejected` (falsely capping the explicit single-cut budget lower bound $\lambda / \delta$ at $100$ across the $6$-slack grid; does not test infinite divergence or refute finite saturation);
   - `unrestricted large-lambda singularity rejected` (falsely asserting $\lambda < I(1/8)$ at $\lambda = 10 > \kappa \log L_\varphi$ where Choice `(F)` has an $L^2$ density);
   - `unbounded initial spike before s0 rejected` (falsely starting Lemma 2.3 at $s_0 = 1$ across an initial spike $> 1$);
   - `subset top-index claim without excess rejected` (falsely asserting $i_* / N_j > \varepsilon$ for $S_j = \{1, 2\}$ at $N_j = 32, \varepsilon = \frac{1}{8}$ without matched expected excess $> \varepsilon$);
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
