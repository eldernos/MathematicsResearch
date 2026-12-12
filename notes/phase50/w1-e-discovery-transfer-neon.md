# Phase 50 Wave 1 — Lane E (Discovery & Cross-Lane Transfer): Orbit-Collapsed Low-Frequency Fourier Minorants, Exact Shift-Invariant Duality, and Transfer to $\ln 2, \sqrt{2}, \varphi, e, \pi$

- **Lane:** `W1-E-DiscoveryTransfer-Neon` (Phase 50 §E — Protected Discovery & Cross-Lane Transfer; revised following cross-provider AI review `notes/phase50/r-e-fourier-review-astra.md`)
- **Owned files:**
  - `notes/phase50/w1-e-discovery-transfer-neon.md` (this note)
  - `scripts/phase50_e_discovery_transfer_neon.py` (exact `int`/`Fraction` certificate verifier; zero floats, zero `assert`, byte-identical stdout under `python -B` and `python -B -O`)
- **Primary target constant & representation:** $\ln 2$ (`BC-09`) in base $4$ via its anchored dyadic Taylor phases $R_{2n} = \sum_{k=1}^{2n} \frac{2^{2n-k}}{k}$ ($4^n \ln 2 \equiv R_{2n} + O(1/n) \pmod 1$) and Chris's decomposition $\ln 2 = S + R$ ($S = \alpha_{2, 3}$).
- **Cross-lane classical targets covered:** $\sqrt{2}$ (`BC-01`) & $\varphi$ (`BC-04`) in base $3$ (Lane B ternary digit `1`), $e = \exp(1)$ (`BC-16`) in base $4$ (Lane D factorial prefixes), and $\pi$ (`BC-08`) in base $10$ (Lane C decimal digit `7`).
- **Evidence labels and review disclaimer (per `docs/research-objectives.md`):**
  - General duality, coboundary reduction, static/nonempty-proper-subset barriers, exact sharp thresholds (Theorems A, B, 1–5, Lemmas 1–4): **Paper proof** supported by exact rational/algebraic **Finite certificate** checks in `scripts/phase50_e_discovery_transfer_neon.py`. (Theorem 5 cites Bailey–Crandall 2002 Corollary 4.9(i) for base-4 normality of $\alpha_{2,3}$ as an **External input**.)
  - Conditional digit-density criteria for $\ln 2, \sqrt{2}, \varphi, e, \pi$ (Section 5): **Conditional** (with the exact first unproved hypothesis named for each constant).
  - Rational-phase computation of $\widetilde{F}_h(100)$ for $\ln 2$ (Section 5.4): **Finite certificate** (explicitly a finite diagnostic measurement only — never asymptotic evidence).
  - Cross-provider AI review (`notes/phase50/r-e-fourier-review-astra.md`, which also noted independent convergence with Sol's A1 note on the base-4 digit-`0` quartic $\sqrt{5} - 2$) is **not independent human peer review**.
  - No benchmark status in `docs/benchmarks/classical-constants.toml` is changed; all distributional properties of $\ln 2, \sqrt{2}, \varphi, e, \pi$ remain **Open**.

---

## Executive Summary (Phase 50 §E Required Handoff Structure)

1. **The Transferable Lemma (Unconditional, All Bases $b \ge 3$):**
   For any integer base $b \ge 3$, digit $d \in \{0, \dots, b-1\}$, and nonempty finite primitive frequency set $S \subset \{h \ge 1 : b \nmid h\}$, static trigonometric minorants of degree $\le b - 1$ are **strictly impossible** (Lemma 1, 3-line root-of-unity obstruction). However, exploiting $\times b$-orbit invariance via any bounded coboundary $Q(bt) - Q(t)$ (which telescopes at rate $2\|Q\|_\infty/N$ along every orbit $\{b^n x\}$, Lemma 2) and the one-line digit-`0` interval expansion $\mathbf{1}_{[0, (1-b^{-m})/(b-1))}(t) \le \sum_{j=0}^{m-1} \mathbf{1}_{[0, 1/b)}(\{b^j t\})$ (Lemma 3) yields an **exact minimax duality** (Theorem A): the sharp threshold
   $$\tau^*(b, d; S) := \min_{\mu \in \mathcal{M}_{b, d}} \max_{h \in S} |\hat{\mu}(h)|$$
   is simultaneously the exact operational threshold below which $\limsup_{N\to\infty}\max_{h \in S}|F_h(N; x, b)| < \tau^*(b, d; S)$ forces strictly positive lower density of digit $d$ (with positive-threshold trigonometric and De Bruijn coboundary certificates for every $0 < \tau < \tau^*$ whenever $\tau^* > 0$), AND is attained along all prefixes $N \to \infty$ by an irrational $x \in (0, 1)$ whose canonical base-$b$ expansion omits digit $d$ completely.

2. **Target Constant & Representation:**
   Primary target: **$\ln 2$ (`BC-09`)** in base $4$, via $4^n \ln 2 \equiv R_{2n} + \varepsilon_{2n} \pmod 1$ with $R_{2n} = \sum_{k=1}^{2n} 2^{2n-k}/k$ and $0 < \varepsilon_{2n} < 1/(2n+1)$ (plus Chris's decomposition $\ln 2 = \alpha_{2, 3} + R$). Directly transferred as well to **$\sqrt{2}, \varphi$** (base 3), **$e$** (base 4), and **$\pi$** (base 10).

3. **New Theorems Actually Proved (Unconditional):**
   - **Theorem 1 (Exact Base-4 Digit `0` & `3` Threshold — 5.90× Phase 50 §A's $1/25$):**
     $$\tau^*(4, 0; \{1, 2, 3\}) = \tau^*(4, 3; \{1, 2, 3\}) = \sqrt{5} - 2 = \varphi^{-3} \approx 0.23606798$$
     proved **with zero gap** by a 5-line degree-4 single-term coboundary identity in $\mathbb{Q}(\sqrt{5})$ (and already $\ge 1/6$ with **zero** coboundary via $16(2u-1)(u+3/4)^2$), matched by an exact 4-orbit dual witness in $\mathcal{M}_{4, 0}$.
   - **Theorem 2 (Sharp All-Digit Base-4 Bracket — > 4.00× Phase 50 §A's $1/25$):**
     $$\frac{4}{25} = 0.16 < \frac{2472}{15445} \le \tau^*(4, 1; \{1, 2, 3\}) = \tau^*(4, 2; \{1, 2, 3\}) = \tau_{\mathrm{all}}^*(4; \{1, 2, 3\}) \le \frac{413}{2500} = 0.1652$$
     certified via an exact `Fraction` Bellman–Ford potential on the 81-vertex, 243-edge De Bruijn graph $G_{4, 1, 5}$ and a 5-orbit dual witness in $\mathcal{M}_{4, 1}$. Whenever $\limsup_{N\to\infty}\max_{1\le h\le 3}|F_h(N; x, 4)| < 2472/15445$ (in particular, the convenient sufficient threshold $< 4/25$), all four base-4 digits occur with positive lower density, implying $D^+(x; 4) < 1$ and $D^+(x; 2) < 1$.
   - **Theorem 3 (Exact Complete Base-3 Theory — Ternary Digit `1` & All Digits):**
     $$\tau^*(3, 1; \{1, 2\}) = \tau_{\mathrm{all}}^*(3; \{1, 2\}) = \frac{1}{4}, \qquad \tau^*(3, 0; \{1, 2\}) = \tau^*(3, 2; \{1, 2\}) = \sqrt{2} - 1 \approx 0.41421356,$$
     both proved **with zero gap** (for $d=1$, via an exact rational degree-6 cosine coboundary factoring as $u^2(4u^2-2u-1)^2 R_{12}(u)$ with $R_{12} < 0$ certified on $[-1/2, 1]$ by exact Bernstein subdivision, matched by $x = 1/10 = 0.\overline{0022}_3$; for $d=0$, via a 1-line cubic identity in $\mathbb{Q}(\sqrt{2})$, matched by a 3-orbit dual witness in $\mathcal{M}_{3,0}$).
   - **Theorem 4 (Certified Base-10 All-Digit Lower Bound — $\pi$ Decimal `7` Target):**
     $$\tau_{\mathrm{all}}^*(10; \{1, \dots, 9\}) \ge \frac{22}{1113} > 0.019766$$
     certified via an explicit degree-10 integer cosine minorant (collapsing $F_{10} \to F_1$) and exact Bernstein negativity on $[-1, 9511/10000]$.
   - **Theorem B (Universal Nonempty Proper-Subset Zero-Threshold Barriers):**
     For every base $b \ge 3$, $\tau^*(b, 0; \{1, \dots, b-2\}) = 0$ (witnessed by $\mu_{\mathrm{fix}} = \frac{1}{b-1}\sum_{a=1}^{b-1}\delta_{a/(b-1)}$ on the $b - 1$ fixed points of $T$, which annihilates every $h$ with $(b-1)\nmid h$). For $b = 3$ and $b = 4$, **every nonempty** proper subset $S \subsetneq \{1, \dots, b-1\}$ has $\tau^*(b, d; S) = 0$ for every digit $d$ — certified in the script with period-$\le 2$ witnesses for base $3$ and base-$4$ outer digits ($d = 0, 3$) and period-$\le 4$ witnesses for base-$4$ interior digits ($d = 1, 2$), together with a proof that period $\le 2$ is strictly insufficient for $(b=4, d=1, S=\{1,2\})$.
   - **Theorem 5 (Unconditional Sharp Separation on a Nonnormal Stoneham-Hybrid Arithmetic Model):**
     An explicit family $\tilde{x}_\lambda$ ($\lambda \in (0, 1)$) built from Stoneham's base-4 normal number $\alpha_{2, 3}$ is strictly nonnormal with exact asymptotic discrepancy $D_\infty(\tilde{x}_\lambda; 4) = \lambda > 0$ and $\lim_{N\to\infty} F_h(N; \tilde{x}_\lambda, 4) = \lambda$ for every $h \ge 1$: for every $\lambda \in (1/25, \sqrt{5}-2)$, normality and Phase 50 §A's $1/25$ criterion both fail, yet Theorem 1 unconditionally proves positive lower density of base-4 digit `0` from $\{F_1, F_2, F_3\}$ alone (and Theorem 2 proves all four digits and $D^+ < 1$ on $(1/25, 2472/15445)$), while the separate dual witness $y^*$ of Theorem 1 omits digit `0` completely at $\lim_{N\to\infty}|F_h(N; y^*, 4)| = \sqrt{5}-2$.

4. **Exact First Unproved Hypothesis on the Target Classical Constants:**
   - **$\ln 2$ (`BC-09`, base 4):** Proving $\limsup_{N\to\infty} \max_{1\le h\le 3} |\widetilde{F}_h(N)| < \sqrt{5} - 2$ (for digit `0`, or even just the single real average $\limsup \frac{1}{N}\sum_{n<N} [\varphi \cos(2\pi(R_{2n} - 2/3)) + \varphi\cos(2\pi(2R_{2n} - 5/6)) + \cos(6\pi R_{2n})] < 1$), or $< 2472/15445$ (conveniently $< 4/25$, for all four digits and $D^+(\ln 2; 2) < 1$); equivalently, in Chris's $\ln 2 = \alpha_{2,3} + R$ split, partial 3-frequency decorrelation $\limsup_{N\to\infty} \max_{1\le h\le 3} |\frac{1}{N}\sum_{n<N} e(h 4^n \alpha_{2,3}) e(h 4^n R)| < \sqrt{5} - 2$.
   - **$\sqrt{2}, \varphi$ (`BC-01`, `BC-04`, base 3):** For ternary digit `1` alone, proving the single signed inequality $\limsup_{N\to\infty} \big(3\operatorname{Re} F_1(N; x, 3) - \operatorname{Re} F_2(N; x, 3)\big) < 1$; for all three ternary digits `0, 1, 2` and $D^+(x; 3) < 1$, proving the unsigned bound $\limsup_{N\to\infty} \max(|F_1(N; x, 3)|, |F_2(N; x, 3)|) < 1/4$.
   - **$e$ (`BC-16`, base 4):** Proving $\limsup_{N\to\infty} \max_{1\le h\le 3} |F_h(N; e, 4)| < \sqrt{5} - 2$ (or $< 2472/15445$) via factorial prefixes $S_{m(n)}$ with truncation schedule $m(n)$ satisfying $\frac{1}{N}\sum_{n<N} 4^n/(m(n)+1)! \to 0$.
   - **$\pi$ (`BC-08`, base 10):** Proving $\limsup_{N\to\infty} \max_{1\le h\le 9} |F_h(N; \pi, 10)| < 22/1113$ via BBP/Machin prefixes.

---

## Summary Comparison Table of Exact Thresholds

| Base $b$ | Digit $d$ | Freq. set $S$ | Static deg-$(b-1)$ ($Q=0$) | Phase 50 §A baseline | **Certified Primal Lower Bound** | **Certified Dual Barrier (in $\mathcal{M}_{b,d}$)** | Gain vs §A | Primary Lane Target |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| $4$ | `0` or `3` | $\{1,2,3\}$ | $0$ (impossible) | $1/25 = 0.04$ | **$\sqrt{5}-2 \approx 0.236068$** (EXACT!) | **$\sqrt{5}-2$** (4-orbit exact) | **$5.90\times$** | $\ln 2$ (A1, A2), $e$ (D) |
| $4$ | `0` or `3` | $\{1,2,3\}$ (no $Q$) | $0$ (on $[0,\frac{1}{4})$) | $1/25 = 0.04$ | **$1/6 \approx 0.166667$** (deg-3 on $[0,\frac{1}{3})$) | $\sqrt{5}-2$ | **$4.17\times$** | $\ln 2$ (A1, A2), $e$ (D) |
| $4$ | `1` or `2` | $\{1,2,3\}$ | $0$ (impossible) | $1/25 = 0.04$ | **$2472/15445 > 4/25 = 0.16$** ($G_{4,1,5}$) | **$413/2500 = 0.1652$** (5-orbit) | **$> 4.00\times$** | $\ln 2, e$ (all digits, $D^+<1$) |
| $4$ | any $d$ | any $\emptyset \ne S \subsetneq \{1,2,3\}$ | $0$ | — | **$0$** | **$0$** ($p\le 2$ outer; $p\le 4$ interior) | Sharp | Frequency necessity |
| $3$ | `1` (middle) | $\{1,2\}$ | $0$ (impossible) | — | **$1/4 = 0.25$** (EXACT!) | **$1/4$** ($x = \frac{1}{10} = 0.\overline{0022}_3$) | Sharp | $\sqrt{2}, \varphi$ (Lane B) |
| $3$ | `0` or `2` | $\{1,2\}$ | $0$ (impossible) | — | **$\sqrt{2}-1 \approx 0.414214$** (EXACT!) | **$\sqrt{2}-1$** (3-orbit exact) | Sharp | $\sqrt{2}, \varphi$ (all ternary) |
| $3$ | any $d$ | $\{1\}$ or $\{2\}$ | $0$ | — | **$0$** | **$0$** ($p\le 2$: $x=\frac{1}{4}, \frac{5}{8}$, etc.) | Sharp | Frequency necessity |
| $10$ | all `0..9` | $\{1,\dots,9\}$ | $0$ (impossible) | — | **$22/1113 > 0.019766$** (deg-10) | Not certified here (lower bound only) | Certified | $\pi$ decimal `7` (Lane C) |
| any $b\ge 3$ | `0` | $\{1,\dots,b-2\}$ | $0$ | — | **$0$** | **$0$** ($\mu_{\mathrm{fix}}$ on $b-1$ fixed pts) | Universal | All bases $b \ge 3$ |

---

## 1. Setup and the General Transferable Framework

Fix an integer base $b \ge 2$ and let $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ equipped with the expanding map $T(t) = \{bt\}$. For $x \in \mathbb{R}$, write its canonical base-$b$ expansion (without trailing $(b-1)^\infty$) as
$$x = \lfloor x \rfloor + \sum_{n=1}^\infty d_n b^{-n}, \qquad d_n \in \{0, 1, \dots, b-1\}.$$
Then $d_{n+1} = d$ if and only if $\{b^n x\} \in I_d := [d/b, (d+1)/b)$. For $N \ge 1$ and $h \in \mathbb{Z} \setminus \{0\}$, define the empirical digit frequency and Weyl–Fourier average
$$f_N(d; x, b) := \frac{1}{N} \sum_{n=0}^{N-1} \mathbf{1}_{I_d}(\{b^n x\}), \qquad F_h(N; x, b) := \frac{1}{N} \sum_{n=0}^{N-1} e(h b^n x), \qquad e(t) := e^{2\pi i t}.$$
Let $\mathcal{M}_b(\mathbb{T})$ be the weak-* compact convex set of $T$-invariant Borel probability measures on $\mathbb{T}$, and let
$$\mathcal{M}_{b, d} := \Big\{\mu \in \mathcal{M}_b(\mathbb{T}) : \mu\big((d/b, (d+1)/b)\big) = 0\Big\}$$
be the weak-* compact convex set of $T$-invariant probability measures omitting the open digit interval $(d/b, (d+1)/b)$.

**Invariant-measure symbolic lift (and endpoint subtlety).** Let $\Sigma_{b, d} := A_d^{\mathbb{N}}$ be the full shift on the allowed alphabet $A_d := \{0, \dots, b-1\} \setminus \{d\}$, with shift map $\sigma$ and projection $\pi(\omega) := \sum_{j=1}^\infty \omega_j b^{-j} \pmod 1$. Notice that the closed topological survivor $\widetilde{K}_{b, d} := \bigcap_{k=0}^\infty T^{-k}(\mathbb{T} \setminus (d/b, (d+1)/b))$ is strictly larger than $\pi(\Sigma_{b, d})$ as a point set (for instance, when $b = 4, d = 0$, the point $t = 1/4$ has forward orbit $1/4 \mapsto 0 \mapsto 0 \mapsto \cdots \subset \mathbb{T} \setminus (0, 1/4)$ and hence lies in $\widetilde{K}_{4, 0}$, even though both expansions $0.1000\ldots_4$ and $0.0333\ldots_4$ contain digit `0`). However, at the **invariant-measure** level the correspondence is exact:
- Every nonzero $b$-adic rational $t \in \mathbb{T} \setminus \{0\}$ is strictly preperiodic to $0$ (and never returns to itself under $T$), so by Poincaré recurrence every $\mu \in \mathcal{M}_b(\mathbb{T})$ assigns mass $0$ to all nonzero $b$-adic rationals.
- Every non-terminating point $t \in \widetilde{K}_{b, d}$ has a unique base-$b$ expansion, which lies in $\Sigma_{b, d}$.
- Coding the circle fixed atom $0 \equiv 1 \pmod 1$ by $(b-1)^\infty \in \Sigma_{b, 0}$ when $d = 0$, and by $0^\infty \in \Sigma_{b, d}$ when $d \ne 0$, defines a Borel-measurable map $\iota : \widetilde{K}_{b, d} \setminus (\text{nonzero } b\text{-adic rationals}) \to \Sigma_{b, d}$ that satisfies $\pi \circ \iota = \mathrm{id}$ and $\sigma \circ \iota = \iota \circ T$ $\mu$-a.e. for every $\mu \in \mathcal{M}_{b, d}$.
- Consequently, every $\mu \in \mathcal{M}_{b, d}$ lifts to a shift-invariant probability measure $\tilde{\mu} := \iota_* \mu$ on $\Sigma_{b, d}$ with $\pi_* \tilde{\mu} = \mu$. In particular, the circle atom at $0 \equiv 1 \pmod 1$ appearing in outer-digit duals ($d = 0$) is coded symbolically by $(b-1)^\infty \in \Sigma_{b, 0}$ (whereas its canonical fractional expansion as a real point is $0^\infty$); in our irrational realizations (Theorem A(2)), it is approximated by arbitrarily long finite runs of $(b-1)$ inside a canonical expansion containing only digits from $\{1, \dots, b-1\}$.

**Reflection symmetry.** The circle involution $R(t) = -t \pmod 1$ commutes with $T$, maps the open hole $(d/b, (d+1)/b)$ onto $((b-1-d)/b, (b-d)/b)$, and therefore maps $\mathcal{M}_{b, d}$ bijectively onto $\mathcal{M}_{b, b-1-d}$ (complementing digits $a \mapsto b-1-a$ on all non-terminating expansions) while conjugating Fourier coefficients $\widehat{R_*\mu}(h) = \overline{\hat{\mu}(h)}$ and preserving $|\hat{\mu}(h)|$. Hence $\tau^*(b, d; S) = \tau^*(b, b-1-d; S)$ for every $b, d, S$.

### Lemma 1 (Static Degree-$(b-1)$ Obstruction — Unconditional, Paper Proof)
Let $b \ge 2$ and $d \in \{0, \dots, b-1\}$. There does **not** exist any real trigonometric polynomial $P(t) = c_0 + \sum_{h=1}^{b-1} (u_h \cos(2\pi h t) + v_h \sin(2\pi h t))$ of degree $\le b - 1$ with $c_0 > 0$ such that $P(t) \le 0$ for all $t \in \mathbb{T} \setminus I_d$.

*Proof.* By continuity of $P$, $P(t) \le 0$ on $\mathbb{T} \setminus [d/b, (d+1)/b)$ implies $P(t) \le 0$ on the closure $\mathbb{T} \setminus (d/b, (d+1)/b)$. Every one of the $b$ equally spaced points $t_j = (d + j)/b \pmod 1$ ($j = 0, 1, \dots, b-1$) lies in $\mathbb{T} \setminus (d/b, (d+1)/b)$. Since $b \nmid h$ for $1 \le h \le b - 1$, orthogonality of roots of unity gives $\sum_{j=0}^{b-1} e(h t_j) = 0$, hence
$$c_0 = \frac{1}{b} \sum_{j=0}^{b-1} P(t_j) \le 0,$$
contradicting $c_0 > 0$. $\square$

*Conceptual remark.* The uniform measure $\frac{1}{b}\sum_{j=0}^{b-1}\delta_{j/b}$ responsible for Lemma 1 is **not** $\times b$-invariant: $T$ collapses all $b$ points onto $0$. Introducing a bounded coboundary $Q(bt) - Q(t)$ destroys this non-invariant obstruction immediately.

### Lemma 2 (Orbit-Coboundary & De Bruijn Transfer Lemma — Unconditional, Paper Proof)
Fix $b \ge 2$, $d \in \{0, \dots, b-1\}$, and a nonempty finite set $S \subset \mathbb{Z}_{\ge 1}$. Suppose $P(t) = c_0 + \sum_{h \in S} (u_h \cos(2\pi h t) + v_h \sin(2\pi h t))$ with $c_0 > 0$, $Q : \mathbb{T} \to \mathbb{R}$ is any **bounded** function ($\|Q\|_\infty = \sup_{t \in \mathbb{T}} |Q(t)| < \infty$), and $M_+ > 0$, $\eta \ge 0$ satisfy
$$P(t) + Q(bt) - Q(t) \le M_+ \mathbf{1}_{I_d}(t) + \eta \qquad \forall t \in [0, 1).$$
Then for **every** real number $x \in \mathbb{R}$ and **every** integer $N \ge 1$,
$$M_+ f_N(d; x, b) + \eta \ge c_0 + \sum_{h \in S} \big(u_h \operatorname{Re} F_h(N; x, b) + v_h \operatorname{Im} F_h(N; x, b)\big) - \frac{2\|Q\|_\infty}{N}$$
$$\ge c_0 - \left(\sum_{h \in S} \sqrt{u_h^2 + v_h^2}\right) \max_{h \in S} |F_h(N; x, b)| - \frac{2\|Q\|_\infty}{N}.$$
In particular, if $\eta = 0$ and $\limsup_{N\to\infty}\max_{h\in S}|F_h(N; x, b)| < \tau := c_0 / \sum_{h\in S}\sqrt{u_h^2 + v_h^2}$, then $\liminf_{N\to\infty} f_N(d; x, b) > 0$.

**De Bruijn Step-Function Reduction.** Let $k \ge 2$, let $A_d := \{0, \dots, b-1\}\setminus\{d\}$, and let $G_{b, d, k}$ be the de Bruijn graph on $V_{\mathrm{good}} = A_d^{k-1}$ with directed edges $e_w : (w_1,\dots,w_{k-1}) \to (w_2,\dots,w_k)$ for $w \in A_d^k$, weighted by any upper bound $W(w) \ge \sup_{t \in I_w} P(t)$. If there exists a potential $q : V_{\mathrm{good}} \to \mathbb{R}$ such that
$$W(w) + q(w_2,\dots,w_k) - q(w_1,\dots,w_{k-1}) \le 0 \qquad \forall w \in A_d^k,$$
then extending $q$ to all $v \in \{0, \dots, b-1\}^{k-1}$ via $q(v) := -(k - r(v)) L$ (for $v \notin V_{\mathrm{good}}$, where $r(v) = \min\{j : v_j = d\}$ and $L := \sup P + \max_{V_{\mathrm{good}}} q - \min_{V_{\mathrm{good}}} q$, after shifting $\min_{V_{\mathrm{good}}} q = 0$) defines a bounded step function $Q(t) := q(d_1(t), \dots, d_{k-1}(t))$ (using canonical base-$b$ digits) satisfying the hypothesis of Lemma 2 with $\eta = 0$, $M_+ = k L$, and $\|Q\|_\infty \le (k - 1)L$.

*Proof.* Averaging $P(\{b^n x\}) + Q(\{b^{n+1} x\}) - Q(\{b^n x\}) \le M_+ \mathbf{1}_{I_d}(\{b^n x\}) + \eta$ over $0 \le n < N$ telescopes the $Q$-terms to $(Q(\{b^N x\}) - Q(\{x\}))/N \ge -2\|Q\|_\infty/N$, and Cauchy–Schwarz gives $u_h \operatorname{Re} F_h + v_h \operatorname{Im} F_h \ge -\sqrt{u_h^2 + v_h^2}|F_h|$. For the De Bruijn extension, the canonical base-$b$ digit map commutes with $t \mapsto \{bt\}$ at every point of $[0, 1)$ (including terminating $b$-adic rationals). Let $t \in [0, 1) \setminus I_d$ have first $k$ canonical base-$b$ digits $w = (w_1, \dots, w_k)$ ($w_1 \ne d$), $u = (w_1, \dots, w_{k-1})$, $v = (w_2, \dots, w_k)$:
- If $w \in A_d^k$, then $P(t) + q(v) - q(u) \le W(w) + q(v) - q(u) \le 0$.
- If $u \in V_{\mathrm{good}}$ and $w_k = d$, then $r(v) = k - 1$, $q(v) = -L$, $q(u) \ge 0$, so $P(t) + q(v) - q(u) \le \sup P - L \le 0$.
- If $u \notin V_{\mathrm{good}}$, then $r(u) \in \{2, \dots, k-1\}$ and $r(v) = r(u) - 1$, so $q(v) - q(u) = -L$, hence $P(t) + q(v) - q(u) \le \sup P - L \le 0$.
- If $t \in I_d$ ($w_1 = d$), then $q(u) = -(k-1)L$ and $q(v) \le \max_{V_{\mathrm{good}}} q$, so $P(t) + q(v) - q(u) \le \sup P + \max_{V_{\mathrm{good}}} q + (k-1)L = k L = M_+$. $\square$

### Lemma 3 (One-Line Digit-`0` Interval Expansion — Unconditional, Paper Proof)
For every base $b \ge 3$, every integer $m \ge 1$, and every $t \in [0, 1)$,
$$\mathbf{1}_{\left[0, \, \frac{1 - b^{-m}}{b - 1}\right)}(t) \le \sum_{j=0}^{m-1} \mathbf{1}_{[0, 1/b)}(\{b^j t\}).$$
Consequently, for every $x \in \mathbb{R}$ and $N \ge 1$,
$$\frac{1}{N} \sum_{n=0}^{N-1} \mathbf{1}_{\left[0, \, \frac{1 - b^{-m}}{b - 1}\right)}(\{b^n x\}) \le m\, f_N(0; x, b) + \frac{m(m - 1)}{2 N}.$$

*Proof.* If none of the first $m$ canonical base-$b$ digits of $t$ equals $0$, then every one is at least $1$, so $t \ge \sum_{j=1}^m b^{-j} = \frac{1 - b^{-m}}{b - 1}$. Contrapositively, $t \in [0, \frac{1-b^{-m}}{b-1})$ implies $\{b^j t\} \in [0, 1/b)$ for some $0 \le j \le m - 1$. Summing over $0 \le n < N$ and noting that the shifted indices $n + j \ge N$ contribute at most $\sum_{j=0}^{m-1} j = \frac{m(m-1)}{2}$ (even when $m > N$) yields the averaged bound. $\square$

### Theorem A (Exact Minimax Duality and Sharp Irrational Realizability — Unconditional, Paper Proof)
Fix $b \ge 3$, $d \in \{0, \dots, b-1\}$, and a nonempty finite set $S \subset \{h \ge 1 : b \nmid h\}$. Define
$$\tau^*(b, d; S) := \min_{\mu \in \mathcal{M}_{b, d}} \max_{h \in S} |\hat{\mu}(h)| \ge 0.$$
1. **Primal forcing and positive coboundary certificates:**
   - For every $\tau^* \ge 0$: if $x \in \mathbb{R}$ satisfies $\limsup_{N\to\infty} \max_{h \in S} |F_h(N; x, b)| < \tau^*(b, d; S)$, then $\liminf_{N\to\infty} f_N(d; x, b) > 0$ (vacuously when $\tau^* = 0$).
   - If $\tau^*(b, d; S) > 0$, then for every $0 < \tau < \tau^*(b, d; S)$ there exist a trigonometric polynomial $P$ supported on $S$ with $c_0 > 0$, a trigonometric polynomial $Q \in \mathrm{Trig}(\mathbb{T})$ (and alternatively a De Bruijn cylinder step function $Q$), and $M_+ > 0$ satisfying $P(t) + Q(bt) - Q(t) \le M_+ \mathbf{1}_{I_d}(t)$ on $[0, 1)$ with $c_0 / \sum_{h \in S}\sqrt{u_h^2 + v_h^2} \ge \tau$.
   - Conversely, no bounded pointwise certificate of Lemma 2 with $c_0 > 0$ and $\eta = 0$ can achieve threshold exceeding $\tau^*(b, d; S)$ (in particular, when $\tau^*(b, d; S) = 0$, no positive-$c_0$ bounded coboundary certificate exists). Hence $\tau^*(b, d; S) = \sup\big(\{0\} \cup \{\tau > 0 : \text{achievable by Lemma 2 with } \eta = 0\}\big)$.
2. **Dual sharpness (all-prefix irrational realizability):**
   For **every** $\mu \in \mathcal{M}_{b, d}$ — constructed explicitly for any finite convex combination of periodic-orbit measures, and constructively relative to a sequence of periodic approximants $(v_j)$ for arbitrary $\mu \in \mathcal{M}_{b, d}$ — there exists an **irrational** number $x \in (0, 1)$ whose canonical base-$b$ expansion **never** contains digit $d$ ($f_N(d; x, b) = 0$ for all $N \ge 1$) and satisfies
   $$\lim_{N \to \infty} F_h(N; x, b) = \hat{\mu}(h) \qquad \forall h \in \mathbb{Z}.$$
   In particular, no bound on $\max_{h \in S} |F_h(N; x, b)|$ weaker than $\tau^*(b, d; S)$ can force digit $d$ to occur even once.

*Proof.*
(1) If $\liminf_{N\to\infty} f_N(d; x, b) = 0$, extract $N_k \to \infty$ with $f_{N_k}(d; x, b) \to 0$ and pass to a weak-* convergent subsequence of empirical measures $\mu_{N_k} = \frac{1}{N_k}\sum_{n=0}^{N_k-1}\delta_{\{b^n x\}} \to \mu \in \mathcal{M}_b(\mathbb{T})$. Because $(d/b, (d+1)/b)$ is open, the Portmanteau theorem gives $\mu((d/b, (d+1)/b)) \le \liminf \mu_{N_k}((d/b, (d+1)/b)) \le \lim f_{N_k}(d; x, b) = 0$, so $\mu \in \mathcal{M}_{b, d}$ and $\limsup_{N\to\infty}\max_{h\in S}|F_h(N)| \ge \max_{h\in S}|\hat{\mu}(h)| \ge \tau^*(b, d; S)$.

Now suppose $\tau^* > 0$ and let $0 < \tau < \tau^*$. The compact convex set $K := \{(\hat{\mu}(h))_{h\in S} : \mu \in \mathcal{M}_{b,d}\} \subset \mathbb{C}^S$ is disjoint from the closed $\ell_\infty$-polydisk of radius $\tau$. By Hahn–Banach separation in $\mathbb{C}^S$ (whose dual norm to $\ell_\infty$ is $\ell_1$), there exists $c \in \mathbb{C}^S$ with $\sum_{h\in S}|c_h| = 1$ and $\beta := \min_{\mu \in \mathcal{M}_{b,d}} \operatorname{Re}\sum_{h\in S} c_h \hat{\mu}(h) > \tau$. Fix $c_0 \in (\tau, \beta)$ and set $P(t) := c_0 - \operatorname{Re}\sum_{h\in S} c_h e(ht)$, so $\max_{\mu \in \mathcal{M}_{b,d}} \int P\,d\mu = c_0 - \beta < 0$. Consider the closed convex cone $\mathcal{C} \subset C(\mathbb{T})$ generated by coboundaries $Q \circ T - Q$ ($Q \in C(\mathbb{T})$) and continuous functions $g \in C(\mathbb{T})$ satisfying $g \le 0$ on $\mathbb{T} \setminus (d/b, (d+1)/b)$. Its polar cone $\mathcal{C}^\circ = \{\nu \in \mathcal{M}(\mathbb{T}) : \int f\,d\nu \le 0 \;\forall f \in \mathcal{C}\}$ consists precisely of positive $T$-invariant measures supported on $\mathbb{T} \setminus (d/b, (d+1)/b)$ (positivity from testing $g \le 0$ everywhere; $T$-invariance from testing $\pm(Q \circ T - Q)$; vanishing on $(d/b, (d+1)/b)$ from testing $\pm g$ supported in $(d/b, (d+1)/b)$), i.e., $\mathbb{R}_{\ge 0} \cdot \mathcal{M}_{b, d}$. Since $\int P\,d\nu \le -( \beta - c_0)\nu(\mathbb{T}) \le 0$ for all $\nu \in \mathcal{C}^\circ$, the bipolar theorem yields $P \in \mathcal{C}$. Using the strict margin $\delta := (\beta - c_0)/2 > 0$, choose $Q \in \mathrm{Trig}(\mathbb{T})$ (or a sufficiently fine cylinder step function $Q$ approximating a continuous $Q$ within $\delta/4$) and $g \le 0$ off $(d/b, (d+1)/b)$ such that $P + Q\circ T - Q \le g + \delta/2$, and absorb the margin into $c_0' \in (\tau, c_0)$ so $P'(t) + Q(bt) - Q(t) \le 0$ on $\mathbb{T} \setminus (d/b, (d+1)/b)$ and $\le M_+ := \sup(P' + Q\circ T - Q) < \infty$ on $(d/b, (d+1)/b) \subset I_d$. Conversely, for any bounded certificate of Lemma 2 with $c_0 > 0, \eta = 0$, telescoping along an irrational avoiding realization $x$ (from Part (2)) of a minimizer $\mu \in \mathcal{M}_{b, d}$ gives $0 \ge c_0 - (\sum_{h\in S}\sqrt{u_h^2+v_h^2})\tau^*(b, d; S)$, forcing $c_0 / \sum \sqrt{u_h^2+v_h^2} \le \tau^*(b, d; S)$ (contradiction if $\tau^* = 0$).

(2) **Finite convex combination $\mu = \sum_{i=1}^r w_i \mu_i$** supported on primitive allowed cycles $C_i \in A_d^{p_i}$ ($w_i > 0$, $\sum w_i = 1$): Set $L := \operatorname{lcm}(p_1, \dots, p_r)$ and enumerate all eventually periodic infinite words over $A_d$ as $\eta^{(1)}, \eta^{(2)}, \dots$ (a countable set). Build $\omega \in A_d^{\mathbb{N}}$ in stages $s = 1, 2, \dots$: stage $s$ concatenates $\lfloor w_i s L / p_i \rfloor$ copies of $C_i$ for each $i = 1, \dots, r$, followed by one diagonal marker symbol $a_s \in A_d$ at a predetermined position $m_s$ chosen with $a_s \ne \eta^{(s)}_{m_s}$ (possible since $|A_d| = b - 1 \ge 2$). This diagonalization ensures $\omega$ is not eventually periodic (so $x := \pi(\omega)$ is irrational and cannot end in $(b-1)^\infty$, hence $\omega$ is its canonical base-$b$ expansion and omits $d$ everywhere). Stage $s$ has length $s L + O(1)$, cumulative length through stage $s$ is $\frac{1}{2} L s^2 + O(s)$, an arbitrary prefix $N$ inside stage $s$ differs from stage $s-1$ by $O(s)$ indices ($O(1/s)$ relative error), each block $C_i^{m_{s, i}}$ incurs at most $2\pi |h| \sum_{t\ge 1} b^{-t} = \frac{2\pi |h|}{b-1}$ geometric tail error ($O(r|h|s/s^2) = O(1/s)$ overall), and markers contribute $O(s/s^2) = O(1/s)$. Hence $\lim_{N\to\infty} F_h(N; x, b) = \hat{\mu}(h)$ for every $h \in \mathbb{Z}$.

**General $\mu \in \mathcal{M}_{b, d}$:** Lift $\mu$ via $\iota$ to $\tilde{\mu} \in \mathcal{M}(\Sigma_{b, d})$. Since $\Sigma_{b, d}$ is a full shift (hence satisfies specification), periodic-orbit measures are weak-* dense in $\mathcal{M}(\Sigma_{b, d})$ (Sigmund 1974, Theorem 4). Choose periodic words $v_j \in A_d^{p_j}$ ($j = 1, 2, \dots$) whose orbit measures approximate $\hat{\mu}(h)$ for all $|h| \le j$ within $1/j$. Build $\omega \in A_d^{\mathbb{N}}$ in stages $j = 1, 2, \dots$: in stage $j$, repeat $v_j$ a number of times $R_j \ge 1$ large enough that (i) stage $j$ has length $R_j p_j \ge j^2$ and (ii) the cumulative length $N_j$ after stage $j$ satisfies $N_j \ge (j + 1)^2 (p_{j+1} + 1)$, then append one diagonal marker $a_j \in A_d \setminus \{\eta^{(j)}_{N_j + 1}\}$ against the enumeration $(\eta^{(j)})$ of eventually periodic words over $A_d$. Then $x = \pi(\omega)$ is irrational with canonical expansion $\omega \in A_d^{\mathbb{N}}$ omitting $d$ everywhere. At any prefix $N \in (N_j, N_{j+1}]$, stage $j+1$ has at most one unfinished period of $v_{j+1}$ (contributing at most $(p_{j+1} + 1)/N_j \le (j+1)^{-2} \to 0$); completed periods of stages $1, \dots, j+1$ have Cesàro weighted mean error $\to 0$ for each fixed $h$; geometric tail errors contribute $O(|h|/(b-1))$ per stage, hence $O(j / \sum_{i=1}^j i^2) = O(1/j^2) \to 0$; and markers contribute $O(j/N_j) \to 0$. Thus $\lim_{N\to\infty} F_h(N; x, b) = \hat{\mu}(h)$ for every $h \in \mathbb{Z}$ along all $N \to \infty$. $\square$

### Theorem B (Universal Nonempty Proper-Subset Zero-Threshold Barrier — Unconditional, Paper Proof + Exact Cert)
1. **Universal base-$b$ barrier:** For every integer base $b \ge 3$,
   $$\tau^*(b, 0; \{1, 2, \dots, b - 2\}) = 0.$$
   Indeed, the $T$-invariant probability measure on the $b - 1$ fixed points of $T$ (corresponding to the allowed constant words $a^\infty$ for $1 \le a \le b - 1$, including $a = b - 1$ projecting to the circle atom $0 \equiv 1$),
   $$\mu_{\mathrm{fix}} := \frac{1}{b - 1} \sum_{a=1}^{b-1} \delta_{a/(b-1)} \in \mathcal{M}_{b, 0},$$
   satisfies $\hat{\mu}_{\mathrm{fix}}(h) = 0$ for **every** integer $h$ with $(b - 1) \nmid h$. By Theorem A(2), an explicit irrational $x \in (0, 1)$ omits base-$b$ digit `0` completely yet satisfies $\lim_{N\to\infty} F_h(N; x, b) = 0$ for every $h$ not divisible by $b - 1$.
2. **Complete nonempty proper-subset necessity in bases $3$ and $4$:** Every **nonempty** proper subset $S \subsetneq \{1, 2\}$ in base $3$ and every **nonempty** proper subset $S \subsetneq \{1, 2, 3\}$ in base $4$ satisfies $\tau^*(b, d; S) = 0$ for every digit $d$. All maximal nonempty proper subsets are certified in `scripts/phase50_e_discovery_transfer_neon.py` (with $d = 2$ in base $3$ and $d = 2, 3$ in base $4$ obtained by reflection $t \mapsto 1 - t$ on $\mathcal{M}_{b, d}$):
   - **Base $3$, $d = 1$ (period $\le 2$):** $S = \{1\} \implies \mu_{02}$ ($x = \frac{1}{4} = 0.\overline{02}_3$, $F_1 = 0$); $S = \{2\} \implies \frac{1}{2}\delta_0 + \frac{1}{2}\mu_{02}$ ($F_2 = 0$).
   - **Base $3$, $d = 0$ (period $\le 2$):** $S = \{1\} \implies \frac{1}{2}\delta_{1/2} + \frac{1}{2}\delta_1$ ($F_1 = 0$); $S = \{2\} \implies \mu_{12}$ ($x = \frac{5}{8} = 0.\overline{12}_3$, $F_2 = 0$).
   - **Base $4$, outer digit $d = 0$ (period $\le 2$, exact in $\mathbb{Q}(\sqrt{5})$):**
     * $S = \{1, 2\} \implies \mu_{\mathrm{fix}} = \frac{1}{3}(\delta_{1/3} + \delta_{2/3} + \delta_1)$ ($F_1 = F_2 = 0$);
     * $S = \{2, 3\} \implies \frac{1}{\sqrt{5}}\delta_{2/3} + \big(1 - \frac{1}{\sqrt{5}}\big)\mu_{13}$ ($F_2 = F_3 = 0$);
     * $S = \{1, 3\} \implies \frac{1}{15+\sqrt{5}}\big((5-\sqrt{5})\delta_{1/3} + 4\delta_1 + (6-2\sqrt{5})\mu_{12} + 4\sqrt{5}\mu_{13}\big)$ ($F_1 = F_3 = 0$).
   - **Base $4$, interior digit $d = 1$ (period $\le 4$; period $\le 2$ is strictly insufficient!):**
     * $S = \{1, 2\} \implies$ the single period-3 cycle $\mu_{032}$ supported on $\{\frac{2}{9}, \frac{5}{9}, \frac{8}{9}\}$ (an exact coset of the order-3 subgroup, so $F_1 = F_2 = 0$ identically!). Moreover, for all six allowed period-$\le 2$ orbits `0, 2, 3, 02, 03, 23` in $\mathcal{M}_{4, 1}$, the script certifies $\operatorname{Re}\hat{\mu}(1) + \operatorname{Im}\hat{\mu}(2) \ge 1368919297/10^{10} > 0.1368 > 0$, ruling out any period-$\le 2$ mixture;
     * $S = \{2, 3\} \implies \frac{5 - \sqrt{5}}{10}\mu_{02} + \frac{5 + \sqrt{5}}{10}\mu_{23}$ (exact in $\mathbb{Q}(\sqrt{5})$: $\mu_{02}$ on $\{\frac{2}{15}, \frac{8}{15}\}$ has $m_2 = -C e(\frac{2}{3}), m_3 = -C$ and $\mu_{23}$ on $\{\frac{11}{15}, \frac{14}{15}\}$ has $m_2 = c e(\frac{2}{3}), m_3 = c$ with $C = \frac{1+\sqrt{5}}{4}, c = \frac{\sqrt{5}-1}{4}$, so $F_2 = F_3 = 0$);
     * $S = \{1, 3\} \implies$ unique strictly positive convex combination of the five period-$\le 4$ orbits `0`, `2`, `0003`, `0022`, `2333` solving $(1, \operatorname{Re} m_1, \operatorname{Im} m_1, \operatorname{Re} m_3, \operatorname{Im} m_3)^T w = (1, 0, 0, 0, 0)^T$ (exact $5 \times 5$ Leibniz rational-interval determinant certification in the script proves $\det M > 6781419/20000000 > 0$ and all five Cramer replacement determinants $> 0$, hence every weight is strictly positive and $F_1 = F_3 = 0$ identically).

---

## 2. Exact Sharp Base-4 Theorems (Direct Target: $\ln 2$ and $e$)

### Theorem 1 (Exact Base-4 Digit `0` & `3` Threshold — Unconditional, Paper Proof + Exact Cert)
For base $b = 4$ and digit $d = 0$ (and by reflection $t \mapsto 1 - t$ on $\mathcal{M}_{4, 0} \to \mathcal{M}_{4, 3}$, digit $d = 3$),
$$\tau^*(4, 0; \{1, 2, 3\}) = \tau^*(4, 3; \{1, 2, 3\}) = \sqrt{5} - 2 = \varphi^{-3} \approx 0.2360679775,$$
where $\varphi = \frac{1 + \sqrt{5}}{2}$. This improves the Phase 50 §A baseline threshold $1/25 = 0.04$ by a factor of **$5.90\times$**, and is **exact** (cannot be improved by any $\varepsilon > 0$).

More quantitatively, for every $x \in \mathbb{R}$, every $N \ge 1$, and every integer $m \ge 1$, with $M_{4,0} := 3 + \frac{7\sqrt{5}}{5} < \frac{31}{5}$,
$$M_{4,0}\!\left(m f_N(0; x, 4) + \frac{m(m-1)}{2N}\right) + 26\cdot 4^{-m} \ge 1 - \operatorname{Re}\!\Big(\varphi e(-\tfrac{2}{3}) F_1(N) + \varphi e(-\tfrac{5}{6}) F_2(N) + F_3(N)\Big) - \frac{2}{\sqrt{5}\, N}$$
$$\ge 1 - (\sqrt{5} + 2)\max_{1 \le h \le 3} |F_h(N; x, 4)| - \frac{2}{\sqrt{5}\, N}.$$
In particular, if $\limsup_{N\to\infty}\max_{1\le h\le 3}|F_h(N; x, 4)| \le (\sqrt{5}-2) - \delta$ ($\delta > 0$), then $\liminf_{N\to\infty} f_N(0; x, 4) > 0$.

**Elementary Zero-Coboundary Corollary (Degree 3 only, no $F_4$ used):**
Setting $u = \cos(2\pi(t - \frac{1}{6}))$, the exact degree-3 polynomial
$$P_{4, 0}^{\mathrm{elem}}(t) := 16(2u - 1)\!\left(u + \frac{3}{4}\right)^2 = 7 + 18\cos\!\left(2\pi(t - \tfrac{1}{6})\right) + 16\cos\!\left(4\pi(t - \tfrac{1}{6})\right) + 8\cos\!\left(6\pi(t - \tfrac{1}{6})\right)$$
satisfies $P_{4, 0}^{\mathrm{elem}}(t) \le 0$ for all $t \in [\frac{1}{3}, 1]$ and $\le 49$ everywhere, giving the immediate zero-coboundary threshold $\tau = \frac{7}{18 + 16 + 8} = \mathbf{\frac{1}{6}}$ (**$4.17\times$** Phase 50 §A's $1/25$).

*Proof of Theorem 1.*
**Primal half ($\tau^* \ge \sqrt{5} - 2$).** Set $s = t - \frac{2}{3}$ and $z = \cos(2\pi s)$. Notice that $4t - \frac{2}{3} = 4s + 2 \equiv 4s \pmod 1$, $\cos(4\pi s) = -\cos(2\pi(2t - \frac{5}{6}))$, and $\cos(6\pi s) = \cos(6\pi t)$. Define the single-term coboundary $Q_{4,0}(t) := \frac{1}{\sqrt{5}}\cos(2\pi(t - \frac{2}{3}))$ (so $\|Q_{4,0}\|_\infty = \frac{1}{\sqrt{5}}$) and
$$G_{4,0}(t) := 1 - \varphi \cos(2\pi s) + \varphi \cos(4\pi s) - \cos(6\pi s) + Q_{4,0}(4t) - Q_{4,0}(t).$$
Substituting $\cos(4\pi s) = 2z^2 - 1$, $\cos(6\pi s) = 4z^3 - 3z$, and $\cos(8\pi s) = 8z^4 - 8z^2 + 1$ yields the exact polynomial identity in $\mathbb{Q}(\sqrt{5})[z]$ (certified identically in `scripts/phase50_e_discovery_transfer_neon.py`):
$$\sqrt{5}\, G_{4,0}(t) = 8z^4 - 4\sqrt{5}\, z^3 + (\sqrt{5} - 3)z^2 + \frac{5\sqrt{5} - 7}{2} z + \frac{\sqrt{5} - 3}{2} = (2z + 1)(z - 1)\!\left(2z - \frac{\sqrt{5} - 1}{2}\right)^{\!2}.$$
- For every $t \in [\frac{1}{3}, 1]$, we have $s \in [-\frac{1}{3}, \frac{1}{3}]$, hence $z \in [-\frac{1}{2}, 1]$, so $2z + 1 \ge 0$, $z - 1 \le 0$, and $(2z - \frac{\sqrt{5}-1}{2})^2 \ge 0$; thus $G_{4,0}(t) \le 0$.
- For every $t \in [0, \frac{1}{3})$, $z \in [-1, -\frac{1}{2}]$ (with $z = -\frac{1}{2}$ at $t = 0$), so $0 \le -(2z+1) \le 1$, $|z-1| \le 2$, and $|2z - \frac{\sqrt{5}-1}{2}| \le \frac{3+\sqrt{5}}{2}$, giving $G_{4,0}(t) \le G_{4,0}(\frac{1}{6}) = \frac{7+3\sqrt{5}}{\sqrt{5}} = 3 + \frac{7\sqrt{5}}{5} = M_{4,0} < \frac{31}{5}$.
- On the boundary strip $t = \frac{1}{3} - \delta$ with $0 \le \delta \le \frac{4^{-m}}{3}$, we have $z = \cos(\frac{2\pi}{3} + 2\pi\delta) \ge -\frac{1}{2} - 2\pi\delta$, hence $0 \le -(2z+1) \le \frac{4\pi}{3} 4^{-m}$ and $G_{4,0}(t) \le \frac{4\pi}{3} M_{4,0} 4^{-m} < 26 \cdot 4^{-m}$.

Applying Lemma 3 and Lemma 2 (with $\ell_1$-weight $\varphi + \varphi + 1 = \sqrt{5} + 2 = (\sqrt{5} - 2)^{-1}$) yields the stated finite-$N$ bound and proves $\tau^*(4, 0; \{1, 2, 3\}) \ge \sqrt{5} - 2$.

**Dual half ($\tau^* \le \sqrt{5} - 2$).** Consider the four symbolic periodic cycles in $\Sigma_{4, 0}$: `1` ($\{\frac{1}{3}\}$), `2` ($\{\frac{2}{3}\}$), `3` (circle atom $0 \equiv 1$), and `13` ($\{\frac{7}{15}, \frac{13}{15}\}$), weighted by
$$w_1 = w_3 = \frac{2\sqrt{5} - 4}{3}, \qquad w_2 = \frac{4\sqrt{5} - 5}{15}, \qquad w_{13} = 4 - \frac{8\sqrt{5}}{5}.$$
All four weights are strictly positive and sum to $1$. Exact evaluation in $\mathbb{Q}(\sqrt{5})$ (certified by script) gives
$$\hat{\mu}(1) = (\sqrt{5}-2)\, e(\tfrac{2}{3}), \qquad \hat{\mu}(2) = (\sqrt{5}-2)\, e(\tfrac{5}{6}), \qquad \hat{\mu}(3) = \sqrt{5} - 2,$$
so $|\hat{\mu}(1)| = |\hat{\mu}(2)| = |\hat{\mu}(3)| = \sqrt{5} - 2$. By Theorem A(2), an explicit irrational $y^* \in (0, 1)$ omits base-4 digit `0` in its canonical expansion and attains $\lim_{N\to\infty}|F_h(N; y^*, 4)| = \sqrt{5} - 2$ for $h \in \{1, 2, 3\}$. $\square$

### Theorem 2 (Sharp All-Digit Base-4 Bracket — Unconditional, Paper Proof + Exact Cert)
For base $b = 4$ and interior digits $d \in \{1, 2\}$,
$$\frac{4}{25} = 0.16 < \frac{2472}{15445} \le \tau^*(4, 1; \{1, 2, 3\}) = \tau^*(4, 2; \{1, 2, 3\}) \le \frac{413}{2500} = 0.1652.$$
Combining with Theorem 1 ($\sqrt{5} - 2 > 0.236$), the **all-digit base-4 threshold** satisfies
$$\tau_{\mathrm{all}}^*(4; \{1, 2, 3\}) := \min_{d \in \{0, 1, 2, 3\}} \tau^*(4, d; \{1, 2, 3\}) \in \left[\frac{2472}{15445}, \, \frac{413}{2500}\right] \subset \left[\frac{4}{25}, \, 0.1652\right].$$
In particular, for **every** $x \in \mathbb{R}$, if $\limsup_{N\to\infty}\max_{1\le h\le 3}|F_h(N; x, 4)| < \frac{2472}{15445}$ (conveniently satisfied whenever $< \frac{4}{25}$, **$4.00\times$** Phase 50 §A's $1/25$), then **all four** base-4 digits $\{0, 1, 2, 3\}$ occur in $x$ with strictly positive lower density; consequently $D^+(x; 4) < 1$ and (since base-4 digits `0, 1, 2, 3` are even-index binary pairs `00, 01, 10, 11`, forcing positive lower density of binary transitions and positive mass in separated binary quarters) $D^+(x; 2) < 1$.

*Proof.*
**Primal half ($\ge 2472/15445 > 4/25$).** Take the integer-coefficient trigonometric polynomial $P_0(t) = \sum_{h=1}^3 (u_h \cos(2\pi h t) + v_h \sin(2\pi h t))$ with $u = (-12, -1, 4)$, $v = (8, -10, 5)$ and $c_0 = \frac{4944}{1000}$. Exact integer squaring certifies $\sqrt{u_1^2 + v_1^2} = \sqrt{208} < \frac{1443}{100}$, $\sqrt{101} < \frac{1005}{100}$, $\sqrt{41} < \frac{641}{100}$, so $\sum_{h=1}^3 r_h < \frac{3089}{100}$ and $c_0 / \sum r_h > \frac{4944/1000}{3089/100} = \frac{2472}{15445} > \frac{4}{25}$. On the 81-vertex, 243-edge De Bruijn graph $G_{4, 1, 5}$ (cylinders $I_w$ of width $4^{-5} = 1/1024$), splitting each cylinder at its midpoint gives half-width $h_{\mathrm{sub}} = 1/2048$ and exact $C^2$ linear-interpolation upper bound $W(w) := c_0 + \max(P_0(a/4^5), P_0((a+\frac{1}{2})/4^5), P_0((a+1)/4^5)) + \frac{1}{8} M_2 h_{\mathrm{sub}}^2$ with $M_2 = \sum_{h=1}^3 (2\pi h)^2 r_h$. In `scripts/phase50_e_discovery_transfer_neon.py`, exact outward-rounded `Fraction` trigonometric enclosures produce rational edge weights $W(w)$ and exact Bellman–Ford computes a rational potential $q : V(G_{4, 1, 5}) \to \mathbb{Q}$ certified on all 243 edges to satisfy $W(w) + q(w_2 w_3 w_4 w_5) - q(w_1 w_2 w_3 w_4) \le 0$. Lemma 2 completes the primal proof.

**Dual half ($\le 413/2500 = 0.1652$).** Consider the 5 periodic cycles in $\Sigma_{4, 1}$: `2`, `002`, `0032`, `00332`, `0322223` with rational weights $(\frac{5}{1000}, \frac{117}{1000}, \frac{447}{1000}, \frac{92}{1000}, \frac{339}{1000})$. Exact rational-interval evaluation in `scripts/phase50_e_discovery_transfer_neon.py` certifies $|\hat{\mu}(h)|^2 < (413/2500)^2$ for all $h \in \{1, 2, 3\}$. Reflection $t \mapsto 1 - t$ maps $\mathcal{M}_{4, 1}$ bijectively onto $\mathcal{M}_{4, 2}$, preserving $|\hat{\mu}(h)|$. $\square$

---

## 3. Exact Complete Base-3 Theory (Direct Target: $\sqrt{2}$ and $\varphi$, Lane B)

### Theorem 3 (Exact Ternary Digit `1`, `0`, `2` Thresholds — Unconditional, Paper Proof + Exact Cert)
For base $b = 3$ and primitive frequencies $S = \{1, 2\}$:
1. **Middle-third Cantor set $\mathcal{M}_{3, 1}$ (ternary digit `1`):**
   $$\tau^*(3, 1; \{1, 2\}) = \tau_{\mathrm{all}}^*(3; \{1, 2\}) = \frac{1}{4}.$$
   Explicitly, with the degree-6 rational cosine coboundary
   $$Q_{3, 1}(t) := \frac{29}{10}\cos(2\pi t) - \frac{137}{40}\cos(4\pi t) + \frac{41}{20}\cos(6\pi t) - \frac{53}{40}\cos(8\pi t) + \frac{1}{2}\cos(10\pi t) - \frac{1}{4}\cos(12\pi t),$$
   we have $\|Q_{3, 1}\|_\infty \le \frac{209}{20}$, $M_{3, 1} < 15$, and for **every** $x \in \mathbb{R}$ and **every** $N \ge 1$,
   $$15\, f_N(1; x, 3) \ge 1 - 3\operatorname{Re} F_1(N; x, 3) + \operatorname{Re} F_2(N; x, 3) - \frac{209}{10 N} \ge 1 - 4\max(|F_1(N)|, |F_2(N)|) - \frac{209}{10 N}.$$
   In particular:
   - The **signed** condition $\limsup_{N\to\infty}(3\operatorname{Re} F_1(N; x, 3) - \operatorname{Re} F_2(N; x, 3)) < 1$ forces positive lower density of ternary digit `1` **alone** (it does *not* force digits `0` or `2`: e.g. $x = \frac{1}{2} = 0.\overline{1}_3$ satisfies $3\operatorname{Re} F_1 - \operatorname{Re} F_2 = -4 < 1$ with $f_N(0) = f_N(2) = 0$).
   - The **unsigned** condition $\limsup_{N\to\infty}\max(|F_1(N; x, 3)|, |F_2(N; x, 3)|) < \frac{1}{4}$ forces positive lower density of **all three** ternary digits `0, 1, 2` (combining with Part 2 below) and hence $D^+(x; 3) < 1$.
   - Conversely, the single period-4 rational $x = \frac{1}{10} = 0.\overline{0022}_3$ omits ternary digit `1` completely and satisfies $(F_1(N), F_2(N)) \to (\frac{1}{4}, -\frac{1}{4})$ (and by Theorem A(2) so does an explicit irrational omitting `1`).
2. **Outer digits $d \in \{0, 2\}$ ($\mathcal{M}_{3, 0}$ and $\mathcal{M}_{3, 2}$):**
   $$\tau^*(3, 0; \{1, 2\}) = \tau^*(3, 2; \{1, 2\}) = \sqrt{2} - 1 \approx 0.4142135624.$$
   Explicitly, with $Q_{3, 0}(t) := -\frac{1}{2\sqrt{2}}\sin(2\pi t)$ and $M_{3, 0} := \frac{4 + 3\sqrt{2}}{2} < \frac{17}{4}$, for every $x \in \mathbb{R}$, $N \ge 1$, and $m \ge 1$,
   $$M_{3, 0}\!\left(m f_N(0; x, 3) + \frac{m(m-1)}{2N}\right) + 14\cdot 3^{-m} \ge 1 + \sqrt{2}\operatorname{Im} F_1(N; x, 3) - \operatorname{Re} F_2(N; x, 3) - \frac{1}{\sqrt{2}\, N}.$$

*Proof.*
(1) Set $u = \cos(2\pi t)$. On $[0, \frac{1}{3}] \cup [\frac{2}{3}, 1]$, $u \in [-\frac{1}{2}, 1]$. Exact Chebyshev expansion in $\mathbb{Q}[u]$ (certified in `scripts/phase50_e_discovery_transfer_neon.py`) gives
$$G_{3, 1}(t) := 1 - 3\cos(2\pi t) + \cos(4\pi t) + Q_{3, 1}(3t) - Q_{3, 1}(t) = u^2 (4u^2 - 2u - 1)^2 R_{12}(u)$$
with zero remainder, where $R_{12} \in \frac{1}{40}\mathbb{Z}[u]$ has degree $12$. Exact Bernstein expansion of $R_{12}$ across $10$ equal subintervals of $[-\frac{1}{2}, 1]$ certifies that every Bernstein coefficient is $\le -\frac{437}{4400} < 0$, proving $G_{3, 1}(t) \le 0$ on $[0, \frac{1}{3}] \cup [\frac{2}{3}, 1]$ (with exact zeros only at $t \in \{\frac{1}{10}, \frac{1}{4}, \frac{3}{10}, \frac{7}{10}, \frac{3}{4}, \frac{9}{10}\}$). Exact Bernstein expansion of $G_{3, 1}$ on $4$ subintervals of $[-1, -\frac{1}{2}]$ certifies $M_{3, 1} \le \frac{5085417371}{350945280} < 15$. Lemma 2 yields the finite-$N$ inequality. For the dual half, $1/10 = 0.\overline{0022}_3$ has orbit $\{\frac{1}{10}, \frac{3}{10}, \frac{9}{10}, \frac{7}{10}\} \subset \mathbb{T} \setminus (\frac{1}{3}, \frac{2}{3})$, with $F_1 = \frac{1}{2}(\cos\frac{\pi}{5} + \cos\frac{3\pi}{5}) = \frac{1}{4}$ and $F_2 = \frac{1}{2}(\cos\frac{2\pi}{5} + \cos\frac{4\pi}{5}) = -\frac{1}{4}$.

(2) Set $y = \sin(2\pi t)$, so $\cos(4\pi t) = 1 - 2y^2$ and $\sin(6\pi t) = 3y - 4y^3$. Direct algebra in $\mathbb{Q}(\sqrt{2})[y]$ gives the exact identity
$$G_{3, 0}(t) := 1 + \sqrt{2}\sin(2\pi t) - \cos(4\pi t) - \frac{\sin(6\pi t) - \sin(2\pi t)}{2\sqrt{2}} = \sqrt{2}\, y\!\left(y + \frac{1}{\sqrt{2}}\right)^{\!2}.$$
On $[\frac{1}{2}, 1]$, $y \in [-1, 0]$, so $G_{3, 0}(t) \le 0$. On $[0, \frac{1}{2})$, $y \in [0, 1]$, so $G_{3, 0}(t) \le \sqrt{2}(1 + 1/\sqrt{2})^2 = M_{3,0} < \frac{17}{4}$, and on $[\frac{1-3^{-m}}{2}, \frac{1}{2})$, $0 \le y \le \pi \cdot 3^{-m}$, giving $G_{3,0}(t) \le \pi M_{3,0} 3^{-m} < 14 \cdot 3^{-m}$. Lemma 3 and Lemma 2 prove $\tau^*(3, 0; \{1, 2\}) \ge \frac{1}{1+\sqrt{2}} = \sqrt{2} - 1$. The dual witness $\frac{\sqrt{2}-1}{2}(\delta_{1/2} + \delta_1) + (2-\sqrt{2})\mu_{12} \in \mathcal{M}_{3, 0}$ attains $\hat{\mu}(1) = -i(\sqrt{2}-1)$ and $\hat{\mu}(2) = \sqrt{2} - 1$. Reflection gives $d = 2$. $\square$

---

## 4. Certified Base-10 All-Digit Lower Bound (Direct Target: $\pi$ Decimal `7`, Lane C)

### Theorem 4 (Base-10 All-Digit Low-Frequency Criterion — Unconditional, Paper Proof + Exact Cert)
Let $b = 10$ and $S = \{1, 2, \dots, 9\}$. With the explicit integer coefficients
$$(a_1, \dots, a_{10}) = (708, 984, 1202, 1339, 1381, 1324, 1172, 938, 646, 323), \qquad \sum_{h=1}^{10} a_h = 10017,$$
for **every** real number $x \in \mathbb{R}$, **every** decimal digit $d \in \{0, 1, \dots, 9\}$ (in particular $d = 7$), and **every** $N \ge 1$,
$$10215\, f_N(d; x, 10) \ge 198 - 10017 \max_{1 \le h \le 9} |F_h(N; x, 10)| - \frac{646}{N}.$$
Consequently, $\tau_{\mathrm{all}}^*(10; \{1, \dots, 9\}) \ge \frac{198}{10017} = \frac{22}{1113} > 0.019766$: whenever $\limsup_{N\to\infty}\max_{1\le h\le 9}|F_h(N; x, 10)| < \frac{22}{1113}$, every decimal digit $0, 1, \dots, 9$ occurs with strictly positive lower density (and $D^+(x; 10) < 1$).

*Proof.* Set $c_d = (2d+1)/20$ and $u = \cos(2\pi(t - c_d))$. For $t \notin (d/10, (d+1)/10)$, the circular distance $\|t - c_d\|_{\mathbb{T}}$ is at least $1/20$ (including wraparound endpoints), so $u \in [-1, \cos(\pi/10)]$. Exact integer arithmetic certifies $(16\cdot (9511/10000)^2 - 10)^2 > 20$ and $16\cdot(9511/10000)^2 > 10$, hence $\cos(\pi/10) = \frac{\sqrt{10+2\sqrt{5}}}{4} < \frac{9511}{10000}$. Exact Bernstein subdivision of $P_{10}(u) = 198 + \sum_{h=1}^{10} a_h T_h(u)$ into $32$ equal subintervals of $[-1, \frac{9511}{10000}]$ certifies $\max P_{10} < 0$ there, while $P_{10}(u) \le 198 + 10017 = 10215$ everywhere. Averaging over $t = \{10^n x\}$ and applying $|F_{10}(N; x, 10) - F_1(N; x, 10)| \le 2/N$ yields the bound. $\square$

---

## 5. Transfer to the Five Classical Constants & Sharp Arithmetic Model

### 5.1 Direct Transfer to $\ln 2$ (`BC-09`) via Anchored Taylor Phases $R_{2n}$ and $\ln 2 = S + R$

#### Lemma 4 (Taylor-Phase Fourier Transfer for $\ln 2$ — Unconditional, Paper Proof)
Let $R_m := \sum_{k=1}^m \frac{2^{m-k}}{k} \in \mathbb{Q}$ ($R_0 = 0$) and $\widetilde{F}_h(N) := \frac{1}{N} \sum_{n=0}^{N-1} e(h R_{2n})$. Then for every $h \ge 1$ and $N \ge 1$,
$$\big|F_h(N; \ln 2, 4) - \widetilde{F}_h(N)\big| \le \frac{\pi h (2 + \ln(2N - 1))}{N} \xrightarrow[N\to\infty]{} 0.$$

*Proof.* For $m = 2n \ge 0$, $4^n \ln 2 - R_{2n} = \sum_{j=1}^\infty \frac{1}{(2n + j) 2^j} \in \big(0, \frac{1}{2n+1}\big)$. Using $|e(h \alpha) - e(h \beta)| \le 2\pi h |\alpha - \beta|$,
$$\big|F_h(N; \ln 2, 4) - \widetilde{F}_h(N)\big| \le \frac{2\pi h}{N} \sum_{n=0}^{N-1} \frac{1}{2n + 1} \le \frac{2\pi h}{N}\!\left(1 + \frac{1}{2}\ln(2N - 1)\right) = \frac{\pi h (2 + \ln(2N-1))}{N}. \quad \square$$

#### Corollary 1 (Sharp Conditional Criteria for $\ln 2$ in Base 4 — Conditional)
- **Digit `0` (hence even-index binary `00`) — sharpest possible 3-frequency threshold:**
  If $\limsup_{N\to\infty} \max_{1\le h\le 3} |\widetilde{F}_h(N)| < \sqrt{5} - 2 \approx 0.236068$ — or even just the single real average
  $$\limsup_{N\to\infty} \frac{1}{N}\sum_{n=0}^{N-1}\left[\varphi\cos\!\left(2\pi(R_{2n} - \tfrac{2}{3})\right) + \varphi\cos\!\left(2\pi(2 R_{2n} - \tfrac{5}{6})\right) + \cos(6\pi R_{2n})\right] < 1,$$
  then base-4 digit `0` (and digit `3` under the reflected sum) occurs in $\ln 2$ with strictly positive lower density.
- **All four base-4 digits and $D^+(\ln 2; 2) < 1$:**
  If $\limsup_{N\to\infty} \max_{1\le h\le 3} |\widetilde{F}_h(N)| < \frac{2472}{15445}$ (in particular $< \frac{4}{25} = 0.16$), then every base-4 digit `0, 1, 2, 3` occurs in $\ln 2$ with strictly positive lower density, whence $D^+(\ln 2; 4) < 1$ and $D^+(\ln 2; 2) < 1$.
- **Chris's decomposition $\ln 2 = S + R$ ($S = \alpha_{2, 3}$, Lane A2):**
  Because $F_h(N; \ln 2, 4) = \frac{1}{N}\sum_{n=0}^{N-1} e(h 4^n S) e(h 4^n R)$, proving full independence or $o(1)$ decorrelation between $S$ and $R$ is **unnecessary**: merely proving $\limsup_{N\to\infty}\max_{1\le h\le 3} |\frac{1}{N}\sum_{n=0}^{N-1} e(h 4^n S) e(h 4^n R)| < \sqrt{5} - 2$ (or $< 2472/15445$) already suffices unconditionally.

### 5.2 Direct Transfer to $\sqrt{2}, \varphi, e, \pi$ (Conditional)

| Constant | Base & Target | Transferred Sharp Criterion | Exact First Unproved Hypothesis |
|---|---|---|---|
| **$\ln 2$ (`BC-09`)** | Base 4 (`0`, all) | $\limsup \max_{1\le h\le 3}|\widetilde{F}_h(N)| < \sqrt{5}-2$ (`0`) or $< 2472/15445$ (all; conveniently $< 4/25$) | Non-trivial $O(1)$ cancellation in rational-phase sums $\widetilde{F}_h(N)$ for $R_{2n}$ (or 3-freq. partial decorrelation of $\alpha_{2,3}$ and $R$) |
| **$\sqrt{2}, \varphi$ (`BC-01, BC-04`)** | Base 3 (digit `1` only) | $\limsup_{N\to\infty}\big(3\operatorname{Re} F_1(N; x, 3) - \operatorname{Re} F_2(N; x, 3)\big) < 1$ | Bounding the single signed two-frequency Cesàro average strictly below $1$ along $\{3^n \sqrt{2}\}$ / $\{3^n \varphi\}$ (forces digit `1` alone; e.g. $x = \frac{1}{2} = 0.\overline{1}_3$ satisfies this with $f_N(0) = f_N(2) = 0$) |
| **$\sqrt{2}, \varphi$ (`BC-01, BC-04`)** | Base 3 (all `0, 1, 2`, $D^+<1$) | $\limsup_{N\to\infty}\max(|F_1(N; x, 3)|, |F_2(N; x, 3)|) < 1/4$ | Bounding both unsigned low-frequency averages strictly below $1/4$ along $\{3^n \sqrt{2}\}$ / $\{3^n \varphi\}$ |
| **$e$ (`BC-16`)** | Base 4 (`0`, all) | $\limsup \max_{1\le h\le 3}|F_h(N; e, 4)| < \sqrt{5}-2$ (`0`) or $< 2472/15445$ (all), transferable via $4^n e \equiv 4^n S_{m(n)} + \eta_n \pmod 1$ with $\frac{1}{N}\sum_{n<N} \frac{4^n}{(m(n)+1)!} \to 0$ (e.g. $m(n) = 2n$) | Controlling the $3$-frequency exponential sums of factorial prefixes $4^n S_{m(n)} \pmod 1$ |
| **$\pi$ (`BC-08`)** | Base 10 (`7`, all) | $\limsup \max_{1\le h\le 9}|F_h(N; \pi, 10)| < 22/1113$ | Non-trivial $O(1)$ cancellation in 9 low-frequency decimal exponential sums of $\pi$ |

### 5.3 Theorem 5: Unconditional Sharp Separation on a Nonnormal Stoneham-Hybrid Arithmetic Model

To demonstrate that Theorems 1–2 do genuine work strictly **outside** the scope of normality and strictly **beyond** the Phase 50 §A baseline $1/25 = 0.04$, fix Stoneham's base-4 normal constant $S = \alpha_{2, 3} = \sum_{k\ge 1} \frac{1}{3^k 2^{3^k}}$ (known unconditionally to be binary-normal by Bailey–Crandall 2002, Corollary 4.9(i), hence base-4 normal by Maxfield's power-of-base theorem; `BC-47`, external input) and a parameter $\lambda \in (0, 1)$.

#### Theorem 5 (Nonnormal Arithmetic Model Separating $1/25$, $2472/15445$, and $\sqrt{5}-2$ — Paper Proof with External Input `BC-47`)
Construct the explicit real number $\tilde{x}_\lambda \in (0, 1)$ in stages $s = 1, 2, \dots$: stage $s$ consists of $\lfloor (1 - \lambda) s \rfloor$ consecutive base-4 digits copied verbatim from the corresponding next block of $S = \alpha_{2, 3}$, followed by $\lceil \lambda s \rceil$ copies of the base-4 digit `3`. Then:
1. $\tilde{x}_\lambda$ is **strictly nonnormal** in base $4$, with exact Fourier limits $\lim_{N\to\infty} F_h(N; \tilde{x}_\lambda, 4) = \lambda$ for every $h \ge 1$ and exact asymptotic discrepancy $D_\infty(\tilde{x}_\lambda; 4) = \lambda > 0$.
2. **Strict gap over Phase 50 §A (`1/25`):** For every $\lambda \in (\frac{1}{25}, \sqrt{5} - 2)$ (an interval of width $0.196068$, nearly **$5\times$** wider than $(0, 1/25)$), **both** Weyl normality ($F_h \to 0$) and the Phase 50 §A degree-4 criterion ($\max_{1\le h\le 3}|F_h| < 1/25$) fail completely, yet **Theorem 1 fires unconditionally** from $\{F_1, F_2, F_3\}$ alone to certify $\liminf_{N\to\infty} f_N(0; \tilde{x}_\lambda, 4) > 0$.
3. **All-digit separation:** For every $\lambda \in (\frac{1}{25}, \frac{2472}{15445})$ (in particular $(\frac{1}{25}, \frac{4}{25})$), **Theorem 2 fires unconditionally** from $\{F_1, F_2, F_3\}$ alone to certify $\liminf_{N\to\infty} f_N(d; \tilde{x}_\lambda, 4) > 0$ for all four digits $d \in \{0, 1, 2, 3\}$ and $D^+(\tilde{x}_\lambda; 4) < 1$.
4. **Sharpness at the boundary:** Separately from the $\tilde{x}_\lambda$ recipe (whose $\lambda = 1$ limit would be $3^\infty$), the explicit irrational dual witness $y^* \in (0, 1)$ of Theorem 1 omits base-4 digit `0` completely ($f_N(0; y^*, 4) = 0$ for all $N$) while attaining $\lim_{N\to\infty} |F_h(N; y^*, 4)| = \sqrt{5} - 2$ for $h = 1, 2, 3$, proving that Theorem 1's boundary $\sqrt{5} - 2$ is **unimprovable**.

*Proof.* After stage $s$, the total length is exactly $s(s+1)/2$, of which $(1-\lambda)s(s+1)/2 + O(s)$ positions traverse one consecutive prefix of the base-4 normal source $S = \alpha_{2, 3}$ (which contains infinitely many non-`3` digits, so $\tilde{x}_\lambda$ does not terminate in $3^\infty$). With $j$ matching tail digits inside a block, the phase error in $e(ht)$ is at most $2\pi|h|4^{-j}$ (including comparison with $3^\infty \equiv 0$ on $\mathbb{T}$), so each block incurs $O_h(1)$ total error ($O_h(s/s^2) = O_h(1/s)$ globally). An arbitrary prefix $N$ inside stage $s$ differs from stage $s-1$ by at most $s$ indices ($O(1/s)$ error). Thus the empirical orbit measures converge weak-* to $(1 - \lambda)\mathrm{Leb} + \lambda \delta_0$, giving $\lim_{N\to\infty} F_h(N; \tilde{x}_\lambda, 4) = \lambda$ for all $h \ge 1$. Moreover, the copied subpopulation converges to uniform measure (discrepancy $\to 0$) while the `3`-subpopulation has mass $\lambda + o(1)$, yielding $\limsup_{N\to\infty} D_N(\tilde{x}_\lambda; 4) \le \lambda$; conversely, testing $[\varepsilon, 1 - \varepsilon)$ and letting $\varepsilon \downarrow 0$ yields $\liminf_{N\to\infty} D_N(\tilde{x}_\lambda; 4) \ge \lambda$, establishing $D_\infty(\tilde{x}_\lambda; 4) = \lambda$. Claims (2)–(4) follow immediately from Theorems 1, 2, and A(2). $\square$

### 5.4 Finite Diagnostic Sanity Check on $\ln 2$ Taylor Phases $R_{2n}$ (Strictly Finite Measurement Only)

> **Evidence disclaimer (per `docs/research-objectives.md` Rule 1):** The numbers below are an exact finite computation at $N = 100$ on the rational Taylor phases $R_{2n}$ only. They do **not** constitute asymptotic evidence for $\ln 2$ and do not alter any open status of `BC-09`.

In `scripts/phase50_e_discovery_transfer_neon.py`, exact rational-interval computation of $\widetilde{F}_h(100) = \frac{1}{100}\sum_{n=0}^{99} e(h R_{2n})$ gives:
- $|\widetilde{F}_1(100)| \in [99/1000, \, 991/10000] = [0.0990, \, 0.0991]$,
- $|\widetilde{F}_2(100)| \in [391/10000, \, 49/1250] = [0.0391, \, 0.0392]$,
- $|\widetilde{F}_3(100)| \in [141/2000, \, 353/5000] = [0.0705, \, 0.0706]$.

Note the diagnostic contrast: even at $N = 100$, $|\widetilde{F}_1(100)| \approx 0.099$ is still **$2.5\times$ above** Phase 50 §A's old $0.04$ threshold, whereas all three values sit below both our Theorem 2 all-digit threshold $2472/15445 > 0.16$ and our Theorem 1 exact digit-`0` threshold $\sqrt{5} - 2 \approx 0.236$.

---

## 6. Why Classical Transfer Stops Here (Structural Diagnostic)

The sharp duality theory above clarifies **both** what low-frequency Fourier methods *can* do and *where* the true arithmetic bottleneck lies:
1. **What is now resolved vs still open on the harmonic-analysis side:** For base $3$ (all digits `0, 1, 2`) and base $4$ outer digits (`0` and `3`), the exact thresholds $\frac{1}{4}$, $\sqrt{2} - 1$, and $\sqrt{5} - 2$ are completely sharp — no cleverer trigonometric polynomial or higher-order coboundary can push them higher using $\{1, \dots, b-1\}$ alone. For base-$4$ interior digits (`1` and `2`), a small unresolved gap of width $\frac{413}{2500} - \frac{2472}{15445} < 0.0052$ remains inside $[0.16005, 0.1652]$, and for base $10$ only the lower bound $22/1113$ is certified here.
2. **Why current rational-approximation methods fall short of even the $O(1)$ threshold $\sqrt{5} - 2$:** Local rational-prefix / denominator-congruence arguments (such as `BA-221` gauge obstructions for $\ln 2$ and $\pi$, or `CC-50` window–denominator barriers) only control isolated windows or local residue classes of $R_{2n}$, whereas bounding $\max_{1\le h\le 3}|\widetilde{F}_h(N)| < \sqrt{5} - 2$ requires **global average cancellation** across the entire sequence $n = 0, \dots, N-1$ simultaneously at **all** primitive frequencies $h \in \{1, \dots, b-1\}$ (by Theorem B, omitting even a single primitive frequency drops the threshold to $0$!).
3. **High-leverage Wave 2 candidate:** All three exact identities (Theorems 1, 3a, 3b) and Lemmas 1–3 are purely algebraic / finite-polynomial identities over $\mathbb{Q}$, $\mathbb{Q}(\sqrt{2})$, and $\mathbb{Q}(\sqrt{5})$ — making them prime candidates for direct **Lean 4 kernel verification** on Hail in Wave 2.

---

## 7. Exact Verification Receipt

Command executed (pure integer / `fractions.Fraction`, zero floats, zero `assert`):
```powershell
python -B scripts/phase50_e_discovery_transfer_neon.py
python -B -O scripts/phase50_e_discovery_transfer_neon.py
```
- **Script SHA-256:** `684a2f462a25a27d26f0e29e9f5abeb19c55d708ec1ff4f9b94ae4cf65d403ed`
- **Exit codes:** `0` (`-B`), `0` (`-B -O`)
- **Byte-identical stdout:** `True`
- **AST audit:** `asserts = []`, `float_literals = []`, `float_names = []`, `imports = ['fractions', 'itertools']`
- **Key certified outputs:**
  - `[PASS] Theorem 1 (b=4, d=0,3; S={1,2,3}): exact tau* = (-2 + (1)*sqrt(5)) (elem deg-3 tau = 1/6, M_{4,0} < 31/5)`
  - `[PASS] Theorem 2 (b=4, d=1,2; S={1,2,3}): De Bruijn G_{4,1,5} (|V|=81, |E|=243) certifies tau >= 2472/15445 > 4/25; 5-orbit dual certifies tau* <= 413/2500`
  - `[PASS] Theorem 3a (b=3, d=1; S={1,2}): exact tau* = 1/4 (R_12 max Bernstein on [-1/2,1] = -437/4400 < 0; M_{3,1} <= 5085417371/350945280 < 15; ||Q_{3,1}||_inf <= 209/20)`
  - `[PASS] Theorem 3b (b=3, d=0,2; S={1,2}): exact tau* = (-1 + (1)*sqrt(2)) (1-term cubic identity + 3-orbit dual in Q(sqrt(2)))`
  - `[PASS] Theorem 4 (b=10, all d=0..9; S={1..9}): cos(pi/10) < 9511/10000; max Bernstein P_10 < 0; tau_all* >= 22/1113 > 1976/100000`
  - `[PASS] Theorem B (Nonempty proper-subset barriers): exact zero-threshold witnesses verified for K_{3,1} (S={1},{2}), K_{3,0} (S={1},{2}), K_{4,0} (period<=2: S={1,2},{1,3},{2,3}), and K_{4,1} (period<=4: S={1,2} [032; period<=2 min Re m1+Im m2 >= 1368919297/10000000000], S={2,3} [02,23], S={1,3} [5-orbit Cramer det > 6781419/20000000 > 0])`
