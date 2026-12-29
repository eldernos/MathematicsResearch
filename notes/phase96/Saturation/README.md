# Bounded One-Pass Investigation of Finite Fourier Saturation at $\varepsilon = 1/2$: Exact Constants, Concrete Unit-Constant Global Counterexample, and Nonlinear vs. Multi-Base Obstructions

**Verdict:** **`OPEN_WITH_SHARPENED_BOUNDS`** (stopped after one bounded pass per [`docs/phase96-dispatch.md`](../../../docs/phase96-dispatch.md) §D.4).

**Evidence status:** `Paper proof` with `Finite certificate` controls ([`verify.py`](verify.py), [`expected.txt`](expected.txt)); whether $c_{\mathrm{sat}, R}^-(1/2) < \infty$ (finite Fourier saturation) or $c_{\mathrm{sat}, R}^-(1/2) = +\infty$ remains **`Open`** across all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$. Cross-model review is not independent human peer review. Finite computations certify only the finite trigonometric identities, rational enclosures, and negative controls explicitly checked; infinite weak-$*$ limits, almost-sure normality, and asymptotic range rates rest exclusively on the analytical proofs below. No metric or singular-measure theorem here implies anything about any individual unmodified classical constant ($\pi, e, \ln 2, \ln 3, \sqrt{2}, \varphi, \zeta(3)$).

**Package:** Phase 96 · Package D ([`docs/phase96-dispatch.md`](../../../docs/phase96-dispatch.md) §§Common contract, D; Wave 3 repair of [`reviews/phase96/D-review.md`](../../../reviews/phase96/D-review.md) at base `6bfc47a0efd4b2e9d7d2677ef888a6d021883ecb`) · **Wave 1 execution base:** `23ad44dd781d8caf7af8f60f552f241fdf733c00`.

---

## Executive Summary & *BaseRange* Editorial Confirmation

1. **Exact constants, variational asymmetry, and known four-range bounds at $\varepsilon = \frac{1}{2}$ (§1 & §2.1):**
   - For $f(p) := D_{\mathrm{KL}}(p + \frac{1}{2} \,\|\, p)$ on $(0, \frac{1}{2})$, neither the right-boundary limit $\lim_{p \uparrow 1/2} f(p) = \ln 2 \approx 0.693147$ nor the symmetric midpoint value $f(\frac{1}{4}) = D_{\mathrm{KL}}(\frac{3}{4} \,\|\, \frac{1}{4}) = \frac{1}{2}\ln 3 \approx 0.549306$ equals $I(\frac{1}{2})$: Kullback–Leibler reflection asymmetry $f(\frac{1}{2} - p) = D_{\mathrm{KL}}(p \,\|\, p + \frac{1}{2}) \ne f(p)$ gives negative midpoint slope $f'(\frac{1}{4}) = 2\ln 3 - \frac{8}{3} < -\frac{469}{1000} < 0$ and rational curvature $f''(p) = \frac{1}{4 p^2(p + 1/2)} + \frac{1}{4(1 - p)^2(1/2 - p)} > 0$ ($f''(\frac{1}{4}) = \frac{64}{9}$), placing the unique interior minimizer $p_*(\frac{1}{2})$ strictly inside $(\frac{1}{4}, \frac{1}{3})$ as the unique root of $\ln\frac{(2 p_* + 1)(1 - p_*)}{p_*(1 - 2 p_*)} = \frac{1}{2 p_*(1 - p_*)}$, with stationarity-simplified rate $I(\frac{1}{2}) = \frac{2 p_* + 1}{4 p_*(1 - p_*)} - \ln\frac{2(1 - p_*)}{1 - 2 p_*}$ and certified 15-digit enclosures:
     ```math
     p_*\left(\frac{1}{2}\right) \in \left(\frac{324{,}619{,}762{,}202{,}819}{10^{15}},\ \frac{324{,}619{,}762{,}202{,}820}{10^{15}}\right),
     ```
     ```math
     \frac{1}{2} < I\left(\frac{1}{2}\right) \in \left(\frac{532{,}297{,}908{,}891{,}999}{10^{15}},\ \frac{532{,}297{,}908{,}892{,}000}{10^{15}}\right) < \frac{1}{2}\ln 3 < \ln 2,
     ```
     ```math
     1 < \sqrt{2 I\left(\frac{1}{2}\right)} \in \left(\frac{1{,}031{,}792{,}526{,}520{,}714}{10^{15}},\ \frac{1{,}031{,}792{,}526{,}520{,}715}{10^{15}}\right).
     ```
   - Keeping the global ($\mathcal{M}_c^{\mathrm{glob}}$), eventual ($\mathcal{M}_c^{\mathrm{ev}}$), and implicit-constant ($\mathcal{M}_c^{\mathrm{O}}$) critical envelopes strictly distinct as measure classes ($\mathcal{M}_c^{\mathrm{glob}} \subsetneq \mathcal{M}_c^{\mathrm{ev}} \subsetneq \mathcal{M}_c^{\mathrm{O}}$) and defining worst-case lower-rate saturation $c_{\mathrm{sat}, R}^-(1/2)$ separately from upper-rate and two-sided limit saturation (without claiming different numerical values, since the two-sided threshold equals the maximum of the one-sided thresholds), all four ranges satisfy $\lim_{c \downarrow 0} \lambda_{-, R}(c, 1/2) / c^2 = \frac{1}{2}$, reversed threshold ordering
     ```math
     \sqrt{2 I(1/2)} \le c_{\mathrm{sat}, B_{\mathrm{star}}}^-(1/2) = c_{\mathrm{sat}, P_{\mathrm{star}}}^-(1/2) \le c_{\mathrm{sat}, B}^-(1/2) = c_{\mathrm{sat}, P}^-(1/2) \le +\infty,
     ```
     an explicit finite star-vs-extreme separation control ($16$ symmetric centered points achieving $D_{16}^\star = \frac{83}{256} \le \frac{1}{2} < \frac{83}{128} = 2 D_{16}^\star = D_{16}$), and a **fully effective large-$c$ doubly-exponential gap bound** (Theorem 1.3): with certified small-base rate $\lambda_0(1/2) = 10^{-7}$ at $c = 1$, $b_1(1/2) = \frac{1}{10{,}000}$, and $c_1(1/2) = 140{,}000$, every $c \ge 140{,}000$ and all four ranges satisfy
     ```math
     0 \le I\left(\frac{1}{2}\right) - \lambda_{-, R}\left(c, \frac{1}{2}\right) \le e^2 \exp\left({-}\exp\left(\frac{c}{10{,}000}\right)\right).
     ```
2. **Concrete closed-form zero-leakage global unit-constant counterexample $\mu \in \mathcal{M}_1^{\mathrm{glob}}$ at $\varepsilon = \frac{1}{2}$ (Proposition 2.1):**
   - Because single-order Fejér pairs $(\psi_d, B_d)$ saturate at tilted mean $\mu_* = \frac{d(2d + 1)}{3(d + 1)^2} < \frac{2}{3}$ (capping $c < \sqrt{4 I(1/2)/3} < 0.85 < 1$ at $\varepsilon = \frac{1}{2}$), pairing a zero-leakage degree-$254$ Jackson minorant $\psi_{\mathrm{J}}(t) \le \mathbf{1}_{[0, 1/128)}(t)$ ($m_1 = 128$) with a degree-$1022$ Jackson bump $B_{\mathrm{J}}(t) \ge \frac{1}{512}$ ($m_2 = 512$, common shift $t_0 = \frac{1}{256}$) raises the exact rational tilted mean to $\mu_* = \frac{77{,}442{,}867{,}631{,}060{,}319}{80{,}294{,}198{,}096{,}097{,}280} > \frac{241}{250} = 0.964$, giving an explicit atomless singular $\mu$-a.s. absolutely normal probability measure $\mu \perp \mathrm{Leb}$ satisfying **globally with unit constant $c = 1$** ($N_1 \ge 16{,}000$):
     ```math
     \big|\widehat{\mu}(h)\big| \le \exp\big({-}\sqrt{\log |h|}\big) \quad (\forall h \in \mathbb{Z} \setminus \{0\}),
     \qquad
     \liminf_{N \to \infty} \frac{\log R_x(N, 1/2)}{N} \le \frac{133}{250} < I\left(\frac{1}{2}\right)\ (\mu\text{-a.e.})
     ```
     across all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$.
3. **One-pass audit of nonlinear positive mechanisms (§3) and correlated multi-base negative mechanisms (§4), with exact first failed implications:**
   - *Positive side (§3):* We prove (i) an exact $s$-th forward finite-difference formula for the $M$-dimensional Fourier transform of multilinear auxiliary-coin polynomials (Proposition 3.1, together with rescaling and threshold-lowering conversions into genuine pointwise majorants of $\mathbf{1}_{E_M}$ on the Fejér-smoothed outer-indicator family), a quantitative conjugate-Dirichlet Wiener-algebra lower bound $\|\widehat{Q}\|_{\ell^1(\mathbb{Z})} \ge \frac{w}{\pi}\log(1/\eta) - O(1)$ valid for **every** 1D polynomial majorant of an indicator jump (Proposition 3.2(1)), and a ceiling-step Lagrange $\Omega(M)$ degree floor for binomial/auxiliary-coin and separated-cylinder polynomial tests (Proposition 3.2(2)); (ii) uniform $\ell^2(\mathbb{Z})$ boundedness $\|\widehat{Q_J}\|_{\ell^2(\mathbb{Z})} = O(1)$ (and Fejér–Riesz factor norm $< 1$) evading `BA-370` on the test-function side, paired with the method-specific $\sqrt{2 K (2 K + 1)^{r - s_1}}$ loss in the pointwise-$T_\mu$ Cauchy–Schwarz upper estimate when $\widehat{\mu} \notin \ell^2(\mathbb{Z})$ (Proposition 3.3); and (iii) a single-base 2-sparse Fourier upper bound whose final modulus estimate ignores Fourier phases (Proposition 3.4).
   - *Negative side (§4):* We test correlated multi-base perturbations restricting stage $j$ to an early prefix of length $\lfloor \delta N_j \rfloor$ ($\delta \ll 1/c^2$), proving (i) under **nonnegative Fourier coefficients $\widehat{B} \ge 0$** ($\widehat{B}(1) > 0$), DC mass inflation $\widehat{\Pi_j}(0) > 1$ and $|\xi| = 1$ leakage in $i = 1$ binomial subset products (contrasted with an explicit signed-second-harmonic counterexample achieving $\widehat{\Pi}(0) = \frac{2{,}146{,}304{,}045}{2{,}147{,}483{,}648} < 1$ despite $B \ge \frac{1}{2}$ and $\widehat{B}(1) = \frac{1}{8} > 0$), plus exact $(s + 1)$-th forward-difference radix-power zero relations (using digits up to $\binom{s + 1}{\lfloor (s + 1)/2 \rfloor}$) and unit-digit symmetric-difference zero relations for subset sizes $\lceil \delta N_j + \alpha\log N_j \rceil \le r \le \lfloor H_j / 2 \rfloor$ ($\alpha > \delta / \lambda$) (Proposition 4.1); (ii) the **conditional dilution-vs-concentration balance** under $\deg(P_j) < H_j^{m_j + 1}$ (Theorem 4.2): each fixed base obeys the exact Lebesgue late-orbit KL tail bound (implying $K_j \ge \exp((1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p) N_j - o(N_j))$ **for a predetermined base list of size $K_j$ or under a post-selection conditional tail bound**, whereas an explicit $|S(x)| = 1$ adaptive base-selection counterexample achieves late-hit probability $\frac{13{,}646{,}940{,}111}{73{,}205{,}000{,}000} > \exp(-2 D_{\mathrm{KL}}(199/200 \,\|\, 199/500))$ and refutes unconditional per-sample necessity), and under that count hypothesis plus a quantitative negative-part bound over all $H_j$ bases, stage-uniform dilution $\Omega(K_j / H_j)$ caps $c = O(\sqrt{\delta}) \to 0$ (while $K_j = 1$ fixed-bump averages with $\delta\log L_B < \lambda$ fall into $\mu \ll \mathrm{Leb}$); (iii) single-base pair-difference survival $\widehat{P_b^{\mathrm{corr}}}(b^m - b) = |\widehat{B}(1)|^2$ under translation averaging (Proposition 4.3); and (iv) single-stage lower triangularity (with nonzero diagonal) and column diagonal dominance $\max_{b \in \mathcal{B}} |\widehat{P_j}(b^{i_*})| \ge \frac{2(1 - \eta_0)(1 + 2\eta_0)}{9 H_j}$ (specializing to $\frac{20}{81 H_j}$ at $\eta_0 = \frac{1}{3}$ and vanishing as $\eta_0 \uparrow 1$) across arbitrary complex base weights $\sum |\theta_b| \ge 1$ for shifted degree-$2$ bumps when ($i_* = 2, H_j \ge 6$) or ($i_* \ge 3, H_j > 2 \cdot 2^{i_*}$) (Proposition 4.4).
4. **Confirmation of prior *BaseRange* editorial clearance:**
   - Registered [`GF-674`](../../phase94/Fourier/Lower/README.md) ([`Upper/README.md`](../../phase94/Fourier/Upper/README.md)), [`GF-675`](../../phase94/Fourier/Boundary/README.md) (`BA-364`, retaining qualifications `R1`–`R7` of [`reviews/phase94/A3-recheck.md`](../../../reviews/phase94/A3-recheck.md)), and [`GF-689`](../../phase95/Critical/README.md) (`BA-370`, [`reviews/phase95/D-signoff.md`](../../../reviews/phase95/D-signoff.md)), together with **expanded *BaseRange*** (noting that Figure 14's non-visual `META["alt"]` text in [`scripts/figures/fig_fourier_decay_threshold.py`](../../../scripts/figures/fig_fourier_decay_threshold.py) line 57 already carries `"universal forall A > 0 at beta = 1/2"`), **retain their full prior editorial clearance with `0` mathematical defects and `0` release holds**.

---

## 1. Exact Framework, Envelope Separation, and $\varepsilon = 1/2$ Constants (§D.1)

### 1.1 Four Ranges, Three Distinct Critical Envelopes, and Lower-Rate vs. Two-Sided Thresholds

Identify $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ with $[0, 1)$ via $t \mapsto \{t\} := t - \lfloor t \rfloor$, using terminating expansions at $b$-adic rationals ($y_i := \{b^i x\}$ for $0 \le i < N$, integer $b \ge 2$). Extreme discrepancy $D_N(x; b)$ tests all half-open intervals $[u, v) \subseteq [0, 1)$; star discrepancy $D_N^\star(x; b)$ tests initial intervals $[0, v)$. Passing at tolerance $\varepsilon = \frac{1}{2}$ means $\le \frac{1}{2}$ (equality passes); failing means $> \frac{1}{2}$. All logarithms are natural ($\log = \ln$).

The four contiguous passing-base ranges taking values in $\mathbb{N}_{\ge 1} \cup \{\infty\}$ are:
- $B_x(N, 1/2) := \sup\{B \ge 1 : D_N(x; b) \le \frac{1}{2}\ \forall\, 2 \le b \le B\}$ (instantaneous extreme),
- $B_{\mathrm{star}, x}(N, 1/2) := \sup\{B \ge 1 : D_N^\star(x; b) \le \frac{1}{2}\ \forall\, 2 \le b \le B\}$ (instantaneous star),
- $P_x(N, 1/2) := \inf_{M \ge N} B_x(M, 1/2)$ (persistent extreme),
- $P_{\mathrm{star}, x}(N, 1/2) := \inf_{M \ge N} B_{\mathrm{star}, x}(M, 1/2)$ (persistent star).

Write $\underline{\rho}_R(x, 1/2) := \liminf_{N \to \infty} N^{-1}\log R_x(N, 1/2)$ and $\overline{\rho}_R(x, 1/2) := \limsup_{N \to \infty} N^{-1}\log R_x(N, 1/2)$. Pointwise everywhere on $[0, 1)$, persistence preserves lower rates (`GF-689` §1.2):

```math
0 \le \underline{\rho}_P(x, 1/2) = \underline{\rho}_B(x, 1/2)
\le \underline{\rho}_{P_{\mathrm{star}}}(x, 1/2) = \underline{\rho}_{B_{\mathrm{star}}}(x, 1/2).
```

For a Borel probability measure $\mu$ on $\mathbb{T}$, put $e(t) := e^{2\pi i t}$, $\widehat{\mu}(h) := \int_{\mathbb{T}} e(-h x)\,d\mu(x)$ ($h \in \mathbb{Z}$), and $T_\mu(H) := \sup_{|h| \ge H} |\widehat{\mu}(h)|$ ($H \ge 1$). At fixed $c > 0$, keep the three critical measure classes **strictly distinct**:

```math
\mathcal{M}_c^{\mathrm{glob}} := \Big\{\mu : \forall h \in \mathbb{Z} \setminus \{0\},\ \big|\widehat{\mu}(h)\big| \le e^{-c\sqrt{\log |h|}}\Big\},
```

```math
\mathcal{M}_c^{\mathrm{ev}} := \Big\{\mu : \exists H_0 \ge 1,\ \forall H \ge H_0,\ T_\mu(H) \le e^{-c\sqrt{\log H}}\Big\},
```

```math
\mathcal{M}_c^{\mathrm{O}} := \Big\{\mu : \exists C_\mu < \infty,\ \forall H \ge 1,\ T_\mu(H) \le C_\mu e^{-c\sqrt{\log H}}\Big\}.
```

By `GF-689` Proposition 1.1, $\mathcal{M}_c^{\mathrm{glob}} \subsetneq \mathcal{M}_c^{\mathrm{ev}} \subsetneq \mathcal{M}_c^{\mathrm{O}}$ strictly, whereas Lebesgue convex dilution $\nu_\theta = (1 - \theta)\mathrm{Leb} + \theta \mu$ ($\theta = C_\mu^{-1} \in (0, 1)$ for $C_\mu > 1$) makes the class-infimum worst-case lower rates identical across all three envelopes for each $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$:

```math
\lambda_{-, R}(c, 1/2) := \inf_{\mu \in \mathcal{M}_c^{\mathrm{O}}} \mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, 1/2)
= \inf_{\mu \in \mathcal{M}_c^{\mathrm{ev}}} \mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, 1/2)
= \inf_{\mu \in \mathcal{M}_c^{\mathrm{glob}}} \mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, 1/2),
```

while single-law singular $\mu$-a.e. counterexamples ($\mu \perp \mathrm{Leb}$ with $\underline{\rho}_R(x, 1/2) \le \lambda < I(1/2)$ $\mu$-a.e.) genuinely separate $\mathcal{M}_c^{\mathrm{glob}}$ from $\mathcal{M}_c^{\mathrm{ev}}$ and $\mathcal{M}_c^{\mathrm{O}}$ because $0 < \theta < 1$ destroys mutual singularity ($\nu_\theta \not\perp \mathrm{Leb}$) and reduces the bad-set mass $\nu_\theta(\{\underline{\rho}_R(\cdot, 1/2) < I(1/2)\})$ from $1$ to $\theta \in (0, 1)$ (leaving mass $1 - \theta > 0$ at $I(1/2)$). Similarly, define the worst-possible upper exponential rate via the class supremum of essential suprema,

```math
\lambda_{+, R}(c, 1/2) := \sup_{\mu \in \mathcal{M}_c^{\mathrm{O}}} \mathrm{ess\,sup}_\mu\, \overline{\rho}_R(\cdot, 1/2).
```

With $\inf \varnothing := +\infty$, the **worst-case lower-rate saturation threshold**

```math
c_{\mathrm{sat}, R}^-(1/2) := \inf\Big\{c > 0 : \lambda_{-, R}(c, 1/2) = I(1/2)\Big\} \in [0, \infty]
```

addresses a different question from the upper-rate threshold $c_{\mathrm{sat}, R}^+(1/2) := \inf\{c > 0 : \lambda_{+, R}(c, 1/2) = I(1/2)\}$ and the two-sided limit threshold $c_{\mathrm{sat}, R}^{\mathrm{lim}}(1/2) = \max\big(c_{\mathrm{sat}, R}^-(1/2), c_{\mathrm{sat}, R}^+(1/2)\big)$ (without implying different numerical values: $c_{\mathrm{sat}, R}^{\mathrm{lim}}(1/2)$ necessarily equals at least one of $c_{\mathrm{sat}, R}^-(1/2)$ and $c_{\mathrm{sat}, R}^+(1/2)$, and all three coincide if, for example, $c_{\mathrm{sat}, R}^-(1/2) = c_{\mathrm{sat}, R}^+(1/2) = +\infty$). Because $\lambda_{-, P}(c, 1/2) = \lambda_{-, B}(c, 1/2) \le \lambda_{-, P_{\mathrm{star}}}(c, 1/2) = \lambda_{-, B_{\mathrm{star}}}(c, 1/2) \le I(1/2)$, saturation for $P$ or $B$ implies saturation for $P_{\mathrm{star}}$ and $B_{\mathrm{star}}$, reversing the threshold order:

```math
c_{\mathrm{sat}, B_{\mathrm{star}}}^-(1/2) = c_{\mathrm{sat}, P_{\mathrm{star}}}^-(1/2)
\le c_{\mathrm{sat}, B}^-(1/2) = c_{\mathrm{sat}, P}^-(1/2).
```

**Lemma 1.1 (Star-vs-extreme separation at $\varepsilon = 1/2$).** *The standard comparison $D_N^\star(x; b) \le D_N(x; b) \le 2 D_N^\star(x; b)$ implies $B_x(N, 1/2) \ge B_{\mathrm{star}, x}(N, 1/4)$ and $\lambda_{-, P}(c, 1/2) \ge \lambda_{-, B_{\mathrm{star}}}(c, 1/4)$, which does not collapse $\lambda_{-, P}(c, 1/2)$ and $\lambda_{-, B_{\mathrm{star}}}(c, 1/2)$ at intermediate $c$. Concretely, the $N = 16$ centered symmetric points $x_k := \frac{5}{16} + \frac{3(2k + 1)}{256}$ ($0 \le k < 16$, satisfying $x_k + x_{15 - k} = 1$ inside $(\frac{5}{16}, \frac{11}{16})$) achieve exact star passage and strict extreme failure at $\varepsilon = \frac{1}{2}$:*

```math
D_{16}^\star = \frac{83}{256} < \frac{1}{2} < \frac{83}{128} = 2 D_{16}^\star = D_{16}.
```

*Proof.* At the lowest point $x_0 = \frac{83}{256}$ and highest point $x_{15} = \frac{173}{256}$, $\sup_{0 \le v \le 1} E_{16}([0, v)) = \max_{0 \le k < 16}\big(\frac{k + 1}{16} - x_k\big) = 1 - \frac{173}{256} = \frac{83}{256}$ (attained at $k = 15$, since $\frac{k + 1}{16} - x_k = \frac{10 k - 67}{256}$ increases linearly with $k$), while $\inf_{0 \le u \le 1} E_{16}([0, u)) = \min_{0 \le k < 16}\big(\frac{k}{16} - x_k\big) = -\frac{83}{256}$ (attained at $k = 0$, since $\frac{10 k - 83}{256}$ increases with $k$). Hence $D_{16}^\star = \frac{83}{256} < \frac{1}{2}$ and $D_{16} = \sup_v E_{16}([0, v)) - \inf_u E_{16}([0, u)) = \frac{83}{256} - (-\frac{83}{256}) = \frac{83}{128} > \frac{1}{2}$ (certified in [`verify.py`](verify.py)). $\square$

### 1.2 Rigorous Variational Characterization of $I(1/2)$ and Exclusion of $\ln 2$ and $\frac{1}{2}\ln 3$

**Proposition 1.2 (Exact variational characterization and rational enclosures of $I(1/2)$).** *Define $f : (0, \frac{1}{2}) \to (0, \infty)$ by*

```math
f(p) := D_{\mathrm{KL}}\left(p + \frac{1}{2} \,\middle\|\, p\right)
= \left(p + \frac{1}{2}\right)\log\frac{p + 1/2}{p} + \left(\frac{1}{2} - p\right)\log\frac{1/2 - p}{1 - p},
\qquad
I\left(\frac{1}{2}\right) := \inf_{0 < p < 1/2} f(p).
```

1. **Derivatives, strict convexity, and reflection asymmetry:** *For every $p \in (0, \frac{1}{2})$,*
   ```math
   f'(p) = \log\frac{(2 p + 1)(1 - p)}{p(1 - 2 p)} - \frac{1}{2 p(1 - p)},
   \qquad
   f''(p) = \frac{1}{4 p^2(p + 1/2)} + \frac{1}{4(1 - p)^2(1/2 - p)} > 0,
   ```
   *with $\lim_{p \downarrow 0} f(p) = +\infty$, $\lim_{p \downarrow 0} f'(p) = -\infty$, $\lim_{p \uparrow 1/2} f(p) = \log 2$, and $\lim_{p \uparrow 1/2} f'(p) = +\infty$. Under reflection $p \mapsto \frac{1}{2} - p$, $f(\frac{1}{2} - p) = D_{\mathrm{KL}}(p \,\|\, p + \frac{1}{2}) \ne f(p)$ in general (e.g. $f(\frac{1}{8}) > f(\frac{3}{8})$); at the symmetric midpoint $p = \frac{1}{4}$, $f(\frac{1}{4}) = \frac{1}{2}\log 3$, $f''(\frac{1}{4}) = \frac{64}{9}$, and*
   ```math
   f'\left(\frac{1}{4}\right) = 2\log 3 - \frac{8}{3} < -\frac{469}{1000} < 0.
   ```
   *Consequently, neither $\log 2$ nor $\frac{1}{2}\log 3$ equals $I(\frac{1}{2})$.*
2. **Unique interior minimizer $p_*(1/2) \in (\frac{1}{4}, \frac{1}{3})$ and stationarity identities:** *There exists a unique minimizer $p_* = p_*(\frac{1}{2}) \in (\frac{1}{4}, \frac{1}{3})$ solving $\log\frac{(2 p_* + 1)(1 - p_*)}{p_*(1 - 2 p_*)} = \frac{1}{2 p_*(1 - p_*)}$. Substituting stationarity into $f(p_*)$ gives the exact identities*
   ```math
   I\left(\frac{1}{2}\right) = \frac{2 p_* + 1}{4 p_*(1 - p_*)} - \log\frac{2(1 - p_*)}{1 - 2 p_*}
   = \log\frac{2 p_* + 1}{2 p_*} - \frac{1 - 2 p_*}{4 p_*(1 - p_*)},
   ```
   *optimal Chernoff tilt $M'(\frac{1}{2}) = t_*(p_*, \frac{1}{2}) = \frac{1}{2 p_*(1 - p_*)}$, and certified rational enclosures:*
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
   *establishing the strict chain $\frac{1}{2} < I(\frac{1}{2}) < \frac{1}{2}\log 3 < \log 2$ and saturation floor $c_{\mathrm{sat}, R}^-(\frac{1}{2}) \ge \sqrt{2 I(\frac{1}{2})} > 1$.*

*Proof.* Differentiating $f(p) = (p + \frac{1}{2})(\log(p + \frac{1}{2}) - \log p) + (\frac{1}{2} - p)(\log(\frac{1}{2} - p) - \log(1 - p))$ gives

```math
f'(p) = \log\frac{p + 1/2}{p} + \left(1 - \frac{p + 1/2}{p}\right) - \log\frac{1/2 - p}{1 - p} + \left(-1 + \frac{1/2 - p}{1 - p}\right)
= \log\frac{(2 p + 1)(1 - p)}{p(1 - 2 p)} - \frac{1}{2 p} - \frac{1}{2(1 - p)},
```

which equals $\log\frac{(2 p + 1)(1 - p)}{p(1 - 2 p)} - \frac{1}{2 p(1 - p)}$. Differentiating again gives

```math
f''(p) = \left(\frac{1}{p + 1/2} - \frac{1}{p} + \frac{1}{2 p^2}\right) + \left(\frac{1}{1/2 - p} - \frac{1}{1 - p} - \frac{1}{2(1 - p)^2}\right)
= \frac{1}{4 p^2(p + 1/2)} + \frac{1}{4(1 - p)^2(1/2 - p)} > 0.
```

At $p = \frac{1}{4}$, $p + \frac{1}{2} = \frac{3}{4}$, so $f(\frac{1}{4}) = \frac{3}{4}\log 3 - \frac{1}{4}\log 3 = \frac{1}{2}\log 3$, $f''(\frac{1}{4}) = \frac{16}{3} + \frac{16}{9} = \frac{64}{9}$, and $f'(\frac{1}{4}) = 2\log 3 - \frac{8}{3} < -\frac{469}{1000} < 0$, while at $p = \frac{1}{3}$, $f'(\frac{1}{3}) = \log 10 - \frac{9}{4} > 2.302 - 2.25 > 0$. By strict convexity ($f'' > 0$), $f'$ has a unique root $p_* \in (\frac{1}{4}, \frac{1}{3})$, which is the unique global minimizer of $f$ on $(0, \frac{1}{2})$. Writing $\log\frac{p_* + 1/2}{p_*} = \log\frac{1/2 - p_*}{1 - p_*} + \frac{1}{2 p_*(1 - p_*)}$ in $f(p_*)$ collapses the two logarithmic weights $(p_* + \frac{1}{2}) + (\frac{1}{2} - p_*) = 1$ to $\log\frac{1 - 2 p_*}{2(1 - p_*)} + \frac{2 p_* + 1}{4 p_*(1 - p_*)}$ (and symmetrically eliminating $\log\frac{1/2 - p_*}{1 - p_*}$ gives the second identity). Exact 60-step rational derivative bisection plus tangent lower bound $f(p_*) \ge f(p_{\mathrm{lo}}) + f'(p_{\mathrm{lo}})(p_{\mathrm{hi}} - p_{\mathrm{lo}})$ in [`verify.py`](verify.py) certifies all four interval brackets (with $\sqrt{2 I(1/2)}$ certified purely by exact rational squaring). $\square$

### 1.3 Known Bounds at $\varepsilon = 1/2$ with Full Quantifiers and Effective Large-$c$ Constants

Reconstructing [`GF-689`](../../phase95/Critical/README.md) Theorems 2.1, 3.4, and 4.1 at $\varepsilon = \frac{1}{2}$ yields:

1. **Exact small-$c$ asymptotic across all four ranges:** For every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,
   ```math
   \lim_{c \downarrow 0} \frac{\lambda_{-, R}(c, 1/2)}{c^2} = \frac{1}{2},
   \qquad
   0 < \Lambda_{\mathrm{low}}(c, 1/2) \le \lambda_{-, P}(c, 1/2) = \lambda_{-, B}(c, 1/2) \le \lambda_{-, P_{\mathrm{star}}}(c, 1/2) = \lambda_{-, B_{\mathrm{star}}}(c, 1/2) \le \min\left(\frac{1}{2} c^2,\, I\left(\frac{1}{2}\right)\right).
   ```
2. **Global unit-prefactor saturation floor across all four ranges:** For every $c \in \big(0, \sqrt{2 I(1/2)}\big)$, there exists an atomless singular $\mu$-a.s. absolutely normal probability measure $\mu \in \mathcal{M}_c^{\mathrm{glob}}$ ($\mu \perp \mathrm{Leb}$) on which $\underline{\rho}_R(x, 1/2) < I(1/2)$ holds $\mu$-a.e. simultaneously for all four ranges, so $\sqrt{2 I(1/2)} \le c_{\mathrm{sat}, B_{\mathrm{star}}}^-(1/2) = c_{\mathrm{sat}, P_{\mathrm{star}}}^-(1/2) \le c_{\mathrm{sat}, B}^-(1/2) = c_{\mathrm{sat}, P}^-(1/2)$.

We now make all existential constants in `GF-689` Theorem 4.1(2)'s large-$c$ gap bound completely explicit at $\varepsilon = \frac{1}{2}$, keeping its exact quantifiers visible.

**Theorem 1.3 (Effective large-$c$ gap bound at $\varepsilon = 1/2$ with explicit rational constants and quantifiers).**
1. **Explicit small-base rate at $c = 1$:** *In `GF-689` Theorem 2.1(2) at $\varepsilon = \frac{1}{2}$, $c = 1$, and $\kappa' = \frac{1}{4}$ ($K = 2304$), the rate $\lambda_0(\frac{1}{2}) := 10^{-7}$ satisfies $\ell = \log\frac{1}{A_*(1/2, 1/4)\lambda_0(1/2)} > 3 \ge 1$ and $\sqrt{\frac{1/4}{\lambda_0(1/2)}} = 500\sqrt{10} > 1 + \beta$, so for every $\mu \in \mathcal{M}_1^{\mathrm{O}}$ (and hence every $\mu \in \mathcal{M}_c^{\mathrm{O}}$ with $c \ge 1$), $\mu$-a.e. $x \in [0, 1)$ satisfies $P_x(N, 1/2) \ge \lfloor e^{10^{-7} N} \rfloor$ for all sufficiently large $N \ge N_{*, 0}(\mu, x)$.*
2. **Explicit finite-slack quantifier statement:** *With boundary tilt caps $t_1 := 7$ on $0 < p \le p_{\min} := \frac{1}{4000}$ and $t_2 := 4$ on $0 < 1 - p - d \le q_{\min} := \frac{1}{200}$ ($W_{\max}^* := 800{,}000$, $C_0(\frac{1}{2}) := 6{,}000{,}000$, $\eta_0(\frac{1}{2}) := \frac{1}{8}$), the actual quantifiers of highest-occupied-index row blocking at $\varepsilon = \frac{1}{2}$ are:*
   ```math
   \forall \eta \in \left(0, \frac{1}{8}\right],\quad
   \forall c \ge 4473\left(I\left(\frac{1}{2}\right) + \log 6{,}000{,}000 + \log\log\frac{e^2}{\eta}\right),\quad
   \forall \mu \in \mathcal{M}_c^{\mathrm{O}}:
   ```
   *for $\mu$-a.e. $x \in [0, 1)$, there exists an onset $N_*(\mu, x, \eta) \in \mathbb{N}$ such that for all $N \ge N_*(\mu, x, \eta)$ and all four ranges $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$, $R_x(N, 1/2) \ge P_x(N, 1/2) \ge \big\lfloor \exp\big((I(1/2) - \eta) N\big) \big\rfloor$, i.e. $\lambda_{-, R}(c, 1/2) \ge I(1/2) - \eta$.*
3. **Explicit doubly-exponential large-$c$ gap bound:** *Setting $b_1(\frac{1}{2}) := \frac{1}{10{,}000} < \frac{1}{4473} < \sqrt{\frac{\lambda_0(1/2)}{2}}$ and $c_1(\frac{1}{2}) := 140{,}000$, every $c \ge 140{,}000$ and every $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$ satisfy*
   ```math
   0 \le I\left(\frac{1}{2}\right) - \lambda_{-, R}\left(c, \frac{1}{2}\right) \le e^2 \exp\left({-}\exp\left(\frac{c}{10{,}000}\right)\right).
   ```
   *Because the required constant $c_{\mathrm{suff}}(1/2, \eta) = 4473(I(1/2) + \log 6{,}000{,}000 + \log\log(e^2 / \eta))$ still diverges to $+\infty$ as $\eta \downarrow 0$ (and $\eta(c) = e^2 \exp(-\exp(c / 10{,}000)) > 0$ for every finite $c$), this theorem proves doubly-exponential convergence $\lambda_{-, R}(c, 1/2) \to I(1/2)$ as $c \to \infty$ and does **not** prove finite saturation $c_{\mathrm{sat}, R}^-(1/2) < \infty$.*

*Proof.* Part (1) is certified directly in exact rational arithmetic in [`verify.py`](verify.py) (alongside the uniform-in-$\kappa'$ analytic cap $\Lambda_{\mathrm{low}}(1, 1/2) \le \sup_{0 < \kappa' < 1/2}(e A_*(1/2, \kappa'))^{-1} < I(1/2)$ from $\ell \ge 1$).

For (2), fix $\eta \in (0, \frac{1}{8}]$ and put $\lambda := I(\frac{1}{2}) - \eta$, $\frac{1}{2} - d := \frac{\eta}{4 M'(1/2)} < \frac{1}{72} < \frac{1}{64}$ (so $d \in (\frac{31}{64}, \frac{1}{2})$ and $I(d) \ge I(\frac{1}{2}) - \frac{\eta}{4}$ by the supporting plane of $D_{\mathrm{KL}}(p + u \,\|\, p)$ at $(p_*(1/2), 1/2)$), $\rho := I(\frac{1}{2}) - \frac{3\eta}{8} > \frac{29}{64} > 0$, $\delta := \min\big(\frac{1/2 - d}{2}, \frac{\eta}{4 I(1/2)}\big) > 0$, and $g := \lceil \frac{4}{1/2 - \delta - d} \rceil$, giving $a_0 := (1 - \delta)\rho - \lambda \ge \frac{3\eta}{8} > 0$. Across all retained grid lengths $0 < p_J < 1 - d$ ($d > \frac{31}{64}$):
- If $0 < p_J \le \frac{1}{4000}$ ($t_1 = 7$), $m(p_J, d, 7) < e^{-217/64}\big(1 + \frac{e^7 - 1}{4000}\big)$ and $w_J < e^7 < 800{,}000$.
- If $0 < u := 1 - p_J - d \le \frac{1}{200}$ ($t_2 = 4$, $p_J < 1 - \frac{31}{64} = \frac{33}{64}$), $m(p_J, d, 4) = (1 - p_J)e^{-4(1 - u)} + p_J e^{4 u} \le \frac{31}{64} e^{-199/50} + \frac{33}{64} e^{1/50}$ and $w_J < e^4 < 800{,}000$.
- If $\frac{1}{4000} < p_J < 1 - d - \frac{1}{200}$ ($t_J = t_*(p_J, d)$), $e^{t_J} = \frac{(p_J + d)(1 - p_J)}{p_J(1 - p_J - d)} < \frac{1}{p_{\min} q_{\min}} = 800{,}000$, so $w_J = e^{-t_J(p_J + d)}(e^{t_J} - 1) < 800{,}000 = W_{\max}^*$, while $m(p_J, d, t_J) \le e^{-I(d)} \le e^{-I(1/2) + \eta/4}$.

In [`verify.py`](verify.py) we certify $e^{-I(1/2)} - m(p_J, d, t_J) > \frac{1}{16}\eta_0 \ge \frac{1}{16}\eta$ on both boundary regimes, while on the interior $e^{-\rho} - e^{-I(1/2) + \eta/4} = e^{-I(1/2) + \eta/4}(e^{\eta/8} - 1) > e^{-I(1/2)}\frac{\eta}{8} > \frac{1}{16}\eta$. Choosing `GF-674` Lemma 3's extension width $v := \frac{\eta}{64 W_{\max}^*} < \frac{1}{5} < \frac{1 - p_J}{2}$ and common Fejér degree $K := \big\lceil \frac{1024(W_{\max}^*)^2}{\eta^2} \big\rceil$ gives $w_J\big(2 v + \frac{1}{2(K + 1)v}\big) < \frac{\eta}{32} + \frac{\eta}{32} = \frac{\eta}{16}$, hence $\widehat{Q_J}(0) < e^{-\rho} < 1$. Since $K < \frac{2 \cdot 1024(W_{\max}^*)^2}{\eta^2}$ and $\log(e^2/\eta) \ge 2 + 3\log 2 > 4$ on $(0, \frac{1}{8}]$,

```math
1 + \log K < \big(\log(2048(W_{\max}^*)^2) - 3\big) + 2\log\frac{e^2}{\eta}
\le \left(\frac{\log(2048(W_{\max}^*)^2) - 3}{4} + 2\right)\log\frac{e^2}{\eta},
```

and [`verify.py`](verify.py) certifies $1 + \frac{2 W_{\max}^*}{\pi}\big(2 + \frac{\log(2048(W_{\max}^*)^2) - 3}{4}\big) < 6{,}000{,}000 = C_0(\frac{1}{2})$, so $\max_J \|\widehat{Q_J}\|_{\ell^1(\mathbb{Z})} \le 6{,}000{,}000 \log(e^2/\eta)$. Since $4473^2 = 20{,}007{,}729 > 2 \cdot 10^7 = \frac{2}{\lambda_0(1/2)}$, we have $\frac{\sqrt{2}}{\sqrt{\lambda_0(1/2)}} < 4473$, so `GF-689` Theorem 4.1(2) yields (2).

For (3), at $c \ge c_1(\frac{1}{2}) = 140{,}000$, $\eta(c) := e^2 \exp(-\exp(c / 10{,}000)) \le e^2 \exp(-e^{14}) < \frac{1}{8} = \eta_0(\frac{1}{2})$ (since $e^{14} > 10^6$ while $\log(8 e^2) < 5$). Moreover, $\frac{c}{4473} - \frac{c}{10{,}000} = \frac{5527 c}{44{,}730{,}000}$ increases with $c$, and at $c = 140{,}000$ [`verify.py`](verify.py) certifies $\frac{140{,}000}{4473} > I(\frac{1}{2}) + \log 6{,}000{,}000 + 14$, so (2) applies at $\eta = \eta(c)$ for every $c \ge 140{,}000$. $\square$

---

## 2. Concrete Closed-Form Global Unit-Constant Counterexample at $c = 1$ ($\varepsilon = 1/2$)

At $\varepsilon = \frac{1}{2}$, the saturation floor $\sqrt{2 I(1/2)} \approx 1.03179$ strictly exceeds $1$, so unit decay constant $c = 1$ in $\mathcal{M}_1^{\mathrm{glob}}$ ($|\widehat{\mu}(h)| \le e^{-\sqrt{\log |h|}}$ for all $h \ne 0$) must fail to force the Lebesgue rate $I(1/2)$. Notice first why a single-order Fejér pair $(\psi_d, B_d)$ (`GF-689` Proposition 3.3's architecture at $\varepsilon = \frac{1}{16}$) **fails** to reach $c = 1$ at $\varepsilon = \frac{1}{2}$: for $\psi_d(t) = \frac{F_d(t - t_0) - 1}{d}$ and $B_d(t) = \frac{d}{d + 1} F_d(t - t_0) + \frac{1}{d + 1}$, Parseval gives $\mu_* = \frac{d(2d + 1)}{3(d + 1)^2} < \frac{2}{3}$ for every $d \ge 1$; to obtain $\kappa \mu_* - p > \frac{1}{2}$ one must take $\kappa > \frac{3}{4}$, which forces $c < \sqrt{\lambda / \kappa} < \sqrt{4 I(1/2)/3} < 0.85 < 1$ (rejected as a negative control in [`verify.py`](verify.py)).

Using **two different Jackson orders** — a degree-$254$ fourth-power Dirichlet minorant $\psi_{\mathrm{J}}$ (zero leakage outside $[0, \frac{1}{128})$) paired with a sharper degree-$1022$ fourth-power Dirichlet bump $B_{\mathrm{J}}$ concentrated near the peak $t_0 = \frac{1}{256}$ where $\psi_{\mathrm{J}}(t_0) = 1$ — lifts $\mu_*$ above $\frac{241}{250} = 0.964$ and yields an explicit closed-form witness in $\mathcal{M}_1^{\mathrm{glob}}$.

**Proposition 2.1 (Explicit zero-leakage Jackson global counterexample in $\mathcal{M}_1^{\mathrm{glob}}$ at $\varepsilon = 1/2$).** *For integer $m \ge 2$, let $G_m(z) := \big(\frac{\sin(m\pi z)}{\sin(\pi z)}\big)^4 = \big(\sum_{|r| < m}(m - |r|) e(r z)\big)^2$ (exact degree $2 m - 2$, peak $G_m(0) = m^4$, positive tetrahedral Fourier coefficients $\widehat{G_m}(h) = \binom{2m - |h| + 1}{3} - 4\binom{\max(0, m - |h| + 1)}{3} > 0$ for $|h| \le 2 m - 2$, and constant term $\widehat{G_m}(0) = \frac{m(2 m^2 + 1)}{3}$). Put $p := \frac{1}{128}$, $t_0 := \frac{1}{256}$, $M_{\mathrm{cap}} := 44{,}096{,}486$, $\kappa := \frac{527}{1000}$, and $\lambda := \frac{133}{250} = \frac{532}{1000} < I(\frac{1}{2})$, and define on $\mathbb{T}$:*

```math
\psi_{\mathrm{J}}(t) := \frac{G_{128}(t - 1/256) - 44{,}096{,}486}{128^4 - 44{,}096{,}486},
\qquad
B_{\mathrm{J}}(t) := \frac{511}{512}\,\frac{G_{512}(t - 1/256)}{\widehat{G_{512}}(0)} + \frac{1}{512} \ge \frac{1}{512} > 0.
```

1. **Zero-leakage pointwise minorant and exact rational moments:** *$\psi_{\mathrm{J}}(t) \le \mathbf{1}_{[0, 1/128)}(t)$ holds pointwise for **every** $t \in [0, 1)$, $\|\widehat{B_{\mathrm{J}}}\|_{\ell^1(\mathbb{Z})} = \frac{68{,}585{,}433{,}771}{89{,}478{,}656} < 767 < 1024$, and*
   ```math
   \mu_* = \int_0^1 \psi_{\mathrm{J}}(t) B_{\mathrm{J}}(t)\,dt = \frac{77{,}442{,}867{,}631{,}060{,}319}{80{,}294{,}198{,}096{,}097{,}280} > \frac{241}{250},
   \qquad
   0 < \sigma_*^2 = \int_0^1 \big(\psi_{\mathrm{J}}(t) - \mu_*\big)^2 B_{\mathrm{J}}(t)\,dt < \frac{1}{50}.
   ```
2. **Global unit-constant envelope $|\widehat{\mu}(h)| \le e^{-\sqrt{\log |h|}}$ and four-range failure:** *In `GF-689` §3.2 (`d_0 = 254`, `d = 1022`), for any sequence $(N_j)_{j \ge 1}$ of integer multiples of $1000$ satisfying $N_1 \ge 16{,}000$, $H_j > 10(1 + \sum_{k < j} D_k)$, and $(\log 1024)\sum_{k < j} m_k \le \frac{1}{1000}\lambda N_j$, the weak-$*$ limit $\mu = \lim_{M \to \infty}(\prod_{k = 1}^M P_k)\,dx$ is an atomless singular probability measure ($\mu \perp \mathrm{Leb}$, $\mu$-a.s. absolutely normal) belonging to $\mathcal{M}_1^{\mathrm{glob}}$:*
   ```math
   \big|\widehat{\mu}(h)\big| \le \exp\big({-}\sqrt{\log |h|}\big) \qquad \forall h \in \mathbb{Z} \setminus \{0\},
   ```
   *while for $\mu$-a.e. $x \in [0, 1)$ and **all four ranges** $R \in \{P, B, P_{\mathrm{star}}, B_{\mathrm{star}}\}$,*
   ```math
   \liminf_{N \to \infty} \frac{\log R_x(N, 1/2)}{N} \le \frac{133}{250} < I\left(\frac{1}{2}\right).
   ```

*Proof.*
(1) For $t \in [0, \frac{1}{128})$, $G_{128}(t - \frac{1}{256}) \le G_{128}(0) = 128^4 = 268{,}435{,}456$ gives $\psi_{\mathrm{J}}(t) \le 1 = \mathbf{1}_{[0, 1/128)}(t)$. For $t \in [\frac{1}{128}, 1)$, $z := \|t - \frac{1}{256}\|_{\mathbb{T}} \in [\frac{1}{256}, \frac{1}{2}]$; since $\sin(\pi z)$ is increasing on $[0, \frac{1}{2}]$ and [`verify.py`](verify.py) certifies $\sin(\pi / 256)^{-4} < 44{,}096{,}486 = M_{\mathrm{cap}}$, this analytical comparison gives $0 \le G_{128}(t - \frac{1}{256}) \le \sin(\pi / 256)^{-4} < M_{\mathrm{cap}}$ and hence $\psi_{\mathrm{J}}(t) < 0 = \mathbf{1}_{[0, 1/128)}(t)$ for all $t \in [\frac{1}{128}, 1)$. Because $\widehat{G_{512}}(h) > 0$ for all $|h| \le 1022$, $|\widehat{B_{\mathrm{J}}}(h)|$ equals the unshifted coefficient of $B_{\mathrm{J}}(t + \frac{1}{256})$, so $\|\widehat{B_{\mathrm{J}}}\|_{\ell^1(\mathbb{Z})} = \frac{1}{512} + \frac{511}{512}\cdot\frac{512^4}{89{,}478{,}656} = \frac{68{,}585{,}433{,}771}{89{,}478{,}656} < 767 < 1024$. Both Method 1 (exact Fourier convolution) and Method 2 ($2048$-node spatial quadrature modulo the Lucas-certified $242$-bit Pierpont prime $p_{\mathrm{big}} = 3^{137}\cdot 2^{24} + 1$, which separately reproduces unit mass and $\mu_*$ and uses Method 1's $\mu_*$ to center the variance integral) certify $\mu_*$ and $\sigma_*^2$.

(2) Since $1000 \mid N_j$ and $N_j \ge 16{,}000$, $m_j = \frac{527}{1000} N_j \in \mathbb{N}$ and $H_j = \lceil e^{133 N_j / 250} \rceil \ge \lceil e^{8512} \rceil > 3062 = 4 d_0 + 2 d + 2$, so `GF-689` Lemma 3.1 applies. On each shell $\mathcal{S}_j = [\frac{1}{2} H_j, 2 D_j]$ ($D_j = (2 H_j)^{m_j + 1}$),

```math
\big|\widehat{\mu}(h)\big| \le 1024^{\sum_{k < j} m_k} \cdot \frac{2 \cdot 1022^2 \cdot \frac{527}{1000} N_j}{H_j}
\le \frac{1{,}100{,}886{,}136}{1000} N_j \exp\left({-}\frac{999}{1000}\lambda N_j\right),
```

while $\log(2 H_j) < \lambda N_j + 1$ gives $\log |h| \le \log(2 D_j) < \kappa\lambda N_j^2 + (\kappa + \lambda) N_j + 2$. Dividing the desired inequality $\frac{999}{1000}\lambda N - \log\big(\frac{1{,}100{,}886{,}136}{1000} N\big) > \sqrt{\kappa\lambda N^2 + (\kappa + \lambda) N + 2}$ by $N > 0$, the left-hand side $\frac{999}{1000}\lambda - N^{-1}\log\big(\frac{1{,}100{,}886{,}136}{1000} N\big)$ strictly increases on $N \ge 16{,}000$ while the right-hand side $\sqrt{\kappa\lambda + \frac{\kappa + \lambda}{N} + \frac{2}{N^2}}$ strictly decreases; at $N_1 = 16{,}000$, $\frac{1{,}100{,}886{,}136}{1000} N_1 = 17{,}614{,}178{,}176 < e^{24}$ leaves the unscaled left side $> 8503.488 - 24 > 8479$ and $8479^2 = 71{,}893{,}441 > 71{,}790{,}130 = \kappa\lambda N_1^2 + (\kappa + \lambda) N_1 + 2$ (certified in [`verify.py`](verify.py)), establishing $|\widehat{\mu}(h)| \le e^{-\sqrt{\log |h|}}$ on every shell $\mathcal{S}_j$ ($j \ge 1$). For every **nonzero** $h \in \mathbb{Z} \setminus \{0\}$ with $|h| \notin \bigcup_{j \ge 1} \mathcal{S}_j$, $\widehat{\mu}(h) = 0$, proving $\mu \in \mathcal{M}_1^{\mathrm{glob}}$. Finally, the continuous penalty $F_j(x) := (\mu_* - \max_{H_j \le b < 2 H_j} A_{j, b}(x))_+^2$ gives $\mu\big(\{x : \max_{H_j \le b < 2 H_j} A_{j, b}(x) \le \frac{241}{250}\}\big) \le (\mu_* - \frac{241}{250})^{-2}\frac{\sigma_*^2}{m_j}$ (summable over $j$). Hence for $\mu$-a.e. $x$ and all large $j$, some $b_j(x) \in [H_j, 2 H_j)$ satisfies $A_{j, b_j(x)}(x) > \frac{241}{250}$, forcing

```math
D_{N_j}^\star\big(x; b_j(x)\big) \ge \frac{m_j}{N_j} A_{j, b_j(x)}(x) - \frac{1}{128}
> \frac{527}{1000}\cdot\frac{241}{250} - \frac{1}{128} = \frac{1{,}000{,}431}{2{,}000{,}000} > \frac{1}{2},
```

so $1 \le R_x(N_j, 1/2) < 2 H_j$ across all four ranges and $\mu \perp \mathrm{Leb}$. $\square$

---

## 3. Positive-Side One-Pass Investigation: Nonlinear Controls vs. `BA-370` (§D.2)

To establish finite saturation $c_{\mathrm{sat}, R}^-(1/2) \le c_0 < \infty$ on the positive side, the exact target is the quantifier statement

```math
\exists c_0 \in [1, \infty),\quad \forall \eta \in \left(0, \frac{1}{8}\right],\quad \forall \mu \in \mathcal{M}_{c_0}^{\mathrm{O}}:\quad \underline{\rho}_R(x, 1/2) \ge I(1/2) - \eta\quad (\mu\text{-a.e. } x).
```

*(Necessary vs. sufficient conditions:* Almost-sure eventual passage neither implies summability of the sum of individual base failure probabilities nor gives uniform summability over $\mu \in \mathcal{M}_{c_0}^{\mathrm{O}}$ or a single slack-independent summable bound $\beta_N$ at a common onset — indeed, even for $\mu = \mathrm{Leb}$, setting $\eta = 1/N$ at $H = \lceil e^{(I(1/2) - \eta) N} \rceil$ and testing $[0, p_b)$ with $p_b = \lfloor b p_*(1/2) \rfloor / b = p_*(1/2) + O(1/b)$ gives an exact $\mathrm{Bin}(N, p_b)$ hit count whose single atom $\lfloor N(p_b + 1/2) \rfloor + 1$ has probability $\gg N^{-1/2} e^{-I(1/2) N}$ uniformly for $b \in [H, 2 H)$ by Stirling's formula, so summing over the shell gives $\gg N^{-1/2}$, non-summable in $N$. Because Theorem 1.3(1) at $c = 1 \le c_0$ already covers $2 \le b \le \lfloor e^{\lambda_0(1/2) N} \rfloor$, a **sufficient** union-bound strategy at fixed $c_0 \ge 1$ is to prove, for each fixed $\eta \in (0, 1/8]$ and each $\mu \in \mathcal{M}_{c_0}^{\mathrm{O}}$, $\sum_{N = 1}^\infty \sum_{\lfloor e^{\lambda_0(1/2) N} \rfloor < b \le \lfloor e^{(I(1/2) - \eta) N} \rfloor} \mu(D_N(x; b) > 1/2) < \infty$, with bounds and onset allowed to depend on both $\mu$ and the fixed slack $\eta$, evading `BA-370`'s single-coordinate $\ell^1(\mathbb{Z})$ divergence.)* We test three nonlinear mechanisms and isolate the exact step where each first fails.

### 3.1 Multi-Slice Threshold Intersections, Exact Finite-Difference Spectra, and Quantitative Wiener/Remez Bounds

Because `GF-689` Theorem 4.1(1) already evaluates a **single** full-orbit block $\{s_1, \dots, N - 1\}$ of length $M = N - s_1$, one need not factor an $M$-slice majorant as a product $\prod_{i = 1}^M Q_1(z_i)$: any nonnegative trigonometric polynomial $\Phi_M(z_1, \dots, z_M) \ge \mathbf{1}_{E_M}(z)$ on $\mathbb{T}^M$ ($E_M := \{z \in \mathbb{T}^M : \sum_{i = 1}^M \mathbf{1}_J(z_i) \ge k_0\}$, $k_0 = \lfloor M(p + d) \rfloor + 1$) of **coordinate degree $\le K$ in each variable $z_i$** ($\mathrm{supp}(\widehat{\Phi_M}) \subseteq [-K, K]^M$) with $\widehat{\Phi_M}(0) \le e^{-\rho M}$ ($\rho = I(1/2) - \frac{3\eta}{8}$) satisfies for $b \ge 2 K + 1$

```math
\mu\big(\{x : (b^{s_1} x, \dots, b^{N - 1} x) \in E_M\}\big)
\le \widehat{\Phi_M}(0) + \sum_{r = 1}^M \left(\sum_{\substack{h \in [-K, K]^r \\ h_r \ne 0}} \big|\widehat{\Phi_M}(h_1, \dots, h_r, 0, \dots, 0)\big|\right) T_\mu\left(\frac{1}{2} b^{s_1 + r - 1}\right).
```

Consider first the multilinear auxiliary-coin polynomial $W_{k_0}(z_1, \dots, z_M) := \sum_{w \in \{0, 1\}^M, \sum w_i \ge k_0} \prod_{i = 1}^M f_{w_i}(z_i)$ ($f_1 = f$, $f_0 = 1 - f$, $0 \le f \le 1$, coordinate degree $\le K$, $\widehat{f}(0) = p_+$). Note carefully that **`GF-674` A2's unrescaled $W_{k_0}$ is not a pointwise majorant of $\mathbf{1}_{E_M}$** when $\sup_J f < 1$ or $\inf_J f < 1$ (for $f = \frac{1}{3} F_1 \le \frac{2}{3}$ as in [`verify.py`](verify.py), even on an all-hit tuple $z \in J^M$ there is probability $\ge (1/3)^M > 0$ of zero successes, so $W_{k_0}(z) \le 1 - (1/3)^M < 1$; `GF-674` A2 §§2–3 instead uses an inner-tapered $f$ to bound false positives on *passing* orbits and covariance upper bounds across base pairs). Proposition 3.1 records the exact algebraic Fourier spectrum of $W_{k_0}$ without assuming domination or a small mean, after which we test both rescaling and threshold lowering on all-hit and exactly-$k_0$-hit tuples.

**Proposition 3.1 (Exact $s$-th forward finite-difference Fourier spectrum of multilinear auxiliary-coin polynomials).** *Let $f \in L^1(\mathbb{T})$ have mean $p_+ := \widehat{f}(0) \in (0, 1)$, put $f_1 := f$ and $f_0 := 1 - f$, and for $1 \le k_0 \le M$ define $W_{k_0}(z_1, \dots, z_M) := \sum_{w \in \{0, 1\}^M, \sum_{i = 1}^M w_i \ge k_0} \prod_{i = 1}^M f_{w_i}(z_i)$ on $\mathbb{T}^M$. Then $\widehat{W_{k_0}}(0) = \Pr(\mathrm{Bin}(M, p_+) \ge k_0)$, and for every nonzero $h = (h_1, \dots, h_M) \in \mathbb{Z}^M \setminus \{0\}$ with support $T := \{1 \le i \le M : h_i \ne 0\}$ of cardinality $s := |T| \ge 1$,*

```math
\widehat{W_{k_0}}(h) = \left(\prod_{i \in T} \widehat{f}(h_i)\right) \sum_{j = 0}^{s - 1} (-1)^{s - 1 - j} \binom{s - 1}{j} \Pr\big(\mathrm{Bin}(M - s, p_+) = k_0 - 1 - j\big).
```

*In particular, if $\mathrm{supp}(\widehat{f}) \subseteq [-K, K]$, then at the full-support top layer $s = M$ ($T = \{1, \dots, M\}$, $M - s = 0$), only $j = k_0 - 1$ is nonzero and*

```math
\sum_{\substack{h \in [-K, K]^M \\ h_i \ne 0\ \forall i}} \big|\widehat{W_{k_0}}(h)\big|
= \binom{M - 1}{k_0 - 1} \left(\sum_{1 \le |u| \le K} \big|\widehat{f}(u)\big|\right)^M.
```

*Proof.* Because $\widehat{f_0}(u) = -\widehat{f}(u)$ for every $u \ne 0$, whereas $\widehat{f_1}(0) = p_+$ and $\widehat{f_0}(0) = 1 - p_+$, splitting $w \in \{0, 1\}^M$ into $r := \sum_{i \in T} w_i \in \{0, \dots, s\}$ and $m := \sum_{i \notin T} w_i \ge k_0 - r$ gives

```math
\widehat{W_{k_0}}(h) = \left(\prod_{i \in T} \widehat{f}(h_i)\right) \sum_{r = 0}^s (-1)^{s - r} \binom{s}{r} \Pr\big(\mathrm{Bin}(M - s, p_+) \ge k_0 - r\big).
```

With $F(r) := \Pr(\mathrm{Bin}(M - s, p_+) \ge k_0 - r)$ ($M - s$ independent of $r$), the inner sum is the $s$-th forward difference $(\Delta^s F)(0)$. Since $(\Delta F)(r) = F(r + 1) - F(r) = \Pr(\mathrm{Bin}(M - s, p_+) = k_0 - 1 - r) =: G(r)$, $(\Delta^s F)(0) = (\Delta^{s - 1} G)(0) = \sum_{j = 0}^{s - 1}(-1)^{s - 1 - j}\binom{s - 1}{j} G(j)$, proving the formula (exhaustively verified across $2 \times 3^4 = 162$ frequency tuples in [`verify.py`](verify.py)). At $s = M$, $\mathrm{Bin}(0, p_+) \equiv 0$, so $G(j) = \mathbf{1}_{\{j = k_0 - 1\}}$. $\square$

**Converting $W$ into an actual pointwise majorant $\Phi_M \ge \mathbf{1}_{E_M}$ on the Fejér outer-indicator family, and near-minimizer vs. away-from-minimizer smoothing cost:** Specialize $f := \mathbf{1}_{J^+} * F_K$ on $J^+ = [u_0 - v, u_0 + p + v)$ ($0 < 2 v < 1 - p$, $p_+ = p + 2 v$, coordinate degree $\le K$), so $0 < f \le 1$ everywhere on $\mathbb{T}$ and $f(z_i) \ge 1 - \eta_1$ on $J$ with $\eta_1 := \frac{1}{2(K + 1)v} \in (0, \frac{1}{2})$ (`GF-674` Lemma 3).
- *Rescaling at unchanged threshold $k_0$:* On any $z \in E_M$ (both **exactly-$k_0$-hit** tuples and **all-hit** tuples $z \in J^M$), selecting $k_0$ coordinates in $J$ (where $f(z_i) \ge 1 - \eta_1$) and using $f(z_i) \ge 0$ on the remaining $M - k_0$ coordinates (comparing against the Bernoulli vector with $k_0$ entries $1 - \eta_1$ and $M - k_0$ zeros, which attains $(1 - \eta_1)^{k_0}$, whereas $f = \mathbf{1}_{J^+} * F_K$ itself is strictly positive everywhere on $\mathbb{T}$) gives $W_{k_0}(z) \ge (1 - \eta_1)^{k_0}$. Thus $\widetilde{W}_{k_0}(z) := (1 - \eta_1)^{-k_0} W_{k_0}(z) \ge \mathbf{1}_{E_M}(z)$ everywhere on $\mathbb{T}^M$, with zero mode $\widehat{\widetilde{W}_{k_0}}(0) = (1 - \eta_1)^{-k_0} \Pr(\mathrm{Bin}(M, p + 2v) \ge k_0)$ and $s = M$ top-layer $\ell^1$ mass $(1 - \eta_1)^{-k_0} \binom{M - 1}{k_0 - 1}(\sum_{1 \le |u| \le K} |\widehat{f}(u)|)^M$.
- *Threshold lowering to $k_1 := \lceil (1 - 2\eta_1) k_0 \rceil$ ($1 \le k_1 \le k_0$) with factor-$2$ rescaling:* On any $z \in E_M$ (both **exactly-$k_0$-hit** tuples and **all-hit** tuples $z \in J^M$), selecting $k_0$ hit coordinates gives an auxiliary success count stochastically dominating $\mathrm{Bin}(k_0, 1 - \eta_1)$; since $k_0 - k_1 = \lfloor 2\eta_1 k_0 \rfloor$ is an integer, Markov's inequality on the failure count $Y \sim \mathrm{Bin}(k_0, \eta_1)$ gives $W_{k_1}(z) \ge 1 - \Pr(Y \ge \lfloor 2\eta_1 k_0 \rfloor + 1) \ge 1 - \frac{\eta_1 k_0}{\lfloor 2\eta_1 k_0 \rfloor + 1} > \frac{1}{2}$ for every $k_0 \ge 1$ and $\eta_1 \in (0, \frac{1}{2})$, so $\Phi_M(z) := 2 W_{k_1}(z) \ge \mathbf{1}_{E_M}(z)$ everywhere on $\mathbb{T}^M$. By Proposition 3.1 at $k_1$, $\widehat{\Phi_M}(0) = 2 \Pr(\mathrm{Bin}(M, p + 2v) \ge k_1)$ and the $s = M$ top layer carries $2 \binom{M - 1}{k_1 - 1}(\sum_{1 \le |u| \le K} |\widehat{f}(u)|)^M$.
- *Exact hypotheses for the smoothing-cost lower and two-sided bounds (and counterexamples outside them):* Pointwise domination $\ge \mathbf{1}_{E_M}$ alone holds for every $0 < 2v < 1 - p$ and $K \ge 1$ with $\eta_1 < \frac{1}{2}$, imposing neither $v, \eta_1 = O(\eta)$ nor a growing Fourier cost. Even when one additionally requires the small-mean condition $\le e^{-\rho M}$ ($\rho = I(1/2) - \frac{3\eta}{8}$, with Theorem 1.3(2)'s $d = \frac{1}{2} - \frac{\eta}{4 M'(1/2)}$) for all sufficiently large $M$, interior lengths $p$ bounded away from $p_*(1/2)$ admit **constant** ($\eta$-independent) degree and smoothing parameters (consistent with `GF-689` Proposition 3.5(1)): for example, at $p = \frac{1}{8}$, $v = \frac{1}{1024}$, and $K = 2^{19} - 1$ ($\eta_1 = \frac{1}{1024}$, $r := p + 2v = \frac{65}{512}$, $q := p + d \to \frac{5}{8}$), Chernoff's inequality bounds the limiting exponential decay rates as $M \to \infty$ of $\widehat{\widetilde{W}_{k_0}}(0)$ and $\widehat{\Phi_M}(0)$ from below by $D_{\mathrm{KL}}(q \,\|\, r) + q\log(1 - \eta_1)$ and $D_{\mathrm{KL}}((1 - 2\eta_1)q \,\|\, r)$, whose $\eta \downarrow 0$ limits at $q = \frac{5}{8}$ both strictly exceed $\frac{9}{10}\log 2 > I(1/2)$ (their exponentials raised to powers $40$ and $20{,}480$ exceed $2^{36}$ and $2^{18{,}432}$ respectively), so by continuity both means satisfy $\le e^{-\rho M}$ for all sufficiently large $M$ at every sufficiently small fixed $\eta > 0$ with constant degree $K = 2^{19} - 1$ and $O(1)$ Fourier norm. Now specify **near-minimizer lengths $p = p_*(1/2) + O(\eta)$**, Theorem 1.3(2)'s $d = \frac{1}{2} - \frac{\eta}{4 M'(1/2)}$ and $\rho = I(1/2) - \frac{3\eta}{8}$, smoothing parameters $(v, K)$ fixed per slack $\eta$, and the small-mean requirement $\widehat{\widetilde{W}_{k_0}}(0) \le e^{-\rho M}$ (respectively $\widehat{\Phi_M}(0) \le e^{-\rho M}$) for all sufficiently large $M$. Write $r := p + 2v \in (0, 1)$, $q := p + d \in (0, 1)$ (for small $\eta$), and $x := q$ for $k(M) = k_0 = \lfloor M q \rfloor + 1$ (respectively $x := (1 - 2\eta_1)q \in (0, 1)$ for $k(M) = k_1 = \lceil (1 - 2\eta_1) k_0 \rceil$). If $x \le r$, evaluating the single binomial atom $k'(M) := \max(k(M), \lceil M r \rceil)$ ($\Pr(\mathrm{Bin}(M, r) \ge k(M)) \ge \Pr(\mathrm{Bin}(M, r) = k'(M)) \ge \frac{1}{M + 1} e^{-M D_{\mathrm{KL}}(k'(M)/M \,\|\, r)}$) gives tail decay rate $D_{\mathrm{KL}}(r \,\|\, r) = 0$, contradicting $\le e^{-\rho M}$ for large $M$ (since $(1 - \eta_1)^{-k_0} \ge 1$ and $2 \ge 1$). Hence $r < x < 1$, and lower-bounding the tail by the single binomial atom at the rounded threshold $k(M)$ ($\Pr(\mathrm{Bin}(M, r) \ge k(M)) \ge \frac{1}{M + 1} e^{-M D_{\mathrm{KL}}(k(M)/M \,\|\, r)}$) and sending $M \to \infty$ yields the necessary rate inequalities $D_{\mathrm{KL}}(q \,\|\, r) + q\log(1 - \eta_1) \ge \rho$ (for rescaling) and $D_{\mathrm{KL}}((1 - 2\eta_1)q \,\|\, r) \ge \rho$ (for threshold lowering). Because $F(p, u) = D_{\mathrm{KL}}(p + u \,\|\, p)$ satisfies $\partial_p F(p_*(1/2), 1/2) = 0$ and $\partial_u F(p_*(1/2), 1/2) = M'(1/2)$, the unsmoothed rate is $D_{\mathrm{KL}}(q \,\|\, p) = I(1/2) - \frac{\eta}{4} + O(\eta^2)$, leaving rate budget $D_{\mathrm{KL}}(q \,\|\, p) - \rho = \frac{\eta}{8} + O(\eta^2)$. On $0 < p \le r < x \le q < 1$, $\partial_r D_{\mathrm{KL}}(x \,\|\, r) = -\frac{x - r}{r(1 - r)} < 0$ and $\partial_x D_{\mathrm{KL}}(x \,\|\, r) = \log\frac{x(1 - r)}{r(1 - x)} > 0$ (with values $-M'(1/2) < 0$ and $M'(1/2) > 0$ at $(p_*(1/2) + 1/2, p_*(1/2))$), while $q\log(1 - \eta_1) \le -q\eta_1 < 0$; strict monotonicity on $[p, q]$ first forces $v, \eta_1 \to 0$ as $\eta \downarrow 0$ and then bounds the rate loss from either rescaling or threshold lowering from below by a positive constant times $v + \eta_1$ for small parameters, forcing $v = O(\eta)$, $\eta_1 = O(\eta)$, and $K + 1 = (2 v \eta_1)^{-1} = \Omega(\eta^{-2})$. Since $|J^+| = p + 2v \to p_*(1/2) \in (\frac{1}{4}, \frac{1}{3})$, the sine-sum estimate of `GF-689` Proposition 3.5(1) gives $\sum_{1 \le |u| \le K} |\widehat{f}(u)| = \Theta(\log K)$ and hence the logarithmic **lower** bound $\sum_{1 \le |u| \le K} |\widehat{f}(u)| = \Omega(\log(1/\eta))$. Imposing a polynomial degree budget such as Theorem 1.3(2)'s $K = \big\lceil \frac{1024(W_{\max}^*)^2}{\eta^2} \big\rceil = \Theta(\eta^{-2})$ yields the two-sided order $\sum_{1 \le |u| \le K} |\widehat{f}(u)| = \Theta(\log(1/\eta))$ (whereas without a degree cap, setting $p = p_*(1/2)$, $v = \eta^2$, and $K = \lceil \exp(1/\eta) \rceil$ gives $\eta_1 = o(\eta^2)$ and qualifying rate $I(1/2) - \frac{\eta}{4} + O(\eta^2) > \rho$, yet $\sum_{1 \le |u| \le K} |\widehat{f}(u)| = \Theta(\log K) = \Theta(1/\eta)$).

We also record two quantitative sharpness barriers complementing Proposition 3.1:

**Proposition 3.2 (Quantitative conjugate-Dirichlet Wiener lower bound and ceiling-step Lagrange polynomial-degree floor).**
1. **Quantitative 1D Wiener-algebra $\Omega(\log(1/\eta))$ bound for arbitrary majorants:** *Let $J = [u_0, u_0 + p) \subset \mathbb{T}$ ($0 < p < 1$), $a \ge 0$, $w > 0$, and $g_J(z) := a + w \mathbf{1}_J(z)$. For **every** real trigonometric polynomial $Q$ on $\mathbb{T}$ satisfying $Q(z) \ge g_J(z)$ a.e. and $\int_{\mathbb{T}}(Q(z) - g_J(z))\,dz \le \varepsilon_1$ ($\varepsilon_1 > 0$), and for **every** integer $M_0 \ge 1$,*
   ```math
   \big\|\widehat{Q}\big\|_{\ell^1(\mathbb{Z})}
   \ge \frac{w}{\pi}\sum_{m = 1}^{M_0} \frac{1 - \cos(2\pi m p)}{m} - 2 M_0 \varepsilon_1.
   ```
   *In particular, for compactly interior $p \in [\alpha_1, 1 - \alpha_1]$ ($\alpha_1 > 0$) and $\varepsilon_1 = C_1 \eta \downarrow 0$, choosing $M_0 = \lfloor (4\pi C_1 \eta)^{-1} \rfloor$ yields $\|\widehat{Q}\|_{\ell^1(\mathbb{Z})} \ge \frac{w}{\pi}\log(1/\eta) - O_{\alpha_1, w, C_1}(1)$ for **every** polynomial majorant $Q$ (sharpening `BA-370`'s qualitative Fatou limit to an explicit $\log(1/\eta)$ lower bound independent of Fejér structure).*
2. **Lagrange/Remez degree floor for binomial/auxiliary-coin and separated-cylinder polynomial tests:** *Let $P(u)$ be any real polynomial of degree $D \ge 1$ satisfying $P(u) \ge 0$ on $\{0, \frac{1}{M}, \dots, 1\}$, $P(q) \ge 1$ at $q \in (\frac{1}{2}, 1)$, and $\mathbb{E}[\,P(\mathrm{Bin}(M, p_+)/M)\,] \le e^{-\rho M}$ where $0 < p_+ < q$ and $\rho > 0$ (as holds identically for the constant Fourier mode $\widehat{W_P}(0) = \int_{\mathbb{T}^M} W_P(z)\,dz$ of any auxiliary-coin polynomial $W_P(z) := \mathbb{E}_U[P(\frac{1}{M}\sum_{i = 1}^M \mathbf{1}_{\{U_i < f(z_i)\}})]$ with $0 \le f \le 1$ and $\widehat{f}(0) = p_+$). Choose $\delta_1 \in (0, \min(p_+, \frac{q - p_+}{2}))$ such that $\sup_{|u - p_+| \le \delta_1} D_{\mathrm{KL}}(u \,\|\, p_+) \le \frac{\rho}{2}$. Whenever $D + 1 \le \delta_1 M$, one has*
   ```math
   1 \le (D + 1)(M + 1) e^{-\rho M / 2} \left(\frac{2 e}{\delta_1}\right)^D,
   \qquad \text{hence} \qquad
   D \ge \frac{\rho M / 2 - \log((D + 1)(M + 1))}{\log(2 e / \delta_1)},
   ```
   *while in the complementary case $D + 1 > \delta_1 M$ one already has $D > \delta_1 M - 1$, establishing $D = \Omega_{\rho, \delta_1}(M)$ unconditionally. (For a direct composition $P(A_M(z))$ of a smoothed average $A_M(z) = \frac{1}{M}\sum_{i = 1}^M f(z_i)$, $A_M$ under $\mathrm{Leb}^{\otimes M}$ is **not** $\mathrm{Bin}(M, p_+)/M$; instead, if $P \ge 0$ on $[0, 1]$, $\int_{\mathbb{T}^M} P(A_M)\,dz \le e^{-\rho M}$, $1 - \eta_1 \le f|_J \le 1$ on $|J| = p$, and $0 \le f|_{\mathbb{T} \setminus J^+} \le \eta_1$ on $|\mathbb{T} \setminus J^+| = 1 - p_+$ with $r_0 := 1 - (p_+ - p) \ge e^{-\rho / 4}$ and $\sup_{|u - p/r_0| \le \delta_1} D_{\mathrm{KL}}(u \,\|\, p/r_0) \le \frac{\rho}{4}$, then whenever $D + 1 \le \delta_1 M$ and $\eta_1 \le \frac{\delta_1}{4 D}$ one obtains $1 \le (D + 1)(M + 1) e^{-\rho M / 2} (4 e / \delta_1)^D$, again forcing $D = \Omega(M)$ or $D > \frac{\delta_1}{4\eta_1}$.)*

*Proof.*
(1) Test $Q(z)$ against the translated conjugate Dirichlet kernel $\Psi_{M_0}(z) := 2\sum_{m = 1}^{M_0} \sin(2\pi m(z - u_0)) = \sum_{1 \le |m| \le M_0} (-i\,\mathrm{sgn}(m)) e(m(z - u_0))$. Notice $\|\widehat{\Psi_{M_0}}\|_{\ell^\infty(\mathbb{Z})} = 1$ and $\|\Psi_{M_0}\|_{L^\infty(\mathbb{T})} \le 2 M_0$. Because $Q$ has finite degree and $Q - g_J \ge 0$ a.e. gives $\|Q - g_J\|_{L^1(\mathbb{T})} = \int_{\mathbb{T}}(Q - g_J)\,dz \le \varepsilon_1$, Parseval's identity yields

```math
\big\|\widehat{Q}\big\|_{\ell^1(\mathbb{Z})}
\ge \left|\int_{\mathbb{T}} Q(z)\Psi_{M_0}(z)\,dz\right|
\ge \int_{\mathbb{T}} g_J(z)\Psi_{M_0}(z)\,dz - \|Q - g_J\|_{L^1(\mathbb{T})}\|\Psi_{M_0}\|_{L^\infty(\mathbb{T})}
\ge \frac{w}{\pi}\sum_{m = 1}^{M_0}\frac{1 - \cos(2\pi m p)}{m} - 2 M_0 \varepsilon_1.
```

Summation by parts on $\sum_{m = 1}^{M_0}\frac{\cos(2\pi m p)}{m} = O_{\alpha_1}(1)$ gives the $\frac{w}{\pi}\log(1/\eta) - O(1)$ bound.

(2) For every integer $k \in [M(p_+ - \delta_1), M(p_+ + \delta_1)]$, the binomial mass satisfies $\Pr(\mathrm{Bin}(M, p_+) = k) \ge \frac{1}{M + 1} e^{-M D_{\mathrm{KL}}(k/M \,\|\, p_+)} \ge \frac{1}{M + 1} e^{-\rho M / 2}$, so nonnegativity of $P$ forces $0 \le P(k/M) \le (M + 1) e^{-\rho M / 2}$. When $D + 1 \le \delta_1 M$, start at $k_{\mathrm{start}} := \lceil M(p_+ - \delta_1) \rceil$ and take the **ceiling step** $s := \lceil \frac{\delta_1 M}{D} \rceil \ge 1$ ($h := \frac{s}{M} \ge \frac{\delta_1}{D}$; by contrast, the floor step $\lfloor \frac{\delta_1 M}{D} \rfloor$ loses up to a factor of $2$ per degree, e.g. at $D = 20, M = 760, \delta_1 = \frac{1}{20}$, certified in [`verify.py`](verify.py)). Since $k_{\mathrm{start}} < M(p_+ - \delta_1) + 1$ and $D s < \delta_1 M + D$, every node $k_j := k_{\mathrm{start}} + j s$ ($0 \le j \le D$) satisfies $M(p_+ - \delta_1) \le k_j < M p_+ + D + 1 \le M(p_+ + \delta_1)$, so $x_j := \frac{k_j}{M} \in [p_+ - \delta_1, p_+ + \delta_1) \subset (0, q)$ and $|q - x_j| < 1$. Moreover, $\lfloor D/2 \rfloor! \lceil D/2 \rceil! = D! / \binom{D}{\lfloor D/2 \rfloor} \ge D! / 2^D > (D / (2 e))^D$ (since $e^D > D^D / D!$). Exact degree-$D$ Lagrange interpolation at $q$ therefore gives $1 \le P(q) = \sum_{j = 0}^D P(x_j)\prod_{\ell \ne j}\frac{q - x_\ell}{x_j - x_\ell} \le (D + 1)(M + 1) e^{-\rho M / 2} \big(h^D \lfloor D/2 \rfloor! \lceil D/2 \rceil!\big)^{-1} \le (D + 1)(M + 1) e^{-\rho M / 2} (2 e / \delta_1)^D$. For the direct smoothed average $A_M$, each cylinder $E_k := \{z \in \mathbb{T}^M : \#\{i : z_i \in J\} = k,\ \#\{i : z_i \in \mathbb{T} \setminus J^+\} = M - k\}$ has Lebesgue measure $r_0^M \Pr(\mathrm{Bin}(M, p/r_0) = k) \ge \frac{1}{M + 1} e^{-\rho M / 2}$ for $k \in [M(p/r_0 - \delta_1), M(p/r_0 + \delta_1)]$ and confines $A_M(z)$ to $[k/M - \eta_1, k/M + \eta_1]$, supplying a point $u_k$ with $0 \le P(u_k) \le (M + 1) e^{-\rho M / 2}$; along $k_j = \lceil M(p/r_0 - \delta_1) \rceil + j \lceil \delta_1 M / D \rceil$, $|u_{k_j} - u_{k_\ell}| \ge |j - \ell| h - 2\eta_1 \ge |j - \ell|(h - 2\eta_1) \ge |j - \ell|\frac{\delta_1}{2 D}$, yielding $(4 e / \delta_1)^D$. $\square$

### 3.2 Cross-Row Fourier Cancellation, $\ell^2(\mathbb{Z})$ Boundedness vs. `BA-370`, and Single-Base 2-Sparse Bounds

**Proposition 3.3 (Uniform $\ell^2(\mathbb{Z})$ majorant boundedness, Fejér–Riesz factorization, and pointwise-$T_\mu$ Cauchy–Schwarz row-support loss).**
1. **$\ell^2(\mathbb{Z})$ evasion of `BA-370`:** *For all $\eta \in (0, \frac{1}{8}]$ and every boundary-capped grid majorant $Q_J > 0$ in Theorem 1.3(2), $\|Q_J\|_{L^\infty(\mathbb{T})} \le 1 + 2 W_{\max}^* = 1{,}600{,}001$, so Parseval's identity gives the $\eta$-independent $\ell^2(\mathbb{Z})$ bound*
   ```math
   \big\|\widehat{Q_J}\big\|_{\ell^2(\mathbb{Z})} = \|Q_J\|_{L^2(\mathbb{T})} \le 1 + 2 W_{\max}^* < \infty \qquad (\forall \eta \in (0, 1/8]),
   ```
   *and by Fejér–Riesz spectral factorization $Q_J(z) = |R_J(z)|^2$ ($R_J(z) = \sum_{u = 0}^K \beta_u e(u z)$), $\|\widehat{R_J}\|_{\ell^2(\mathbb{Z})}^2 = \widehat{Q_J}(0) < e^{-\rho} < 1$.*
2. **Upper overlap bound and loss in the pointwise-$T_\mu$ Cauchy–Schwarz estimate:** *For $b \ge 2 K + 1$ and $\ell := r - s_1 + 1 \ge 1$, let $\alpha_h := \prod_{i = s_1}^r \widehat{Q_J}(h_i)$ on $\mathcal{R}_r := \{h \in [-K, K]^{[s_1, r]} : h_r \ne 0\}$, so $|\mathcal{R}_r| = 2 K (2 K + 1)^{\ell - 1}$ and $|\mathcal{R}_r|^{1/2} = \sqrt{2 K (2 K + 1)^{\ell - 1}}$. Although $\|\alpha\|_{\ell^2(\mathcal{R}_r)} \le (1 + 2 W_{\max}^*)^\ell$ is bounded independently of $\eta$, bounding $|\widehat{\mu}(-\xi_b(h))| \le T_\mu(\frac{1}{2} b^r)$ inside the pointwise Cauchy–Schwarz upper estimate gives*
   ```math
   \left(\sum_{h \in \mathcal{R}_r} |\alpha_h|^2\right)^{1/2} \left(\sum_{h \in \mathcal{R}_r} \big|\widehat{\mu}(-\xi_b(h))\big|^2\right)^{1/2}
   \le \|\alpha\|_{\ell^2(\mathcal{R}_r)}\, \sqrt{2 K (2 K + 1)^{r - s_1}}\, T_\mu\left(\frac{1}{2} b^r\right),
   ```
   *losing $\sqrt{2 K (2 K + 1)^{r - s_1}} \ge (2 K)^{(r - s_1 + 1)/2} = \Omega(\eta^{-(r - s_1 + 1)}) \gg (\log(1/\eta))^{r - s_1 + 1}$. Grouping $\Gamma_r(\xi) := \sum_{H \le b < 2 H} \sum_{h \in \mathcal{R}_r, \xi_b(h) = \xi} \alpha_h$ across $b \in [H, 2 H)$ ($H > 4 K + 2$) overlaps at most $2 K^2$ bases at any frequency $\xi$, giving the upper $\ell^2$ bound $\|\Gamma_r\|_{\ell^2(\mathbb{Z})} \le \sqrt{2 K^2 H}\,\|\alpha\|_{\ell^2(\mathcal{R}_r)}$ while singular measures $\mu \perp \mathrm{Leb}$ satisfy $\sum_{\xi \in \mathbb{Z}} |\widehat{\mu}(\xi)|^2 = +\infty$ (so global Parseval on $\widehat{\mu}$ is unavailable, and bounding $|\widehat{\mu}(-\xi)| \le T_\mu(\frac{1}{2} H^r)$ in $\|\Gamma_r\|_{\ell^2}(\sum_{\xi \in \mathrm{supp}(\Gamma_r)} |\widehat{\mu}(-\xi)|^2)^{1/2}$ again incurs $\sqrt{H \cdot 2 K (2 K + 1)^{r - s_1}}$). (Scope: the $\le 2 K^2$ multiplicity estimate is purely an upper bound and does not bound phased cancellation in $\Gamma_r$ or $\sum_\xi \Gamma_r(\xi)\widehat{\mu}(-\xi)$ from below, nor does $\sum_{\xi \in \mathbb{Z}} |\widehat{\mu}(\xi)|^2 = +\infty$ lower-bound $\widehat{\mu}$ on the selected rows.)*

*Proof.* On $\mathbb{T}$, $0 \le \mathbf{1}_{J^+} * F_K \le 1$, $\eta_{\mathrm{Fej}} < 1$, and $a_J \le 1$, so $0 < Q_J(z) \le 1 + 2 w_J < 1 + 2 W_{\max}^*$, proving (1). In (2), digit injectivity for $b \ge 2 K + 1$ maps the $2 K (2 K + 1)^{r - s_1}$ rows of $\mathcal{R}_r$ to distinct frequencies $\xi_b(h)$ with $|\xi_b(h)| > \frac{1}{2} b^r$, while `GF-689` Lemma 3.1(2) bounds the number of bases $b \in [H, 2 H)$ hitting any $\xi$ at fixed top index $r$ across $K$ sign-matched values of $h_r$ by $2 K^2$ (giving $|\Gamma_r(\xi)|^2 \le 2 K^2 \sum_{b, h : \xi_b(h) = \xi} |\alpha_h|^2$). Finally, if $\widehat{\mu} \in \ell^2(\mathbb{Z})$, the Riesz–Fischer theorem supplies $g \in L^2(\mathbb{T})$ with $\widehat{g} = \widehat{\mu}$, forcing $d\mu = g\,dx \ll \mathrm{Leb}$ by uniqueness of Fourier coefficients, impossible when $\mu \perp \mathrm{Leb}$. $\square$

**Proposition 3.4 (Uniform phase-blind 2-sparse Fourier upper bound for single-base failure at $\varepsilon = 1/2$).** *Fix any $\kappa' \in (0, \frac{1}{2})$, put $\nu_0 := \frac{1/2 - \kappa'}{2} > 0$, $g := \lceil \frac{12}{1/2 - \kappa'} \rceil$, $K_0 := \lceil \frac{144}{(1/2 - \kappa')^2} \rceil$, $\overline{L}_0 := \frac{2}{\pi}(1 + \log K_0)$, and $s_1 := \lceil \kappa' N \rceil$. For **every** Borel probability measure $\mu$ on $\mathbb{T}$, **every** $N \ge N_{\mathrm{red}}(\frac{1}{2}, \kappa')$, and **every** integer base $b \ge 2$,*

```math
\mu\Big(\big\{x \in [0, 1) : D_N(x; b) > \tfrac{1}{2}\big\}\Big)
\le \frac{16 e g^2 \overline{L}_0^2}{\nu_0^2(1 - \kappa') N}
+ \frac{g^2 \overline{L}_0^2}{\nu_0^2} \max_{\substack{s_1 \le i_1, i_2 < N \\ 1 \le |h_1|, |h_2| \le K_0 \\ h_1 b^{i_1} + h_2 b^{i_2} \ne 0}} \Big|\widehat{\mu}\big(h_1 b^{i_1} + h_2 b^{i_2}\big)\Big|.
```

*Proof.* Set $m = 1$ in `GF-689` Theorem 2.1(1) at $\varepsilon = \frac{1}{2}$: on $\{D_N(x; b) > \frac{1}{2}\}$, at least one of the $< g^2$ centered late polynomials $Z_G(b^{s_1} x) = \sum_{j = 0}^{n - 1}(f_G(b^{s_1 + j} x) - p_G)$ ($n = N - s_1 \ge \frac{1 - \kappa'}{2} N$) exceeds $\nu_0 n$, so the nonnegative sum $\frac{1}{(\nu_0 n)^2}\sum_G Z_G(b^{s_1} x)^2$ exceeds $1$ (note that this finite discrete-grid sum of squares is **not** translation-invariant — e.g. at $\frac{1}{2} - \kappa' = \frac{12}{\sqrt{650}}$, where $g = 26$ and $K_0 = 650$, its harmonic $2 K_0$ is a nonzero sum of squares of real top coefficients — whereas the final modulus upper bound above ignores Fourier phases of $\widehat{\mu}$). Every nonzero harmonic of $Z_G(b^{s_1} x)^2$ has the 2-sparse form $h_1 b^{i_1} + h_2 b^{i_2} \ne 0$ ($s_1 \le i_1, i_2 < N$, $1 \le |h_1|, |h_2| \le K_0$, modulus $\ge b^{s_1}$), total nonzero $\ell^1$ weight $\le (n \overline{L}_0)^2$, and Lebesgue constant term $\le 8 e \overline{L}_0^2 n$. $\square$

### 3.3 Exact First Failed Implication on the Positive Side

- **Open step and first failed implication (Positive side):** The open positive-side step is proving a lower-rate estimate $\underline{\rho}_R(x, 1/2) \ge I(1/2) - \eta$ ($\mu$-a.e.) at **one common finite $c_0 \ge 1$** for **arbitrarily small fixed slack $\eta \in (0, 1/8]$** and each $\mu \in \mathcal{M}_{c_0}^{\mathrm{O}}$ (for which a sufficient strategy is summability in $N$ of $\sum_{\lfloor e^{\lambda_0(1/2) N} \rfloor < b \le \lfloor e^{(I(1/2) - \eta) N} \rfloor} \mu(D_N(x; b) > 1/2)$, with estimates allowed to depend on each fixed $\eta$ and $\mu$):
  1. In **multi-slice auxiliary-coin majorization** (§3.1) on the Fejér outer-indicator family $f = \mathbf{1}_{J^+} * F_K$, pointwise domination $\ge \mathbf{1}_{E_M}$ alone imposes neither $v, \eta_1 = O(\eta)$ nor a growing Fourier norm (and interior lengths bounded away from $p_*(1/2)$, such as $p = \frac{1}{8}$, still admit constant degree and $O(1)$ norm under the large-$M$ mean bound), **but** on near-minimizer arcs $p = p_*(1/2) + O(\eta)$ with Theorem 1.3(2)'s $d = \frac{1}{2} - \frac{\eta}{4 M'(1/2)}$ and smoothing parameters $(v, K)$ fixed per slack $\eta$, requiring $(1 - \eta_1)^{-k_0} \widehat{W_{k_0}}(0) \le e^{-\rho M}$ or $2 \widehat{W_{k_1}}(0) \le e^{-\rho M}$ ($\rho = I(1/2) - \frac{3\eta}{8}$, $k_1 = \lceil (1 - 2\eta_1) k_0 \rceil$) for all sufficiently large $M$ forces $v = O(\eta)$ and $\eta_1 = O(\eta)$ ($K = \Omega(\eta^{-2})$), leaving Proposition 3.1's full-support top layer $s = M$ with $\ell^1$ base $\sum_{1 \le |u| \le K} |\widehat{f}(u)| = \Omega(\log(1/\eta)) \to \infty$ as $\eta \downarrow 0$ (and $\Theta(\log(1/\eta))$ under Theorem 1.3(2)'s degree choice $K = \Theta(\eta^{-2})$).
  2. In **cross-row $L^2$ / Fejér–Riesz estimation** (§3.2), $\|\widehat{Q_J}\|_{\ell^2(\mathbb{Z})} = O(1)$ evades `BA-370` on the test coefficients $\alpha_h$, **but** singular measures satisfy $\widehat{\mu} \notin \ell^2(\mathbb{Z})$, and bounding $|\widehat{\mu}(-\xi)|$ pointwise by $T_\mu(\frac{1}{2} b^r)$ in Proposition 3.3(2)'s Cauchy–Schwarz upper estimate introduces the exact row-support factor $|\mathcal{R}_r|^{1/2} = \sqrt{2 K (2 K + 1)^{r - s_1}} \ge (2 K)^{(r - s_1 + 1)/2} = \Omega(\eta^{-(r - s_1 + 1)})$ (without ruling out phased cancellation in $\sum_\xi \Gamma_r(\xi)\widehat{\mu}(-\xi)$).
  3. In **second-moment / variance estimation** (§3.1–3.2), Proposition 3.4 gives an $\eta$-free $\frac{O(1)}{N}$ Lebesgue term (too large to sum over $H = \lceil e^{\lambda N} \rceil$ bases without raising $Z_G$ to power $2m \asymp \lambda N$, which cannot reach $I(1/2)$), while `GF-674` A2's lower-tail Chebyshev bound $\mu(S < \frac{1}{2}\mathbb{E} S) \le \frac{4\,\mathrm{Var}(S)}{(\mathbb{E} S)^2}$ requires covariance **upper** bounds on passing-orbit false-positive indicators (positivity $\mathbb{E}[S^2] \ge (\mathbb{E} S)^2$ alone gives no lower-tail bound) and goes in the upper-rate rather than upper-union-bound direction.

---

## 4. Negative-Side One-Pass Investigation: Correlated Multi-Base Perturbations at Large $c$ (§D.3)

Conversely, to refute finite saturation ($c_{\mathrm{sat}, R}^-(1/2) = +\infty$), one must construct for **arbitrarily large fixed $c > \sqrt{2 I(1/2)}$** a measure $\mu \in \mathcal{M}_c^{\mathrm{glob}}$ lowering $\mathrm{ess\,inf}_\mu\, \underline{\rho}_R(\cdot, 1/2)$ below $I(1/2)$ by even a tiny $c$-dependent amount $\eta(c) > 0$ (recognizing that Theorem 1.3 already forces $\eta(c) \le e^2 \exp(-\exp(c / 10{,}000))$ for $c \ge 140{,}000$, and that a finite shift of the initial scale $N_1$ only converts an eventual bound into a global bound at the **same** $c$ without increasing $c$ asymptotically). We test four candidate negative-side correlation mechanisms.

### 4.1 Subset-Product Mass & Low-Frequency Corruption and Forward-Difference Zero Relations

To shrink stage $j$'s maximum log-frequency from $\frac{1}{2}\lambda N_j^2$ to $\delta \lambda N_j^2$ ($\delta \ll 1/c^2$) while attempting to boost a subset of $K_j \gg 1$ bases in $[H_j, 2 H_j)$ simultaneously, a natural multiplicative candidate is the **binomial subset-product mixture**

```math
\Pi_j(x) := \prod_{b = H_j}^{2 H_j - 1} \Big((1 - \theta_j) + \theta_j P_{j, b}^{\mathrm{early}}(x)\Big)
= \sum_{S \subseteq [H_j, 2 H_j)} \theta_j^{|S|}(1 - \theta_j)^{H_j - |S|} \prod_{b \in S} P_{j, b}^{\mathrm{early}}(x) > 0
```

(with $\theta_j = K_j / H_j \in (0, 1)$), or the fixed-size average $\binom{H_j}{K_j}^{-1}\sum_{|S| = K_j} \prod_{b \in S} P_{j, b}^{\mathrm{early}}(x)$.

**Proposition 4.1 (Nonnegative-spectrum subset-product mass inflation, signed-spectrum counterexample, and forward-difference / symmetric-difference zero relations).**
1. **First-power $|\xi| = 1$ leakage and DC mass inflation under $\widehat{B} \ge 0$ (and signed-spectrum reversal):** *Suppose $P_{j, b}^{\mathrm{early}}(x)$ includes power $i = 1$ ($P_{j, b}^{\mathrm{early}}(x) = \prod_{i \in I_j} B(b^i x)$ with $1 \in I_j$, real $B \ge 0$, $\widehat{B}(0) = 1$, $\widehat{B}(1) > 0$, $\theta_j \in (0, 1]$) and **`B` has nonnegative Fourier coefficients** $\widehat{B}(h) \ge 0$ for all $h \in \mathbb{Z}$. Because every factor $(1 - \theta_j) + \theta_j P_{j, b}^{\mathrm{early}}$ has nonnegative Fourier coefficients, zero cancellation can occur across tuples: for $H_j \ge 2$, the $H_j - 1$ adjacent pairs $(b, b + 1)$ contribute $(b + 1)^1 - b^1 = 1$ and force $\widehat{\Pi_j}(1) \ge (H_j - 1)\theta_j^2 \widehat{B}(1)^2 > 0$ (destroying the inter-stage spectral gap $[1, \frac{1}{2} H_j)$), and for $H_j \ge 4$, the $H_j - 3$ consecutive 4-tuples $(b, b + 1, b + 2, b + 3)$ satisfy $\pm(b + (b + 3) - (b + 1) - (b + 2)) = 0$ and force $\widehat{\Pi_j}(0) \ge 1 + 2(H_j - 3)\theta_j^4 \widehat{B}(1)^4 > 1$. Separate four-factor example: on $b \in \{8, 9, 10, 11\}$ with $\theta = \frac{1}{2}$ and $B(t) = 1 + \cos(2\pi t)$ ($i = 1$), its two signed zero tuples give $\widehat{\Pi_1}(0) = 1 + \frac{2}{256} = \frac{129}{128} > 1$ and its three adjacent differences give $\widehat{\Pi_1}(1) = \frac{3}{16} > 0$. **Refuted unconditional boundary ($\widehat{B}$ signed):** $\widehat{B}(1) > 0$ alone does **not** imply $\widehat{\Pi_j}(0) \ge 1$ (nor determine the sign or nonvanishing of $\widehat{\Pi_j}(1)$) when $\widehat{B}$ has negative harmonics: on the full one-position shell $8 \le b < 16$ at $\theta = \frac{1}{2}$, $B_-(t) := 1 + \frac{1}{4}\cos(2\pi t) - \frac{1}{4}\cos(4\pi t) \ge \frac{1}{2} > 0$ has $\widehat{B_-}(0) = 1$ and $\widehat{B_-}(1) = \frac{1}{8} > 0$, yet three-base zero relations $b + (b + 2) - 2(b + 1) = 0$ carry negative weight and pull $\widehat{\Pi_-}(0) = \frac{2{,}146{,}304{,}045}{2{,}147{,}483{,}648} < 1$ (whereas flipping the second harmonic to $B_+(t) := 1 + \frac{1}{4}\cos(2\pi t) + \frac{1}{4}\cos(4\pi t)$ restores $\widehat{B_+} \ge 0$ and gives $\widehat{\Pi_+}(0) = \frac{2{,}177{,}393{,}845}{2{,}147{,}483{,}648} > 1$ and $\widehat{\Pi_+}(1) = \frac{90{,}841{,}371}{2{,}147{,}483{,}648} > 0$, both cross-checked by dual methods in [`verify.py`](verify.py)).*
2. **Exact $(s + 1)$-th forward-difference zero relations and unit-digit symmetric-difference pigeonhole collisions:** *Omitting early powers $1 \le i < s$ does not restore dissociation across bases: for **every** integer exponent $s \ge 1$ and **every** integer $b$, the polynomial $u \mapsto u^s$ of degree $s$ has identically vanishing $(s + 1)$-th forward difference across $s + 2$ consecutive bases $b, b + 1, \dots, b + s + 1$:*
   ```math
   \sum_{r = 0}^{s + 1} (-1)^{s + 1 - r} \binom{s + 1}{r} (b + r)^s = 0
   ```
   *(realizing this $(s + 2)$-base zero tuple in a single-position product requires bump harmonics up to magnitude $\binom{s + 1}{\lfloor (s + 1)/2 \rfloor}$ in $\mathrm{supp}(\widehat{B})$ — already $|h| = 3$ at $s = 2$ — plus $\widehat{B} \ge 0$ to preclude cancellation). Independently, using **only unit digits $h_b \in \{\pm 1\}$** at a single power $i \in \{1, \dots, m_j\}$ ($m_j = \lfloor \delta N_j \rfloor$), fix any constant $\alpha > \frac{\delta}{\lambda}$: for all sufficiently large $N_j$ and every integer $r$ in the range*
   ```math
   \big\lceil \delta N_j + \alpha\log N_j \big\rceil \le r \le \left\lfloor \frac{H_j}{2} \right\rfloor,
   ```
   *the subset count $\binom{H_j}{r}$ strictly exceeds $r(2 H_j - 1)^i + 1$ (note $r = \lfloor \delta N_j \rfloor + O(1)$ is insufficient because $\log\binom{H_j}{r} = \delta\lambda N_j^2 - \delta N_j\log N_j + O(N_j)$ falls below $\delta\lambda N_j^2$, and $r \le \lfloor H_j / 2 \rfloor$ is required since $\binom{H_j}{H_j} = 1$). By pigeonhole, two distinct $r$-subsets $T_1 \ne T_2 \subseteq [H_j, 2 H_j)$ have equal $+1$ sums $\sum_{b \in T_1} b^i = \sum_{b \in T_2} b^i$; canceling $T_1 \cap T_2$ yields an exact **unit-digit ($\pm 1$) zero-frequency ($\xi = 0$) relation** $\sum_{b \in T_1 \setminus T_2} b^i - \sum_{b \in T_2 \setminus T_1} b^i = 0$ on the symmetric difference $T_1 \triangle T_2$ of even size $4 \le |T_1 \triangle T_2| = 2|T_1 \setminus T_2| \le 2 r$ (without guaranteeing any particular small nonzero frequency when $i \ge 2$).*

*Proof.* In (1), nonnegativity $\widehat{B} \ge 0$ makes every product coefficient a sum of nonnegative terms, giving the stated $(H_j - 1)\theta_j^2 \widehat{B}(1)^2$ and $1 + 2(H_j - 3)\theta_j^4 \widehat{B}(1)^4$ lower bounds; on $\{8, 9, 10, 11\}$ with $1 + \frac{1}{4}(e(bx) + e(-bx))$, only the empty subset and $\pm(8 + 11 - 9 - 10) = 0$ hit $\xi = 0$ ($1 + 2 \cdot 4^{-4} = \frac{129}{128}$) and only $(9 - 8), (10 - 9), (11 - 10)$ hit $\xi = 1$ ($3 \cdot 4^{-2} = \frac{3}{16}$, as 4-subsets have even sum), while for $B_\mp(t) = \frac{5}{4} + \frac{1}{4} u - \frac{1}{2} u^2 \ge \frac{1}{2}$ (resp. $\frac{1}{2}(u + \frac{1}{4})^2 + \frac{23}{32} \ge \frac{23}{32}$, $u = \cos 2\pi t$) [`verify.py`](verify.py) certifies $\widehat{\Pi_\mp}(0)$ and $\widehat{\Pi_+}(1)$ identically by dictionary multiplication and $256$-node DFT. In (2), $\Delta^{s + 1}(u^s) \equiv 0$ since each forward difference reduces degree by $1$. For $r_0 := \lceil \delta N_j + \alpha\log N_j \rceil$ ($\alpha > \delta / \lambda$) and large $N_j$, $\log\binom{H_j}{r_0} \ge r_0\log(H_j / r_0) \ge (\delta N_j + \alpha\log N_j)(\lambda N_j - \log N_j - O(1)) = \delta\lambda N_j^2 + (\alpha\lambda - \delta) N_j\log N_j - O(N_j) > \delta\lambda N_j^2 + O(N_j) \ge \log(H_j(2 H_j)^{m_j} + 1)$, and monotonicity of $r \mapsto \binom{H_j}{r}$ on $r_0 \le r \le \lfloor H_j / 2 \rfloor$ gives $\binom{H_j}{r} \ge \binom{H_j}{r_0} > r(2 H_j - 1)^i + 1$; finally $|T_1 \setminus T_2| \ge 2$ because $b \mapsto b^i$ is injective on $[H_j, 2 H_j)$. $\square$

### 4.2 Conditional Dilution-vs-Concentration Balance, Adaptive-Selection Counterexample, and $L^2$-Density Trap

Even if one renormalizes $\widetilde{\Pi}_j := \Pi_j / \widehat{\Pi_j}(0)$ or replaces subset products by an **arbitrary** correlated early-prefix stage density $P_j(x) \ge 0$ ($\int_{\mathbb{T}} P_j(x)\,dx = 1$) of **strictly small common degree $\deg(P_j) < H_j^{m_j + 1}$** ($m_j = \lfloor \delta N_j \rfloor$, $\delta \in (0, \frac{1}{2})$; note that the weaker cutoff $\deg(P_j) < (2 H_j)^{m_j + 1}$ would allow $1 + \cos(2\pi H_j^{m_j + 1} x)$, whose pushforward under $x \mapsto \{H_j^{m_j + 1} x\}$ is $(1 + \cos(2\pi y))\,dy \ne \mathrm{Leb}$), every individual base $b \in [H_j, 2 H_j)$ retains its exact Lebesgue late-orbit law. Crucially, however, marginal late-orbit bounds force an exponential base count $K_j$ **only for predetermined base lists or under a post-selection conditional tail bound** — **not** for unrestricted sample-adaptive lists $S(x)$ of size $K_j$.

**Theorem 4.2 (Exact late Lebesgue pushforward, conditional vs. adaptive multi-base count, conditional dilution loss, and $L^2$-density trap).** *Fix $p \in (0, \frac{1}{2})$, $\delta \in (0, \frac{1}{2})$, and $\lambda \in (0, I(1/2))$, and put $H_j := \lceil e^{\lambda N_j} \rceil$ and $m_j := \lfloor \delta N_j \rfloor \ge 2$. Let $P_j(x) \ge 0$ ($\int_{\mathbb{T}} P_j(x)\,dx = 1$) be any trigonometric polynomial density on $\mathbb{T}$ of degree $\deg(P_j) < H_j^{m_j + 1}$ (hence $< b^{m_j + 1}$ for all $b \in [H_j, 2 H_j)$).*
1. **Exact late Lebesgue pushforward, predetermined/conditional count necessity, and adaptive-selection counterexample:** *For any base $b \in [H_j, 2 H_j)$, let $S_b^{\mathrm{early}}(x) := \sum_{i = 0}^{m_j} \mathbf{1}_{[0, p)}(\{b^i x\})$ and $S_b^{\mathrm{late}}(x) := \sum_{i = m_j + 1}^{N_j - 1} \mathbf{1}_{[0, p)}(\{b^i x\})$ ($n := N_j - m_j - 1 \ge 1$). Because $\deg(P_j) < H_j^{m_j + 1} \le b^{m_j + 1}$, the pushforward of $P_j(x)\,dx$ under $x \mapsto y := \{b^{m_j + 1} x\}$ is **identically $\mathrm{Leb}$** on $[0, 1)$, so $S_b^{\mathrm{late}}$ under $P_j(x)\,dx$ has the **exact Lebesgue $b$-adic orbit law** of $S_b^{\mathrm{late}, 0}(y) := \sum_{r = 0}^{n - 1} \mathbf{1}_{[0, p)}(\{b^r y\})$ under $\mathrm{Leb}$ (equal to $\mathrm{Bin}(n, p)$ whenever $b p \in \mathbb{Z}$). For any early fraction $q_{\mathrm{early}} \in (p, 1]$, put $\delta_j := \frac{m_j + 1}{N_j} = \delta + O(N_j^{-1})$ and $q_{\mathrm{late}} := \frac{N_j(p + 1/2) - (m_j + 1) q_{\mathrm{early}}}{n}$. If $q_{\mathrm{late}} > 1$ then $\{S_b^{\mathrm{early}} \le (m_j + 1) q_{\mathrm{early}}\} \cap \{S_b^{\mathrm{early}} + S_b^{\mathrm{late}} > N_j(p + \frac{1}{2})\}$ is empty; if $p + H_j^{-1} < q_{\mathrm{late}} \le 1$, then for every $b \in [H_j, 2 H_j)$,*
   ```math
   \int_{\mathbb{T}} \mathbf{1}_{\{S_b^{\mathrm{late}}(x) \ge n q_{\mathrm{late}}\}}\, P_j(x)\,dx
   = \mathrm{Leb}\big(\{y \in [0, 1) : S_b^{\mathrm{late}, 0}(y) \ge n q_{\mathrm{late}}\}\big)
   \le \exp\Big({-}n D_{\mathrm{KL}}\big(q_{\mathrm{late}} \,\|\, p + H_j^{-1}\big)\Big),
   ```
   *and by strict convexity of $u \mapsto D_{\mathrm{KL}}(u \,\|\, p)$,*
   ```math
   \delta_j D_{\mathrm{KL}}(q_{\mathrm{early}} \,\|\, p) + (1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p)
   \ge D_{\mathrm{KL}}\left(p + \frac{1}{2} \,\middle\|\, p\right) \ge I\left(\frac{1}{2}\right)
   ```
   *(strict $> D_{\mathrm{KL}}(p + \frac{1}{2} \,\|\, p)$ whenever $q_{\mathrm{early}} \ne p + \frac{1}{2}$, with $D_{\mathrm{KL}}(1 \,\|\, p) := \log(1 / p)$ at $q_{\mathrm{late}} = 1$). Consequently, if $\mathbb{P}_{P_j}(\exists b \in S(x) : S_b^{\mathrm{late}}(x) \ge n q_{\mathrm{late}}) \ge \theta_1 \in (0, 1)$ holds either for a **predetermined ($x$-independent) list** $S(x) \equiv \mathcal{L}_j \subseteq [H_j, 2 H_j)$ of size $|\mathcal{L}_j| \le K_j$ ($C_{\mathrm{sel}} := 1$) or for a measurable list $S(x) \subseteq [H_j, 2 H_j)$ with $\mathbb{E}_{P_j}[|S(x)|] \le K_j$ satisfying the **post-selection conditional tail bound** $\mathbb{P}_{P_j}(S_b^{\mathrm{late}}(x) \ge n q_{\mathrm{late}} \mid b \in S(x)) \le C_{\mathrm{sel}} \exp(-n D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p + H_j^{-1}))$ for all $b \in [H_j, 2 H_j)$ with $\mathbb{P}_{P_j}(b \in S(x)) > 0$ ($C_{\mathrm{sel}} < \infty$), then necessarily*
   ```math
   K_j \ge \frac{\theta_1}{C_{\mathrm{sel}}} \exp\Big(n D_{\mathrm{KL}}\big(q_{\mathrm{late}} \,\|\, p + H_j^{-1}\big)\Big)
   = \exp\Big((1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p) N_j - o(N_j)\Big)
   ```
   *(as $N_j \to \infty$ at fixed $\theta_1, C_{\mathrm{sel}} > 0$). **Refuted unconditional adaptive boundary:** Without a predetermined list or conditional tail bound after selection, $|S(x)| = K_j$ alone does **not** yield factor $K_j$: for $P_j \equiv 1$, $N = 5$, $\delta = \frac{2}{5}$, $\lambda = \frac{\log 10}{5}$, $H = 10$, $p = \frac{149}{500}$, and $q_{\mathrm{early}} = \frac{2}{3}$ ($m = 2$, $n = 2$, $q_{\mathrm{late}} = \frac{199}{200}$, $p + H^{-1} = \frac{199}{500}$), selecting $S(x) := \{10\}$ when $S_{10}^{\mathrm{late}}(x) = 2$ and $S(x) := \{11\}$ otherwise satisfies $|S(x)| = 1$ everywhere yet succeeds on $\{S_{10}^{\mathrm{late}} = 2\} \cup \{S_{11}^{\mathrm{late}} = 2\}$ with exact Lebesgue measure*
   ```math
   \frac{13{,}646{,}940{,}111}{73{,}205{,}000{,}000} > 0.186 > 0.17 > \exp\Big({-}2 D_{\mathrm{KL}}\big(199/200 \,\|\, 199/500\big)\Big)
   ```
   *(certified via exact interval merging and 100th-power rational comparison against $\frac{602 \cdot 2^{199}}{5^{200}}$ in [`verify.py`](verify.py); this tests the selected late tail alone and does not assert a full discrepancy counterexample).*
2. **Conditional dilution-loss reversal ($c = O(\sqrt{\delta}) \to 0$ under the count and negative-part hypotheses):** *Suppose that on an event $E_j$ of $P_j$-probability $\ge \theta_0 \in (0, 1)$, at least $K_j$ ($1 \le K_j \le H_j$) bases $b \in [H_j, 2 H_j)$ satisfy $A_b(x) := \frac{1}{m_j - s_j + 1}\sum_{i = s_j}^{m_j} \psi_0(b^i x) \ge \gamma_0 > 0$ ($s_j := \lceil \frac{\delta}{2} N_j \rceil$, $\psi_0$ a fixed real polynomial of degree $d_0$ with $\widehat{\psi_0}(0) = 0$ and $\sum_{1 \le |h| \le d_0} |\widehat{\psi_0}(h)| =: L_0$), **and** the negative parts summed over **all** $H_j$ shell bases satisfy $\sum_{b = H_j}^{2 H_j - 1} \mathbb{E}_{P_j}[(A_b(x))_-] \le \frac{1}{2}\theta_0 \gamma_0 K_j$ (an explicit quantitative assumption: unbiasedness $\mathbb{E}_{P_j}[A_b] = 0$ or nonnegative spectrum $\widehat{P_j} \ge 0$ does **not** imply it automatically, as shown by $P_j \equiv 1$, $\psi_0(t) = \cos(2\pi t)$, $K_j = 1$, $\gamma_0 = \frac{1}{2}$ for small $\theta_0 > 0$, where all bases exceed $\frac{1}{2}$ near $0$ while $\mathbb{E}[(A_b)_-] > 0$ is fixed). Then there exist $b_* \in [H_j, 2 H_j)$, $i_* \in [s_j, m_j]$, and $1 \le |h_*| \le d_0$ such that*
   ```math
   \big|\widehat{P_j}(h_* b_*^{i_*})\big| \ge \frac{\theta_0 \gamma_0}{2 L_0} \cdot \frac{K_j}{H_j}.
   ```
   *If, in addition, $1 \le K_j \le H_j$ satisfies the exponential count hypothesis $K_j \ge \exp\big((1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p) N_j - o(N_j)\big)$ with $q_{\mathrm{early}} \le q_{\max} < 1$ (note that at **fixed** $p, \lambda < I(1/2), q_{\max} < 1$, for small $\delta$ one has $(1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p) > \lambda$ so this required count exceeds $H_j$ outright and no $K_j \le H_j$ exists; when $K_j \le H_j$ is feasible, including when $\lambda \in [\lambda_{\min}, I(1/2))$ is tuned within $O(\delta)$ of $I(1/2)$), part (1) gives $\frac{K_j}{H_j} \ge \exp\big({-}(\delta D_{\mathrm{KL}}(q_{\max} \,\|\, p) + o(1)) N_j\big)$ against $\log |h_* b_*^{i_*}| \ge \frac{\delta}{2}\lambda N_j^2$, forcing any stage-uniform envelope $|\widehat{P_j}(\xi)| \le e^{-c\sqrt{\log |\xi|}}$ to satisfy*
   ```math
   c \le \frac{D_{\mathrm{KL}}(q_{\max} \,\|\, p)}{\sqrt{\lambda / 2}} \sqrt{\delta} \longrightarrow 0 \qquad (\delta \downarrow 0,\ \lambda \ge \lambda_{\min} > 0).
   ```
3. **$L^2$-density trap when base count outruns single-stage concentration cost:** *If instead one keeps $K_j = 1$ (plain base average $P_j = H_j^{-1}\sum_{b = H_j}^{2 H_j - 1} P_{j, b}^{\mathrm{early}}$, $P_{j, b}^{\mathrm{early}}(x) = \prod_{i = 1}^{m_j} B(b^i x)$) with a fixed bump $B$ ($\|\widehat{B}\|_{\ell^1} = L_B < \infty$) on $m_j = \lfloor \delta N_j \rfloor$ early positions where $\delta \log L_B < \lambda$ and separated stages $H_j > 10(1 + \sum_{k < j} D_k)$, then $\|P_j - 1\|_{L^2(\mathbb{T})} \le \sqrt{\frac{2 d_B^2 m_j}{H_j} L_B^{m_j}} = \exp\big({-}\frac{1}{2}(\lambda - \delta\log L_B) N_j + o(N_j)\big)$ is summable over $j$, so $\prod_{j \ge 1} P_j$ converges in $L^2(\mathbb{T})$ to an **absolutely continuous density** $\mu \ll \mathrm{Leb}$, on which $\underline{\rho}_R(x, 1/2) = I(1/2)$ $\mu$-a.e. (`GF-663`).*

*Proof.*
(1) For every $b \in [H_j, 2 H_j)$ and integer $h \ne 0$, $|h b^{m_j + 1}| \ge b^{m_j + 1} \ge H_j^{m_j + 1} > \deg(P_j)$, so $\int_{\mathbb{T}} e(-h b^{m_j + 1} x) P_j(x)\,dx = \widehat{P_j}(h b^{m_j + 1}) = 0 = \widehat{\mathrm{Leb}}(h)$. By uniqueness of Fourier coefficients on $\mathbb{T}$, the pushforward of $P_j(x)\,dx$ under $x \mapsto y := \{b^{m_j + 1} x\}$ is identically $\mathrm{Leb}$, giving $S_b^{\mathrm{late}}$ the exact Lebesgue law of $S_b^{\mathrm{late}, 0}$. For $t > 0$, define the positive Perron–Frobenius operator $(M_b \phi)(y) := \frac{1}{b}\sum_{d = 0}^{b - 1} e^{t \mathbf{1}_{[0, p)}((y + d)/b)} \phi\big(\frac{y + d}{b}\big)$ on $L^1([0, 1))$. Substituting $u = \frac{y + k}{b^n}$ ($0 \le k < b^n$, where $\{b^r u\} = \big\{\frac{y + (k \bmod b^{n - r})}{b^{n - r}}\big\}$ for $0 \le r < n$) gives $\int_0^1 e^{t S_b^{\mathrm{late}, 0}(u)}\,du = \int_0^1 (M_b^n \mathbf{1})(y)\,dy$ by induction on $n \ge 1$. Since $\#\{0 \le d < b : y + d < b p\} \le \lfloor b p \rfloor + 1 \le b p + 1$, $(M_b \mathbf{1})(y) \le 1 + (p + H_j^{-1})(e^t - 1)$ pointwise, so positivity of $M_b$ and Markov's inequality (sending $t \to +\infty$ at $q_{\mathrm{late}} = 1$) give $\mathrm{Leb}(S_b^{\mathrm{late}, 0} \ge n q_{\mathrm{late}}) \le \exp\big({-}n D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p + H_j^{-1})\big)$ for $p + H_j^{-1} < q_{\mathrm{late}} \le 1$. Convexity of $u \mapsto D_{\mathrm{KL}}(u \,\|\, p)$ on $\delta_j q_{\mathrm{early}} + (1 - \delta_j) q_{\mathrm{late}} = p + \frac{1}{2}$ yields the KL balance. Under a predetermined list $\mathcal{L}_j$ or the conditional tail bound $\mathbb{P}_{P_j}(S_b^{\mathrm{late}} \ge n q_{\mathrm{late}} \mid b \in S(x)) \le C_{\mathrm{sel}} \exp(-n D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p + H_j^{-1}))$,

```math
\theta_1 \le \sum_{b = H_j}^{2 H_j - 1} \mathbb{P}_{P_j}\big(b \in S(x),\ S_b^{\mathrm{late}}(x) \ge n q_{\mathrm{late}}\big)
\le C_{\mathrm{sel}} \mathbb{E}_{P_j}[|S(x)|] \exp\Big({-}n D_{\mathrm{KL}}\big(q_{\mathrm{late}} \,\|\, p + H_j^{-1}\big)\Big),
```

giving $K_j \ge \frac{\theta_1}{C_{\mathrm{sel}}} \exp(n D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p + H_j^{-1})) = \exp((1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p) N_j - o(N_j))$ because $n = (1 - \delta_j) N_j$ and $n H_j^{-1} \to 0$. In the $N = 5$ adaptive counterexample, $\{S_b^{\mathrm{late}} = 2\}$ is the disjoint union over $0 \le i < b^3$ and integral $0 \le k < b p$ of $[\frac{b i + k}{b^4}, \frac{b i + k + \min(p, b p - k)}{b^4})$, whose merged union over $b \in \{10, 11\}$ has measure $\frac{13{,}646{,}940{,}111}{73{,}205{,}000{,}000}$.

(2) Using $A_b = (A_b)_+ - (A_b)_-$ and $\sum_{b = H_j}^{2 H_j - 1} (A_b)_+ \ge \gamma_0 K_j$ on $E_j$ gives

```math
\sum_{b = H_j}^{2 H_j - 1} \int_{\mathbb{T}} A_b(x) P_j(x)\,dx
= \sum_{b = H_j}^{2 H_j - 1} \mathbb{E}_{P_j}[(A_b)_+] - \sum_{b = H_j}^{2 H_j - 1} \mathbb{E}_{P_j}[(A_b)_-]
\ge \theta_0 \gamma_0 K_j - \frac{1}{2}\theta_0 \gamma_0 K_j = \frac{1}{2}\theta_0 \gamma_0 K_j.
```

On the other hand, expanding $\psi_0(b^i x) = \sum_{1 \le |h| \le d_0} \widehat{\psi_0}(h) e(h b^i x)$ gives $\big|\int_{\mathbb{T}} A_b(x) P_j(x)\,dx\big| \le L_0 \max_{s_j \le i \le m_j, 1 \le |h| \le d_0} |\widehat{P_j}(h b^i)|$, so averaging over the $H_j$ bases in $[H_j, 2 H_j)$ forces $\max_{b, i, h} |\widehat{P_j}(h b^i)| \ge \frac{\theta_0 \gamma_0}{2 L_0} \cdot \frac{K_j}{H_j}$. Substituting $K_j / H_j \ge \exp\big(((1 - \delta_j) D_{\mathrm{KL}}(q_{\mathrm{late}} \,\|\, p) - \lambda - o(1)) N_j\big) \ge \exp\big({-}(\delta D_{\mathrm{KL}}(q_{\mathrm{early}} \,\|\, p) + o(1)) N_j\big)$ (from part 1 and $\lambda < I(1/2)$) against $\log |h_* b_*^{i_*}| \ge s_j \log H_j \ge \frac{\delta}{2}\lambda N_j^2$ yields $c \le \frac{D_{\mathrm{KL}}(q_{\max} \,\|\, p)}{\sqrt{\lambda / 2}}\sqrt{\delta}$.

(3) By `GF-689` Lemma 3.1(2) and Parseval's identity, $\|P_j - 1\|_{L^2(\mathbb{T})}^2 = \sum_{\xi \ne 0} |\widehat{P_j}(\xi)|^2 \le \|\widehat{P_j}\|_{\ell^\infty(\mathbb{Z}\setminus\{0\})} \|\widehat{P_j}\|_{\ell^1(\mathbb{Z})} \le \frac{2 d_B^2 m_j}{H_j} L_B^{m_j}$; on separated stages $H_j > 10(1 + \sum_{k < j} D_k)$, the previous product costs $\|\prod_{k < j} P_k\|_{L^\infty(\mathbb{T})} \le L_B^{\sum_{k < j} m_k} = e^{o(N_j)}$, so $\|Q_j - Q_{j - 1}\|_{L^2(\mathbb{T})} \le e^{o(N_j)} \|P_j - 1\|_{L^2(\mathbb{T})}$ is summable over $j$, giving $L^2(\mathbb{T})$ convergence of $Q_M = \prod_{k = 1}^M P_k$ to a unit-mass density and $\mu \ll \mathrm{Leb}$. $\square$

### 4.3 Single-Base Phase-Randomization Pair Survival and Single-Stage Shifted Degree-$2$ Lower-Triangular Dominance

**Proposition 4.3 (Single-base phase randomization kills single-site harmonics but leaves top pair differences undiluted).** *For any real bump $B(z) = \sum_{|h| \le d_B} \widehat{B}(h) e(h z)$ ($B \ge 0$, $\widehat{B}(0) = 1$, $\widehat{B}(1) \ne 0$) and single fixed integer base $b \ge 2 d_B + 1$, $m \ge 2$, define the translation-averaged correlated single-base density*

```math
P_b^{\mathrm{corr}}(x) := \int_{\mathbb{T}} \prod_{i = 1}^m B\big(b^i x - \theta\big)\,d\theta \ge 0.
```

*Then $\widehat{P_b^{\mathrm{corr}}}(0) = 1$ and $\widehat{P_b^{\mathrm{corr}}}(h b^i) = 0$ for every single-site harmonic ($1 \le i \le m$, $1 \le |h| \le d_B$), **yet** at the top pair-difference frequency $\xi_{\mathrm{pair}} := b^m - b$ ($\log \xi_{\mathrm{pair}} = m \log b + O(b^{-(m - 1)})$), digit injectivity leaves the unique zero-sum tuple $h = (-1, 0, \dots, 0, +1)$ and yields*

```math
\widehat{P_b^{\mathrm{corr}}}(b^m - b) = \big|\widehat{B}(1)\big|^2 > 0
```

*(undiluted in $m$ for that single base $b$, specializing to $\frac{16}{81}$ when $|\widehat{B}(1)| = \frac{4}{9}$ and vanishing as $|\widehat{B}(1)| \to 0$; similarly, for a single fixed base $b$, Proposition 3.4 rules out $o(1)$ decay across 2-sparse modes $h_1 b^{i_1} + h_2 b^{i_2}$ on any probability law giving $N$-uniform positive mass to $\{D_N(x; b) > 1/2\}$, without claiming shell-wide multi-base aggregation).*

*Proof.* Expanding $\prod_{i = 1}^m B(b^i x - \theta)$ over $h \in [-d_B, d_B]^m$ and integrating $e(-\theta \sum_{i = 1}^m h_i)$ over $\theta \in \mathbb{T}$ enforces $\sum_{i = 1}^m h_i = 0$. Since $b \ge 2 d_B + 1$, `GF-675` Lemma 1.2(1) makes $h \mapsto \sum_{i = 1}^m h_i b^i$ injective on $[-d_B, d_B]^m$: every single-site tuple has $\sum_i h_i = h_{i_0} \ne 0$ (hence vanishes), whereas $b^m - b$ has unique preimage $(-1, 0, \dots, 0, +1)$ of sum $0$ and weight $\widehat{B}(-1)\widehat{B}(1) = |\widehat{B}(1)|^2$ (since $B$ is real). $\square$

**Proposition 4.4 (Single-stage lower triangularity and complex-weight non-cancellation for shifted degree-$2$ bumps).** *Fix any shift $t_0 \in \mathbb{T}$, $\eta_0 \in (0, 1)$ ($a := 1 - \eta_0 \in (0, 1)$), and $B(t) := (1 - \eta_0) F_2(t - t_0) + \eta_0$ (degree $d_B = 2$, $|\widehat{B}(\pm 1)| = \frac{2}{3} a$, $|\widehat{B}(\pm 2)| = \frac{1}{3} a$). Assume **either ($i_* = 2$ and $H \ge 6$) or ($i_* \ge 3$ and $H > 2 \cdot 2^{i_*}$)**, and on $\mathcal{B} := [H, 2 H) \cap \mathbb{Z}$ set $P_b(x) := \prod_{i = 1}^{i_*} B(b^i x)$ and $M_{b, b'}^{(1)} := \widehat{P_{b'}}(b^{i_*})$ ($b, b' \in \mathcal{B}$).*
1. **Lower triangularity with nonzero diagonal and zero pure-power off-diagonals:** *$M^{(1)}$ is lower triangular with nonzero diagonal $M_{b, b}^{(1)} = \frac{2}{3}(1 - \eta_0) e(-t_0) \ne 0$ and strictly lower-triangular off-diagonal part ($M_{b, b'}^{(1)} = 0$ for every $b' > b$ in $\mathcal{B}$). Every nonzero off-diagonal entry ($b' < b$) requires $b' \mid b^{i_*}$, top digit $h_{i_*} = +2$, and **at least one nonzero lower digit** $h_r \ne 0$ ($1 \le r < i_*$), each contributing at most $\frac{2}{3}(1 - \eta_0)$, so $|M_{b, b'}^{(1)}| \le \frac{2}{9}(1 - \eta_0)^2$ (with genuine Pell collisions occurring at $i_* = 2$, e.g. $35^2 = 2 \cdot 25^2 - 25$ on $[18, 36)$, certified in [`verify.py`](verify.py)).*
2. **Column diagonal dominance and single-stage arbitrary complex-weight lower bound:** *For each fixed $b' \in \mathcal{B}$, at most $2$ bases $b \in \mathcal{B}$ with $b > b'$ satisfy $M_{b, b'}^{(1)} \ne 0$ (and at most $1$ base when $i_* \ge 5$). Consequently, for **every** complex weight vector $(\theta_b)_{b \in \mathcal{B}} \in \mathbb{C}^H$ with $\sum_{b \in \mathcal{B}} |\theta_b| \ge 1$ and single-stage linear combination $P(x) := \sum_{b \in \mathcal{B}} \theta_b P_b(x)$,*
   ```math
   \max_{b \in \mathcal{B}} \big|\widehat{P}(b^{i_*})\big|
   \ge \frac{\frac{2}{3} a - \frac{4}{9} a^2}{H}
   = \frac{2(1 - \eta_0)(1 + 2\eta_0)}{9 H}
   \qquad
   \left(\text{and } \ge \frac{\frac{2}{3} a - \frac{2}{9} a^2}{H} = \frac{2(1 - \eta_0)(2 + \eta_0)}{9 H} \text{ for } i_* \ge 5\right).
   ```
   *(Scope: at $\eta_0 = \frac{1}{3}$ this gives $\frac{20}{81 H}$ and $\frac{28}{81 H}$, whereas at fixed $H$ and uniform weights every probe tends to $0$ as $\eta_0 \uparrow 1$; the spacing condition $H > 2 \cdot 2^{i_*}$ is an explicit hypothesis not implied by $i_* \ge (\frac{1}{2} - o(1)) N$ alone — e.g. $i_* = N - 1$ violates $H > 2 \cdot 2^{i_*}$ whenever $H = \lceil e^{\lambda N} \rceil$ with $\lambda < I(1/2) < \log 2$ — and this single-stage lower bound applies to stage-uniform envelopes on $P_j$ without automatically surviving convolution $\widehat{Q_{j - 1}} * \widehat{P_j}$ with previous phased stages unless stage preservation is separately established as in `GF-689` §4.2.)*

*Proof.*
(1) Let $b' \in \mathcal{B}$ ($b' \ge 6 > 2 d_B + 1$, so signed-digit representations in $[-2, 2]^{i_*}$ are unique) have $\widehat{P_{b'}}(b^{i_*}) \ne 0$, so $b^{i_*} = \sum_{r = 1}^k h_r (b')^r$ with $h_r \in \{-2, -1, 0, 1, 2\}$ and $h_k \ge 1$ ($1 \le k \le i_*$). Clearly $b' \mid b^{i_*}$.
- *Case $i_* = 2$ ($H \ge 6$):* If $k = 1$, $h_1 b' \le 2 b' \le 4 H - 2 < H^2 \le b^2$, impossible; hence $k = 2$. If $b' = b + 1$, $\gcd(b, b + 1) = 1 \implies (b + 1) \nmid b^2$, while for $b' \ge b + 2$, $h_2 (b')^2 + h_1 b' \ge (b + 2)^2 - 2(b + 2) = b^2 + 2 b > b^2$, so $b' > b$ is impossible. At $b' = b$, uniqueness gives $(h_1, h_2) = (0, 1)$ and $M_{b, b}^{(1)} = \frac{2}{3} a e(-t_0)$. For $b' < b$, $h_2 = 1$ gives $(b')^2 + h_1 b' \le (b')^2 + 2 b' = (b' + 1)^2 - 1 \le b^2 - 1 < b^2$, forcing $h_2 = 2$.
- *Case $i_* \ge 3$ ($H > 2 \cdot 2^{i_*}$, so $H - 1 \ge 2 \cdot 2^{i_*} \ge 16$ and $b, b' \ge 17$):* If $k \le i_* - 1$, $\sum_{r = 1}^k h_r (b')^r \le 2\frac{(b')^{i_*} - b'}{b' - 1} < \frac{2}{H - 1}(2 b)^{i_*} \le b^{i_*}$, impossible; hence $k = i_*$. If $b' > b$, $h_{i_*}(b')^{i_*} - 2\frac{(b')^{i_*} - b'}{b' - 1} > (b + 1)^{i_*}(1 - \frac{2}{b}) \ge b^{i_*}(1 + \frac{1}{b})^3(1 - \frac{2}{b}) = b^{i_*}\big(1 + \frac{1}{b} - \frac{3}{b^2} - \frac{5}{b^3} - \frac{2}{b^4}\big) = b^{i_*}\big(1 + \frac{b^3 - 3 b^2 - 5 b - 2}{b^4}\big) > b^{i_*}$ (since $b \ge 17 \ge 5$), impossible. At $b' = b$, uniqueness gives $M_{b, b}^{(1)} = \frac{2}{3} a e(-t_0)$. For $b' < b$, $h_{i_*} = 1$ gives $(b')^{i_*} + 2\frac{(b')^{i_*} - b'}{b' - 1} < (b - 1)^{i_*}\frac{b}{b - 2} \le b^{i_*}\frac{(b - 1)^3}{b^2(b - 2)} = b^{i_*}\big(1 - \frac{b(b - 3) + 1}{b^2(b - 2)}\big) < b^{i_*}$, forcing $h_{i_*} = 2$.

In both cases, for $b' < b$, $2(b')^{i_*} = b^{i_*}$ has no integer solutions for $i_* \ge 2$ ($2^{1/i_*} \notin \mathbb{Q}$), so at least one lower digit $h_r$ ($1 \le r < i_*$) is nonzero. Because $\max(|\widehat{B}(\pm 1)|, |\widehat{B}(\pm 2)|) = \frac{2}{3} a < 1 = \widehat{B}(0)$, each nonzero lower digit contributes **at most** $\frac{2}{3} a$, giving $|M_{b, b'}^{(1)}| \le |\widehat{B}(2)| \cdot \frac{2}{3} a = \frac{2}{9} a^2$.

(2) Fix $b' \in \mathcal{B}$ and suppose $b' < b_1 < b_2$ in $\mathcal{B}$ both satisfy $M_{b_s, b'}^{(1)} \ne 0$. If $i_* = 2$, $2(b')^2 - 2 b' \le b_1^2 < b_2^2 \le 2(b')^2 + 2 b'$ gives $2 b'(b_2 - b_1) < (b_2 - b_1)(b_2 + b_1) = b_2^2 - b_1^2 \le 4 b'$, forcing $b_2 - b_1 < 2$ (so $b_2 - b_1 \le 1$, at most $2$ bases $b > b'$). If $i_* \ge 3$ ($b' \ge 17$), $(b_2 - b_1) i_* (b')^{i_* - 1} < (b_2 - b_1) i_* b_1^{i_* - 1} < b_2^{i_*} - b_1^{i_*} \le \frac{4((b')^{i_*} - b')}{b' - 1} < \frac{4(b')^{i_*}}{b' - 1}$, so $(b_2 - b_1) i_* < \frac{4 b'}{b' - 1} \le \frac{68}{16} < 5$, forcing $b_2 - b_1 \le 1$ (at most $2$ bases) for $i_* \in \{3, 4\}$ and $b_2 - b_1 < 1$ (at most $1$ base) for $i_* \ge 5$. Summing $|\widehat{P}(b^{i_*})|$ over $b \in \mathcal{B}$ by the reverse triangle inequality yields

```math
H \max_{b \in \mathcal{B}} \big|\widehat{P}(b^{i_*})\big|
\ge \sum_{b \in \mathcal{B}} \left|\sum_{b' \in \mathcal{B}} M_{b, b'}^{(1)} \theta_{b'}\right|
\ge \sum_{b' \in \mathcal{B}} \left(\big|M_{b', b'}^{(1)}\big| - \sum_{b > b'} \big|M_{b, b'}^{(1)}\big|\right) |\theta_{b'}|
\ge \left(\frac{2}{3} a - \frac{4}{9} a^2\right) \sum_{b' \in \mathcal{B}} |\theta_{b'}|,
```

and dividing by $H$ gives $\frac{2a/3 - 4a^2/9}{H}\sum_{b'} |\theta_{b'}| = \frac{2(1 - \eta_0)(1 + 2\eta_0)}{9 H}\sum_{b'} |\theta_{b'}|$ (improving to $\frac{2a/3 - 2a^2/9}{H}\sum_{b'} |\theta_{b'}|$ for $i_* \ge 5$). $\square$

### 4.4 Exact First Failed Implication on the Negative Side

- **Missing negative implication (Negative side):** Constructing, for arbitrarily large fixed $c > \sqrt{2 I(1/2)}$, a normalized singular limiting probability law $\mu \in \mathcal{M}_c^{\mathrm{glob}}$ ($\mu \perp \mathrm{Leb}$) with global decay $|\widehat{\mu}(h)| \le e^{-c\sqrt{\log |h|}}$ ($\forall h \in \mathbb{Z} \setminus \{0\}$) and a positive-mass lower-rate deficit $\mu\big(\{x \in [0, 1) : \underline{\rho}_R(x, 1/2) < I(1/2)\}\big) > 0$:
  1. *High-index single-base-per-sample stage mechanisms:* Single-base translation averaging leaves $\widehat{P_b^{\mathrm{corr}}}(b^m - b) = |\widehat{B}(1)|^2$ undiluted on each fixed base $b$ (Proposition 4.3), and for fixed shifted degree-$2$ bumps ($\eta_0 \in (0, 1)$ fixed away from $1$) under spacing $H_j > 2 \cdot 2^{i_{*, j}}$ ($i_{*, j} \ge 3$) or $i_{*, j} = 2, H_j \ge 6$, complex base weights still satisfy the single-stage lower bound $\max_{b \in \mathcal{B}_j} |\widehat{P_j}(b^{i_{*, j}})| \ge \frac{2(1 - \eta_0)(1 + 2\eta_0)}{9 H_j}$ (Proposition 4.4; under a stage-uniform envelope or nonnegative-spectrum separated-stage limit preservation as in `GF-689` §4.2, $i_{*, j} \ge (\frac{1}{2} - o(1)) N_j$ caps $c \le \sqrt{2\lambda} < \sqrt{2 I(1/2)}$, whereas $i_{*, j} = N_j - 1$ lies outside $H_j > 2 \cdot 2^{i_{*, j}}$ for $\lambda < I(1/2) < \log 2$ and convolution with earlier phased stages is not automatically bounded below).
  2. *Early-prefix ($\deg P_j < H_j^{m_j + 1}$, $m_j = \lfloor \delta N_j \rfloor$, $\delta \ll 1/c^2$) multi-base stage mechanisms:* Under **nonnegative** bump spectrum $\widehat{B} \ge 0$ ($\widehat{B}(1) > 0$), $i = 1$ subset products inflate $\widehat{\Pi_j}(0) > 1$ and leak to $|\xi| = 1$, and unit-digit symmetric-difference zero relations force $\xi = 0$ collisions for $\lceil \delta N_j + \alpha\log N_j \rceil \le r \le \lfloor H_j / 2 \rfloor$ ($\alpha > \delta/\lambda$), whereas signed second harmonics can pull $\widehat{\Pi}(0) < 1$ (Proposition 4.1). For general $\deg(P_j) < H_j^{m_j + 1}$, late orbits obey the exact single-base Lebesgue KL bound: **under a predetermined base list of size $K_j$ or a post-selection conditional tail bound** (though **not** for unrestricted adaptive $|S(x)| = K_j$, as shown by the $N = 5$ counterexample) together with Theorem 4.2(2)'s all-base negative-part hypothesis and a stage-uniform envelope, $K_j \le H_j$ either fails outright (at fixed $\lambda < I(1/2)$ for small $\delta$) or loses dilution to $\Omega(K_j / H_j)$ and forces $c = O(\sqrt{\delta}) \to 0$, while $K_j = 1$ fixed-bump averages with $\delta\log L_B < \lambda$ converge in $L^2(\mathbb{T})$ to $\mu \ll \mathrm{Leb}$ (Theorem 4.2(3)).

---

## 5. Dependency Table, Preserved Rejected Attempts, and Zero-Float Certificate

### 5.1 Input & Nearest-Prior-Work Table (`0` External Unrefereed Inputs)

| Source / Result | Evidence Status | Role in This Investigation |
| --- | --- | --- |
| [`GF-674`](../../phase94/Fourier/Lower/README.md) (`Lower`, `Upper`, `Phase94Fourier*.lean`) | `Lean-supported paper proof` | Universal $\forall A > 0$ two-sided $I(\varepsilon)$ law, outward grid rounding (`A1` Lemma 2), 1D polynomial majorants (`A1` Lemma 3), and multilinear auxiliary-coin test (`A2` §§2–3). Editorial clearance confirmed (`0` changes). |
| [`GF-675`](../../phase94/Fourier/Boundary/README.md) (`BA-364`, [`A3-recheck.md`](../../../reviews/phase94/A3-recheck.md)) | `Paper proof` + `Finite certificate` | Existential $\exp(-c\sqrt{\log|h|})$ singular counterexample at $\varepsilon = 1/16$, $\alpha < 1/2$ rate-zero/persistent-separation theorem, and continuous-penalty weak-$*$ passage. Editorial clearance confirmed (`R1`–`R7` retained, `0` changes). |
| [`GF-689`](../../phase95/Critical/README.md) (`BA-370`, [`D-signoff.md`](../../../reviews/phase95/D-signoff.md)) | `Paper proof` + `Finite certificate` | Small-$c$ equivalent $\varepsilon c^2$, saturation floor $\sqrt{I(\varepsilon)/\varepsilon}$, highest-occupied-index row blocking, and 1D Fatou Wiener barrier (`BA-370`). Specialized and made fully effective at $\varepsilon = 1/2$ here; editorial clearance confirmed (`0` changes). |

### 5.2 Summary of Rejected Candidate Attempts Preserved in Record

| Side | Candidate Route Tested | Exact Failure Mechanism Certifying Rejection |
| --- | --- | --- |
| Constants | $I(1/2) \stackrel{?}{=} \ln 2$ or $I(1/2) \stackrel{?}{=} \frac{1}{2}\ln 3$ ($p_* = 1/4$) | $\ln 2$ is the $p \uparrow 1/2$ boundary limit ($f' \to +\infty$); at $p = 1/4$, KL asymmetry gives $f'(1/4) = 2\ln 3 - 8/3 < 0$, shifting $p_*(1/2) \in (1/4, 1/3)$ and $I(1/2) \approx 0.532298 < \frac{1}{2}\ln 3$ (Prop. 1.2). |
| Concrete $c = 1$ | Single-order Fejér pair $(\psi_d, B_d)$ at $\varepsilon = 1/2$ | $\int \psi_d B_d = \frac{d(2d+1)}{3(d+1)^2} < \frac{2}{3}$ forces $\kappa > \frac{3}{4}$ and $c < \sqrt{4 I(1/2)/3} < 0.85 < 1$; resolved by two-order Jackson pair $(G_{128}, G_{512})$ achieving $\mu_* > \frac{241}{250}$ and global $c = 1$ (Prop. 2.1). |
| Positive | Rescaled / threshold-lowered auxiliary-coin majorant $\Phi_M \ge \mathbf{1}_{E_M}$ or $W_P$ / $P(A_M)$ | Unrescaled $W_{k_0} < 1$ on $E_M$; pointwise domination alone (or away-from-$p_*(1/2)$ arcs such as $p = \frac{1}{8}$) permits $O(1)$ degree, whereas on near-minimizer arcs $p = p_*(1/2) + O(\eta)$ with Theorem 1.3(2)'s $d$, $(v, K)$ fixed per $\eta$, and mean $\le e^{-\rho M}$ for all large $M$, rescaling $(1 - \eta_1)^{-k_0} W_{k_0}$ or lowering threshold to $2 W_{k_1}$ on $f = \mathbf{1}_{J^+} * F_K$ forces $v, \eta_1 = O(\eta)$, $K = \Omega(\eta^{-2})$, and top-layer base $\Omega(\log(1/\eta))$ ($\Theta(\log(1/\eta))$ under Theorem 1.3(2)'s $K = \Theta(\eta^{-2})$; §3.1, Prop. 3.1), while ceiling-step Lagrange interpolation forces $\deg(P) = \Omega(M)$ (Prop. 3.2(2)). |
| Positive | Fejér–Riesz / Parseval $\ell^2(\mathbb{Z})$ pointwise-$T_\mu$ Cauchy–Schwarz across rows & bases | $\lVert\widehat{Q_J}\rVert_{\ell^2} = O(1)$ evades `BA-370`, but $\widehat{\mu} \notin \ell^2(\mathbb{Z})$ for $\mu \perp \mathrm{Leb}$, and pointwise $T_\mu$ inside Cauchy–Schwarz incurs $\lvert\mathcal{R}_r\rvert^{1/2} = \sqrt{2 K (2 K + 1)^{r - s_1}} = \Omega(\eta^{-(r - s_1 + 1)})$ (upper overlap $\le 2 K^2$ does not bound phased cancellation from below; Prop. 3.3). |
| Negative | Early-prefix ($\deg P_j < H_j^{m_j + 1}$, $\delta \ll 1/c^2$) subset-product or predetermined-$K_j$ mixture | Under $\widehat{B} \ge 0$ ($\widehat{B}(1) > 0$), $i = 1$ products leak to $\lvert\xi\rvert = 1$ and inflate mass (`129/128`, whereas signed second harmonics can give $\widehat{\Pi}(0) < 1$), unit-digit symmetric differences collide at $\xi = 0$ for $\lceil\delta N_j + \alpha\log N_j\rceil \le r \le \lfloor H_j/2\rfloor$, and predetermined/conditionally bounded $K_j$ + all-base negative-part control cap stage-uniform $c = O(\sqrt{\delta}) \to 0$ (unconditional adaptive $\lvert S(x)\rvert = K_j$ necessity is refuted at $N = 5$; Prop. 4.1, Thm 4.2). |
| Negative | Single-base arc-phase randomization or single-stage shifted degree-$2$ complex base weights | Single-base phase averaging kills $h b^i$ but leaves $b^m - b$ at $\lvert\widehat{B}(1)\rvert^2$ ($\frac{16}{81}$ at $\eta_0 = \frac{1}{3}$, $\to 0$ as $\eta_0 \uparrow 1$; Prop. 4.3); under ($i_* = 2, H \ge 6$) or ($i_* \ge 3, H > 2 \cdot 2^{i_*}$), $M^{(1)}$ is lower triangular with nonzero diagonal and single-stage max $\ge \frac{2(1-\eta_0)(1+2\eta_0)}{9 H}$ ($\frac{20}{81 H}$ at $\eta_0 = \frac{1}{3}$; Prop. 4.4). |

### 5.3 Exact Zero-Float Verification Scope and Isolated Scratch Replay

[`verify.py`](verify.py) (standard library only; pure `int` and `fractions.Fraction`) enforces at the AST and byte levels over its own source file: **zero CR bytes**, **zero `float` or `complex` literals or constructor names**, **zero `/` or `/=` division nodes**, and **zero `assert` statements** (raising `ValueError` on every failed check).

- **Method attribution and exact finite scope:**
  - *Check 1 (`certify_half_tolerance_constants`):* 60-step rational derivative bisection + convexity tangent lower bound certifying 15-digit enclosures for $p_*(1/2)$, $I(1/2)$, and $\sqrt{2 I(1/2)}$ (via exact rational squaring) and 12-digit enclosure for $M'(1/2)$; stationarity-identity overlap check; exclusions of $\ln 2$ and $\frac{1}{2}\ln 3$ ($f'(1/4) < -\frac{469}{1000}$, $f''(1/4) = \frac{64}{9}$, $f(1/8) > f(3/8)$); exact 16-point star-vs-extreme separation ($D_{16}^\star = \frac{83}{256} < \frac{1}{2} < \frac{83}{128} = D_{16}$); small-$c$ normalized trial ratios $\lambda / (\varepsilon c^2) = \lambda / (\frac{1}{2} c^2)$ giving $\frac{114}{125} < \frac{2853}{3125}$ at $c = 2^{-3000}$; admissibility of $\lambda_0(1/2) = 10^{-7}$ at $c = 1, \kappa' = \frac{1}{4}$ plus uniform analytic cap; and all rational inequalities for $C_0(1/2) = 6{,}000{,}000$, $b_1(1/2) = \frac{1}{10{,}000}$, and $c_1(1/2) = 140{,}000$.
  - *Check 2 (`certify_unit_c_jackson_witness`):* Verifies the tetrahedral binomial identity for $\widehat{G_m}(h)$ ($m \in \{2, 3, 5, 8, 16\}$), $\sin(\pi / 256)^{-4} < 44{,}096{,}486 < 128^4$ (from which Proposition 2.1(1)'s paper proof deduces the pointwise minorant $\psi_{\mathrm{J}} \le \mathbf{1}_{[0, 1/128)}$ on $[0, 1)$), $\|\widehat{B_{\mathrm{J}}}\|_{\ell^1} = \frac{68{,}585{,}433{,}771}{89{,}478{,}656} < 767$, excess $\frac{1{,}000{,}431}{2{,}000{,}000} > \frac{1}{2}$, and global $c = 1$ onset at $N_1 = 16{,}000$ ($8479^2 = 71{,}893{,}441 > 71{,}790{,}130$). Both **Method 1** (Fourier dictionary convolution) and **Method 2** ($2048$-node spatial quadrature modulo the Lucas-certified $242$-bit Pierpont prime $p_{\mathrm{big}} = 3^{137}\cdot 2^{24} + 1$ with explicit shift $t_0 = \frac{8}{2048}$, checking peak placement $k = 8 \in \{0, \dots, 15\}$ and shifted even-256th zeros of $G_{128}$ without ordering modular field values, and separately reproducing unit mass $1$ and $\mu_*$ while using Method 1's $\mu_*$ to center the variance sum) certify $\mu_* = \frac{77{,}442{,}867{,}631{,}060{,}319}{80{,}294{,}198{,}096{,}097{,}280}$ and $\sigma_*^2 < \frac{1}{50}$.
  - *Check 3 (`certify_positive_side_mechanisms`):* Exhaustively checks Proposition 3.1's $s$-th forward finite-difference formula across $2 \times 3^4 = 162$ frequency tuples ($M = 4, k_0 \in \{2, 3\}$); conjugate-Dirichlet dual pairings vs. uniform $\ell^2$ boundedness ($< \frac{1}{2}$) and full two-coordinate box $[-K, K]^2$ ($2 K + 1$) comparison at $M = 2$ on the smoothed half-arc indicator $\phi_K = \mathbf{1}_{[0, 1/2)} * F_K$ across $K \in \{8, 16, 32, 64\}$ (keeping Proposition 3.2(1)'s arbitrary-majorant bound under paper proof); exact degree-$4$ Lagrange amplification factor $25{,}089$ plus the $D = 20, M = 760, \delta_1 = \frac{1}{20}$ ceiling-step vs. floor-step feasibility and factor-of-two test; and 16-shift cyclotomic invariance of the single-character modulus squared $|8^{-1}\sum_{k = 0}^7 e(y_k)|^2$ (distinct from Proposition 3.4's discrete-grid sum $\sum_G Z_G^2$) + $9$ distinct positive 2-sparse late modes at $b = 8, s_1 = 2, N = 5$.
  - *Check 4 (`certify_negative_side_mechanisms`):* Cross-checks four-factor subset-product mass inflation $\widehat{\Pi_1}(0) = \frac{129}{128}$ and low-frequency leakage $\widehat{\Pi_1}(1) = \frac{3}{16}$ on $\{8, 9, 10, 11\}$ ($64$-node DFT mod $p_{\mathrm{fast}} = 998{,}244{,}353$) **and** both signs of the second harmonic on the full shell $8 \le b < 16$ ($\theta = \frac{1}{2}$, $256$-node DFT mod $p_{\mathrm{big}}$: signed $B_-$ giving $\widehat{\Pi_-}(0) = \frac{2{,}146{,}304{,}045}{2{,}147{,}483{,}648} < 1$ vs. nonnegative-spectrum $B_+$ giving $\widehat{\Pi_+}(0) = \frac{2{,}177{,}393{,}845}{2{,}147{,}483{,}648} > 1$ and $\widehat{\Pi_+}(1) = \frac{90{,}841{,}371}{2{,}147{,}483{,}648} > 0$) by **both** Method 1 and Method 2; exact rational checks alone verify the $(s + 1)$-th forward-difference zero relation ($s \in \{1, 2, 3, 4\}, b \in \{8, \dots, 20\}$), $K = 3, H = 6$ two-term isolation $19^{10} > 18^{10} + 17^{10}$ paired with direct enumeration of all $20$ triples ($19^{10} - 18^{10} - 17^{10} - 16^{10} = -554{,}906{,}497{,}048 < 0$) giving $\frac{1}{4} = \frac{K}{H}\cdot\frac{1}{2} > \frac{1}{12}$, three early/late KL convexity splits, the $N = 5$ adaptive $|S(x)| = 1$ late-union interval-merge stress test ($\frac{13{,}646{,}940{,}111}{73{,}205{,}000{,}000} > \frac{186}{1000} > \frac{17}{100}$ and $(17/100)^{100} > \frac{602 \cdot 2^{199}}{5^{200}}$), single-base phase-randomized single-site vanishing vs. $\widehat{P_8^{\mathrm{corr}}}(504) = \frac{16}{81}$ ($\eta_0 = \frac{1}{3}$), and the $18 \times 18$ shifted degree-$2$ transfer matrix on $\{18, \dots, 35\}$ ($i_* = 2$, unique Pell off-diagonal entry at $(35, 25)$ from $35^2 = 2 \cdot 25^2 - 25$, lower triangularity with nonzero diagonal, column off-diagonal sum $\le \frac{16}{81} < \frac{4}{9}$, and $\ge \frac{20}{81 \cdot 18}$ across **four** $\mathbb{Q}[i]$ geometric-phase weight vectors while Proposition 4.4(2)'s all-weight lower bound is a paper proof).
  - *Twenty-one active negative-control rejections (`negative_controls_rejected=21`):* `7` AST source-guard injections plus `14` mathematical/CLI rejections (`false I(1/2)=ln(2)`, `false I(1/2)=(1/2)*ln(3)`, `false star-forces-extreme at eps=1/2`, `single-Fejer c=1 witness at eps=1/2`, `under-onset N1=8000 for c=1`, `multilinear finite-difference Fourier identity mismatch`, `Cauchy-Schwarz row-support factor omission`, `Lagrange floor-step factor-of-two loss`, `subset-product false unit-mass claim`, `false 1/H dilution for K-subset product`, `false phase-randomization pair decay claim`, `false positive-mode1 implies mass inflation claim`, `false unconditional adaptive-base KL union bound`, and `unexpected CLI arguments`), plus nonzero exit on corrupted `--check` reference bytes.

Copy [`verify.py`](verify.py) and [`expected.txt`](expected.txt) into an empty scratch directory and run:

```sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
```

Every run exits with code `0`, empty `stderr`, and pure-LF `stdout` byte-identical to [`expected.txt`](expected.txt).
