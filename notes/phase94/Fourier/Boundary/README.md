# Boundary Singular Measures and Sharpness of the $\sqrt{\log |h|}$ Fourier-Decay Threshold for Simultaneous Discrepancy Base Ranges

**Evidence status:** `Paper proof` with `Finite certificate` controls ([`verify.py`](verify.py), [`expected.txt`](expected.txt)). Cross-model review is not independent human peer review. Finite computations certify only the finite trigonometric identities, rational enclosures, and negative controls explicitly checked; infinite weak-$*$ limits, almost-sure normality, and asymptotic range rates rest exclusively on the analytical proofs below. No metric or singular-measure theorem here implies anything about any individual unmodified classical constant ($\pi, e, \ln 2, \ln 3, \sqrt{2}, \varphi, \zeta(3)$).

**Package base commit:** `954b0438fb6298dbc4b98f697540549ffdd8061d` · **Wave 2 repair base commit:** `31fffd456c9c983c5d3b71f01e29cb1f0acba930` (`research/phase-94-fourier-and-structure`).

---

## Executive Verdict

This note resolves **Phase 94 · Package A3** ([`docs/phase94-dispatch.md`](../../../../docs/phase94-dispatch.md) §§Common conventions, A, A3), incorporating all Wave 2 mathematical and verifier repairs. Every step of the base-averaged Riesz-type singular measure construction is proved from scratch with explicit constants and sharp scope boundaries:

1. **Existential $\exp(-c\sqrt{\log |h|})$ decay fails the Lebesgue range law (Theorems 1.4, 1.5, and 2.4):** At tolerance $\epsilon = \frac{1}{16}$ and rate parameter $\lambda = \frac{1}{256} < \frac{1}{128} < I(\frac{1}{16})$, the weak-$*$ limit $\mu$ of $\mu_m = (\prod_{k=1}^m P_k)\,dx$ is a Borel probability measure on $[0, 1)$ satisfying
   ```math
   \big|\widehat{\mu}(h)\big| \le \exp\left(-c \sqrt{\log |h|}\right) \qquad \forall h \in \mathbb{Z} \setminus \{0\}
   ```
   globally with $c = \frac{1}{1250}$ for every admissible stage sequence $(N_j)_{j \ge 1}$ (and eventually for all $|h| > 2 D_1$ with $c = \frac{5}{128\sqrt{2}} > \frac{1}{32\sqrt{2}} > \frac{1}{46}$ — or globally for all $h \ne 0$ with $c = \frac{1}{32\sqrt{2}}$ whenever $N_1 \ge 9600$ and with $c = \frac{5}{128\sqrt{2}}$ whenever $N_1 \ge 22{,}528$). Despite being **almost surely absolutely normal**, $\mu$ is **mutually singular** with respect to Lebesgue measure ($\mu \perp \mathrm{Leb}$) and satisfies for **all four** discrepancy ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:
   ```math
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/16)}{N} \le \frac{1}{256} < \frac{1}{128} < I\left(\frac{1}{16}\right) \qquad \text{for } \mu\text{-almost every } x \in [0, 1).
   ```
   Consequently, in the Phase 94 §A candidate criterion $\forall A > 0,\ T(H) \le \exp(-A\sqrt{\log H}) \text{ eventually}$, the universal quantifier **$\forall A > 0$ cannot be weakened to $\exists c > 0$**.
2. **Every sub-critical exponent $\alpha \in (0, 1/2)$ collapses the lower exponential rate to zero (Theorem 3.1):** Replacing $\lambda N_j$ by $N_j^\kappa$ with $\frac{\alpha}{1 - \alpha} < \kappa < 1$ produces an atomless singular probability measure $\mu^{(\alpha)} \perp \mathrm{Leb}$ that is **almost surely absolutely normal**, satisfies $\big|\widehat{\mu^{(\alpha)}}(h)\big| \le \exp(-A(\log |h|)^\alpha)$ eventually for every $A > 0$ (in particular $A = 1$), yet satisfies
   ```math
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/16)}{N} = 0 < I\left(\frac{1}{16}\right) \qquad \text{for } \mu^{(\alpha)}\text{-almost every } x \in [0, 1)
   ```
   across all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$. Thus the exponent $1/2$ in $\exp(-A(\log H)^{1/2})$ is **sharp**.
3. **Upper-rate vs. lower-rate separation on the SAME measure (Theorems 3.2 and 3.3):** Rapid stage spacing **strictly separates** $\limsup_{N \to \infty} N^{-1}\log R_x(N, 1/16)$ from $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16)$ on the **same** measure for **all four ranges**: along an explicit intermediate sequence $(M_j)_{j \ge 2}$ chosen after stage $j - 1$ and before stage $j$, $\lim_{j \to \infty} M_j^{-1}\log R_x(M_j, 1/16) = I(1/16)$ holds almost surely, giving $\liminf \le \frac{1}{256} < I(\frac{1}{16}) \le \limsup$ on $\mu$ and $\liminf = 0 < I(\frac{1}{16}) \le \limsup$ on $\mu^{(\alpha)}$. Setting $T_j := \sqrt{\lambda}\, N_j = \frac{1}{16} N_j$ on $\mu$ and $T_j := N_j^{(1+\kappa)/2}$ on $\mu^{(\alpha)}$, **all four ranges** also satisfy the exact restricted upper-rate equality $\limsup_{N \to \infty, N \in \mathcal{G}} N^{-1}\log R_x(N, 1/16) = I(1/16)$ on the **rate-independent common inter-stage gap union** $\mathcal{G} := \bigcup_{j = 2}^\infty [\lceil j T_{j - 1} \rceil, \lfloor T_j / j \rfloor] \cap \mathbb{Z}$ ($M_j \in \mathcal{G}$). Moreover, for the **persistent** ranges $R \in \{P, P_{\mathrm{star}}\}$ on $\mu^{(\alpha)}$, combining each fixed-$r$ sufficient gap union ($r > I(1/16)$) with persistence up to $N_j$ across its leftover sublinear intervals $B_j(r, d) \subset (0, N_j)$ yields the **exact full-sequence pair** $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) = 0$ and $\limsup_{N \to \infty} N^{-1}\log R_x(N, 1/16) = I(1/16)$ $\mu^{(\alpha)}$-a.e. Outside the sufficient gap intervals, we distinguish $B_j(r, d)$ from actual shell intersection $[L_N, U_N] \cap \mathcal{S}_j \ne \varnothing$ (exhibiting interior lengths in $B_j(r, d)$ that miss $\mathcal{S}_j$ completely below or above) and prove that stage-$j$ edge modes $\widehat{\nu}(H_j^{s_j}) \ge (2 H_j)^{-1}$ rule out Phase 94 A2's uniform monotone-tail budget $(6 K)^{2 N} T_\nu(L_N) \le e^{-4 r N}$ when $L_N \le H_j^{s_j}$ on the subcritical window, while leaving the full-sequence instantaneous upper rates **`Open`**.

---

## 0. Exact Notation, Quantifiers, Phase 93 Translation, and Prior-Work Map

### 0.1 Discrepancies, All Four Base Ranges, and Phase 93 Translation

Identify the circle $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ canonically with $[0, 1)$ via $t \mapsto \{t\} := t - \lfloor t \rfloor$. For $x \in [0, 1)$, an integer radix $b \ge 2$, and $n \ge 0$, put $T_b^n x := \{b^n x\} \in [0, 1)$, adopting the canonical terminating expansion at $b$-adic rationals ($T_b^n(a / b^k) = 0$ for all $n \ge k$). For $N \ge 1$, define the **extreme discrepancy** and **star discrepancy** using half-open intervals:

```math
D_N(x; b) := \sup_{0 \le u \le v \le 1} \left| \frac{1}{N} \#\big\{0 \le n < N : T_b^n x \in [u, v)\big\} - (v - u) \right|,
```

```math
D_N^\star(x; b) := \sup_{0 \le v \le 1} \left| \frac{1}{N} \#\big\{0 \le n < N : T_b^n x \in [0, v)\big\} - v \right|.
```

Since $\mathbf{1}_{[u, v)} = \mathbf{1}_{[0, v)} - \mathbf{1}_{[0, u)}$ on $[0, 1)$ for $0 \le u \le v \le 1$, every $x \in [0, 1)$, $b \ge 2$, and $N \ge 1$ satisfies $D_N^\star(x; b) \le D_N(x; b) \le 2 D_N^\star(x; b)$. Passing at tolerance $\epsilon \in (0, 1)$ means $\le \epsilon$; failing means $> \epsilon$.

Following the Phase 94 common conventions ([`docs/phase94-dispatch.md`](../../../../docs/phase94-dispatch.md)), define the four contiguous passing-base ranges (taking values in $\mathbb{N}_{\ge 1} \cup \{\infty\}$, with value $1$ denoting failure at base $b = 2$ and $\min \varnothing - 1 := \infty$):

```math
B_x(N, \epsilon) := \sup\big\{B \in \mathbb{N}_{\ge 1} : D_N(x; b) \le \epsilon \text{ for all } 2 \le b \le B\big\}
= \min\big\{b \ge 2 : D_N(x; b) > \epsilon\big\} - 1,
```

```math
B_{\mathrm{star}, x}(N, \epsilon) := \sup\big\{B \in \mathbb{N}_{\ge 1} : D_N^\star(x; b) \le \epsilon \text{ for all } 2 \le b \le B\big\}
= \min\big\{b \ge 2 : D_N^\star(x; b) > \epsilon\big\} - 1,
```

```math
P_x(N, \epsilon) := \sup\big\{B \in \mathbb{N}_{\ge 1} : D_M(x; b) \le \epsilon \text{ for all } M \ge N \text{ and } 2 \le b \le B\big\}
= \inf_{M \ge N} B_x(M, \epsilon),
```

```math
P_{\mathrm{star}, x}(N, \epsilon) := \sup\big\{B \in \mathbb{N}_{\ge 1} : D_M^\star(x; b) \le \epsilon \text{ for all } M \ge N \text{ and } 2 \le b \le B\big\}
= \inf_{M \ge N} B_{\mathrm{star}, x}(M, \epsilon).
```

For each range $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$, the corresponding first failing base is $F_x(N, \epsilon) := R_x(N, \epsilon) + 1$. Pointwise everywhere on $[0, 1)$, for every $N \ge 1$ and $\epsilon \in (0, 1)$:

```math
1 \le P_x(N, \epsilon) \le B_x(N, \epsilon) \le B_{\mathrm{star}, x}(N, \epsilon),
\qquad
1 \le P_x(N, \epsilon) \le P_{\mathrm{star}, x}(N, \epsilon) \le B_{\mathrm{star}, x}(N, \epsilon).
```

**Explicit translation to Phase 93 notation:** In Phase 93 ([`Frontier/README.md`](../../../phase93/Frontier/README.md) and [`Resonance/README.md`](../../../phase93/Resonance/README.md)), a superscript $*$ denoted persistence over $M \ge N$:

| Range definition | Phase 94 symbol | Phase 93 A1 ([`Frontier`](../../../phase93/Frontier/README.md)) | Phase 93 A2 ([`Resonance`](../../../phase93/Resonance/README.md)) |
| --- | --- | --- | --- |
| Instantaneous extreme ($M = N$, $D_N \le \epsilon$) | $B_x(N, \epsilon)$ | $B_x(N, \epsilon)$ | $B_x(N, \epsilon)$ |
| Persistent extreme ($\forall M \ge N$, $D_M \le \epsilon$) | $P_x(N, \epsilon)$ | $B_x^*(N, \epsilon)$ | $B_x^*(N, \epsilon)$ |
| Instantaneous star ($M = N$, $D_N^\star \le \epsilon$) | $B_{\mathrm{star}, x}(N, \epsilon)$ | $S_x(N, \epsilon)$ | $B_x^{\mathrm{star}}(N, \epsilon)$ |
| Persistent star ($\forall M \ge N$, $D_M^\star \le \epsilon$) | $P_{\mathrm{star}, x}(N, \epsilon)$ | $S_x^*(N, \epsilon)$ | $B_x^{\mathrm{star}, *}(N, \epsilon)$ |

Because $B_{\mathrm{star}, x}(N, \epsilon)$ dominates all four ranges pointwise, an upper bound $B_{\mathrm{star}, x}(N_j, \epsilon) < 2 H_j$ immediately forces $R_x(N_j, \epsilon) < 2 H_j$ for **all four** ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$; conversely, a lower bound $P_x(M_j, \epsilon) \ge B_0$ on the smallest range immediately forces $R_x(M_j, \epsilon) \ge B_0$ for all four ranges.

**Orbit samples vs. radix cylinder scale:** At length $N$, $D_N^\star(x; b)$ inspects **only $N$ orbit samples** $\{x\}, \{bx\}, \dots, \{b^{N-1}x\}$. When $b \in [H_j, 2H_j)$ with $H_j = \lceil \exp(\lambda N_j) \rceil$, specifying $b$ requires $\log_2 b \asymp (\lambda / \log 2) N_j$ bits and a depth-$N_j$ base-$b$ radix cylinder has length $b^{-N_j}$, corresponding to logarithmic binary scale $N_j \log_2 b \asymp (\lambda / \log 2) N_j^2$ (the oscillation scale of $x \mapsto \{b^{N_j - 1} x\}$), even though the sample count is $N_j$. No uniform finite number of binary input bits decides exact half-open interval membership near non-dyadic cylinder endpoints at odd radices (cf. [`Upper/README.md`](../Upper/README.md) §7). This quadratic scale $N_j \log H_j \asymp \lambda N_j^2$ is the exact origin of the $\sqrt{\log |h|}$ Fourier-decay threshold ($\sqrt{\log D_j} \asymp \sqrt{\lambda}\, N_j \asymp \lambda^{-1/2} \log H_j$).

### 0.2 Bernoulli Relative Entropy Rate $I(\epsilon)$ and Strict Inequality $I(1/16) > 1/128 > 1/256$

Throughout this note, $\log$ denotes the natural logarithm (with $0 \log 0 := 0$). For $\epsilon \in (0, 1)$ and $p \in (0, 1 - \epsilon)$, define

```math
D_{\mathrm{KL}}(p + \epsilon \,\|\, p)
:= (p + \epsilon)\log\frac{p + \epsilon}{p} + (1 - p - \epsilon)\log\frac{1 - p - \epsilon}{1 - p},
\qquad
I(\epsilon) := \inf_{0 < p < 1 - \epsilon} D_{\mathrm{KL}}(p + \epsilon \,\|\, p).
```

**Lemma 0.1 (Self-contained proof of $I(\epsilon) > 2\epsilon^2$ and $I(1/16) > 1/128 > 1/256$).** *For every $\epsilon \in (0, 1)$, $I(\epsilon) > 2\epsilon^2$. In particular, at $\epsilon = \frac{1}{16}$ and $\lambda = \frac{1}{256}$,*

```math
I\left(\frac{1}{16}\right) > 2\left(\frac{1}{16}\right)^2 = \frac{1}{128} > \frac{1}{256} = \lambda.
```

*Proof.* Fix $\epsilon \in (0, 1)$ and $p \in (0, 1 - \epsilon)$, and put $g_p(u) := D_{\mathrm{KL}}(p + u \,\|\, p)$ for $u \in [0, \epsilon]$. Differentiating with respect to $u$ gives $g_p(0) = 0$, $g_p'(u) = \log\frac{(p + u)(1 - p)}{p(1 - p - u)}$ (so $g_p'(0) = 0$), and

```math
g_p''(u) = \frac{1}{p + u} + \frac{1}{1 - p - u} = \frac{1}{(p + u)(1 - p - u)}.
```

For every $t \in (0, 1)$, $t(1 - t) = \frac{1}{4} - (t - \frac{1}{2})^2 \le \frac{1}{4}$, with strict inequality $t(1 - t) < \frac{1}{4}$ for all $t \ne \frac{1}{2}$. Hence $g_p''(u) \ge 4$ for all $u \in [0, \epsilon]$ and $g_p''(u) > 4$ except at most at the single point $u = \frac{1}{2} - p$. Taylor's formula with integral remainder gives

```math
D_{\mathrm{KL}}(p + \epsilon \,\|\, p) = g_p(\epsilon) = \int_0^\epsilon (\epsilon - u) g_p''(u)\,du > 4 \int_0^\epsilon (\epsilon - u)\,du = 2\epsilon^2
```

for every interior $p \in (0, 1 - \epsilon)$. To ensure the infimum over $p \in (0, 1 - \epsilon)$ cannot drop to $2\epsilon^2$ at the boundary, check the two endpoint limits of $p \mapsto D_{\mathrm{KL}}(p + \epsilon \,\|\, p)$: as $p \downarrow 0$, $-(p + \epsilon)\log p \to +\infty$; as $p \uparrow 1 - \epsilon$, $D_{\mathrm{KL}}(p + \epsilon \,\|\, p) \to -\log(1 - \epsilon)$, and

```math
-\log(1 - \epsilon) - 2\epsilon^2 = \int_0^\epsilon \left(\frac{1}{1 - u} - 4u\right) du = \int_0^\epsilon \frac{(1 - 2u)^2}{1 - u}\,du > 0.
```

Because $p \mapsto D_{\mathrm{KL}}(p + \epsilon \,\|\, p)$ is continuous on $(0, 1 - \epsilon)$ and tends to $+\infty$ at $0^+$ and to $-\log(1 - \epsilon)$ at $(1 - \epsilon)^-$ (while its derivative $\partial_p D_{\mathrm{KL}}(p + \epsilon \,\|\, p) = \log\frac{(p+\epsilon)(1-p)}{p(1-p-\epsilon)} - \frac{\epsilon}{p(1-p)} \to +\infty$ as $p \uparrow 1 - \epsilon$, so interior points near $1 - \epsilon$ take values strictly below $-\log(1 - \epsilon)$), the infimum $I(\epsilon)$ is attained at an interior point $p_*(\epsilon) \in (0, 1 - \epsilon)$, yielding $I(\epsilon) = D_{\mathrm{KL}}(p_*(\epsilon) + \epsilon \,\|\, p_*(\epsilon)) > 2\epsilon^2$. Evaluating at $\epsilon = 1/16$ gives $I(1/16) > 2 / 256 = 1/128 > 1/256$. (`verify.py` additionally encloses $10^7 \cdot I(1/16) \in (78192, 78193)$ in exact rational arithmetic.) $\square$

### 0.3 Dependency and Nearest-Prior-Work Table

| Source / Component | Relationship to Package A3 | How Used or Separated Here |
| --- | --- | --- |
| Phase 93 A1 ([`Frontier/README.md`](../../../phase93/Frontier/README.md)) | Proves $\liminf_{N \to \infty} N^{-1}\log P_x(N, \epsilon) \ge I(\epsilon)$ for Lebesgue-a.e. $x \in [0, 1)$ and explicit digit-cylinder bound (2). | Invoked **only** in Corollary 2.5 to deduce $\mu \perp \mathrm{Leb}$ from $\liminf \le 1/256 < I(1/16)$, and in §3.3 (via rational cylinder bound (2)) for the intermediate-scale $\limsup \ge I(1/16)$ separation. All Fourier, normality, and $\liminf \le 1/256$ proofs are self-contained. |
| Phase 93 A2 ([`Resonance/README.md`](../../../phase93/Resonance/README.md)) | Proves $\limsup_{N \to \infty} N^{-1}\log B_{\mathrm{star}, x}(N, \epsilon) \le I(\epsilon)$ under polynomial Fourier decay $|\widehat{\mu}(\xi)| \le C_\mu |\xi|^{-\sigma}$, and notes single-base dyadic-mixture obstruction $\mu_\gamma \ll \mathrm{Leb}$ (Prop. 5.4(2)). | $\mu_\gamma$ in Prop. 5.4(2) was absolutely continuous ($\mu_\gamma \ll \mathrm{Leb}$), so it still obeyed the $I(\epsilon)$ law a.e. and only obstructed a proof method. Package A3 constructs genuinely **singular** measures $\mu, \mu^{(\alpha)} \perp \mathrm{Leb}$ with $\exp(-c\sqrt{\log |h|})$ and $\exp(-(\log |h|)^\alpha)$ Fourier decay where the $I(\epsilon)$ range law **actually fails** a.e. Theorem 3.1 of Phase 93 A2 is used in §3.3 for the matching upper bound along $(M_j)$ and on inter-stage spectral-gap sets ($\le r$ on $\mathcal{A}(r, d)$, $= I(1/16)$ on the common gap set $\mathcal{G}$ and full-sequence for $P, P_{\mathrm{star}}$ on $\mu^{(\alpha)}$). |
| Phase 93 Images ([`Images/Decay.md`](../../../phase93/Images/Decay.md)) | Curved Cantor pushforwards $H_* \mu_Y$ achieving polynomial Fourier decay $O(|\xi|^{-1/36})$. | Polynomial decay satisfies $|\xi|^{-1/36} = o(\exp(-A\sqrt{\log |\xi|}))$ as $|\xi| \to \infty$ (comparing negative logarithms: $\frac{1}{36}\log |\xi| \gg A\sqrt{\log |\xi|}$ for every fixed $A > 0$), so it lies strictly inside the fast-decay regime where the Lebesgue range law holds; A3 locates the exact sub-polynomial decay boundary where it breaks. |
| Classical single-base Riesz products $\prod_j (1 + \cos(2\pi b^{n_j} x))$ for integer $b \ge 3$ and $1 \le n_1 < n_2 < \dots$ (Riesz 1918; Zygmund, *Trig. Series* Ch. V §7) | Produces dissociated singular continuous measures along one lacunary sequence when $b \ge 3$ and $1 \le n_1 < n_2 < \dots$, with $\limsup_{|h| \to \infty} |\widehat{\nu}(h)| = 1/2 \not\to 0$ (whereas at $b = 2$ with consecutive exponents $n_j = j - 1 \ge 0$, the partial products are normalized Fejér kernels converging weak-$*$ to $\delta_0$ with limiting coefficients identically $1$). | Control (i) (§4.2): a single unaveraged base $P_{j, b}$ ($b \ge 8$) gives $\sup_{h \ne 0} |\widehat{P_{j, b}}(h)| = 1/2$ and fails Rajchman decay. Base-averaging across $b \in [H_j, 2H_j)$ spreads frequencies across $H_j$ distinct geometric progressions to achieve $O(N_j / H_j)$ decay per stage while preserving bad-base typicality via $\max_b C_{j, b}$. |
| Davenport–Erdős–LeVeque $L^2$ Weyl criterion (1963) | Square-subsequence Borel–Cantelli + block interpolation from $O(N)$ exponential-sum variance. | Reproved self-containedly in Theorem 1.5 for stretched-logarithmic Fourier decay $\exp(-c(\log |m|)^\alpha)$ ($\alpha > 0$), where the entire off-diagonal sum is $O_{c, \alpha}(1)$ uniformly in $b \ge 2$, $h \ne 0$, and $N \ge 1$. |

---

## 1. Base-Averaged Riesz Construction, Spectral Gaps, Frequency Spreading, Fourier Decay, and Absolute Normality

### 1.1 Stage Parameters and Explicit Existence of Admissible Sequences

Fix $\epsilon := \frac{1}{16}$ and $\lambda := \frac{1}{256}$. Let $(N_j)_{j \ge 1}$ be a sequence of positive integer multiples of $16$, and define for each $j \ge 1$:

```math
s_j := \frac{N_j}{16} \in \mathbb{N}_{\ge 1},
\qquad
L_j := N_j - s_j = \frac{15}{16} N_j \in \mathbb{N}_{\ge 15},
\qquad
H_j := \big\lceil \exp(\lambda N_j) \big\rceil,
\qquad
D_j := (2 H_j)^{N_j}.
```

Write $I_j := \{s_j, s_j + 1, \dots, N_j - 1\}$ ($|I_j| = L_j$), and define the single-base and base-averaged trigonometric polynomials on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$:

```math
P_{j, b}(x) := \prod_{i = s_j}^{N_j - 1} \big(1 + \cos(2\pi b^i x)\big),
\qquad
P_j(x) := \frac{1}{H_j} \sum_{b = H_j}^{2 H_j - 1} P_{j, b}(x).
```

We require $(N_j)_{j \ge 1}$ to satisfy for every $j \ge 1$:

```math
H_j \ge 8,
\qquad
N_j \ge 2^j,
\qquad
H_j^{s_j} > 10\left(1 + \sum_{k < j} D_k\right),
\qquad
(\log 2) \sum_{k < j} N_k < \frac{\lambda N_j}{4},
```

where empty sums over $k < 1$ equal $0$.

**Lemma 1.1 (Minimum onset $N_1 \ge 512$ and existence of admissible sequences).**
1. *Every multiple $N_j$ of $16$ satisfying $H_j = \lceil \exp(N_j / 256) \rceil \ge 8$ necessarily satisfies $N_j \ge 512$ and $\lambda N_j \ge 2$ (hence $s_j \ge 32$ and $H_j^{s_j} \ge 8^{32} = 2^{96} > 10$). Moreover, for every admissible sequence $(N_j)_{j \ge 1}$ and every $j \ge 2$, $(\log 2) N_1 < \frac{N_2}{1024}$ forces $N_j \ge N_2 > 1024 (\log 2) \cdot 512 > 360{,}448$.*
2. *Admissible sequences $(N_j)_{j \ge 1}$ exist explicitly: for instance $N_j := 512 \cdot 2048^{j - 1}$ ($j \ge 1$), or any faster-growing sequence of multiples of $16$ chosen recursively so that $N_j \ge 2048 \sum_{k < j} N_k$ and $H_j^{N_j / 16} > 10(1 + \sum_{k < j} D_k)$.*

*Proof.* (1) If $N_j$ is a multiple of $16$ with $N_j \le 496$, then $\lambda N_j \le \frac{496}{256} = \frac{31}{16}$. By the Taylor series of $\exp$, $\exp(31/16) < 7 < \exp(2) < 8$ (certified in exact rational arithmetic in `verify.py`), so $\lceil \exp(496 / 256) \rceil = 7 < 8$, whereas at $N_j = 512$ one has $\lceil \exp(2) \rceil = 8$. Hence $N_j \ge 512$ for all $j \ge 1$. For $j \ge 2$, $N_j \ge N_2 > \frac{4 \log 2}{\lambda} N_1 \ge 1024 (\log 2) \cdot 512$; using $\log 2 > \frac{11}{16}$ gives $N_2 > 360{,}448$.
(2) Take $N_1 = 512$ (or $N_1 = 9600$): at $j = 1$, $16 \mid N_1$, $H_1 \ge 8$, $N_1 \ge 2^1$, $H_1^{s_1} \ge 8^{32} > 10 = 10(1 + 0)$, and $0 < \lambda N_1 / 4$. Given $N_1, \dots, N_{j - 1}$, as $N \to \infty$ through multiples of $16$, both $\lambda N / 4 \to \infty$ and $\lceil e^{\lambda N} \rceil^{N / 16} \to \infty$ while $(\log 2)\sum_{k < j} N_k$ and $10(1 + \sum_{k < j} D_k)$ remain fixed; specifically, for $N_j = 512 \cdot 2048^{j - 1}$ ($j \ge 2$), $\sum_{k < j} N_k < \frac{N_j}{2047}$, so $(\log 2)\sum_{k < j} N_k < \frac{1}{2047} N_j < \frac{1}{1024} N_j = \frac{\lambda N_j}{4}$, and since $2 H_k < \frac{16}{7} e^{\lambda N_k} < e^{\lambda N_k + 1}$ gives $\log D_k < \lambda N_k^2 + N_k$, we have $\log(10(1 + \sum_{k < j} D_k)) \le \log 20 + \lambda N_{j - 1}^2 + N_{j - 1} < 2 \lambda N_{j - 1}^2 < 262{,}144 \lambda N_{j - 1}^2 = \frac{\lambda}{16} N_j^2 \le \log(H_j^{s_j})$. $\square$

### 1.2 Signed-Digit Uniqueness, Mass One, Frequency Support, and Exact $\ell^1$ Norm

Write $e(t) := e^{2\pi i t}$, and define the Fourier coefficients of a $1$-periodic integrable function $F$ (or Borel measure $\nu$) on $\mathbb{T}$ by $\widehat{F}(h) := \int_0^1 F(x) e(-h x)\,dx$ (respectively $\widehat{\nu}(h) := \int_{\mathbb{T}} e(-h x)\,d\nu(x)$). Because every $P_{j, b}$ is real and even ($P_{j, b}(-x) = P_{j, b}(x)$), $\widehat{P_{j, b}}(h) = \widehat{P_{j, b}}(-h) \in \mathbb{R}$ under either sign convention.

**Lemma 1.2 (Bounded signed-digit uniqueness, exact Fourier spectrum, support, and $\ell^1$ norm of $P_j$).**
1. **Zero-relation uniqueness vs. signed-digit injectivity:** *Let $I = \{s, s + 1, \dots, N - 1\}$ ($N - s \ge 1$) and $M \ge 1$.*
   - *If $b \ge M + 1$ and $d = (d_r)_{r \in I} \in \{-M, \dots, M\}^I$ satisfies $\sum_{r \in I} d_r b^r = 0$, then $d = (0, \dots, 0)$.*
   - *Consequently, for $K \ge 1$, the evaluation map $\Phi_b : \{-K, \dots, K\}^I \to \mathbb{Z}$, $\Phi_b(\epsilon) := \sum_{r \in I} \epsilon_r b^r$, is injective whenever $b \ge 2 K + 1$ (and, when $|I| \ge 2$, is injective **if and only if** $b \ge 2 K + 1$).*
2. **Positivity, mass $1$, and single-base spectrum:** *For every $j \ge 1$ and every $b \in [H_j, 2 H_j) \cap \mathbb{Z}$, $P_{j, b}(x) \ge 0$ and $P_j(x) \ge 0$ for all $x \in \mathbb{T}$. Since $b \ge H_j \ge 8 \ge 3 = 2(1) + 1$, $\Phi_{j, b} : \{-1, 0, 1\}^{I_j} \to \mathbb{Z}$ is injective, and*
   ```math
   P_{j, b}(x) = \sum_{\epsilon \in \{-1, 0, 1\}^{I_j}} 2^{-\|\epsilon\|_1} e\big(\Phi_{j, b}(\epsilon) x\big),
   \qquad
   \|\epsilon\|_1 := \sum_{i = s_j}^{N_j - 1} |\epsilon_i|.
   ```
   *In particular, $\widehat{P_{j, b}}(0) = \widehat{P_j}(0) = \int_0^1 P_j(x)\,dx = 1$, $\widehat{P_{j, b}}(h) \in \{0\} \cup \{2^{-1}, \dots, 2^{-L_j}\} \subseteq [0, \frac{1}{2}]$ for all $h \ne 0$ (with $\widehat{P_{j, b}}(b^i) = \frac{1}{2}$, so $\sup_{h \ne 0} |\widehat{P_{j, b}}(h)| = \frac{1}{2}$), and $\widehat{P_j}(h) \in [0, \frac{1}{2}]$ for all $h \ne 0$.*
3. **Exact $\ell^1$ Fourier norm ($2^{L_j}$ vs. $2^{N_j}$):** *Because $\widehat{P_{j, b}}(h) \ge 0$ and $\widehat{P_j}(h) \ge 0$ for every $h \in \mathbb{Z}$,*
   ```math
   \big\|\widehat{P_{j, b}}\big\|_{\ell^1(\mathbb{Z})}
   = \big\|\widehat{P_j}\big\|_{\ell^1(\mathbb{Z})}
   = \sum_{h \in \mathbb{Z}} \widehat{P_j}(h)
   = P_j(0)
   = 2^{L_j} = 2^{\frac{15}{16} N_j} < 2^{N_j}.
   ```
4. **Support of nonzero frequencies of $P_j$ inside $[H_j^{s_j}, D_j]$:** *Every nonzero frequency $h \in \mathrm{supp}(\widehat{P_j}) \setminus \{0\}$ satisfies*
   ```math
   H_j^{s_j} \le |h| \le \frac{(2 H_j - 1)^{N_j} - (2 H_j - 1)^{s_j}}{2 H_j - 2} < \frac{1}{14} D_j < D_j = (2 H_j)^{N_j}.
   ```

*Proof.*
(1) Suppose $d \in \{-M, \dots, M\}^I \setminus \{0\}$ satisfies $\sum_{r \in I} d_r b^r = 0$, and let $r_0 := \min\{r \in I : d_r \ne 0\}$. Dividing by $b^{r_0}$ gives $d_{r_0} = -b \sum_{r > r_0} d_r b^{r - r_0 - 1}$, so $b \mid d_{r_0}$, contradicting $1 \le |d_{r_0}| \le M < b$. Next, $\Phi_b(\epsilon) = \Phi_b(\epsilon') \iff \sum_{r \in I} (\epsilon_r - \epsilon'_r) b^r = 0$ with $\epsilon - \epsilon' \in \{-2K, \dots, 2K\}^I$; if $b \ge 2K + 1$, the first claim with $M = 2K$ forces $\epsilon = \epsilon'$, whereas if $|I| \ge 2$ and $2 \le b \le 2K$, setting $\epsilon_s = \lceil b/2 \rceil \le K$, $\epsilon'_s = -\lfloor b/2 \rfloor \ge -K$ (so $\epsilon_s - \epsilon'_s = b$), $\epsilon_{s+1} = -1, \epsilon'_{s+1} = 0$, and remaining coordinates $0$ yields $\Phi_b(\epsilon) = \Phi_b(\epsilon')$ with $\epsilon \ne \epsilon'$.

(2)–(3) Since $1 + \cos(2\pi b^i x) = \sum_{\epsilon_i \in \{-1, 0, 1\}} 2^{-|\epsilon_i|} e(\epsilon_i b^i x) \ge 0$, expanding the product over $i \in I_j$ gives the displayed formula, and injectivity of $\Phi_{j, b}$ means each frequency $h \in \mathbb{Z}$ receives at most one term $\epsilon \in \{-1, 0, 1\}^{I_j}$. Only $\epsilon = 0$ gives $h = 0$ (weight $2^0 = 1$), and every $\epsilon \ne 0$ has $\|\epsilon\|_1 \ge 1$ (weight $\le 1/2$, attained at $\|\epsilon\|_1 = 1$, i.e. $h = \pm b^i$). Summing the nonnegative coefficients $\widehat{P_j}(h) \ge 0$ over $h \in \mathbb{Z}$ evaluates the finite trigonometric series $P_j(x)$ at $x = 0$, where $1 + \cos(0) = 2$ gives $P_{j, b}(0) = P_j(0) = 2^{L_j} < 2^{N_j}$.

(4) Let $h = \Phi_{j, b}(\epsilon)$ with $b \in [H_j, 2H_j) \cap \mathbb{Z}$ and $\epsilon \in \{-1, 0, 1\}^{I_j} \setminus \{0\}$, and let $i := \max\{r \in I_j : \epsilon_r \ne 0\} \in [s_j, N_j - 1]$ be the highest occupied index ($|\epsilon_i| = 1$).
- If $i = s_j$, then $|h| = b^{s_j} \ge H_j^{s_j}$ (attained at $b = H_j$).
- If $i \ge s_j + 1$, then $b^i \ge b \cdot b^{s_j}$ and $b \ge H_j \ge 8$, so
  ```math
  |h| \ge b^i - \sum_{r = s_j}^{i - 1} b^r = b^i - \frac{b^i - b^{s_j}}{b - 1} = \frac{(b - 2)b^i + b^{s_j}}{b - 1}
  \ge \frac{(b - 2)b + 1}{b - 1} b^{s_j} = \frac{(b - 1)^2}{b - 1} b^{s_j} = (b - 1) b^{s_j} \ge 7 H_j^{s_j} > H_j^{s_j}.
  ```
- For the upper bound, since $b \le 2 H_j - 1$ and $u \mapsto \frac{u^{N_j} - u^{s_j}}{u - 1} = \sum_{r = s_j}^{N_j - 1} u^r$ is strictly increasing on $u > 0$,
  ```math
  |h| \le \sum_{r = s_j}^{N_j - 1} b^r \le \sum_{r = s_j}^{N_j - 1} (2 H_j - 1)^r = \frac{(2 H_j - 1)^{N_j} - (2 H_j - 1)^{s_j}}{2 H_j - 2}
  < \frac{(2 H_j)^{N_j}}{2 H_j - 2} \le \frac{D_j}{14} < D_j
  ```
  because $2 H_j - 2 \ge 14$. $\square$

### 1.3 Frequency Spreading Across Bases in $[H_j, 2 H_j)$

**Theorem 1.3 (Sharp $O(1)$ base count per top exponent and $N_j / H_j$ Fourier decay of $P_j$).** *Fix $j \ge 1$ ($H_j \ge 8$) and any nonzero integer $h \in \mathbb{Z} \setminus \{0\}$.*
1. **Top-power proximity for both signs:** *If $b \in [H_j, 2 H_j) \cap \mathbb{Z}$ satisfies $\widehat{P_{j, b}}(h) \ne 0$, let $\epsilon \in \{-1, 0, 1\}^{I_j} \setminus \{0\}$ be its unique signed-digit vector with $h = \Phi_{j, b}(\epsilon)$ and let $i := \max\{r \in I_j : \epsilon_r \ne 0\} \in [s_j, N_j - 1]$ be its highest occupied index. Then (for both $\epsilon_i = +1$ and $\epsilon_i = -1$)*
   ```math
   \big||h| - b^i\big| \le \frac{b^i - b^{s_j}}{b - 1} < \frac{b^i}{b - 1} \le \frac{b^i}{H_j - 1}.
   ```
2. **Explicit $O(1)$ base count per $(h, i)$:** *For each fixed $h \in \mathbb{Z} \setminus \{0\}$ and fixed $i \in [s_j, N_j - 1]$, **at most $2$** integers $b \in [H_j, 2 H_j)$ can contribute to $\widehat{P_j}(h)$ with highest occupied index $i$ (in fact at most $1$ base when $i = s_j$ or when $i \ge 3$; the bound $2$ is sharp at $i = 2, s = 1$, where $8^2 + 8 = 72 = 9^2 - 9$). Even using only the relaxed inequality $||h| - b^i| \le \frac{b^i}{H_j - 1}$ for arbitrary $i \ge 1$ and $H_j \ge 8$, at most $5$ integers $b \in [H_j, 2 H_j)$ satisfy it for $i = 1$ and at most $3$ for $i \ge 2$.*
3. **Uniform Fourier bound ($C_0 = 1$):** *Consequently,*
   ```math
   \sup_{h \in \mathbb{Z} \setminus \{0\}} \big|\widehat{P_j}(h)\big| \le \frac{L_j}{H_j} = \frac{15}{16}\frac{N_j}{H_j} < \frac{N_j}{H_j}.
   ```

*Proof.*
(1) Write $h = \epsilon_i b^i + \tau$ where $\epsilon_i \in \{-1, +1\}$ and $\tau := \sum_{r = s_j}^{i - 1} \epsilon_r b^r$. By the geometric sum (including $i = s_j$, where $\tau = 0 = \frac{b^{s_j} - b^{s_j}}{b - 1}$),

```math
|\tau| \le \sum_{r = s_j}^{i - 1} b^r = \frac{b^i - b^{s_j}}{b - 1} < \frac{b^i}{b - 1} \le \frac{b^i}{H_j - 1} \le \frac{b^i}{7}.
```

Check both signs of $\epsilon_i$ explicitly:
- If $\epsilon_i = +1$, then $h = b^i + \tau > \frac{6}{7} b^i > 0$, so $|h| = h = b^i + \tau$ and $||h| - b^i| = |\tau|$.
- If $\epsilon_i = -1$, then $h = -b^i + \tau < -\frac{6}{7} b^i < 0$, so $|h| = -h = b^i - \tau$ and $||h| - b^i| = |-\tau| = |\tau|$.

In both cases $||h| - b^i| = |\tau| \le \frac{b^i - b^{s_j}}{b - 1} < \frac{b^i}{b - 1} \le \frac{b^i}{H_j - 1}$.

(2) Fix $h \ne 0$ and $i \in [s_j, N_j - 1]$ ($s_j \ge 1$).
- If $i = s_j$, then $\tau = 0$, so $|h| = b^{s_j}$; since $b \mapsto b^{s_j}$ is strictly increasing on $\mathbb{N}_{\ge 1}$, at most **one** integer $b$ satisfies $b^{s_j} = |h|$.
- If $i \ge s_j + 1$ (so $i \ge 2$), suppose two integers $H_j \le b_1 < b_2 < 2 H_j$ both contribute at top index $i$, and put $m := b_2 - b_1 \in \mathbb{N}_{\ge 1}$. Using $b_2^i - b_1^i = (b_2 - b_1)\sum_{t = 0}^{i - 1} b_2^t b_1^{i - 1 - t}$ (which contains the distinct endpoint terms $t = i - 1$ and $t = 0$ because $i \ge 2$) together with part (1) gives

```math
m\big(b_2^{i - 1} + b_1^{i - 1}\big) \le b_2^i - b_1^i \le \big|b_2^i - |h|\big| + \big||h| - b_1^i\big|
< \frac{b_2}{b_2 - 1} b_2^{i - 1} + \frac{b_1}{b_1 - 1} b_1^{i - 1}
\le \frac{H_j}{H_j - 1}\big(b_2^{i - 1} + b_1^{i - 1}\big).
```

Dividing by $b_2^{i - 1} + b_1^{i - 1} > 0$ yields $m < \frac{H_j}{H_j - 1} \le \frac{8}{7} < 2$, hence $m = b_2 - b_1 = 1$. Thus the diameter of the set of contributing bases is at most $1$, so **at most $2$** integers $b \in [H_j, 2H_j)$ can contribute! (Moreover, when $i \ge 3$ and $b_2 = b_1 + 1$, retaining the middle term $t = i - 2$ adds $b_2^{i-2} b_1 = \frac{b_1}{b_1 + 1} b_2^{i-1} \ge \frac{8}{9} b_2^{i-1} > \frac{2}{7} b_2^{i-1} > \frac{1}{7}(b_2^{i-1} + b_1^{i-1})$, contradiction, so at most **one** base contributes for every $i \ge 3$.)
*(Direct check from the coarser bound $||h| - b^i| \le \frac{b^i}{H_j - 1}$ alone:* For $i = 1$, $b_2 - b_1 \le \frac{b_2 + b_1}{H_j - 1} < \frac{4 H_j}{H_j - 1} \le \frac{32}{7} < 5 \implies b_2 - b_1 \le 4$, at most $5$ bases; for $i \ge 2$, $m(b_2^{i-1} + b_1^{i-1}) \le \frac{b_2^i + b_1^i}{H_j - 1} < \frac{2 H_j}{H_j - 1}(b_2^{i-1} + b_1^{i-1}) \le \frac{16}{7}(b_2^{i-1} + b_1^{i-1}) \implies m \le 2$, at most $3$ bases.)

(3) By Lemma 1.2(2), each $b \in [H_j, 2 H_j)$ contributing to $\widehat{P_j}(h)$ has a **unique** digit vector $\epsilon \in \{-1, 0, 1\}^{I_j} \setminus \{0\}$ (hence a unique highest occupied index $i \in [s_j, N_j - 1]$) and satisfies $0 < \widehat{P_{j, b}}(h) \le \frac{1}{2}$. Partitioning contributing bases by their unique top index $i \in I_j$ gives

```math
0 \le \widehat{P_j}(h)
= \frac{1}{H_j} \sum_{i = s_j}^{N_j - 1} \sum_{\substack{H_j \le b < 2 H_j \\ \mathrm{top}(b, h) = i}} \widehat{P_{j, b}}(h)
\le \frac{1}{H_j} \sum_{i = s_j}^{N_j - 1} 2 \cdot \frac{1}{2}
= \frac{L_j}{H_j} = \frac{15}{16}\frac{N_j}{H_j} < \frac{N_j}{H_j}. \qquad \square
```

### 1.4 Partial Products $\mu_m$, Stabilization, Unique Weak-$*$ Limit $\mu$, Disjoint Shells, and $\exp(-c\sqrt{\log |h|})$ Decay

For $m \ge 0$, set $Q_0(x) := 1$ and $Q_m(x) := \prod_{k = 1}^m P_k(x) \ge 0$, and let $d\mu_m(x) := Q_m(x)\,dx$ on $\mathbb{T}$.

**Theorem 1.4 (Stabilization, unique atomless weak-$*$ limit, disjoint shells, and explicit $\exp(-c\sqrt{\log |h|})$ decay).**
1. **Mass $1$ and finite-stage support:** *For every $m \ge 0$, $\mu_m$ is a Borel probability measure on $\mathbb{T}$ ($\widehat{Q_m}(0) = \int_0^1 Q_m(x)\,dx = 1$), $\widehat{Q_m}(h) \ge 0$ for all $h \in \mathbb{Z}$, $\|\widehat{Q_m}\|_{\ell^1(\mathbb{Z})} = 2^{\sum_{k = 1}^m L_k} \le 2^{\sum_{k = 1}^m N_k}$, and $\mathrm{supp}(\widehat{Q_m}) \subseteq \big[-\sum_{k = 1}^m D_k,\ \sum_{k = 1}^m D_k\big] \cap \mathbb{Z}$.*
2. **Exact Fourier stabilization and unique weak-$*$ limit $\mu$:** *For every $m \ge 1$ and every $h \in \mathbb{Z}$ satisfying $|h| < H_m^{s_m} - \sum_{k < m} D_k$ (in particular, whenever $|h| \le \frac{1}{2} H_m^{s_m}$),*
   ```math
   \widehat{\mu_m}(h) = \widehat{\mu_{m - 1}}(h).
   ```
   *Consequently, $(\mu_m)_{m \ge 1}$ converges weak-$*$ on $\mathbb{T}$ (without passing to any subsequence) to a **unique** Borel probability measure $\mu$ on $\mathbb{T}$, satisfying $\widehat{\mu}(h) = \lim_{m \to \infty} \widehat{\mu_m}(h)$ for every $h \in \mathbb{Z}$.*
3. **Disjoint highest-stage shells and convolution bound:** *Define the shells*
   ```math
   \mathcal{S}_j := \left[ \frac{1}{2} H_j^{s_j},\ 2 D_j \right] \qquad (j \ge 1).
   ```
   *Then $2 D_{j - 1} < \frac{1}{5} H_j^{s_j} < \frac{1}{2} H_j^{s_j}$ for every $j \ge 2$, so the shells $(\mathcal{S}_j)_{j \ge 1}$ are **strictly increasing and pairwise disjoint**. Moreover, $\mathrm{supp}(\widehat{\mu}) \subseteq \{0\} \cup \bigcup_{j = 1}^\infty \{h \in \mathbb{Z} : |h| \in \mathcal{S}_j\}$ (so $\widehat{\mu}(h) = 0$ identically outside these shells), and for every $j \ge 1$ and every $h \in \mathbb{Z}$ with $|h| \in \mathcal{S}_j$,*
   ```math
   0 \le \widehat{\mu}(h) = \widehat{\mu_j}(h) \le 2^{\sum_{k < j} L_k} \sup_{u \ne 0} \big|\widehat{P_j}(u)\big|
   \le 2^{\sum_{k < j} N_k} \cdot \frac{N_j}{H_j}
   \le N_j \exp\left(-\frac{3}{4}\lambda N_j\right).
   ```
   *Combining this bound for $j \ge 2$ (where $N_j > 360{,}448$ already makes $N_j \exp(-\frac{3}{4}\lambda N_j) < \frac{1}{2}$) with the direct stage-$1$ bound $\widehat{\mu}(h) = \widehat{P_1}(h) \le \frac{1}{2}$ from Lemma 1.2(2) (at $N_1 = 512, H_1 = 8$ the intermediate factor $N_1 / H_1 = 64$ exceeds $\frac{1}{2}$) gives $\widehat{\mu}(h) \le \min\big(\frac{1}{2},\, N_j \exp(-\frac{3}{4}\lambda N_j)\big)$ for every $j \ge 1$ and $|h| \in \mathcal{S}_j$.*
4. **Explicit $\exp(-c\sqrt{\log |h|})$ decay and atomlessness:** *For every $j \ge 1$, $\log(2 D_j) < 2 \lambda N_j^2$. Consequently:*
   - *For every $h \in \mathbb{Z}$ with $|h| > 2 D_1$ (and for **every** $h \in \mathbb{Z} \setminus \{0\}$ whenever $N_1 \ge 9600$),*
     ```math
     \big|\widehat{\mu}(h)\big| \le \exp\left(-\frac{\sqrt{\lambda}}{2\sqrt{2}} \sqrt{\log |h|}\right)
     = \exp\left(-\frac{1}{32\sqrt{2}} \sqrt{\log |h|}\right)
     \le \exp\left(-\frac{1}{46} \sqrt{\log |h|}\right),
     ```
     *and in fact for every $h \in \mathbb{Z}$ with $|h| > 2 D_1$ (and for **every** $h \in \mathbb{Z} \setminus \{0\}$ whenever $N_1 \ge 22{,}528$),*
     ```math
     \big|\widehat{\mu}(h)\big| \le \exp\left(-\frac{5\sqrt{\lambda}}{8\sqrt{2}} \sqrt{\log |h|}\right)
     = \exp\left(-\frac{5}{128\sqrt{2}} \sqrt{\log |h|}\right)
     < \exp\left(-\frac{1}{32\sqrt{2}} \sqrt{\log |h|}\right).
     ```
   - *Globally for **every** admissible sequence $(N_j)_{j \ge 1}$ (even if $512 \le N_1 < 9600$) and **every** $h \in \mathbb{Z} \setminus \{0\}$,*
     ```math
     \big|\widehat{\mu}(h)\big| \le \exp\left(-\frac{1}{1250} \sqrt{\log |h|}\right).
     ```
   - *In particular $\lim_{|h| \to \infty} \widehat{\mu}(h) = 0$, so $\mu$ is **atomless** ($\mu(\{x_0\}) = 0$ for every $x_0 \in \mathbb{T}$, including $0 \sim 1$), identifying Borel probability sets on $\mathbb{T}$ and $[0, 1)$ without boundary-atom discrepancy.*

*Proof.*
(1) Induct on $m \ge 0$. The base case $m = 0$ ($Q_0 \equiv 1$) is trivial. Suppose (1) holds at $m - 1 \ge 0$. Since $Q_m = Q_{m - 1} P_m$, $\widehat{Q_m}(h) = \sum_{u \in \mathbb{Z}} \widehat{Q_{m - 1}}(h - u)\widehat{P_m}(u) \ge 0$. By Lemma 1.2(4) and the inductive hypothesis, $\widehat{Q_{m - 1}}(h - u) \ne 0$ and $\widehat{P_m}(u) \ne 0$ imply $|h - u| \le \sum_{k < m} D_k$ and $|u| \le D_m$, so $|h| \le \sum_{k = 1}^m D_k$. At $h = 0$, any $u \in \mathrm{supp}(\widehat{P_m}) \setminus \{0\}$ satisfies $|{-u}| = |u| \ge H_m^{s_m} > 10(1 + \sum_{k < m} D_k) > \sum_{k < m} D_k$ by Lemma 1.2(4) and stage separation, so $\widehat{Q_{m - 1}}(-u) = 0$; hence only $u = 0$ survives and $\widehat{Q_m}(0) = \widehat{Q_{m - 1}}(0)\widehat{P_m}(0) = 1$. Evaluating $Q_m(0) = \prod_{k = 1}^m P_k(0) = 2^{\sum_{k = 1}^m L_k}$ gives $\|\widehat{Q_m}\|_{\ell^1} = 2^{\sum_{k = 1}^m L_k} \le 2^{\sum_{k = 1}^m N_k}$.

(2) In $\widehat{Q_m}(h) = \widehat{Q_{m - 1}}(h)\widehat{P_m}(0) + \sum_{u \ne 0} \widehat{Q_{m - 1}}(h - u)\widehat{P_m}(u)$, if $|h| < H_m^{s_m} - \sum_{k < m} D_k$ (which holds whenever $|h| \le \frac{1}{2} H_m^{s_m}$, since $\sum_{k < m} D_k < \frac{1}{10} H_m^{s_m} < \frac{1}{2} H_m^{s_m}$), then every $u \in \mathrm{supp}(\widehat{P_m}) \setminus \{0\}$ satisfies $|h - u| \ge |u| - |h| \ge H_m^{s_m} - |h| > \sum_{k < m} D_k$, forcing $\widehat{Q_{m - 1}}(h - u) = 0$ and $\widehat{Q_m}(h) = \widehat{Q_{m - 1}}(h)$. Since $H_m^{s_m} \ge 8^{N_m / 16} \ge 8^{2^m / 16} \to \infty$, $\ell(h) := \lim_{m \to \infty} \widehat{\mu_m}(h)$ stabilizes in finitely many steps for every $h \in \mathbb{Z}$. For any trigonometric polynomial $T(x) = \sum_{|h| \le M} c_h e(h x)$, $\int_{\mathbb{T}} T\,d\mu_m = \sum_{|h| \le M} c_h \widehat{\mu_m}(-h)$ stabilizes as $m \to \infty$. For any $f \in C(\mathbb{T})$ and $\eta > 0$, Fejér's theorem supplies a trigonometric polynomial $T$ with $\|f - T\|_\infty < \eta/3$, so $|\int_{\mathbb{T}} f\,d\mu_m - \int_{\mathbb{T}} f\,d\mu_n| \le \frac{2\eta}{3} + |\int_{\mathbb{T}} T\,d\mu_m - \int_{\mathbb{T}} T\,d\mu_n| < \eta$ for all large $m, n$. Hence $\Lambda(f) := \lim_{m \to \infty} \int_{\mathbb{T}} f\,d\mu_m$ exists for every $f \in C(\mathbb{T})$, defining a positive linear functional on $C(\mathbb{T})$ with $\Lambda(1) = 1$. By the Riesz–Markov–Kakutani representation theorem on the compact Hausdorff space $\mathbb{T}$, there exists a unique Borel probability measure $\mu$ on $\mathbb{T}$ representing $\Lambda$, and testing $f(x) = e(-h x)$ gives $\widehat{\mu}(h) = \ell(h)$ for all $h \in \mathbb{Z}$ (with uniqueness also immediate because trigonometric polynomials are uniformly dense in $C(\mathbb{T})$).

(3) For $j \ge 2$, $H_j^{s_j} > 10(1 + \sum_{k < j} D_k) > 10 D_{j - 1}$ implies $2 D_{j - 1} < \frac{1}{5} H_j^{s_j} < \frac{1}{2} H_j^{s_j}$, so $(\mathcal{S}_j)_{j \ge 1}$ are strictly increasing and pairwise disjoint. Fix $h \in \mathbb{Z} \setminus \{0\}$ with $\widehat{\mu}(h) \ne 0$, and choose $m$ with $|h| \le \frac{1}{2} H_{m + 1}^{s_{m + 1}}$ so $\widehat{\mu}(h) = \widehat{Q_m}(h)$. Expanding $\widehat{Q_m}(h) = \sum_{u_1 + \dots + u_m = h} \prod_{k = 1}^m \widehat{P_k}(u_k)$, every nonzero summand has a highest nonconstant index $j := \max\{1 \le k \le m : u_k \ne 0\}$. Then $u_{j + 1} = \dots = u_m = 0$, $H_j^{s_j} \le |u_j| \le D_j$, and $|u_1 + \dots + u_{j - 1}| \le \sum_{k < j} D_k < \frac{1}{10} H_j^{s_j} \le \frac{1}{10} D_j$, so

```math
\frac{1}{2} H_j^{s_j} < \frac{9}{10} H_j^{s_j} \le |u_j| - \sum_{k < j} D_k \le |h| \le |u_j| + \sum_{k < j} D_k < \frac{11}{10} D_j < 2 D_j,
```

i.e. $|h| \in \mathcal{S}_j$. By disjointness of $(\mathcal{S}_r)_{r \ge 1}$, $j$ is uniquely determined by $|h|$ (independent of the summand!), and $|h| \le 2 D_j < \frac{1}{2} H_{j + 1}^{s_{j + 1}}$ implies $\widehat{\mu}(h) = \widehat{Q_j}(h) = \sum_{w \in \mathbb{Z}} \widehat{Q_{j - 1}}(w)\widehat{P_j}(h - w)$. Moreover, $w = h$ cannot appear because $|h| \ge \frac{1}{2} H_j^{s_j} > \sum_{k < j} D_k \implies \widehat{Q_{j - 1}}(h) = 0$. Therefore every nonzero term in the sum has $h - w \ne 0$, and Theorem 1.3(3), part (1), $H_j \ge e^{\lambda N_j}$, and $(\log 2)\sum_{k < j} N_k < \frac{\lambda N_j}{4}$ give

```math
0 \le \widehat{\mu}(h)
\le \|\widehat{Q_{j - 1}}\|_{\ell^1} \cdot \sup_{u \ne 0} \widehat{P_j}(u)
\le 2^{\sum_{k < j} N_k} \cdot \frac{N_j}{H_j}
\le N_j \exp\left(\frac{\lambda N_j}{4} - \lambda N_j\right)
= N_j \exp\left(-\frac{3}{4}\lambda N_j\right).
```

At $j = 1$, $Q_0 \equiv 1$ gives $\widehat{\mu}(h) = \widehat{P_1}(h) \le \frac{1}{2}$ directly by Lemma 1.2(2), while for $j \ge 2$ Lemma 1.1(1) gives $N_j > 360{,}448$ so $N_j \exp(-\frac{3}{4}\lambda N_j) < \frac{1}{2}$; taking the minimum only for $\widehat{\mu}(h)$ itself yields $\widehat{\mu}(h) \le \min\big(\frac{1}{2},\, N_j \exp(-\frac{3}{4}\lambda N_j)\big)$.

(4) By Lemma 1.1(1), $\lambda N_j \ge 2$ and $e^{\lambda N_j} > 7$ for all $j \ge 1$, so $H_j < e^{\lambda N_j} + 1 < \frac{8}{7} e^{\lambda N_j}$ and $2 H_j < \frac{16}{7} e^{\lambda N_j} < e^{\lambda N_j + 1}$. Using $1 \le \frac{1}{2}\lambda N_j$ and $\log 2 < 1 \le \frac{1}{2}\lambda N_j^2$ gives, for every $|h| \in \mathcal{S}_j$,

```math
\log |h| \le \log(2 D_j) = \log 2 + N_j \log(2 H_j) < \log 2 + \lambda N_j^2 + N_j \le \frac{1}{2}\lambda N_j^2 + \lambda N_j^2 + \frac{1}{2}\lambda N_j^2 = 2 \lambda N_j^2,
```

so $N_j > \frac{\sqrt{\log |h|}}{\sqrt{2\lambda}}$. Next:
- $\psi_4(u) := \frac{u}{1024} - \log u$ has derivative $\frac{1}{1024} - \frac{1}{u} > 0$ for $u > 1024$ and $\psi_4(9600) = \frac{75}{8} - \log 9600 > 9.375 - 9.17 > 0$, so $N \le \exp(\frac{1}{4}\lambda N)$ for all $N \ge 9600$.
- $\psi_8(u) := \frac{u}{2048} - \log u$ has derivative $\frac{1}{2048} - \frac{1}{u} > 0$ for $u > 2048$ and $\psi_8(22{,}528) = 11 - \log 22{,}528 > 11 - 10.03 > 0$, so $N \le \exp(\frac{1}{8}\lambda N)$ for all $N \ge 22{,}528$ (certified in exact rational arithmetic in `verify.py`).

By Lemma 1.1(1), **every** $j \ge 2$ satisfies $N_j > 360{,}448 > 22{,}528 > 9600$, yielding for all $j \ge 2$ (and for $j = 1$ as well whenever $N_1 \ge 22{,}528$) and all $|h| \in \mathcal{S}_j$:

```math
\widehat{\mu}(h) \le N_j \exp\left(-\frac{3}{4}\lambda N_j\right)
\le \exp\left(-\frac{5}{8}\lambda N_j\right)
\le \exp\left(-\frac{5\sqrt{\lambda}}{8\sqrt{2}}\sqrt{\log |h|}\right)
= \exp\left(-\frac{5}{128\sqrt{2}}\sqrt{\log |h|}\right),
```

while for $N_1 \ge 9600$ at $j = 1$, $N_1 \exp(-\frac{3}{4}\lambda N_1) \le \exp(-\frac{1}{2}\lambda N_1) \le \exp(-\frac{1}{32\sqrt{2}}\sqrt{\log |h|})$.

For $h \ne 0$ outside $\bigcup_{j \ge 1} \mathcal{S}_j$ (in particular $1 \le |h| < \frac{1}{2} H_1^{s_1}$), $\widehat{\mu}(h) = 0$, so the bound holds trivially. Finally, if $512 \le N_1 < 9600$ and $|h| \in \mathcal{S}_1$, then $\log |h| < 2 \lambda N_1^2 < \frac{2 \cdot 9600^2}{256} = 720{,}000 \implies \sqrt{\log |h|} < 849$, while $\widehat{\mu}(h) = \widehat{P_1}(h) \le \frac{1}{2} = e^{-\log 2} < \exp(-\frac{1}{1250}\sqrt{\log |h|})$ (since $\frac{849}{1250} = 0.6792 < 0.6931 < \log 2$). Thus $|\widehat{\mu}(h)| \le \exp(-\frac{1}{1250}\sqrt{\log |h|})$ holds for **every** $h \in \mathbb{Z} \setminus \{0\}$ without exception. Finally, for any $x_0 \in \mathbb{T}$ and $M \ge 1$, the nonnegative Fejér translate $K_M(x) := \frac{1}{M^2}\big|\sum_{r = 0}^{M - 1} e(r(x - x_0))\big|^2 = \frac{1}{M}\sum_{|h| < M}\big(1 - \frac{|h|}{M}\big) e(h(x - x_0)) \ge 0$ satisfies $K_M(x_0) = 1$, so $\mu(\{x_0\}) \le \int_{\mathbb{T}} K_M(x)\,d\mu(x) \le \frac{1}{M}\sum_{|h| < M}\big(1 - \frac{|h|}{M}\big)|\widehat{\mu}(-h)| \to 0$ as $M \to \infty$. $\square$

### 1.5 Self-Contained Proof of Almost-Sure Absolute Normality Under Stretched-Logarithmic Decay

We prove almost-sure absolute normality simultaneously for $\mu$ ($\alpha = 1/2$) and for all §3 measures $\mu^{(\alpha)}$ ($\alpha \in (0, 1/2)$).

**Theorem 1.5 (Uniform $O(N)$ exponential-sum variance and $\nu$-almost-sure absolute normality).** *Let $\nu$ be any Borel probability measure on $[0, 1)$ such that for constants $C_1 > 0$, $c > 0$, and $\alpha > 0$,*

```math
\big|\widehat{\nu}(m)\big| \le C_1 \exp\big(-c (\log |m|)^\alpha\big) \qquad \forall m \in \mathbb{Z},\ |m| \ge 2.
```

*Then:*
1. *There exists a finite constant $K_0 = K_0(C_1, c, \alpha) < \infty$ (independent of $b$, $h$, and $N$) such that for **every** integer radix $b \ge 2$, **every** nonzero integer $h \in \mathbb{Z} \setminus \{0\}$, and **every** $N \ge 1$,*
   ```math
   \int_{[0, 1)} \left| \sum_{n = 0}^{N - 1} e(h b^n x) \right|^2 d\nu(x) \le K_0 N.
   ```
2. *There exists a Borel set $\Omega_{\mathrm{norm}} \subseteq [0, 1)$ with $\nu(\Omega_{\mathrm{norm}}) = 1$ such that every $x \in \Omega_{\mathrm{norm}}$ is **normal in every integer base $b \ge 2$** (every length-$k$ base-$b$ digit block occurs with limiting frequency $b^{-k}$, $\lim_{N \to \infty} D_N(x; b) = \lim_{N \to \infty} D_N^\star(x; b) = 0$ for all $b \ge 2$, and $\lim_{N \to \infty} R_x(N, \eta) = \infty$ for all four ranges and all $\eta \in (0, 1)$).*

*Proof.*
(1) Write $S_{N; b, h}(x) := \sum_{n = 0}^{N - 1} e(h b^n x)$. Expanding $|S_{N; b, h}(x)|^2$ into diagonal ($n_1 = n_2$) and off-diagonal ($0 \le r < k \le N - 1$) pairs gives

```math
\int_{[0, 1)} |S_{N; b, h}(x)|^2\,d\nu(x)
\le N + 2 \sum_{k = 1}^{N - 1} \sum_{r = 0}^{k - 1} \Big|\widehat{\nu}\big(h(b^k - b^r)\big)\Big|.
```

At $k = 1$ ($r = 0$, one pair), $|\widehat{\nu}(h(b - 1))| \le 1$. For every $k \ge 2$ and $0 \le r \le k - 1$, since $b \ge 2$ and $|h| \ge 1$, we have

```math
\big|h(b^k - b^r)\big| \ge b^k - b^{k - 1} = (b - 1) b^{k - 1} \ge 2^{k - 1} \ge 2,
```

so $(\log |h(b^k - b^r)|)^\alpha \ge c' (k - 1)^\alpha$ where $c' := (\log 2)^\alpha > 0$. Choose an integer $q \ge \lceil 3 / \alpha \rceil$ (so $q \alpha \ge 3$); since $e^u > \frac{u^q}{q!}$ for all $u > 0$, summing over the $k$ values $r \in \{0, \dots, k - 1\}$ at each $k \ge 2$ gives

```math
\sum_{k = 2}^\infty k \exp\big(-c c' (k - 1)^\alpha\big)
= \sum_{m = 1}^\infty (m + 1) \exp(-c c' m^\alpha)
\le \sum_{m = 1}^\infty \frac{2 m \cdot q!}{(c c')^q m^{q \alpha}}
\le \frac{2 \cdot q!}{(c c')^q} \sum_{m = 1}^\infty \frac{1}{m^2} =: M_0(c, \alpha) < \infty.
```

Thus $\int_{[0, 1)} |S_{N; b, h}(x)|^2\,d\nu(x) \le N + 2 + 2 C_1 M_0(c, \alpha) \le K_0 N$ for all $N \ge 1$, with $K_0 := 3 + 2 C_1 M_0(c, \alpha)$.

(2) Fix $b \ge 2$ and $h \in \mathbb{Z} \setminus \{0\}$. Along square lengths $N = m^2$ ($m \ge 1$), Tonelli's theorem and part (1) give

```math
\int_{[0, 1)} \sum_{m = 1}^\infty \left| \frac{S_{m^2; b, h}(x)}{m^2} \right|^2 d\nu(x)
= \sum_{m = 1}^\infty \int_{[0, 1)} \frac{|S_{m^2; b, h}(x)|^2}{m^4}\,d\nu(x)
\le K_0 \sum_{m = 1}^\infty \frac{1}{m^2} < \infty.
```

Hence $\Omega_{b, h} := \{x \in [0, 1) : \lim_{m \to \infty} m^{-2} S_{m^2; b, h}(x) = 0\}$ satisfies $\nu(\Omega_{b, h}) = 1$. For any $N \ge 1$, put $m := \lfloor \sqrt{N} \rfloor \ge 1$, so $m^2 \le N < (m + 1)^2 = m^2 + 2m + 1$ and $0 \le N - m^2 \le 2m$. Then $|S_{N; b, h}(x) - S_{m^2; b, h}(x)| \le N - m^2 \le 2m$, whence

```math
\left| \frac{S_{N; b, h}(x)}{N} \right| \le \frac{|S_{m^2; b, h}(x)|}{m^2} + \frac{2m}{m^2}
= \frac{|S_{m^2; b, h}(x)|}{m^2} + \frac{2}{\lfloor \sqrt{N} \rfloor} \longrightarrow 0 \qquad (N \to \infty)
```

for every $x \in \Omega_{b, h}$. Set $\Omega_{\mathrm{norm}} := \bigcap_{b = 2}^\infty \bigcap_{h \in \mathbb{Z} \setminus \{0\}} \Omega_{b, h}$; as a countable intersection of $\nu$-full-measure sets, $\nu(\Omega_{\mathrm{norm}}) = 1$.

For $x \in \Omega_{\mathrm{norm}}$ and $b \ge 2$, $\frac{1}{N}\sum_{n = 0}^{N - 1} T(T_b^n x) \to \int_0^1 T(t)\,dt$ for every trigonometric polynomial $T$. Given any half-open interval $[u, v) \subseteq [0, 1)$ and $\delta > 0$, sandwich $\mathbf{1}_{[u, v)}$ pointwise on $\mathbb{T}$ between continuous $1$-periodic trapezoids $\phi_- \le \mathbf{1}_{[u, v)} \le \phi_+$ with $\int_0^1 (\phi_+ - \phi_-)\,dt < \delta$, and convolve $\phi_\pm$ with a Fejér kernel $F_K$ so $\|T_\pm - \phi_\pm\|_\infty < \delta$; then $T_- - \delta \le \mathbf{1}_{[u, v)} \le T_+ + \delta$ yields $\lim_{N \to \infty} \frac{1}{N}\#\{0 \le n < N : T_b^n x \in [u, v)\} = v - u$. Under the canonical terminating expansion, each length-$k$ digit word $w = (w_1, \dots, w_k) \in \{0, \dots, b - 1\}^k$ corresponds exactly to $T_b^n x \in [a_w b^{-k}, (a_w + 1)b^{-k})$ ($a_w = \sum_{r = 1}^k w_r b^{k - r}$), proving base-$b$ normality; partitioning $[0, 1)$ into $M$ equal intervals $[r/M, (r + 1)/M)$ gives $\limsup_{N \to \infty} D_N(x; b) \le 2/M \to 0$ as $M \to \infty$, and therefore $\lim_{N \to \infty} P_x(N, \eta) = \infty$ for every $\eta \in (0, 1)$. $\square$

---

## 2. Bad-Base Typicality, Tilted Moments, Continuous Penalty, Koksma Bound, and Singularity

### 2.1 Exact Tilted Moments of $C_{j, b}$ and Magnitude-$3$ Signed-Digit Audit

For $j \ge 1$ and $b \in [H_j, 2 H_j) \cap \mathbb{Z}$, define the late-orbit cosine average

```math
C_{j, b}(x) := \frac{1}{L_j} \sum_{i = s_j}^{N_j - 1} \cos(2\pi b^i x).
```

**Lemma 2.1 (Magnitude-$3$ expansion and exact tilted mean $1/2$ and variance $1/(4 L_j)$).** *Let $I_j = \{s_j, \dots, N_j - 1\}$ ($|I_j| = L_j \ge 1$) and $b \ge 7$ (in particular, any $b \in [H_j, 2 H_j) \cap \mathbb{Z}$ since $H_j \ge 8$).*
1. **Single-coordinate harmonic identities:** *For every $t \in \mathbb{R}$,*
   ```math
   \left(\cos(2\pi t) - \frac{1}{2}\right)\big(1 + \cos(2\pi t)\big) = \frac{1}{2}\cos(2\pi t) + \frac{1}{2}\cos(4\pi t),
   ```
   ```math
   \left(\cos(2\pi t) - \frac{1}{2}\right)^2 \big(1 + \cos(2\pi t)\big) = \frac{1}{4} + \frac{1}{4}\cos(6\pi t) = \frac{1}{4} + \frac{1}{8} e(3t) + \frac{1}{8} e(-3t).
   ```
2. **Full magnitude-$3$ uniqueness and single-stage tilted moments:** *Expanding $R_{j, b}(x) := \big(C_{j, b}(x) - \frac{1}{2}\big)^2 P_{j, b}(x)$ into diagonal ($u = v \in I_j$) and off-diagonal ($u \ne v \in I_j$) terms produces signed-digit vectors $d \in \{-3, -2, -1, 0, 1, 2, 3\}^{I_j}$, whose evaluation map $d \mapsto \sum_{r \in I_j} d_r b^r$ is **injective** because $b \ge 7 = 2 \cdot 3 + 1$ (Lemma 1.2(1)). Only coordinatewise constant terms ($d = 0$) map to frequency $0$, yielding*
   ```math
   \int_0^1 C_{j, b}(x) P_{j, b}(x)\,dx = \frac{1}{2},
   \qquad
   \int_0^1 \left(C_{j, b}(x) - \frac{1}{2}\right)^2 P_{j, b}(x)\,dx = \frac{1}{4 L_j}.
   ```
3. **Exact nonzero frequency support of $R_{j, b}$:** *For every $b \in [H_j, 2 H_j) \cap \mathbb{Z}$ ($H_j \ge 8$),*
   ```math
   \mathrm{supp}\big(\widehat{R_{j, b}}\big) \subseteq \{0\} \cup \big\{h \in \mathbb{Z} : H_j^{s_j} \le |h| \le 3 D_j\big\}
   \quad
   \left(\text{in fact } |h| < \frac{3}{14} D_j < D_j < 3 D_j\right).
   ```

*Proof.*
(1) Put $c := \cos(2\pi t)$. Then $(c - \frac{1}{2})(1 + c) = c^2 + \frac{1}{2}c - \frac{1}{2} = \frac{1 + \cos(4\pi t)}{2} + \frac{1}{2}\cos(2\pi t) - \frac{1}{2} = \frac{1}{2}\cos(2\pi t) + \frac{1}{2}\cos(4\pi t)$, and $(c - \frac{1}{2})^2(1 + c) = c^3 - \frac{3}{4}c + \frac{1}{4} = \frac{1}{4} + \frac{1}{4}(4c^3 - 3c) = \frac{1}{4} + \frac{1}{4}\cos(6\pi t)$.

(2) Write $C_{j, b}(x) - \frac{1}{2} = \frac{1}{L_j}\sum_{u \in I_j} (\cos(2\pi b^u x) - \frac{1}{2})$. Using part (1):
- In $\big(C_{j, b}(x) - \frac{1}{2}\big) P_{j, b}(x) = \frac{1}{L_j}\sum_{u \in I_j} \big(\frac{1}{2}\cos(2\pi b^u x) + \frac{1}{2}\cos(4\pi b^u x)\big)\prod_{r \in I_j \setminus \{u\}} (1 + \cos(2\pi b^r x))$, every expanded exponential $e((\sum_{r \in I_j} d_r b^r) x)$ has $|d_r| \le 2$ and $d_u \in \{-2, -1, +1, +2\} \ne 0$. Since $b \ge 7 > 2$, Lemma 1.2(1) implies $\sum_{r \in I_j} d_r b^r \ne 0$ for every term, so $\int_0^1 (C_{j, b}(x) - \frac{1}{2}) P_{j, b}(x)\,dx = 0$, i.e. $\int_0^1 C_{j, b}(x) P_{j, b}(x)\,dx = \frac{1}{2}\int_0^1 P_{j, b}(x)\,dx = \frac{1}{2}$.
- In $R_{j, b}(x) = \big(C_{j, b}(x) - \frac{1}{2}\big)^2 P_{j, b}(x)$, separating $u = v$ from $u \ne v$ gives
  ```math
  R_{j, b}(x) = \frac{1}{L_j^2} \sum_{u \in I_j} \left(\frac{1}{4} + \frac{1}{4}\cos(6\pi b^u x)\right) \prod_{r \in I_j \setminus \{u\}} \big(1 + \cos(2\pi b^r x)\big)
  + \frac{1}{L_j^2} \sum_{\substack{u, v \in I_j \\ u \ne v}} \prod_{w \in \{u, v\}} \left(\frac{1}{2}\cos(2\pi b^w x) + \frac{1}{2}\cos(4\pi b^w x)\right) \prod_{r \in I_j \setminus \{u, v\}} \big(1 + \cos(2\pi b^r x)\big).
  ```
  Every expanded exponential has digit vector $d \in \{-3, -2, -1, 0, 1, 2, 3\}^{I_j}$. Since $b \ge 7 = 2 \cdot 3 + 1$, Lemma 1.2(1) guarantees that $\{-3, \dots, 3\}^{I_j} \ni d \mapsto \sum_{r \in I_j} d_r b^r$ is **injective** (no two distinct digit vectors collide, and $\sum_{r \in I_j} d_r b^r = 0 \iff d = 0$). In every off-diagonal term ($u \ne v$), $d_u, d_v \in \{-2, -1, +1, +2\}$ are both nonzero, so $d \ne 0$ and its integral vanishes. In each of the $L_j$ diagonal terms ($u = v$), only $d = 0$ (selecting $\frac{1}{4}$ at $u$ and $1$ at every $r \ne u$) vanishes in frequency, contributing $\frac{1}{4}$; hence $\int_0^1 R_{j, b}(x)\,dx = \frac{L_j \cdot (1/4)}{L_j^2} = \frac{1}{4 L_j}$.

*(Remark on exact small-base thresholds, certified in Control (iii):* Zero-frequency isolation alone requires $b \ge 4$ because $|d_r| \le 3$; at $b = 3$ and $L_j \ge 2$, the $L_j - 1$ magnitude-$3$ zero relations $d_u = \pm 3, d_{u + 1} = \mp 1$ ($3 \cdot 3^u - 3^{u + 1} = 0$) survive with weight $2 \cdot \frac{1}{8} \cdot \frac{1}{2} = \frac{1}{8}$ each, strictly perturbing the tilted variance to $\frac{1}{4 L_j} + \frac{L_j - 1}{8 L_j^2} > \frac{1}{4 L_j}$ even though the tilted mean remains $\frac{1}{2}$! For $b \in \{4, 5, 6\}$, zero-isolation holds, **but** nonzero modes of $R_{j, b}$ collide because $b < 7 = 2 \cdot 3 + 1$. Requiring $H_j \ge 8 > 7$ clears both thresholds simultaneously.)

(3) Let $h = \sum_{r \in I_j} d_r b^r$ with $d \in \{-3, \dots, 3\}^{I_j} \setminus \{0\}$ and $8 \le H_j \le b \le 2 H_j - 1$, and let $i := \max\{r \in I_j : d_r \ne 0\} \in [s_j, N_j - 1]$ ($1 \le |d_i| \le 3$).
- If $i = s_j$, $|h| = |d_{s_j}| b^{s_j} \ge b^{s_j} \ge H_j^{s_j}$.
- If $i \ge s_j + 1$, then $b^i \ge b \cdot b^{s_j}$ and $b \ge 8 > 4$, so
  ```math
  |h| \ge |d_i| b^i - 3 \sum_{r = s_j}^{i - 1} b^r \ge b^i - 3 \frac{b^i - b^{s_j}}{b - 1}
  = \frac{(b - 4) b^i + 3 b^{s_j}}{b - 1} \ge \frac{(b - 4)b + 3}{b - 1} b^{s_j}
  = \frac{(b - 1)(b - 3)}{b - 1} b^{s_j} = (b - 3) b^{s_j} \ge 5 H_j^{s_j} > H_j^{s_j}.
  ```
- For the upper bound, $|h| \le 3 \sum_{r = s_j}^{N_j - 1} b^r \le 3 \frac{(2 H_j - 1)^{N_j} - (2 H_j - 1)^{s_j}}{2 H_j - 2} < \frac{3}{14} D_j < D_j < 3 D_j$ (matching the coarse degree bound $\deg(C_{j, b}^2 P_{j, b}) \le 2 \deg(C_{j, b}) + \deg(P_{j, b}) \le 3 D_j$). $\square$

### 2.2 Multi-Stage Moment Preservation and Role of the Factor $10$

**Lemma 2.2 (Exact tilted second moment in the presence of all other stages).** *For every $j \ge 1$, every $m \ge j$, and every $b \in [H_j, 2 H_j) \cap \mathbb{Z}$,*

```math
\int_0^1 \left(C_{j, b}(x) - \frac{1}{2}\right)^2 P_{j, b}(x) \prod_{\substack{1 \le k \le m \\ k \ne j}} P_k(x)\,dx = \frac{1}{4 L_j}.
```

*Proof.* Set $G_{j, b, j}(x) := Q_{j - 1}(x) R_{j, b}(x)$ and recursively $G_{j, b, r}(x) := G_{j, b, r - 1}(x) P_r(x)$ for $r = j + 1, \dots, m$. We prove by induction on $r \in \{j, \dots, m\}$ that

```math
\widehat{G_{j, b, r}}(0) = \frac{1}{4 L_j}
\qquad \text{and} \qquad
\mathrm{supp}\big(\widehat{G_{j, b, r}}\big) \subseteq \left[ -\left(2 D_j + \sum_{k = 1}^r D_k\right),\ 2 D_j + \sum_{k = 1}^r D_k \right] \cap \mathbb{Z}.
```

- *Base case $r = j$:* By Theorem 1.4(1) and Lemma 2.1(2)–(3), $\mathrm{supp}(\widehat{Q_{j - 1}}) \subseteq [-\sum_{k < j} D_k, \sum_{k < j} D_k]$ and $\mathrm{supp}(\widehat{R_{j, b}}) \subseteq \{0\} \cup \{u : H_j^{s_j} \le |u| \le 3 D_j\}$. Thus $\mathrm{supp}(\widehat{G_{j, b, j}}) \subseteq [-(3 D_j + \sum_{k < j} D_k), 3 D_j + \sum_{k < j} D_k] = [-(2 D_j + \sum_{k = 1}^j D_k), 2 D_j + \sum_{k = 1}^j D_k]$. In $\widehat{G_{j, b, j}}(0) = \sum_{u \in \mathbb{Z}} \widehat{Q_{j - 1}}(-u)\widehat{R_{j, b}}(u)$, every $u \in \mathrm{supp}(\widehat{R_{j, b}}) \setminus \{0\}$ has $|{-u}| = |u| \ge H_j^{s_j} > 10(1 + \sum_{k < j} D_k) > \sum_{k < j} D_k$, so $\widehat{Q_{j - 1}}(-u) = 0$; hence $\widehat{G_{j, b, j}}(0) = \widehat{Q_{j - 1}}(0)\widehat{R_{j, b}}(0) = 1 \cdot \frac{1}{4 L_j} = \frac{1}{4 L_j}$.
- *Inductive step $r - 1 \to r$ ($r \ge j + 1$):* Adding $\mathrm{supp}(\widehat{P_r}) \subseteq [-D_r, D_r]$ extends the support bound to $2 D_j + \sum_{k = 1}^r D_k$. In $\widehat{G_{j, b, r}}(0) = \widehat{G_{j, b, r - 1}}(0)\widehat{P_r}(0) + \sum_{u \ne 0} \widehat{G_{j, b, r - 1}}(-u)\widehat{P_r}(u)$, since $j \le r - 1$ implies $D_j \le \sum_{k < r} D_k$, every frequency in $\mathrm{supp}(\widehat{G_{j, b, r - 1}})$ has magnitude at most
  ```math
  2 D_j + \sum_{k < r} D_k \le 3 \sum_{k < r} D_k < 10\left(1 + \sum_{k < r} D_k\right) < H_r^{s_r}.
  ```
  *(This exhibits the exact role of the factor $10$: even against the $3 D_j$ support bound of $R_{j, b}$, all accumulated frequencies below stage $r$ have magnitude $\le 3 \sum_{k < r} D_k < H_r^{s_r}$.)* Therefore $\widehat{G_{j, b, r - 1}}(-u) = 0$ for every $u \in \mathrm{supp}(\widehat{P_r}) \setminus \{0\}$ ($|u| \ge H_r^{s_r}$), leaving $\widehat{G_{j, b, r}}(0) = \widehat{G_{j, b, r - 1}}(0) \cdot 1 = \frac{1}{4 L_j}$. Setting $r = m$ completes the proof. $\square$

### 2.3 Continuous Penalty, Koksma's Inequality, Lower-Rate Upper Bound, and Singularity

**Lemma 2.3 (Self-contained Koksma bound for $\cos(2\pi t)$ under half-open star discrepancy).** *For every $N \ge 1$ and every finite sequence $y_0, \dots, y_{N - 1} \in [0, 1)$, let $D_N^\star := \sup_{0 \le v \le 1} \big|\frac{1}{N}\#\{0 \le n < N : y_n \in [0, v)\} - v\big|$. Then*

```math
\left| \frac{1}{N} \sum_{n = 0}^{N - 1} \cos(2\pi y_n) \right| \le 4 D_N^\star.
```

*Proof.* For any $y \in [0, 1)$, since $y < t \iff y \in [0, t)$ for $t \in [0, 1]$, the fundamental theorem of calculus gives

```math
\cos(2\pi y) = \cos(2\pi) - \int_y^1 \big(-2\pi \sin(2\pi t)\big)\,dt
= 1 + 2\pi \int_0^1 \mathbf{1}_{[0, t)}(y) \sin(2\pi t)\,dt.
```

Similarly, integrating by parts gives $1 + 2\pi \int_0^1 t \sin(2\pi t)\,dt = 1 + \big[-t\cos(2\pi t)\big]_0^1 + \int_0^1 \cos(2\pi t)\,dt = 1 - 1 + 0 = 0$. Averaging over $y = y_0, \dots, y_{N - 1}$ and subtracting $0 = 1 + 2\pi \int_0^1 t \sin(2\pi t)\,dt$ yields the exact identity (valid even at ties or $y_n = 0$):

```math
\frac{1}{N} \sum_{n = 0}^{N - 1} \cos(2\pi y_n)
= 2\pi \int_0^1 \left( \frac{1}{N} \sum_{n = 0}^{N - 1} \mathbf{1}_{[0, t)}(y_n) - t \right) \sin(2\pi t)\,dt.
```

Taking absolute values and noting that $\cos(2\pi t)$ has total variation $\int_0^1 |{-2\pi \sin(2\pi t)}|\,dt = 4\pi \int_0^{1/2} \sin(2\pi t)\,dt = 4$ on $[0, 1]$ gives $\big|\frac{1}{N}\sum_{n = 0}^{N - 1} \cos(2\pi y_n)\big| \le D_N^\star \cdot 4 = 4 D_N^\star$. $\square$

**Theorem 2.4 (Lower-rate upper bound $\le 1/256 < I(1/16)$ across all four ranges).** *There exists a Borel set $\Omega_{\mathrm{full}} \subseteq [0, 1)$ with $\mu(\Omega_{\mathrm{full}}) = 1$ such that every $x \in \Omega_{\mathrm{full}}$ is **normal in every integer base $b \ge 2$** and simultaneously satisfies, for all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*

```math
\liminf_{N \to \infty} \frac{\log R_x(N, 1/16)}{N} \le \lambda = \frac{1}{256} < \frac{1}{128} < I\left(\frac{1}{16}\right).
```

*Proof.* For each $j \ge 1$, define on $\mathbb{T}$ the continuous nonnegative penalty

```math
M_j(x) := \max_{H_j \le b < 2 H_j} C_{j, b}(x),
\qquad
F_j(x) := \left(\frac{1}{2} - M_j(x)\right)_+^2 = \left(\max\left(0,\, \frac{1}{2} - M_j(x)\right)\right)^2.
```

1. **Continuity and pointwise dominance:** Each $C_{j, b}$ is a finite sum of continuous $1$-periodic functions, so $M_j$ (a finite pointwise maximum) and $F_j$ are continuous on $\mathbb{T}$ ($F_j \in C(\mathbb{T})$, $0 \le F_j \le \frac{9}{4}$). For every $x \in \mathbb{T}$ and every $b \in [H_j, 2 H_j) \cap \mathbb{Z}$, $C_{j, b}(x) \le M_j(x)$ implies $\frac{1}{2} - M_j(x) \le \frac{1}{2} - C_{j, b}(x)$; if $\frac{1}{2} - M_j(x) \le 0$ then $F_j(x) = 0 \le (C_{j, b}(x) - \frac{1}{2})^2$, and if $\frac{1}{2} - M_j(x) > 0$ then $0 < \frac{1}{2} - M_j(x) \le \frac{1}{2} - C_{j, b}(x)$ gives $F_j(x) \le (C_{j, b}(x) - \frac{1}{2})^2$. Hence $0 \le F_j(x) \le (C_{j, b}(x) - \frac{1}{2})^2$ pointwise everywhere on $\mathbb{T}$ for every $b \in [H_j, 2 H_j) \cap \mathbb{Z}$.
2. **Termwise opening of $P_j$ and weak-$*$ limit passage:** Let $m \ge j$. Because $P_{j, b}(x) \ge 0$ and $\prod_{1 \le k \le m, k \ne j} P_k(x) \ge 0$ everywhere on $\mathbb{T}$, opening $P_j = H_j^{-1}\sum_{b = H_j}^{2 H_j - 1} P_{j, b}$ termwise and applying Lemma 2.2 to each $b$ yields
   ```math
   \int_{\mathbb{T}} F_j(x)\,d\mu_m(x)
   = \frac{1}{H_j} \sum_{b = H_j}^{2 H_j - 1} \int_0^1 F_j(x) P_{j, b}(x) \prod_{\substack{1 \le k \le m \\ k \ne j}} P_k(x)\,dx
   \le \frac{1}{H_j} \sum_{b = H_j}^{2 H_j - 1} \frac{1}{4 L_j}
   = \frac{1}{4 L_j}.
   ```
   Since $F_j \in C(\mathbb{T})$ and $\mu_m \stackrel{w^*}{\longrightarrow} \mu$ on $\mathbb{T}$ (Theorem 1.4(2)), passing to the limit $m \to \infty$ gives
   ```math
   \int_{\mathbb{T}} F_j(x)\,d\mu(x) = \lim_{m \to \infty} \int_{\mathbb{T}} F_j(x)\,d\mu_m(x) \le \frac{1}{4 L_j}.
   ```
3. **Markov's inequality and Borel–Cantelli:** Define $E_j := \{x \in [0, 1) : M_j(x) \le \frac{2}{5}\}$. On $E_j$, $\frac{1}{2} - M_j(x) \ge \frac{1}{10} > 0$, so $F_j(x) \ge \frac{1}{100}$. By Markov's inequality and $L_j = \frac{15}{16} N_j$ with $N_j \ge 2^j$,
   ```math
   \mu(E_j) \le 100 \int_{[0, 1)} F_j(x)\,d\mu(x) \le \frac{25}{L_j} = \frac{80}{3 N_j} \le \frac{80}{3} \cdot 2^{-j},
   \qquad
   \sum_{j = 1}^\infty \mu(E_j) \le \frac{80}{3} < \infty.
   ```
   By the first Borel–Cantelli lemma, $\Omega_{\mathrm{slow}} := \bigcup_{J = 1}^\infty \bigcap_{j = J}^\infty ([0, 1) \setminus E_j)$ has $\mu(\Omega_{\mathrm{slow}}) = 1$. Put $\Omega_{\mathrm{full}} := \Omega_{\mathrm{norm}} \cap \Omega_{\mathrm{slow}}$ (using Theorem 1.5 with Theorem 1.4(4)), so $\mu(\Omega_{\mathrm{full}}) = 1$.
4. **Full cosine average, Koksma discrepancy failure, and range bound:** Let $x \in \Omega_{\mathrm{full}}$. There exists $j_0(x) \ge 1$ such that for every $j \ge j_0(x)$, some integer base $b_j(x) \in [H_j, 2 H_j) \cap \mathbb{Z}$ satisfies $C_{j, b_j(x)}(x) > \frac{2}{5}$. Using $\cos(2\pi b_j(x)^i x) \ge -1$ on the initial $s_j = \frac{1}{16} N_j$ samples and $L_j = \frac{15}{16} N_j$ on the late samples gives
   ```math
   \frac{1}{N_j} \sum_{i = 0}^{N_j - 1} \cos\big(2\pi b_j(x)^i x\big)
   = \frac{s_j}{N_j}\left(\frac{1}{s_j}\sum_{i = 0}^{s_j - 1} \cos\big(2\pi b_j(x)^i x\big)\right) + \frac{L_j}{N_j} C_{j, b_j(x)}(x)
   > -\frac{1}{16} + \frac{15}{16} \cdot \frac{2}{5} = \frac{5}{16}.
   ```
   Applying Lemma 2.3 to $y_i = T_{b_j(x)}^i x$ ($0 \le i < N_j$, noting $\cos(2\pi y_i) = \cos(2\pi b_j(x)^i x)$) yields
   ```math
   D_{N_j}^\star\big(x; b_j(x)\big) \ge \frac{1}{4}\left|\frac{1}{N_j}\sum_{i = 0}^{N_j - 1} \cos\big(2\pi b_j(x)^i x\big)\right| > \frac{5}{64} > \frac{4}{64} = \frac{1}{16}.
   ```
   Because $b_j(x) \ge H_j \ge 8 \ge 2$ fails star discrepancy at tolerance $\frac{1}{16}$ at length $N_j$, every range $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ satisfies
   ```math
   1 \le R_x\left(N_j, \frac{1}{16}\right) \le B_{\mathrm{star}, x}\left(N_j, \frac{1}{16}\right) \le b_j(x) - 1 < 2 H_j = 2\big\lceil \exp(\lambda N_j) \big\rceil \le 4 \exp(\lambda N_j).
   ```
   Taking logarithms and dividing by $N_j$ gives $0 \le N_j^{-1}\log R_x(N_j, 1/16) < \lambda + (\log 4)/N_j$ for all $j \ge j_0(x)$; letting $j \to \infty$ ($N_j \to \infty$) yields $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) \le \lambda = \frac{1}{256} < \frac{1}{128} < I(\frac{1}{16})$ by Lemma 0.1. $\square$

**Corollary 2.5 (Mutual singularity $\mu \perp \mathrm{Leb}$).** *The measure $\mu$ is mutually singular with respect to Lebesgue measure on $[0, 1)$.*

*Proof.* By Phase 93 A1 ([`Frontier/README.md`](../../../phase93/Frontier/README.md)), $\Omega_{\mathrm{Leb}} := \{x \in [0, 1) : \liminf_{N \to \infty} N^{-1}\log P_x(N, 1/16) \ge I(1/16)\}$ has $\mathrm{Leb}(\Omega_{\mathrm{Leb}}) = 1$. By Theorem 2.4, $\mu(\Omega_{\mathrm{full}}) = 1$ and $\Omega_{\mathrm{full}} \cap \Omega_{\mathrm{Leb}} = \varnothing$ (since $\frac{1}{256} < I(\frac{1}{16})$), so $\mathrm{Leb}(\Omega_{\mathrm{full}}) = 0$ and $\mu \perp \mathrm{Leb}$. $\square$

---

## 3. Sub-Exponential $\alpha \in (0, 1/2)$ Variant, Exponent Sharpness vs. Constants, and Upper-vs-Lower Rate Separation

### 3.1 Zero Lower Rate Under $\exp(-(\log |h|)^\alpha)$ Decay for Every $\alpha \in (0, 1/2)$

**Theorem 3.1 (Sub-exponential variant $\mu^{(\alpha)}$ with zero lower rate).** *Fix any $\alpha \in (0, \frac{1}{2})$ and any $\kappa \in \left(\frac{\alpha}{1 - \alpha}, 1\right)$ (nonempty since $0 < \alpha < \frac{1}{2} \implies 0 < \frac{\alpha}{1 - \alpha} < 1$). Choose multiples $N_j$ of $16$ ($j \ge 1$) with $s_j = N_j / 16$, $L_j = N_j - s_j$, $H_j := \lceil \exp(N_j^\kappa) \rceil$, and $D_j := (2 H_j)^{N_j}$ satisfying*

```math
H_j \ge 8,
\qquad
s_j \ge 2,
\qquad
N_j \ge 2^j,
\qquad
H_j^{s_j} > 10\left(1 + \sum_{k < j} D_k\right),
\qquad
(\log 2) \sum_{k < j} N_k < \frac{1}{4} N_j^\kappa.
```

*Then the weak-$*$ limit $\mu^{(\alpha)} := \lim_{m \to \infty} (\prod_{k = 1}^m P_k)\,dx$ is a unique atomless Borel probability measure on $[0, 1)$ satisfying:*
1. **Eventual $\exp(-A(\log |h|)^\alpha)$ decay:** *For every $A > 0$ (in particular $A = 1$), $\big|\widehat{\mu^{(\alpha)}}(h)\big| \le \exp(-A(\log |h|)^\alpha)$ for all sufficiently large $|h|$ (and $\big|\widehat{\mu^{(\alpha)}}(h)\big| \le C_\alpha \exp(-(\log |h|)^\alpha)$ for all $|h| \ge 2$).*
2. **Almost-sure absolute normality, zero lower rate, and singularity:** *$\mu^{(\alpha)} \perp \mathrm{Leb}$, and for $\mu^{(\alpha)}$-almost every $x \in [0, 1)$, $x$ is normal in every integer base $b \ge 2$ while satisfying for **all four** ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*
   ```math
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/16)}{N} = 0 < I\left(\frac{1}{16}\right).
   ```

*Proof.* Put $u_j := N_j^\kappa$. Existence of $(N_j)_{j \ge 1}$ is immediate by recursion: choose any multiple $N_1 \ge 32$ of $16$ with $\lceil e^{N_1^\kappa} \rceil \ge 8$, i.e. $u_1 > \log 7$ (for example, at $\alpha = \frac{1}{8}$ and $\kappa = \frac{1}{5} \in (\frac{1}{7}, 1)$, $N_1 = 32$ gives $u_1 = 2 > \log 7$, $H_1 = \lceil e^2 \rceil = 8$, $s_1 = 2$, and $H_1^{s_1} = 64 > 10$), and given $N_1, \dots, N_{j - 1}$ choose a multiple $N_j \ge \max(32, 2^j)$ of $16$ large enough that $\frac{1}{4} N_j^\kappa > (\log 2)\sum_{k < j} N_k$ and $H_j^{N_j / 16} > 10(1 + \sum_{k < j} D_k)$ (super-geometric growth $N_j \gg N_{j - 1}^{1/\kappa}$ since $\kappa < 1$).

Lemmas 1.2, 2.1, 2.2, Theorem 1.3, Theorem 1.4(1)–(2), and the disjoint-shell convolution bound $0 \le \widehat{\mu^{(\alpha)}}(h) = \widehat{\mu_j^{(\alpha)}}(h) \le 2^{\sum_{k < j} N_k}(N_j / H_j)$ in Theorem 1.4(3) used only $H_j \ge 8$, $s_j \ge 1$, and $H_j^{s_j} > 10(1 + \sum_{k < j} D_k)$, so they transfer verbatim to $\mu^{(\alpha)}$ (stopping before the final $\lambda N_j$ substitution of Theorem 1.4(3)).
(1) Substituting $H_j \ge e^{u_j}$ and $(\log 2)\sum_{k < j} N_k < \frac{1}{4} u_j$ into $2^{\sum_{k < j} N_k}(N_j / H_j)$ gives $\widehat{\mu^{(\alpha)}}(h) \le N_j \exp(-\frac{3}{4} u_j)$ for all $|h| \in \mathcal{S}_j = [\frac{1}{2} H_j^{s_j}, 2 D_j]$ (and $\widehat{\mu^{(\alpha)}}(h) = \widehat{P_1}(h) \le \frac{1}{2}$ at $j = 1$). Because $H_j = \lceil e^{u_j} \rceil \ge 8$ forces $e^{u_j} > 7$, i.e. $u_j > \log 7 > \frac{7}{4}$, every $j \ge 1$ satisfies $H_j < e^{u_j} + 1 < \frac{8}{7} e^{u_j}$ and $2 H_j < \frac{16}{7} e^{u_j} < e^{u_j + 1}$. Because $s_j \ge 2$ gives $N_j \ge 32$, we also have $1 + \frac{\log 2}{N_j} < \frac{33}{32} < \log 7 < u_j$, so $\log 2 + N_j < N_j u_j$ and hence for **every** $j \ge 1$ and $|h| \in \mathcal{S}_j$:

```math
\log |h| \le \log(2 D_j) < \log 2 + N_j(u_j + 1) < 2 N_j u_j = 2 N_j^{1 + \kappa}
\implies
u_j = N_j^\kappa > \left(\frac{\log |h|}{2}\right)^{\frac{\kappa}{1 + \kappa}}.
```

Because $\kappa > 0$ and $N_j \ge 2^j \to \infty$, $N_j \le \exp(\frac{1}{4} N_j^\kappa)$ holds once $N_j$ passes a fixed threshold $N_*(\kappa)$ (hence for all sufficiently large $j$, including any arbitrarily large continuation past $N_1 = 32$), giving $\widehat{\mu^{(\alpha)}}(h) \le \exp(-\frac{1}{2} u_j) \le \exp\big(-2^{-\frac{1 + 2\kappa}{1 + \kappa}} (\log |h|)^{\frac{\kappa}{1 + \kappa}}\big)$ on every stage with $N_j \ge N_*(\kappa)$. Since $\kappa > \frac{\alpha}{1 - \alpha} \iff \frac{\kappa}{1 + \kappa} > \alpha$, for every $A > 0$ we have $2^{-\frac{1 + 2\kappa}{1 + \kappa}} (\log |h|)^{\frac{\kappa}{1 + \kappa}} \ge A (\log |h|)^\alpha$ for all sufficiently large $|h|$ (while $\widehat{\mu^{(\alpha)}}(h) = 0$ outside $\bigcup_{j \ge 1} \mathcal{S}_j$, and the finitely many stages with $N_j < N_*(\kappa)$ have bounded support $\le \exp(2 N_*(\kappa)^{1+\kappa})$ and $|\widehat{\mu^{(\alpha)}}(h)| \le \frac{1}{2}$, yielding $C_\alpha < \infty$ for all $|h| \ge 2$).

(2) Theorem 1.5 with exponent $\alpha > 0$ gives $\mu^{(\alpha)}$-almost-sure absolute normality. Repeating Theorem 2.4 verbatim gives $1 \le R_x(N_j, 1/16) < 2 H_j \le 4 \exp(N_j^\kappa)$ eventually for $\mu^{(\alpha)}$-a.e. $x$; since $\kappa < 1$,

```math
0 \le \frac{\log R_x(N_j, 1/16)}{N_j} \le N_j^{\kappa - 1} + \frac{\log 4}{N_j} \longrightarrow 0 \qquad (j \to \infty),
```

forcing $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) = 0$ across all four ranges, and $\mu^{(\alpha)} \perp \mathrm{Leb}$ as in Corollary 2.5. $\square$

### 3.2 Sharpness of the Power $1/2$ vs. Threshold Infimum at Fixed Tolerance

Two distinct sharpness questions must not be conflated:

1. **Sharpness of the exponent $\beta = 1/2$ and of the universal quantifier $\forall A > 0$:** Among decay classes $T_\nu(H) := \sup_{|h| \ge H} |\widehat{\nu}(h)| \le \exp(-A (\log H)^\beta)$:
   - For every $\beta = \alpha \in (0, 1/2)$, Theorem 3.1 refutes any positive exponential lower rate even when the decay holds **for every $A > 0$**.
   - At the critical exponent $\beta = 1/2$, Theorem 1.4 + Theorem 2.4 prove that **$\exists c > 0$** ($c = \frac{5}{128\sqrt{2}} > \frac{1}{32\sqrt{2}}$) does **not** suffice to force the Lebesgue rate $I(\epsilon)$, so a sufficient condition at $\beta = 1/2$ must quantify over sufficiently large $A$ (or $\forall A > 0$ uniformly across tolerances and rate slacks).
2. **Threshold infimum $A_*(\epsilon)$ at a fixed tolerance $\epsilon$:** For fixed $\epsilon \in (0, 1)$, define (with empty-set convention $\inf \varnothing := +\infty$)
   ```math
   A_*(\epsilon) := \inf\Big\{A > 0 : \text{every circle probability } \nu \text{ with } T_\nu(H) \le e^{-A\sqrt{\log H}} \text{ eventually satisfies } \liminf_{N \to \infty} N^{-1}\log P_x(N, \epsilon) \ge I(\epsilon)\ \nu\text{-a.e.}\Big\} \in [0, \infty].
   ```
   Because $\mu$ satisfies $T_\mu(H) \le \exp(-\frac{5}{128\sqrt{2}}\sqrt{\log H})$ for all $H > 2 D_1$ (Theorem 1.4(4)) yet fails $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) \ge I(1/16)$ across all four ranges (Theorem 2.4), monotonicity in $A$ excludes every $A \le \frac{5}{128\sqrt{2}}$ from the sufficient set, proving the **strict** lower bound
   ```math
   A_*\left(\frac{1}{16}\right) \ge \frac{5}{128\sqrt{2}} > \frac{1}{32\sqrt{2}}.
   ```
   Conversely, within the fixed exponential cosine family $H_j = \lceil e^{\lambda N_j} \rceil$, nonnegativity of $\widehat{Q_{j - 1}}$ ($\widehat{Q_{j - 1}}(0) = 1$) and the last-place single-digit coefficient $\widehat{P_{j, H_j}}(H_j^{N_j - 1}) = \frac{1}{2}$ force $\widehat{\mu}(H_j^{N_j - 1}) \ge \frac{1}{2 H_j}$ while $\log(H_j^{N_j - 1}) = \lambda N_j^2 + O(N_j)$, so any eventual bound $T_\mu(H) \le e^{-c\sqrt{\log H}}$ for this family satisfies $c \le \sqrt{\lambda}$ ($< \sqrt{I(\epsilon)}$ whenever $\lambda < I(\epsilon)$). On the positive side, Phase 94 A1 ([`Lower/README.md`](../Lower/README.md) §6) proves that any single $c > 0$ forces a positive lower rate $> 0$ (Corollary 2.1) and supplies a finite constant $A(\epsilon, \lambda)$ for each strict slack $\lambda < I(\epsilon)$, with $A(\epsilon, \lambda) \to \infty$ as $\lambda \uparrow I(\epsilon)$ and no single finite $A < \infty$ proved sufficient at the exact rate $I(\epsilon)$. Whether $A_*(1/16)$ is finite and its exact value in $[\frac{5}{128\sqrt{2}}, \infty]$ remain **`Open`**.

### 3.3 Separating Upper and Lower Exponential Rates on the SAME Measure

We now resolve whether suitable stage spacing separates $\limsup_{N \to \infty} N^{-1}\log R_x(N, 1/16)$ from $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16)$ on the **same** measure. Throughout §3.3, define the natural stage frequency scale

```math
T_j := \begin{cases}
\sqrt{\lambda}\, N_j = \frac{1}{16} N_j & \text{for } \nu = \mu\ \left(\lambda = \frac{1}{256}\right), \\[4pt]
N_j^{(1 + \kappa)/2} & \text{for } \nu = \mu^{(\alpha)}\ \left(0 < \alpha < \frac{1}{2},\ \frac{\alpha}{1 - \alpha} < \kappa < 1\right),
\end{cases}
```

and the rate-independent common inter-stage gap intervals $G_j := \big[\lceil j T_{j - 1} \rceil,\ \lfloor T_j / j \rfloor\big] \cap \mathbb{Z}$ ($j \ge 2$), $\mathcal{G} := \bigcup_{j = 2}^\infty G_j$.

**Theorem 3.2 (Unconditional $\limsup$ vs. $\liminf$ separation across all four ranges on $\mu$ and $\mu^{(\alpha)}$).** *In both Theorem 2.4 ($\mu$, $\lambda = \frac{1}{256}$) and Theorem 3.1 ($\mu^{(\alpha)}$, $0 < \alpha < \frac{1}{2}$, $\frac{\alpha}{1 - \alpha} < \kappa < 1$), one can choose the stage sequence $(N_j)_{j \ge 1}$ recursively together with intermediate lengths $M_j \in G_j \cap (N_{j - 1}, N_j)$ ($j \ge 2$) so that on a single full-measure Borel set ($\mu$-a.e., respectively $\mu^{(\alpha)}$-a.e.):*
1. *Every $x$ is normal in every integer base $b \ge 2$;*
2. *Along $(N_j)_{j \ge 1}$, all four ranges satisfy $\liminf_{N \to \infty} N^{-1}\log R_x(N, 1/16) \le \frac{1}{256}$ under $\mu$ (respectively $= 0$ under $\mu^{(\alpha)}$);*
3. *Along $(M_j)_{j \ge 2}$, **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ attain the exact Lebesgue rate:*
   ```math
   \lim_{j \to \infty} \frac{\log P_x(M_j, 1/16)}{M_j}
   = \lim_{j \to \infty} \frac{\log B_x(M_j, 1/16)}{M_j}
   = \lim_{j \to \infty} \frac{\log P_{\mathrm{star}, x}(M_j, 1/16)}{M_j}
   = \lim_{j \to \infty} \frac{\log B_{\mathrm{star}, x}(M_j, 1/16)}{M_j}
   = I\left(\frac{1}{16}\right).
   ```
   *In particular, for every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*
   ```math
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/16)}{N}
   < I\left(\frac{1}{16}\right)
   \le \limsup_{N \to \infty} \frac{\log R_x(N, 1/16)}{N}.
   ```

*Proof.* Put $\epsilon_0 := \frac{1}{16}$. First observe that the uniform variance constant $K_0$ in Theorem 1.5(1) depends **only** on the global decay constants $(C_1, c, \alpha)$: for $\mu$, Theorem 1.4(4) gives $C_1 = 1, c = \frac{1}{1250}, \alpha = \frac{1}{2}$ for **every** admissible sequence $(N_j)_{j \ge 1}$; for $\mu^{(\alpha)}$, choosing $N_1 \ge 32$ once past the explicit onset where $\frac{\kappa}{4} N_1^\kappa > 1$ (so $N \mapsto \frac{1}{4} N^\kappa - \log N$ is strictly increasing on $[N_1, \infty)$), $\frac{1}{4} N_1^\kappa \ge \log N_1$, and $2^{-\frac{1+2\kappa}{1+\kappa}}(\log(\frac{1}{2}H_1^{s_1}))^{\frac{\kappa}{1+\kappa} - \alpha} \ge 1$ gives $C_1 = 1, c = 1$ for **every** admissible continuation $(N_j)_{j \ge 2}$. Thus $K_0$ is fixed **before** the recursion over $j \ge 2$ begins.

Fix also an absolute Fejér grid covering of $\{D_M(x; b) > \epsilon_0\}$ (depending only on $\epsilon_0 = \frac{1}{16}$): set $\Delta_0 := \frac{\epsilon_0}{4} = \frac{1}{64}$, grid denominator $g := 64$, taper width $\delta := \frac{1}{192}$, and degree $K_0^* := \lceil \frac{4}{\delta \Delta_0} \rceil = 49{,}152$. For each grid arc $G = [a, a + L) \pmod 1$ ($a \in \frac{1}{g}\mathbb{Z}/\mathbb{Z}$, $L \in \{\frac{1}{g}, \dots, \frac{g-1}{g}\}$, $L \le 1 - 2\Delta_0$), let $\psi_G := h_G * F_{K_0^*}$ where $h_G$ is the outer trapezoid equal to $1$ on $[a - \delta/2, a + L + \delta/2] \pmod 1$ and ramping linearly to $0$ over width $\delta/2$ on each side. Then $\int_0^1 \psi_G = L + \frac{1}{2}\Delta_0$ and $\mathbf{1}_G \le \psi_G + \frac{1}{(K_0^* + 1)\delta} < \psi_G + \frac{1}{4}\Delta_0$. Whenever $D_M(x; b) > \epsilon_0$, circular arc complementation ([`Frontier/README.md`](../../../phase93/Frontier/README.md) §1) supplies an arc $A$ of length $\ell \in (0, 1 - \epsilon_0)$ with count fraction $> \ell + \epsilon_0$, whose outward $1/g$-rounding $G \supseteq A$ has $L < \ell + 2\Delta_0 \le 1 - 2\Delta_0$ and $\frac{1}{M}\sum_{n = 0}^{M - 1} \psi_G(b^n x) > \ell + \epsilon_0 - \frac{1}{4}\Delta_0 > (L + \frac{1}{2}\Delta_0) + \Delta_0 = \int_0^1 \psi_G + \Delta_0$. Since $|\widehat{\psi_G}(h)| \le 1$ for $1 \le |h| \le K_0^*$, this forces at least one harmonic $1 \le |h| \le K_0^*$ to satisfy $\big|\frac{1}{M} S_{M; b, h}(x)\big| > \frac{\Delta_0}{2 K_0^*} =: \theta_0$. By square-length interpolation $m = \lfloor \sqrt{M} \rfloor$ ($\frac{2}{m} \le \frac{\theta_0}{2}$ once $m \ge \lceil 4/\theta_0 \rceil$) and Chebyshev under Theorem 1.5(1), for **any** integer $B_0 \ge 2$ and **any** $m_0 \ge \lceil 4/\theta_0 \rceil$,

```math
\nu\Big(\big\{x \in [0, 1) : \exists M \ge m_0^2,\ \exists\, 2 \le b \le B_0,\ D_M(x; b) > \epsilon_0\big\}\Big)
\le B_0 \cdot 2 K_0^* \sum_{m = m_0}^\infty \frac{4 K_0}{\theta_0^2 m^2}
\le \frac{16 B_0 K_0^* K_0}{\theta_0^2 m_0},
```

where $\nu \in \{\mu, \mu^{(\alpha)}\}$ — **independently of how $N_j, N_{j + 1}, \dots$ are chosen later**.

Now construct $(M_j, N_j)$ recursively at step $j \ge 2$ given $N_1, \dots, N_{j - 1}$:
1. **Fix $Q_{j - 1}$ and rate brackets:** With $N_1, \dots, N_{j - 1}$ fixed, $Q_{j - 1}(x) = \prod_{k = 1}^{j - 1} P_k(x)$ satisfies $0 \le Q_{j - 1}(x) \le \Lambda_{j - 1} := 2^{\sum_{k < j} L_k}$ everywhere on $\mathbb{T}$. Choose rationals $\lambda_{-, j} \in (0, I(\epsilon_0))$ and $\lambda_{+, j} > I(\epsilon_0)$ with $I(\epsilon_0) - \frac{1}{j} < \lambda_{-, j} < I(\epsilon_0) < \lambda_{+, j} < I(\epsilon_0) + \frac{1}{j}$.
2. **Choose $M_j \ge \max(N_{j - 1} + 1, \lceil j T_{j - 1} \rceil)$:**
   - By Phase 93 A1 Formula (2) ([`Frontier/README.md`](../../../phase93/Frontier/README.md) §3), for every $M \ge 1$, the persistent failure event $\bigcup_{M' \ge M} \bigcup_{2 \le b \le \lfloor e^{\lambda_{-, j} M'} \rfloor} \{x : D_{M'}(x; b) > \epsilon_0\}$ is covered by rational digit cylinders of total Lebesgue measure $\le C_-(\lambda_{-, j}) e^{-c_-(\lambda_{-, j}) M}$ ($c_-(\lambda_{-, j}) > 0$).
   - By Phase 93 A2 Theorem 4.1 ([`Resonance/README.md`](../../../phase93/Resonance/README.md) §§2–4), at rate $\lambda_{+, j} > I(\epsilon_0)$ (fixing degree $K_j^+$ and gap $\Delta_j^+ > 0$ depending only on $\epsilon_0, \lambda_{+, j}$), the event $E_M(\epsilon_0, \lambda_{+, j}) := \{x : D_M^\star(x; b) \le \epsilon_0\ \forall b \in [H_{+, M}, 2 H_{+, M})\}$, $H_{+, M} := \lceil e^{\lambda_{+, j} M} \rceil$, satisfies $T_{M, j}^{\mathrm{upper}}(x) := \frac{(S_M(x) - \mathbb{E}_{\mathrm{Leb}}[S_M])^2}{\frac{1}{4}(\mathbb{E}_{\mathrm{Leb}}[S_M])^2} \ge 1$ pointwise on $E_M(\epsilon_0, \lambda_{+, j})$, where $T_{M, j}^{\mathrm{upper}} \ge 0$ is a nonnegative trigonometric polynomial of degree $\le 2 K_j^+ (2 H_{+, M})^M$ with $\int_0^1 T_{M, j}^{\mathrm{upper}}(x)\,dx \le 4 C_{K_j^+}^* M^2 e^{-(\Delta_j^+ / 3) M}$.
   - Choose an integer $M_j \ge \max(N_{j - 1} + 1, \lceil j T_{j - 1} \rceil)$ so large that **both** $\Lambda_{j - 1} C_-(\lambda_{-, j}) e^{-c_-(\lambda_{-, j}) M_j} \le 2^{-j - 3}$ **and** $\Lambda_{j - 1} \cdot 4 C_{K_j^+}^* M_j^2 e^{-(\Delta_j^+ / 3) M_j} \le 2^{-j - 2}$ (plus $M_j$ past Phase 93 A2's finite onset $N_0(\epsilon_0, \lambda_{+, j})$).
3. **Truncate persistence at $\widetilde{M}_j$ and smooth the finite cylinder union:** Put $B_{0, j} := \lfloor e^{\lambda_{-, j} M_j} \rfloor$, choose $m_{0, j} \ge \max\big(\lceil 4/\theta_0 \rceil,\, \lceil \frac{16 B_{0, j} K_0^* K_0}{\theta_0^2} 2^{j + 2} \rceil\big)$, and set $\widetilde{M}_j := \max(M_j, m_{0, j}^2)$. Then $\nu(\exists M \ge \widetilde{M}_j,\ \exists\, 2 \le b \le B_{0, j},\ D_M(x; b) > \epsilon_0) \le 2^{-j - 2}$. For the **finite** window $M_j \le M \le \widetilde{M}_j$ and $2 \le b \le B_{0, j}$, Phase 93 A1's covering cylinders form a **finite** union $U_j = \bigcup_{\ell = 1}^{R_j} [a_\ell, c_\ell)$ of $R_j$ half-open intervals with $\mathrm{Leb}(U_j) \le C_-(\lambda_{-, j}) e^{-c_-(\lambda_{-, j}) M_j} \le (8 \Lambda_{j - 1})^{-1} 2^{-j}$. If $R_j = 0$ ($U_j = \varnothing$), set $T_j^{\mathrm{lower}}(x) := 0$ ($K_j^- := 0$). If $R_j \ge 1$, choose $0 < \delta_j \le \min\big(\frac{1}{8},\, \frac{2^{-j}}{128 R_j \Lambda_{j - 1}}\big)$ so $4 R_j \delta_j \le (32 \Lambda_{j - 1})^{-1} 2^{-j}$; for each cylinder $[a_\ell, c_\ell)$, let $h_\ell \in C(\mathbb{T})$ equal $1$ on the **extended closed plateau** $[a_\ell - \delta_j, c_\ell + \delta_j] \pmod 1$ and ramp linearly to $0$ over width $\delta_j$ on each side (or $h_\ell \equiv 1$ on $\mathbb{T}$ if $c_\ell - a_\ell + 4\delta_j \ge 1$), so $\int_{\mathbb{T}} h_\ell\,dt \le (c_\ell - a_\ell) + 3\delta_j < (c_\ell - a_\ell) + 4\delta_j$ and every $x \in [a_\ell, c_\ell)$ lies at circular distance $\ge \delta_j$ from $\{h_\ell < 1\}$. Put $h_{U_j} := \max_{1 \le \ell \le R_j} h_\ell \in C(\mathbb{T})$, choose kernel degree $K_j^- := \lceil \frac{2}{\delta_j} \rceil$ so $2(K_j^- + 1)\delta_j > 4$, and set $T_j^{\mathrm{lower}}(x) := \big(1 - \frac{1}{2(K_j^- + 1)\delta_j}\big)^{-1}(h_{U_j} * F_{K_j^-})(x) \ge 0$. Because $\int_{\delta_j \le |u| \le 1/2} F_{K_j^-}(u)\,du < \frac{1}{2(K_j^- + 1)\delta_j} < \frac{1}{4}$, $T_j^{\mathrm{lower}}$ is a nonnegative trigonometric polynomial of degree $\le K_j^-$ satisfying $T_j^{\mathrm{lower}}(x) \ge 1$ everywhere on $U_j$ and
   ```math
   \Lambda_{j - 1}\int_0^1 T_j^{\mathrm{lower}}(x)\,dx
   \le \frac{4}{3}\Lambda_{j - 1}\big(\mathrm{Leb}(U_j) + 4 R_j \delta_j\big)
   \le \frac{4}{3}\left(\frac{1}{8} + \frac{1}{32}\right) 2^{-j}
   = \frac{5}{24}\cdot 2^{-j} < 2^{-j - 2}.
   ```
4. **Choose $N_j > \widetilde{M}_j$ with $T_j \ge j M_j$:** Choose a multiple $N_j > \widetilde{M}_j$ of $16$ satisfying all stage-$j$ constraints of Theorem 2.4 (or Theorem 3.1), $T_j \ge j M_j$ (so $M_j \in G_j$), **and**
   ```math
   \frac{1}{2} H_j^{s_j} > \max\Big(K_j^-,\ 2 K_j^+ \big(2 H_{+, M_j}\big)^{M_j}\Big).
   ```

Now evaluate $\nu$-probabilities at $M_j$! Because $\widehat{\nu}(h) = \widehat{\mu_{j - 1}}(h)$ for all $|h| \le \frac{1}{2} H_j^{s_j}$ (Theorem 1.4(2)) and both $T_j^{\mathrm{lower}} \ge 0$ and $T_{M_j, j}^{\mathrm{upper}} \ge 0$ have degree $< \frac{1}{2} H_j^{s_j}$:

```math
\nu\Big(P_x(M_j, \epsilon_0) < \big\lfloor e^{\lambda_{-, j} M_j} \big\rfloor\Big)
\le \int_{\mathbb{T}} T_j^{\mathrm{lower}}\,d\nu + 2^{-j - 2}
= \int_0^1 T_j^{\mathrm{lower}}(x) Q_{j - 1}(x)\,dx + 2^{-j - 2}
\le \Lambda_{j - 1} \int_0^1 T_j^{\mathrm{lower}}(x)\,dx + 2^{-j - 2}
\le 2^{-j - 1},
```

```math
\nu\Big(B_{\mathrm{star}, x}(M_j, \epsilon_0) \ge 2 \big\lceil e^{\lambda_{+, j} M_j} \big\rceil\Big)
\le \nu\big(E_{M_j}(\epsilon_0, \lambda_{+, j})\big)
\le \int_{\mathbb{T}} T_{M_j, j}^{\mathrm{upper}}\,d\nu
= \int_0^1 T_{M_j, j}^{\mathrm{upper}}(x) Q_{j - 1}(x)\,dx
\le 2^{-j - 2}.
```

Both bounds are summable over $j \ge 2$. By Borel–Cantelli, for $\nu$-a.e. $x$ and all large $j$,

```math
\big\lfloor e^{\lambda_{-, j} M_j} \big\rfloor \le P_x(M_j, \epsilon_0) \le R_x(M_j, \epsilon_0) \le B_{\mathrm{star}, x}(M_j, \epsilon_0) < 2 \big\lceil e^{\lambda_{+, j} M_j} \big\rceil,
```

giving $\lim_{j \to \infty} M_j^{-1}\log R_x(M_j, \epsilon_0) = I(\epsilon_0)$ for all four ranges simultaneously with Theorem 2.4 / Theorem 3.1. $\square$

**Theorem 3.3 (Exact full-sequence persistent $\limsup = I(1/16)$ on $\mu^{(\alpha)}$, common gap set $\mathcal{G}$, and scope of the uniform-tail limitation).**
1. **Exact full-sequence rates for $P_x$ and $P_{\mathrm{star}, x}$ on $\mu^{(\alpha)}$:** *Under Theorem 3.2's measure $\mu^{(\alpha)}$ ($0 < \alpha < \frac{1}{2}$, $\frac{\alpha}{1 - \alpha} < \kappa < 1$), for $\mu^{(\alpha)}$-almost every $x \in [0, 1)$, both persistent ranges $R \in \{P, P_{\mathrm{star}}\}$ satisfy across **all** $N \in \mathbb{N}$:*
   ```math
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/16)}{N} = 0
   \qquad \text{and} \qquad
   \limsup_{N \to \infty} \frac{\log R_x(N, 1/16)}{N} = I\left(\frac{1}{16}\right).
   ```
2. **Sufficient gap intervals, rate-independent common gap set $\mathcal{G}$, non-characterization of shell intersection, and uniform-tail limitation:** *For any fixed $r > I(1/16)$, choose $p \in (0, \frac{15}{16})$, $\tau \in (p + \frac{1}{16}, 1)$ with $D_{\mathrm{KL}}(\tau \,\|\, p) < r$, inner taper width $\rho \in (0, \frac{p}{4})$ with $\tilde{p} = p - 3\rho$ and $D_{\mathrm{KL}}(\tau \,\|\, \tilde{p}) < \lambda' < r$, put $\sigma_0 := \frac{\tau - p - 1/16}{2} > 0$, choose a prefix fraction $d \in \big(0, \frac{\sigma_0}{2(p + 1/16 + \sigma_0)}\big]$ (including the right endpoint $d = \frac{\sigma_0}{2(p + 1/16 + \sigma_0)}$), and fix $\eta := \min\big(\frac{\sigma_0}{2},\, \sigma_0 \exp(-\frac{2 r + 1}{(1 - d)\sigma_0})\big)$ and Fejér degree $K := \lceil \frac{1}{2\rho \eta} \rceil$ before taking $N$ large. For $H = \lceil e^{r N} \rceil$ and $s = \lfloor d N \rfloor$, every nonzero single-base frequency and every far-pair frequency ($|\xi| \ge H^{s - 1}$) of the auxiliary test $W_b^{(s)}$ lies in the closed envelope $[L_N(r, d), U_N(r)] := [H^{s - 1}, 2 K (2 H)^N]$.*
   - **(2a) Fixed-$r$ sufficient gap intervals and restricted $\limsup = I(1/16)$ on $\mathcal{G}$:** *Put $c_1(r) := \frac{1}{8\sqrt{r}}$ and $C_2(r, d) := \frac{3}{\sqrt{d r}}$. For both $\nu = \mu$ ($T_j = \frac{1}{16} N_j$) and $\nu = \mu^{(\alpha)}$ ($T_j = N_j^{(1+\kappa)/2}$), every sufficiently large $j$ and every integer $N \in A_j(r, d) := \big[\lceil C_2(r, d) T_{j - 1} \rceil,\ \lfloor c_1(r) T_j \rfloor\big] \cap \mathbb{Z}$ satisfy $2 D_{j - 1} < L_N(r, d) \le U_N(r) < \frac{1}{2} H_j^{s_j}$, placing $[L_N(r, d), U_N(r)]$ strictly inside the inter-stage spectral gap where $\widehat{\nu}(\xi) = 0$ identically, so on $\mathcal{A}(r, d) := \bigcup_{j \ge 2} A_j(r, d)$ one has the fixed-$r$ bound $\limsup_{N \to \infty, N \in \mathcal{A}(r, d)} N^{-1}\log B_{\mathrm{star}, x}(N, 1/16) \le r$ $\nu$-a.e. Because $d \downarrow 0$ and $C_2(r, d) \to \infty$ as $r \downarrow I(1/16)$, $\mathcal{A}(r, d)$ changes with $r$; however, on the **rate-independent common gap union** $\mathcal{G} = \bigcup_{j = 2}^\infty G_j$ ($G_j = [\lceil j T_{j - 1} \rceil, \lfloor T_j / j \rfloor] \cap \mathbb{Z}$, containing $M_j \in G_j$ by Theorem 3.2), every fixed rational $r > I(1/16)$ satisfies $G_j \subseteq A_j(r, d(r))$ eventually, yielding across **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:*
     ```math
     \limsup_{\substack{N \to \infty \\ N \in \mathcal{G}}} \frac{\log R_x(N, 1/16)}{N} = I\left(\frac{1}{16}\right) \qquad \text{for } \nu\text{-almost every } x \in [0, 1)
     ```
     *(without asserting a pointwise limit throughout $G_j$).*
   - **(2b) Leftover intervals $B_j(r, d)$ vs. actual shell intersection $[L_N, U_N] \cap \mathcal{S}_j \ne \varnothing$:** *The remaining large integers $B_j(r, d) := (\lfloor c_1(r) T_j \rfloor, \lceil C_2(r, d) T_j \rceil) \cap \mathbb{Z}$ are only the lengths left uncovered by those sufficient gap bounds — **not** an exact characterization of intersection with $\mathcal{S}_j = [\frac{1}{2} H_j^{s_j}, 2 D_j]$. Two closed intervals $[L_N, U_N]$ and $\mathcal{S}_j$ intersect if and only if **both** $U_N \ge \frac{1}{2} H_j^{s_j}$ **and** $L_N \le 2 D_j$. Under $N = \lfloor t T_j \rfloor$ ($t > 0$ fixed), $T_j^{-2}(\log L_N, \log U_N) \to (d r t^2, r t^2)$ while $T_j^{-2}(\log(\frac{1}{2} H_j^{s_j}), \log(2 D_j)) \to (\frac{1}{16}, 1)$ on both $\mu$ and $\mu^{(\alpha)}$. Both $t_1 := \frac{3}{16\sqrt{r}}$ and $t_2 := \frac{2}{\sqrt{d r}}$ lie strictly inside $(c_1(r), C_2(r, d))$, yet for all sufficiently large $j$, $N = \lfloor t_1 T_j \rfloor \in B_j(r, d)$ satisfies $U_N < \frac{1}{2} H_j^{s_j}$ (**entirely below** $\mathcal{S}_j$) and $N = \lfloor t_2 T_j \rfloor \in B_j(r, d)$ satisfies $L_N > 2 D_j$ (**entirely above** $\mathcal{S}_j$). On $\mu^{(\alpha)}$, $\frac{1 + \kappa}{2} < 1$ gives $B_j(r, d) \subset (0, N_j)$ eventually for every $(r, d)$. On $\mu$ ($T_j = \frac{1}{16} N_j$), $C_2(r, d) T_j < N_j$ can hold at large $r$, whereas for every squeezing rate $r \in (I(1/16), \frac{9}{1024}]$ Pinsker's inequality forces $d < \frac{1}{30}$ and $\frac{1}{16\sqrt{d r}} > 3 > 1$, so both $B_j(r, d)$ and actual shell intersection extend strictly past $N_j$.*
   - **(2c) Limitation of Phase 94 A2's uniform tail budget and `Open` full-sequence instantaneous upper rate:** *For both $\nu \in \{\mu, \mu^{(\alpha)}\}$, positivity gives $\widehat{\nu}(H_j^{s_j}) \ge \frac{1}{2 H_j}$ for all $j \ge 1$ (with $\widehat{\nu}(H_j^{s_j}) = \frac{1}{2 H_j}$ eventually) and $\widehat{\nu}((2 H_j - 1)^{N_j - 1}) \ge \frac{1}{2 H_j}$, while the test's constant term $a_N := \widehat{W_b^{(s)}}(0) = \Pr(\mathrm{Bin}(N - s, \tilde{p}) \ge \lceil \tau(N - s) \rceil)$ satisfies $-N^{-1}\log a_N \to (1 - d) D_{\mathrm{KL}}(\tau \,\|\, \tilde{p}) > I(1/16)$ strictly. Whenever $L_N(r, d) \le H_j^{s_j}$ (or $L_N(r, d) \le (2 H_j - 1)^{N_j - 1}$), the monotone Fourier tail $T_\nu(L_N(r, d)) \ge \frac{1}{2 H_j}$ violates Phase 94 A2's uniform tail budget $(6 K)^{2 N} T_\nu(L_N(r, d)) \le e^{-4 r N}$ ([`Upper/README.md`](../Upper/README.md) §5) throughout $\{N \in B_j(r, d) : L_N(r, d) \le (2 H_j - 1)^{N_j - 1}\}$ on $\mu^{(\alpha)}$ (and for $N \ge N_j$ with $L_N(r, d) \le (2 H_j - 1)^{N_j - 1}$ on $\mu$ when $r \in (I(1/16), \frac{9}{1024}]$, though $(2 H_j)^{-1} / a_N \to 0$ can occur at shorter lengths $N < N_j$ on $\mu$). This is a limitation of the monotone tail estimate only — not a proved lower bound on $\mathrm{Var}_\nu(\sum_b W_b^{(s)})$, keeping the full-sequence instantaneous upper rates **`Open`**.*

*Proof.* Fix $r > I(\frac{1}{16})$ and choose $p, \tau, \rho, \tilde{p}, \lambda', \sigma_0, d, \eta, K$ in the stated order (before taking $N$ large; cf. [`Upper/README.md`](../Upper/README.md) §§2–4). Put $s := \lfloor d N \rfloor$, $N' := N - s \ge (1 - d) N$, $H := \lceil e^{r N} \rceil$, and $W_b^{(s)}(x) := \Pr(\sum_{i = s}^{N - 1} \mathbf{1}_{U_i < f(T_b^i x)} \ge \lceil \tau N' \rceil \mid x)$ for $b \in [H, 2 H) \cap \mathbb{Z}$, where $f = g * F_K$ has mean $\tilde{p}$ and leakage $< \frac{1}{2(K + 1)\rho} \le \eta$ outside $[0, p)$.
- **Passing-base leakage and constant term $a_N$:** Since $d \le \frac{\sigma_0}{2(p + 1/16 + \sigma_0)}$ gives $1 - d \ge \frac{2(p + 1/16) + \sigma_0}{2(p + 1/16 + \sigma_0)} > \frac{p + 1/16}{p + 1/16 + \sigma_0}$, whenever $D_N^\star(x; b) \le \frac{1}{16}$ the retained count in $[0, p)$ is at most $N(p + \frac{1}{16}) \le \frac{p + 1/16}{1 - d} N' < (p + \frac{1}{16} + \sigma_0) N' = (\tau - \sigma_0) N'$, forcing at least $\sigma_0 N'$ auxiliary successes outside $[0, p)$. Because $(1 - d) D_{\mathrm{KL}}(\sigma_0 \,\|\, \eta) \ge (1 - d)\big(\sigma_0\log\frac{\sigma_0}{\eta} + (1 - \sigma_0)\log(1 - \sigma_0)\big) \ge 2 r + 1 - \frac{1 - d}{e} > 2 r$, Chernoff's bound gives $W_b^{(s)}(x) \le \exp(-N' D_{\mathrm{KL}}(\sigma_0 \,\|\, \eta)) \le e^{-2 r N}$. Meanwhile $a_N = \Pr(\mathrm{Bin}(N', \tilde{p}) \ge \lceil \tau N' \rceil)$ satisfies $-N^{-1}\log a_N \to (1 - d) D_{\mathrm{KL}}(\tau \,\|\, \tilde{p}) \in (I(1/16), \lambda')$ by Chernoff and the modal lower bound ([`Upper/README.md`](../Upper/README.md) §3): specifically $(1 - d)\tau > p + \frac{1}{16} > \tilde{p} + \frac{1}{16}$ implies $z := (1 - d)\tau + d\tilde{p} > \tilde{p} + \frac{1}{16}$, and convexity of $D_{\mathrm{KL}}(\cdot \,\|\, \tilde{p})$ gives $(1 - d) D_{\mathrm{KL}}(\tau \,\|\, \tilde{p}) \ge D_{\mathrm{KL}}(z \,\|\, \tilde{p}) > I(\frac{1}{16})$, while $a_N \ge e^{-\lambda' N'} \ge e^{-\lambda' N}$ for all large $N$.
- **Gap estimates on $A_j(r, d)$ and squeezing on $\mathcal{G}$ (2a):** Once $H \ge 4 K + 2$ and $s \ge 1$, every nonzero single-base row has modulus in $[H^s, K(2 H)^N]$, every pair with exactly one zero row has modulus $\ge H^s > L_N(r, d)$, at most $C_K N^2$ ordered partners $c \in [H, 2 H)$ per base $b$ are near ($|\xi| < L_N(r, d)$), and every far pair's nonzero row terms lie in $[L_N(r, d), U_N(r)] = [H^{s - 1}, 2 K (2 H)^N]$ ([`Upper/README.md`](../Upper/README.md) §§3–4). On **both** $\mu$ ($T_j = \sqrt{\lambda}\, N_j$) and $\mu^{(\alpha)}$ ($T_j = N_j^{(1+\kappa)/2}$), $\log(2 D_{j - 1}) < 2 T_{j - 1}^2$ for all $j \ge 2$ and $\log(\frac{1}{2} H_j^{s_j}) \ge \frac{1}{16} T_j^2 - \log 2 > \frac{1}{32} T_j^2$ for all large $j$, while for $N \in A_j(r, d)$ at large $j$,
  ```math
  \log L_N(r, d) \ge \frac{1}{2} d r N^2 \ge \frac{9}{2} T_{j - 1}^2 > \log(2 D_{j - 1}),
  \qquad
  \log U_N(r) = r N^2 + O_K(N) < 2 r N^2 \le \frac{1}{32} T_j^2 < \log\left(\frac{1}{2} H_j^{s_j}\right).
  ```
  By Theorem 1.4(3), $\widehat{\nu}(\xi) = 0$ identically throughout $(2 D_{j - 1}, \frac{1}{2} H_j^{s_j})$, so $\mathbb{E}_\nu[W_b^{(s)}] = a_N$ and every far covariance vanishes identically! Charging near pairs via $0 \le W_b^{(s)} W_c^{(s)} \le W_b^{(s)}$ bounds $\nu(B_{\mathrm{star}, x}(N, 1/16) \ge 2 H) \le \frac{20 C_K N^2}{H a_N} \le 20 C_K N^2 e^{-(r - \lambda') N}$, which is summable over all $N \in \mathbb{N}$ (hence over $\mathcal{A}(r, d)$ without any charge for interval counts or sizes), giving $\limsup_{N \in \mathcal{A}(r, d)} N^{-1}\log B_{\mathrm{star}, x}(N, 1/16) \le r$ $\nu$-a.e. For each fixed rational $r > I(1/16)$, once $j \ge \max(\lceil C_2(r, d(r)) \rceil, \lceil 1/c_1(r) \rceil)$, we have $G_j \subseteq A_j(r, d(r))$, so $\limsup_{N \in \mathcal{G}} N^{-1}\log B_{\mathrm{star}, x}(N, 1/16) \le r$ $\nu$-a.e.; intersecting countably over rational $r > I(1/16)$ and combining with $M_j \in G_j$ (Theorem 3.2(3)) proves $\limsup_{N \in \mathcal{G}} N^{-1}\log R_x(N, 1/16) = I(1/16)$ for all four ranges.
- **Full-sequence persistent closure on $\mu^{(\alpha)}$ (1):** On $\mu^{(\alpha)}$, $(\log 2) N_{j - 1} < \frac{1}{4} N_j^\kappa$ implies $T_j / T_{j - 1} \to \infty$, so for each fixed rational $r > I(1/16)$ the closed integer intervals $A_j(r, d)$ and intervening leftover sets $B_j(r, d)$ partition all sufficiently large integers. Since $\frac{1 + \kappa}{2} < 1$, every $N \in B_j(r, d)$ eventually satisfies $c_1(r) N_j^{(1+\kappa)/2} < N < C_2(r, d) N_j^{(1+\kappa)/2} < N_j$. On the $\mu^{(\alpha)}$-full-measure set of Theorem 3.1, persistence up to $N_j$ (requiring **no** spectral overlap calculation) gives $1 \le P_x(N, 1/16) \le P_{\mathrm{star}, x}(N, 1/16) \le B_{\mathrm{star}, x}(N_j, 1/16) < 2 H_j \le 4 \exp(N_j^\kappa)$, whence
  ```math
  0 \le \frac{\log P_{\mathrm{star}, x}(N, 1/16)}{N}
  \le \frac{N_j^\kappa + \log 4}{c_1(r) N_j^{(1 + \kappa)/2}} \longrightarrow 0 < r
  ```
  uniformly over $N \in B_j(r, d)$. Thus $\limsup_{N \to \infty} N^{-1}\log P_{\mathrm{star}, x}(N, 1/16) \le r$ across **all** $N \in \mathbb{N}$ $\mu^{(\alpha)}$-a.e.; intersecting countably over rational $r > I(1/16)$ and combining with Theorem 3.2(3) and Theorem 3.1(2) proves part (1).
- **Interior non-intersection witnesses, Pinsker persistence overflow on $\mu$, and uniform-tail limitation (2b)–(2c):** For fixed $t > 0$ and $N = \lfloor t T_j \rfloor$, $\log L_N = (\lfloor d N \rfloor - 1)(r N + O(e^{-r N})) = d r t^2 T_j^2 + O(T_j)$ and $\log U_N = \log(2 K) + N(\log 2 + r N + O(e^{-r N})) = r t^2 T_j^2 + O(T_j)$, while $\log(\frac{1}{2} H_j^{s_j}) = \frac{1}{16} T_j^2 + O(N_j e^{-T_j^2 / N_j}) - \log 2$ and $\log(2 D_j) = T_j^2 + N_j\log 2 + O(1)$, giving the limits $(d r t^2, r t^2)$ and $(\frac{1}{16}, 1)$. At $t_1 = \frac{3}{16\sqrt{r}}$ ($r t_1^2 = \frac{9}{256} < \frac{1}{16}$, $d r t_1^2 > 0$) and $t_2 = \frac{2}{\sqrt{d r}}$ ($d r t_2^2 = 4 > 1$), the strict margins persist after floor/ceiling rounding for all large $j$ (since $T_{j + 1} / T_j > 700$ on $\mu$ and $\to \infty$ on $\mu^{(\alpha)}$, putting $U_{\lfloor t_2 T_j \rfloor} < \frac{1}{2} H_{j + 1}^{s_{j + 1}}$ as well). On $\mu$ for $r \in (I(1/16), \frac{9}{1024}]$, Pinsker's inequality $2(\tau - p)^2 < D_{\mathrm{KL}}(\tau \,\|\, p) < r \le \frac{9}{1024}$ gives $\tau - p < \frac{3}{32\sqrt{2}} < \frac{1}{15}$, so $\sigma_0 = \frac{\tau - p - 1/16}{2} < \frac{1}{480}$ and $d \le \frac{\sigma_0}{2(p + 1/16 + \sigma_0)} < \frac{1/480}{1/16} = \frac{1}{30}$, forcing $256 d r < 256 \cdot \frac{1}{30} \cdot \frac{9}{1024} = \frac{3}{40} < \frac{1}{9}$, i.e. $\frac{1}{\sqrt{d r}} T_j = \frac{1}{16\sqrt{d r}} N_j > 3 N_j > N_j$. Finally, $\widehat{\nu}(H_j^{s_j}) \ge \widehat{Q_{j - 1}}(0) H_j^{-1}\widehat{P_{j, H_j}}(H_j^{s_j}) = \frac{1}{2 H_j}$ (and similarly at $(2 H_j - 1)^{N_j - 1}$); for eventual equality at $H_j^{s_j}$, any other stage-$j$ mode has top index $i \ge s_j + 1$ (modulus $\ge 7 H_j^{s_j}$ by Lemma 1.2(4)) or $i = s_j, b \ge H_j + 1$ (distance $\ge (H_j + 1)^{s_j} - H_j^{s_j} \ge H_j^{s_j - 1}$ from $H_j^{s_j}$), which earlier stages cannot bridge because $\log(\sum_{k < j} D_k) \le \log j + 2 T_{j - 1}^2 < \frac{1}{32} T_j^2 \le (s_j - 1)\log H_j$ eventually. Comparing $(6 K)^{2 N} T_\nu(L_N) \ge \frac{(6 K)^{2 N}}{2 H_j}$ against $e^{-4 r N}$ (and verifying $D_{\mathrm{KL}}(\frac{9}{16} \,\|\, \frac{1}{2}) < \frac{1}{100} < \frac{1}{64}$ for the $r = 1, p = \frac{1}{2}, N = \lfloor N_j / 4 \rfloor$ example on $\mu$, both certified in `verify.py`) yields (2c). $\square$

### 3.4 Package A3 Matrix and First Unsupported Implications

| Decay Hypothesis on Circle Probability $\nu$ | Tolerance Regime | Lower Rate ($\liminf N^{-1}\log R_x$) | Upper Rate ($\limsup N^{-1}\log R_x$) | Effectivity / Witness Scope | Status & Source |
| --- | --- | --- | --- | --- | --- |
| Lebesgue measure ($\widehat{\nu}(h) = 0$ for $h \ne 0$) | All $\epsilon \in (0, 1)$ simultaneously | $= I(\epsilon)$ (all 4 ranges) | $= I(\epsilon)$ (all 4 ranges) | Metric a.e.; explicit rational exceptional bounds | `Paper proof` (Phase 93 A1 & A2) |
| Polynomial decay $\big|\widehat{\nu}(h)\big| \le C_\nu |h|^{-\sigma}$ ($\sigma > 0$) | All $\epsilon \in (0, 1)$ simultaneously | Exponential bases $\ge e^{\eta_0 N}$ proved in Phase 93 Prop. 5.4(1); full lower bound proved in Phase 94 A1 | $\le I(\epsilon)$ (all 4 ranges) | Metric $\nu$-a.e. (includes curved Cantor images) | Upper: `Paper proof` (Phase 93 Thm 5.3); Lower: Phase 94 A1 |
| Existential root-log decay $\exists c > 0,\ \big|\widehat{\nu}(h)\big| \le \exp(-c\sqrt{\log |h|})$ | Fixed $\epsilon = \frac{1}{16}$ | **Fails $I(\epsilon)$:** $\mu \perp \mathrm{Leb}$ has $\liminf \le \frac{1}{256} < I(\frac{1}{16})$ (all 4 ranges), yet $\mu$-a.s. absolutely normal | Rapid spacing gives $\limsup \ge I(\frac{1}{16})$ (all 4 ranges; $= I(\frac{1}{16})$ along $M_j$ and as restricted $\limsup$ on $\mathcal{G}$, $T_j = \frac{1}{16} N_j$; $\le r$ on $\mathcal{A}(r, d)$; full-sequence $\limsup$ `Open`) | Explicit weak-$*$ limit $\mu$; metric $\mu$-a.e. (not an individual computable point) | **`Paper proof` + `Finite certificate` (Theorems 1.4, 1.5, 2.4, 3.2, 3.3)** |
| Sub-critical stretched-log $\forall A > 0,\ \big|\widehat{\nu}(h)\big| \le \exp(-A(\log |h|)^\alpha)$ eventually ($0 < \alpha < \frac{1}{2}$) | Fixed $\epsilon = \frac{1}{16}$ | **Collapses to $0$:** $\mu^{(\alpha)} \perp \mathrm{Leb}$ has $\liminf = 0 < I(\frac{1}{16})$ (all 4 ranges), yet $\mu^{(\alpha)}$-a.s. absolutely normal | **Exact $= I(\frac{1}{16})$** for persistent $P, P_{\mathrm{star}}$ across all $N \in \mathbb{N}$; for $B, B_{\mathrm{star}}$, $\ge I(\frac{1}{16})$ (restricted $\limsup = I(\frac{1}{16})$ on $\mathcal{G}$, $T_j = N_j^{(1+\kappa)/2}$; $\le r$ on $\mathcal{A}(r, d)$; full-sequence $\limsup$ `Open`) | Explicit weak-$*$ limit $\mu^{(\alpha)}$; metric $\mu^{(\alpha)}$-a.e. | **`Paper proof` + `Finite certificate` (Theorems 3.1, 3.2, 3.3)** |

**First unsupported implications (`Open` boundaries from Package A3 alone):**
1. *Fixed-tolerance threshold infimum $A_*(\epsilon)$:* At $\beta = 1/2$ and fixed $\epsilon = 1/16$, Theorems 1.4(4) and 2.4 prove $A_*(1/16) \ge \frac{5}{128\sqrt{2}} > \frac{1}{32\sqrt{2}}$ (with $\inf \varnothing := +\infty$), while Phase 94 A1 supplies finite constants only for strict slacks $\lambda < I(1/16)$; whether $A_*(1/16)$ is finite and its exact value in $[\frac{5}{128\sqrt{2}}, \infty]$ remain **`Open`**.
2. *Full-sequence instantaneous upper rate (and persistent upper rate on $\mu$):* When $[L_N(r, d), U_N(r)]$ genuinely intersects $\mathcal{S}_j = [\frac{1}{2} H_j^{s_j}, 2 D_j]$ ($U_N \ge \frac{1}{2} H_j^{s_j}$ and $L_N \le 2 D_j$), Phase 94 A2's monotone tail budget $(6 K)^{2 N} T_\nu(L_N) \le e^{-4 r N}$ fails where $L_N \le (2 H_j - 1)^{N_j - 1}$ on $\mu^{(\alpha)}$ (and for $N \ge N_j$ at small $r > I(1/16)$ on $\mu$), but no row-weighted covariance lower bound is proved; whether $\limsup_{N \to \infty} N^{-1}\log B_{\mathrm{star}, x}(N, 1/16) = I(1/16)$ across all $N \in \mathbb{N}$ (and likewise for $P, P_{\mathrm{star}}$ on $\mu$) is **`Open`**.
3. *Individual computable witnesses and named constants:* $\mu$ and $\mu^{(\alpha)}$ prove almost-everywhere behavior on singular probability spaces; extracting an oracle-free computable transcendental real with slow lower rate (or inferring anything about $\pi, e, \ln 2, \sqrt{2}$) is completely outside A3.

---

## 4. Dual-Method Zero-Float Verification, Five Mandatory Controls, and Replay

### 4.1 Scope of Finite Computation and Dual Exact Architecture

[`verify.py`](verify.py) uses only the Python standard library, with **zero floating-point literals or operations**, **zero true-division operators `/` or `/=`** (using `Fraction(num, den)` and integer `//` exclusively), and **zero `assert` statements** (all enforced at the AST level by `check_self_ast()` over its own source bytes, including a zero-CR byte check). Polynomial identities and controls are verified using **two distinct exact methods**:

- **Method 1 (Frequency-domain sparse Fourier dictionaries):** Represents trigonometric polynomials as exact `dict[int, Fraction]` maps $h \mapsto \widehat{F}(h) \in \mathbb{Q}$ and multiplies factors by exact discrete dictionary convolution.
- **Method 2 (Spatial-domain pointwise regular-grid quadrature & DFT on $\mathbb{Z}/M\mathbb{Z}$):** Never constructs a Fourier dictionary or performs a convolution. Instead, for dyadic grid sizes $M = 2^r > \deg(F) + |h|$ (strict zero-aliasing check enforced before every evaluation), it evaluates $P_{j, b}(k/M)$, $P_j(k/M)$, and $C_{j, b}(k/M)$ **pointwise at each node $k \in \{0, \dots, M - 1\}$** using an element $\omega_M$ of exact multiplicative order $M$ modulo a **Lucas-certified prime** $p \equiv 1 \pmod M$ ($p_{\mathrm{fast}} = 7 \cdot 17 \cdot 2^{23} + 1 = 998{,}244{,}353$ for bounded denominators and the $147$-bit Pierpoint prime $p_{\mathrm{big}} = 3^{77} \cdot 2^{24} + 1$ for deep powers, both deterministically certified prime inside `verify.py` via Lucas's prime-order test on all prime divisors of $p - 1$). Because $2 Q_{\max} \|\widehat{F}\|_{\ell^1} + 1 < p$ is checked explicitly before every lift, the balanced modular representative in $(-p/2, p/2)$ recovers the **unique exact integer numerator** $Q_{\max} \widehat{F}(h) \in \mathbb{Z}$ and hence the exact `Fraction` in $\mathbb{Q}$. Method 2 is further cross-checked mode-for-mode against **direct cyclotomic quotient ring arithmetic in $\mathbb{Q}[z]/(z^{32} + 1)$** (`cyclotomic_quotient_dft_spectrum`, $33$ nonzero modes at $b = 8, s = 0, N = 2$, exact degree $25$ below the coarse bound $3(1 + 8) = 27$).

**Exact per-method coverage across the multi-stage, spreading, and parameter checks:**
- *Separated $2$-stage product (`Stage 1`: $H_1 = 8, s_1 = 0, N_1 = 2, L_1 = 2$; `Stage 2`: $H_2 = 8, s_2 = 3, N_2 = 5, L_2 = 2$, $H_2^{s_2} = 512 > 170$, $1{,}495$ nonzero modes):* Method 1 verifies mass $1$, exact $\ell^1$ norms $2^{L_j} = 4$ and $2^{L_1 + L_2} = 16$, full low-frequency stabilization across all $|h| \le 256$, edge-mode identities $\widehat{Q_2}(H_2^{s_2}) = \widehat{Q_2}((2 H_2 - 1)^{N_2 - 1}) = \frac{1}{2 H_2}$, and single-stage + coupled tilted moments across all $8 + 8$ bases; Method 2 verifies mass $1$ of $P_1, P_2, Q_2$, $9$ DFT mode probes of $Q_2$, and all $8 + 8$ coupled tilted means $\frac{1}{2}$ and centered second moments $\frac{1}{4 L_j} = \frac{1}{8}$ on $M = 2^{16}$ (handling $b_2 \le 12$) and $M = 2^{18} = 262{,}144$ (handling $b_2 \in \{13, 14, 15\}$, max degree $16 + 15^3 + 3 \cdot 15^4 = 155{,}266 < 262{,}144$).
- *Full-$D_k$ $3$-stage product (`(8, 2, 4)`, `(8, 7, 9)`, `(8, 14, 16)`, $274{,}625$ nonzero modes):* Method 1 verifies mass $1$, $\ell^1$ norm $64$, exact edge modes $\widehat{Q_3}(H_j^{s_j}) = \widehat{Q_3}((2 H_j - 1)^{N_j - 1}) = \frac{1}{16}$, disjointness of $[\frac{1}{2}H_j^{s_j}, 2 D_j]$, the convolution bound on all $274{,}624$ nonzero modes, and $3$-stage tilted variance $\frac{1}{8}$ across $3$ sampled bases $\{8, 11, 15\}$ per stage.
- *Frequency-spreading audit (`(H, s, N) = (8, 1, 5)`):* Visits all $8 \times 3^4 = 648$ digit vectors, skipping the $8$ zero vectors and auditing Theorem 1.3 on all $640$ nonzero placements (both $\pm b^i$ signs), confirming the sharp $2$-base collision at $(h, i) = (72, 2)$ ($8^2 + 8 = 9^2 - 9$) and $\le 1$ base for $i = s$ and all $i \ge 3$.
- *Rational calculus, onset, and §3.3 window/tail scope (`certify_parameters_and_entropy`, `certify_window_and_tail_scope`):* Certifies $10^7 \cdot I(1/16) \in (78192, 78193)$, critical onsets at $N = 512, 9600, 22{,}528$, the boundary subcritical initialization $\alpha = \frac{1}{8}, \kappa = \frac{1}{5}, N_1 = 32$ ($u_1 = 2 > \log 7, H_1 = 8, s_1 = 2$) with a large continuation $N_2 = 32 \cdot 10^{10}$, $494$ rational-cosine Koksma star-discrepancy cases, concrete interior non-intersection witnesses $N = \lfloor \frac{3}{16\sqrt{r}} T_j \rfloor$ (below $\mathcal{S}_j$) and $N = \lfloor \frac{2}{\sqrt{d r}} T_j \rfloor$ (above $\mathcal{S}_j$) alongside midpoint intersection $N = T_j$ on both $\mu$ ($T_j = N_j / 16$) and $\mu^{(\alpha)}$ ($T_j = N_j^{(1+\kappa)/2}$), Pinsker overflow $\frac{1}{16\sqrt{d r}} > 3 > 1$ on $\mu$ for $r \in (I(1/16), \frac{9}{1024}]$, and $D_{\mathrm{KL}}(\frac{9}{16} \,\|\, \frac{1}{2}) < \frac{1}{100} < \frac{1}{64}$.

### 4.2 Summary of the Five Mandatory Decisive Controls

Each of the five mandatory controls has substantive calculations in **both** Method 1 and Method 2 in [`verify.py`](verify.py):

1. **Control (i) — Single unaveraged base (`certify_control_1_unaveraged_base`):** At $H_1 = 8, s_1 = 1, N_1 = 4$ ($L_1 = 3$), Method 1 computes full dictionary spectra showing $\sup_{h \ne 0} |\widehat{P_{1, b}}(h)| = \frac{1}{2}$ for every $b \in \{8, \dots, 15\}$ (zero decay in $H_1$) versus $\sup_{h \ne 0} |\widehat{P_1}(h)| = \frac{1}{16} = \frac{1}{2 H_1}$ after base-averaging, while Method 2 independently verifies unit mass and lifts the extremizing nonzero DFT modes $h = b^1$ ($\frac{1}{2}$) and $h = 72$ ($\frac{1}{16}$) on $M = 2^{13}$.
2. **Control (ii) — Insufficient separation between stages (`certify_control_2_insufficient_separation`):** Pairing `Stage 1` ($H_1 = 8, s_1 = 1, N_1 = 3$, frequencies in $[8, 240]$) with an under-separated `Stage 2` ($H_2 = 9, s_2 = 1, N_2 = 3$, where $H_2^{s_2} = 9 \le 240$) creates cross-stage frequency cancellation $u_1 + u_2 = 0$. Both Method 1 and Method 2 verify total averaged mass $\int_0^1 P_1 P_2^{\mathrm{bad}}\,dx = \frac{55}{48} \ne 1$, broken stabilization $\widehat{P_1 P_2^{\mathrm{bad}}}(9) > \widehat{P_1}(9)$, $b = 9$ single-tilt mass $\int_0^1 P_{1, 9} P_2^{\mathrm{bad}}\,dx = \frac{83}{72} \ne \frac{55}{48}$, perturbed renormalized mean $\frac{45}{83} \ne \frac{1}{2}$, perturbed MSE about $\frac{1}{2}$ both unnormalized ($\frac{9}{64} \ne \frac{1}{8}$) and renormalized ($\frac{81}{664} \ne \frac{1}{8}$), **and** perturbed true centered variance $\frac{81}{664} - (\frac{45}{83} - \frac{1}{2})^2 = \frac{6625}{55112} \ne \frac{1}{8}$.
3. **Control (iii) — Small-base signed-digit collisions (`certify_control_3_small_bases`):** Across $b \in \{2, 3, 4, 5, 6, 7, 8\}$ at $s = 1, N = 3$ ($L = 2$), both Method 1 and Method 2 verify:
   - $b = 2$: perturbs tilted mean ($\frac{5}{8} \ne \frac{1}{2}$), MSE about $\frac{1}{2}$ ($\frac{3}{16} \ne \frac{1}{8}$), **and** true centered variance ($\frac{3}{16} - (\frac{1}{8})^2 = \frac{11}{64} \ne \frac{1}{8}$).
   - $b = 3$: preserves mass $1$ and tilted mean $\frac{1}{2}$ (since $|d_r| \le 2 < 3$), **but** the magnitude-$3$ relation $3 \cdot 3^1 - 1 \cdot 3^2 = 0$ perturbs the centered tilted variance (= MSE about $\frac{1}{2}$) to $\frac{5}{32} = \frac{1}{4 L} + \frac{L - 1}{8 L^2} \ne \frac{1}{8}$, proving why checking signed digits through magnitude $1$ or $2$ is insufficient.
   - $b \in \{4, 5, 6\}$: zero-isolation holds (mean $\frac{1}{2}$, centered variance $\frac{1}{8}$), **but** $\{-3, \dots, 3\}^2$ digit uniqueness fails ($31, 37, 43 < 49$ distinct frequencies; $25, 29, 31 < 33$ modes in $R_{1, b}$; strictly inflated $L^2$ norm $\|R_{1, b}\|_{L^2}^2 > \frac{21}{512}$).
   - $b \in \{7, 8\}$: full $49/49$ injectivity on $\{-3, \dots, 3\}^2$, $33$ collision-free modes, tilted mean $\frac{1}{2}$, centered tilted variance $\frac{1}{8}$, and $\|R_{1, b}\|_{L^2}^2 = \frac{21}{512}$.
4. **Control (iv) — Tilted stage $P_{j, b}$ vs. averaged stage $P_j$ and cross-base coupling (`certify_control_4_tilted_vs_averaged`):** At $H_1 = 8, s_1 = 1, N_1 = 3$ ($L_1 = 2$), both Method 1 and Method 2 verify that a fixed observable $C_{1, 8}$ has mean $\frac{1}{2}$ and MSE $\frac{1}{8}$ around $\frac{1}{2}$ under its matched tilt $P_{1, 8}\,dx$, mean $0$ and MSE $\frac{9}{16}$ under $P_{1, 9}\,dx$ (via $8^2 + 8 = 72 = 9^2 - 9$), mean $0$ and MSE $\frac{1}{2}$ under $P_{1, b}\,dx$ for $b \in \{10, \dots, 15\}$, and mean $\frac{1}{16} \ne \frac{1}{2}$ with MSE $\frac{59}{128} > \frac{1}{4}$ under the **averaged** density $P_1\,dx$, whereas opening $P_1$ termwise yields the exact shell average $\frac{1}{8}$ (paired with pointwise checks of $F_1 \le (C_{1, b} - \frac{1}{2})^2$ at $x = 0$, $x = \frac{1}{2}$, and a strictly positive sub-threshold branch).
5. **Control (v) — Non-independence across separated stages (`certify_control_5_cross_stage_dependence`):** Even when `Stage 1` ($H_1 = 8, s_1 = 0, N_1 = 2$, max frequency $16$) and `Stage 2` ($H_2 = 14, s_2 = 2, N_2 = 4$, $H_2^{s_2} = 196 > 170 = 10(1 + 16)$) satisfy full spectral separation, both Method 1 and Method 2 (using the $147$-bit Pierpoint prime) verify $\mathbb{E}_{\mathrm{Leb}}[P_1 P_2] = 1 = \mathbb{E}_{\mathrm{Leb}}[P_1]\mathbb{E}_{\mathrm{Leb}}[P_2]$ alongside $\mathrm{Cov}_{\mathrm{Leb}}(P_1^{13}, P_2) > 0$ strictly at power $m = 13$ ($13 \times 16 = 208 \ge 196 = 14^2$). Our proof never assumes cross-stage probabilistic independence and uses only bounded-degree zero-frequency isolation.

In addition, `verify.py` executes and counts **$14$ live corruption rejections** ($4$ AST float/div/assert/type-name injections, false entropy-rate claim, false window-characterization claim inside $(c_1 T_j, C_2 T_j)$, under-sized aliased Method 2 grid $M = 16 \le 25$, false single-base decay claim, unseparated stage claim, $b = 3$ and $b = 6$ small-base claims, fixed-base-under-average claim, cross-stage independence claim, and unexpected CLI argument injection).

### 4.3 Exact Replay Commands and Frozen Pins

- **Package base commit:** `954b0438fb6298dbc4b98f697540549ffdd8061d` · **Wave 2 repair base commit:** `31fffd456c9c983c5d3b71f01e29cb1f0acba930` (`research/phase-94-fourier-and-structure`)
- **Verifier [`verify.py`](verify.py) (56,888 B) SHA-256:** `8f9f2c0c7d3d5466324a500427afd5c48a574c23079106554ed54e359bea7f6f`
- **Frozen transcript [`expected.txt`](expected.txt) (1,044 B) SHA-256:** `e9edf2371a86cc97de0efaed4d77967322e1a302e732c4536801b810bd5685e5`

From any working directory (including an isolated empty scratch directory):

```sh
python -I -B notes/phase94/Fourier/Boundary/verify.py
python -I -B -O notes/phase94/Fourier/Boundary/verify.py
python -I -B notes/phase94/Fourier/Boundary/verify.py --check notes/phase94/Fourier/Boundary/expected.txt
```

Both interpreter modes (`-I -B` and `-I -B -O`) must exit with status `0`, emit empty `stderr`, and produce stdout matching [`expected.txt`](expected.txt) byte-for-byte (pure LF line endings).
