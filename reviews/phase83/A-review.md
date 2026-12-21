# Phase 83 · Wave 2 · Independent Adversarial Review of Package A

*Reviewed commit `755676e583bed5b22c30b77e54f89aea9c73ea2e` (tree `dc1a46ade74613e008d17f31ff5e02905c4508b9`), verified via `git rev-parse HEAD 'HEAD^{tree}'` before any edit. Exclusive write scope: `reviews/phase83/A-review.md` only. No child agents, no `git push`. **Cross-model review is not independent human peer review.** Finite checks verify finite instances only. No benchmark status changes. Nothing here bears on the normality of ln 2 or any named benchmark constant.*

Reviewed target: [notes/phase83/Fields/README.md](../../notes/phase83/Fields/README.md) · [checker.py](../../notes/phase83/Fields/checker.py) · [expected_output.txt](../../notes/phase83/Fields/expected_output.txt)  
Cross-checked against: [reviews/phase83/A-independent.md](A-independent.md) · [notes/phase83/Priority/README.md](../../notes/phase83/Priority/README.md) · [NormalityChecker/Phase83FieldReduction.lean](../../NormalityChecker/Phase83FieldReduction.lean) · [docs/phase83-dispatch.md](../../docs/phase83-dispatch.md) · [docs/phase83-fields.md](../../docs/phase83-fields.md)

## 0. Executive Verdict and Claim Table

**Overall editorial decision:** **ADMIT A1(a)–(e) and A2(a)–(d) (Paper proof, modulo LS-30 and LS-31) with minor text repairs; REVISE A3 (§4) before admitting to G.**

No mathematical falsity or fatal gap was found in the deductions of A1(a)–(e) or A2(a)–(d) from the registered Phase 82 results LS-30 and LS-31. Every theorem, including the incomparability claim $W_0 \in K_1 \setminus R_0$ and the polylogarithmic covering bound in Lemma 4.1, survives adversarial reconstruction. The earliest issues are:

1. **A3 (§4.1–4.3, priority & title — REVISE):** Wave 1 missed Gerald Kuba's explicit uncountable normal-irrational subfield (*Evasive field extensions*, arXiv:2612.24541v1, §6 Theorem 3 & Corollary 2) and left the Mycielski (1967) measure route and its dimension-zero thinning unverified; both are now established in [Priority/README.md](../../notes/phase83/Priority/README.md) and [A-independent.md](A-independent.md).
2. **A2(d) (§3.3, line 226 — ACCEPT WITH MINOR REVISIONS):** The general rank-raising claim for $W_0 \in K_1 \setminus R_0$ over arbitrary finite subsets of $\mathcal{P}_\omega$ cites only the finite check `(B.4)` ($d = 4$) instead of giving the 3-line general proof for all $d \ge 0$.
3. **A1(d) (§2.4, lines 16, 108, 122, 143 — ACCEPT WITH MINOR REVISIONS):** Three precision slips: $\bar w_r = \max_{t \le r}\min(w_t, 3^t) \le w_r$ (equality fails on early oversized shells where $w_r > 3^r$); $\mathcal{X}_{1,1}$ has coefficients in $\{-1,0,1\}$ rather than $\{0,1\}$; and interval traces with box dimension $1$ must specify **bounded** intervals with interior.

| Claim | Locator in `Fields/README.md` | Verdict | Earliest faulty step / required revision | Strongest valid version |
|---|---|---|---|---|
| **A1(a)** | §2.1 (lines 52–69), §0 (line 13) | **ACCEPT** | None (note: $K_0 \cap F = \mathbb{Q}$ is proved in §2.2; make the 1-line coefficient-ratio step $F \cap \mathbb{Q}(T) = \mathbb{Q}$ explicit). | As stated (Paper proof from LS-30(4),(6)). |
| **A1(b)** | §2.2 (lines 70–82), §0 (line 14) | **ACCEPT** | None (same 1-line $F \cap \mathbb{Q}(T) = \mathbb{Q}$ polish in line 75). | As stated, including $C_0$-translates and exclusion of simple normality (Paper proof from LS-30, LS-31(4)). |
| **A1(c)** | §2.3 (lines 83–101), §0 (line 15) | **ACCEPT** | None (empty tuple $m=0$ vacuous; statement covers all $m \ge 1$). | As stated (Paper proof + External input: Kuipers–Niederreiter Ch. 1 §6 Thm 6.2). |
| **A1(d)** | §2.4 (lines 102–144), §0 (line 16) | **ACCEPT WITH MINOR REVISIONS** | Line 108: $\bar w_r = w_r$ fails on early shells with $w_r > 3^r$ (write $\bar w_r = \min(w_r, 3^r) \le w_r$). Line 122: $\mathcal{X}_{1,1}$ is $\{-1,0,1\}$-valued, not binary. Lines 16 & 143: specify **bounded** interval $I$ with interior. | As stated, deterministically for every outcome whenever $w_r$ is nondecreasing with $w_r = o(3^r)$ (or non-monotone with $\bar w_r = o(3^r)$). |
| **A1(e)** | §2.5 (lines 145–156), §0 (line 17) | **ACCEPT** | None. Upgrade note: irrationality of $\ln 2$ is now **kernel-verified** in `Phase83FieldReduction.log_two_irrational`, so Lindemann is no longer required as an external input for $\ell \notin K_0$. | As stated (Paper proof + kernel-verified `log_two_irrational`; computable partition over $\mathbb{Q}(\ell)$ stays Open). |
| **A2(a)** | §3.1 (lines 157–187), §0 (line 18) | **ACCEPT** | None (polish: note in Lemma 3.1 that $s$ is the common denominator of the finite matrix $B_0$, giving a single denominator for all infinitely many $u_i$). | As stated (Paper proof from LS-30(4), LS-31(4); deterministic dimension $0$). |
| **A2(b)** | §3.2 (lines 188–207, 210), §0 (line 19) | **ACCEPT** | None (minor polish in Cor. 4, line 207: specify nonempty proper $S$ for the exhaustive pair $(W_S, W_{\mathbb{N}\setminus S})$). | As stated (Paper proof + External input: multidimensional Weyl criterion). |
| **A2(c)** | §3.2 Cor. 5 (line 208), §0 (line 20) | **ACCEPT** | None. Cross-check note: RHS is Open for $F = \mathbb{Q}(\ell)$ (includes BC-09), and **provably false** for $F = F_c$ via Becher–Slaman ([A-independent.md](A-independent.md), line 62). | As stated, explicitly keeping the RHS Open for $F = \mathbb{Q}(\ell)$ and noting unconditional failure for $F \supseteq \{\text{computable reals}\}$. |
| **A2(d)** | §3.3 (lines 212–227), §0 (line 21) | **ACCEPT WITH MINOR REVISIONS** | Line 226 cites only finite check `(B.4)` for "$W_0$ raises the difference rank to $d+1$" instead of giving the general proof for all $d \ge 0$ distinct paths. | As stated, with the 3-line general proof of $W_0 \in K_1 \setminus R_0$ inserted (verified in §2.4 below). |
| **A3** | §4 (lines 228–264), §0 (line 22) | **REVISE** | §4.1–4.3 missed Kuba (arXiv:2612.24541v1, Cor. 2) and left Mycielski (1967) / HJS Thm 2.13 + thinning unverified; §4.2 title suggestions lead with the field headline rather than the fixed-series rational-image theorem. | Cite Kuba Cor. 2 and HJS Thm 2.13 (ambient existence + $\dim_H = \dim_P = 0$ as formal corollary not stated), adopt G2's title *Absolutely normal rational functions of logarithm subsums*, present A1 as a boxed corollary, and keep fixed-series priority Open pending human MathSciNet/zbMATH search. |
| **Checker & Hail replay** | §6 (lines 279–302) | **ACCEPT** | None (note: in §E, `primitive(h)` per RREF vector does not guarantee saturation in general, so the explicit `gcd_maximal_minors(B) == 1` check is doing real work and passes on all fixtures). | 39 exact integer/`Fraction` checks, zero floats, zero asserts, independently replayed byte-for-byte on Hail (§5). |

---

## 1. Adversarial Audit of A1(a)–(e) (`K_0 = Q(P)`)

### 1.1 Setting, single event, and quantifier order (§1)

- **Law compatibility:** LS-30 Theorem 5.1 requires nondecreasing $w_r \to \infty$ with $w_r^2 = o(3^r)$. Under schedule (S), $K_r \to \infty$ is nondecreasing with $K_r \le r/4$ eventually, so $w_r = \max(1, \lfloor K_r/3 \rfloor) = \lfloor K_r/3 \rfloor \le r/12$ eventually, giving $w_r^2 = O(r^2) = o(3^r)$. Both $\Omega_A(F)$ (LS-30) and $\Omega_B(F, C)$ (LS-31) are probability-one events of the **exact same** LS-29 block-permutation law for one fixed width sequence $(w_r)$, one fixed countable field $F \ni \ell$, and one fixed nonempty compact upper-box-zero set $C$ ($C_0 = C \cup \{0\}$). Intersecting them into $\Omega_F = \Omega_A(F) \cap \Omega_B(F, C)$ is valid and matches [reviews/phase82/ABC-combined-review.md §1.4](../phase82/ABC-combined-review.md). (In fact LS-31(2) already recovers algebraic independence in affine coordinates on $\Omega_B(F, C)$ alone by degree descent.)
- **Quantifier order:** $F, C \to \text{schedule (S)} \to \text{law} \to \omega \in \Omega_F$, and only **after** $\omega$ is drawn are paths, bounded patterns, rational functions, tuples, and integer rows selected. No uncountable intersection is taken.
- **Prefix-path convention:** Including the empty prefix `""` (label $0$) matches [notes/phase82/Independence/checker.py §J](../../notes/phase82/Independence/checker.py). Because every class $D_i$ is nonempty for every outcome (Phase 81 Thm 2.1(2)) and binary subsums are injective by LS-30 Lemma 2.1, $\Phi : \{0, 1\}^{\mathbb{N}} \to \mathcal{P}_\omega$ is a continuous injection on a compact space, hence a homeomorphism onto the perfect compact set $\mathcal{P}_\omega$, deterministically for **every** outcome.

### 1.2 A1(a) — Finite path representation, explicit witnesses, denominators (§2.1)

- **Finite distinct generators:** Every $x \in K_0 = \mathbb{Q}(\mathcal{P}_\omega)$ lies in $\mathbb{Q}(g_1, \dots, g_d)$ for finitely many distinct $g_j = \Phi(x_j) \in \mathcal{P}_\omega$ (constants in $\mathbb{Q}$ can be written with $d = 1$ as $q/1$ since $\mathcal{P}_\omega \ne \emptyset$, or with $d = 0$ as in Lean's `finite_fraction`). Merging repeated generators in a valid expression $P(g)/Q(g)$ with $Q(g) \ne 0$ substitutes $T_j \leftarrow T_i$ and keeps $Q_{\mathrm{sub}}(g_{\mathrm{distinct}}) = Q(g) \ne 0$, so $Q_{\mathrm{sub}}$ remains a nonzero polynomial. (Invalid expressions such as $(u^2 - v^2)/(u - v)$ at $u = v$ have $Q(g) = 0$ and never represent field elements in the first place, matching [A-independent.md](A-independent.md), line 37.)
- **Explicit $d + 1$ witness labels:** For $d \ge 1$ distinct infinite paths $x_1, \dots, x_d$, choosing the least $n$ with $x_1|_n, \dots, x_d|_n$ pairwise distinct and $2^n > d$ (which always exists and forces $n \ge 1$) produces a spare length-$n$ string $\tau \notin \{x_1|_n, \dots, x_d|_n\}$. At the $d + 1$ distinct labels $\operatorname{lab}(x_1|_n), \dots, \operatorname{lab}(x_d|_n), \operatorname{lab}(\tau)$, the columns are $e_1, \dots, e_d$ and $0$. Since $V = \operatorname{span}_{\mathbb{Q}}\{v_i - v_0\} = \operatorname{span}_{\mathbb{Q}}\{v_i - v_k\}$, the differences $e_j - 0 = e_j$ give $V = \mathbb{Q}^d$ and $A = \ell v_0 + \mathbb{R}^d = \mathbb{R}^d$. The root column $v_0 = (1, \dots, 1)$ is harmless.
- **Simultaneous relation theorem & denominators:** Applying LS-30(4) on $\Omega_A(F)$ to this single post-selected $d$-tuple of binary patterns yields $\operatorname{trdeg}_F F(\Phi(x_1), \dots, \Phi(x_d)) = d$. Therefore evaluation $F[T_1, \dots, T_d] \to \mathbb{R}$ is injective: every nonzero polynomial denominator $Q \in F[T]$ evaluates to a nonzero real, evaluation extends to an $F$-isomorphism $F(T_1, \dots, T_d) \cong F(\Phi(x_1), \dots, \Phi(x_d))$, and removable poles such as $(T_1^2 - T_1 T_2)/(T_1 - T_2)$ at distinct paths evaluate cleanly because $T_1 - T_2 \ne 0$.
- **Transcendence degree:** Since every finite subset of $\mathcal{P}_\omega$ is algebraically independent over $F \supseteq \mathbb{Q}$ and $|\mathcal{P}_\omega| = 2^{\aleph_0}$, $\mathcal{P}_\omega$ is a transcendence basis of $K_0/\mathbb{Q}$ and $F(\mathcal{P}_\omega)/F$, giving $\operatorname{trdeg}_{\mathbb{Q}} K_0 = \operatorname{trdeg}_F F(\mathcal{P}_\omega) = 2^{\aleph_0}$.

**Verdict for A1(a): ACCEPT.**

### 1.3 A1(b) — Scalar equivalences and simple-normality control (§2.2)

- **Constant vs. nonconstant:** Write $x = f(y)$ with $f = P/Q \in \mathbb{Q}(T_1, \dots, T_d)$, $Q \ne 0$.
  - If $f \in \mathbb{Q}$ is constant (zero is $P = 0$), then $x \in \mathbb{Q}$, which is algebraic over $\mathbb{Q}$ and normal in no integer base (finite orbit $\{b^n p/q \bmod 1\}$ of size at most $q$).
  - If $f \notin \mathbb{Q}$, check first that $f \notin F$ inside $F(T)$: if $P = c Q$ in $F[T]$ for some $c \in F$, comparing any multi-index $\alpha$ with $q_\alpha \ne 0$ gives $c = p_\alpha / q_\alpha \in \mathbb{Q}$, contradicting $f \notin \mathbb{Q}$. (Line 75 assumes this micro-step implicitly; making it explicit aligns §2.2 directly with `Phase83FieldReduction.ground_field_descent`.) Since $F$ is algebraically closed in $F(T_1, \dots, T_d)$ and evaluation $F(T) \cong F(y)$ is an $F$-isomorphism, $x = f(y)$ is transcendental over $F$ (hence over $\mathbb{Q}$ and outside $F$).
  - For normality: since $A = \mathbb{R}^d$, $Q \ne 0 \implies Q|_A \not\equiv 0$ and $f \notin F \implies f|_A$ is nonconstant. LS-31(4) gives $y_0 + x$ absolutely normal for every $y_0 \in C_0$ (including $y_0 = 0$).
- **Equivalence & ground intersection:** The cycle $x \notin \mathbb{Q} \Rightarrow f$ nonconstant $\Rightarrow$ ($x$ transcendental over $F$ and $y_0 + x$ absolutely normal for all $y_0 \in C_0$) $\Rightarrow$ ($x$ transcendental over $\mathbb{Q}$, or normal in one base) $\Rightarrow x \notin \mathbb{Q}$ closes cleanly, and forces $K_0 \cap F = \mathbb{Q}$.
- **Simple normality control:** $1234567890/9999999999 = 0.\overline{1234567890} \in \mathbb{Q} \subset K_0$ is simply normal in base $10$ (every digit occurs once per period of length $10$), yet the 2-digit block `11` never appears (only $10$ of $100$ digit pairs occur). Thus simple normality is strictly weaker and properly excluded from A1(b).

**Verdict for A1(b): ACCEPT.**

### 1.4 A1(c) — Joint normality in $K_0$ (§2.3)

- Placing $x_1, \dots, x_m \in K_0$ ($m \ge 1$) over the finite union of their distinct paths gives $x_j = f_j(y)$ and $h \cdot x = g_h(y) \in K_0$ for every $h \in \mathbb{Z}^m$ (denominator $\prod Q_j \ne 0$).
- **Clearing denominators:** A nontrivial relation $q_0 + \sum_{j=1}^m q_j x_j = 0$ over $\mathbb{Q}$ cannot have $q_1 = \dots = q_m = 0$ (else $q_0 = 0$); multiplying by $s = \operatorname{lcm}(\operatorname{den}(q_0), \dots, \operatorname{den}(q_m))$ gives $0 \ne h \in \mathbb{Z}^m$ with $h \cdot x = p \in \mathbb{Z}$, so $e(b^n h \cdot x) = e(b^n p) = 1$ for all $n$ and all bases $b \ge 2$, refuting joint normality in every base.
- **Converse:** If $1, x_1, \dots, x_m$ are $\mathbb{Q}$-linearly independent, then $h \cdot x \in K_0 \setminus \mathbb{Q}$ for every $0 \ne h \in \mathbb{Z}^m$, so $h \cdot x$ is absolutely normal by A1(b), hence $\frac{1}{M}\sum_{n < M} e(b^n h \cdot x) \to 0$ for every base $b \ge 2$. By the multidimensional Weyl criterion (Kuipers & Niederreiter, *Uniform Distribution of Sequences*, 1974, Ch. 1 §6, Theorem 6.2, Eq. (6.2), p. 48), $(b^n x)_{n \ge 0}$ is uniformly distributed modulo $1$ in $[0, 1)^m$ for every base $b \ge 2$.
- All six controls in checker §E.1 (repeated coordinate, rational translate, proportional pair, affine relation vs. $(y_1, y_1^2)$ and $(y_1, y_2, y_1 y_2)$) are exact.

**Verdict for A1(c): ACCEPT.**

### 1.5 A1(d) — Dimension audit (§2.4)

Every mathematical conclusion of §2.4 is **true** and **deterministic** (holds for every outcome of the law, using no independence event):

1. **Lemma 4.1 (covering & polylogarithmic bound):**
   - *Compactness:* $([-H, H]^d \cap \mathbb{Z}^d)^{\mathbb{N}}$ is compact by Tychonoff; agreement below label $n$ bounds $\|X - X'\|_\infty \le 2H \sum_{i \ge n} W_i \to 0$, so the summation map is continuous and $\mathcal{X}_{d,H}$ is compact.
   - *Active labels (minor precision slip #1):* Line 108 writes "Every label occurring below $3N$ is below $\bar w_r = \max_{t \le r} \min(w_t, 3^t) = w_r$." Under (S), early shells may have $w_t > 3^t$ (as in Phase 81 Thm 2.1(2), e.g. $w_1 = 4 > 3^1$), on which $\bar w_r = \min(w_r, 3^r) < w_r$. The correct statement is $\bar w_r = \max_{t \le r} \min(w_t, 3^t) = \min(w_r, 3^r) \le w_r$ for nondecreasing $w_r$ (with equality once $w_r \le 3^r$), and $\bar w_r = \max_{t \le r} \min(w_t, 3^t)$ if non-monotone widths are allowed (requiring $\bar w_r = o(3^r)$). Because $\bar w_r \le w_r$ holds for every $r \ge 1$, the truncation count bound $(2H+1)^{d \bar w_r} \le (2H+1)^{d w_r}$ remains valid for all $r \ge 1$.
   - *Tail and cube side:* From $a_{m+2}/a_m = m/(9(m+2)) < 1/9$, $\sum_{m \ge 3^{r+1}} a_m \le \frac{9}{8} a_{3^{r+1}}$, so $\|X - T\|_\infty \le \frac{9}{8} H a_{3^{r+1}}$ and $\mathcal{X}_{d,H}$ is covered by at most $(2H+1)^{d w_r}$ cubes of $\ell_\infty$-side $\delta_r = 2 \cdot \frac{9}{8} H a_{3^{r+1}} = \frac{9H}{2 \cdot 3^{r+1} \cdot 3^{3^{r+1}}}$.
   - *Scale interpolation:* For $r \ge 2$, $2 \cdot 3^r \ge 18 > 9$, so $1/\delta_{r-1} = \frac{2 \cdot 3^r \cdot 3^{3^r}}{9H} > \frac{3^{3^r}}{H}$ (note: at $r = 1$, $2 \cdot 3^1 = 6 < 9$, so $r \ge 2$ is needed and holds for small $\delta$; checker H.4 checks $r = 2, 3, 4$). For $\delta \in [\delta_r, \delta_{r-1})$, $N_\delta(\mathcal{X}_{d,H}) \le (2H+1)^{d w_r}$ and $\log(1/\delta) > 3^r \log 3 - \log H$, giving $\frac{\log N_\delta}{\log(1/\delta)} \le \frac{d w_r \log(2H+1)}{3^r \log 3 - \log H} \to 0$ whenever $w_r = o(3^r)$.
   - *Verification of the polylogarithmic bound (line 106):* Under (S), eventually $w_r \le r/12$, and since $\log 3 > 1$, for all sufficiently large $r$ we have $3^r < 3^r \log 3 - \log H < \log(1/\delta)$ across $[\delta_r, \delta_{r-1})$. Hence
     $$N_\delta(\mathcal{X}_{d,H}) \le (2H+1)^{d r / 12} = (3^r)^{d \log_3(2H+1)/12} \le (\log(1/\delta))^{d \log_3(2H+1)/12},$$
     confirming line 106 (with $c = 1$ for sufficiently small $\delta$, or $c = (2H+1)^d$ using $w_r \le 1 + r/12$; and likewise in Euclidean metric since $\sqrt{d}$ is absorbed into $\log(\sqrt{d} H)$).
   - *Finite products (minor precision slip #2):* Line 122 calls $\mathcal{X}_{1,1}$ "the binary set $\mathcal{X}_{1,1}$." By Lemma 4.1, $\mathcal{X}_{1,1}$ has coefficients in $\{-1, 0, 1\}$, not $\{0, 1\}$. The containment $\mathcal{P}_\omega^d \subseteq \mathcal{X}_{1,1}^d = \mathcal{X}_{d,1}$ is nevertheless exact, so $\overline{\dim}_B(\mathcal{P}_\omega^d) = 0$ holds.
2. **Lemma 4.2 (Lipschitz off poles):** The exact identity
   $$\frac{P(X)}{Q(X)} - \frac{P(X')}{Q(X')} = \frac{(P(X) - P(X')) Q(X') - P(X')(Q(X) - Q(X'))}{Q(X) Q(X')}$$
   applies the mean value theorem only to the polynomials $P, Q$ on the convex cube $B \supseteq \mathcal{X}_{d,H}$, so the segment $[X, X']$ may freely cross $\{Q = 0\}$ (including opposite signs of $Q(X)$ and $Q(X')$). The constant $\rho^{-2}(L_P M_Q + M_P L_Q)$ is valid (note: [A-independent.md](A-independent.md) line 74 gets the slightly sharper $\rho^{-1} L_P + \rho^{-2} M_P L_Q$ by canceling $|Q(X')|$ in the first term). Hence $\overline{\dim}_B(f(G)) \le \overline{\dim}_B(G) = 0$ on every compact piece $G = \{y \in \mathcal{P}_\omega^d : |Q(y)| \ge \rho\}$.
3. **Countable union, Hausdorff & packing dimensions, category & measure:** The countable union over $d \ge 1$, $P, Q \in \mathbb{Q}[T_1, \dots, T_d]$ (with $Q = 0$ contributing $\emptyset$), and $\rho \in \mathbb{Q}_{>0}$ equals $K_0$ for every outcome. Each compact piece has $\dim_H = \overline{\dim}_B = 0$, empty interior, and Lebesgue measure $0$, so $K_0$ is a meager Lebesgue-null $F_\sigma$ set with $\dim_H K_0 = 0$ and modified upper box dimension $\overline{\dim}_{MB} K_0 = 0$, hence $\dim_P K_0 = 0$ (by Falconer, *Fractal Geometry*, 3rd ed., Prop. 3.8, or directly without an external citation via the dyadic packing-premeasure calculation in [A-independent.md](A-independent.md), line 77).
4. **Interval-trace countercheck (minor precision slip #3):** Lines 16 and 143 write "an interval with interior" without stating **bounded**. Because box dimension is defined only for bounded sets (as line 143 itself notes for $K_0$), both lines should read "**bounded** interval with interior" (matching [docs/phase83-fields.md](../../docs/phase83-fields.md) line 32 and [A-independent.md](A-independent.md) line 15). On every nondegenerate bounded interval $I$, $\overline{K_0 \cap I} = \overline{I}$ gives $\underline{\dim}_B(K_0 \cap I) = \overline{\dim}_B(K_0 \cap I) = 1$.

**Verdict for A1(d): ACCEPT WITH MINOR REVISIONS** (fix the three wording/precision slips above).

### 1.6 A1(e) — Exclusion of $\ln 2$ and computability (§2.5)

- **$\ell \notin K_0$:** Follows from $K_0 \cap F = \mathbb{Q}$, $\ell \in F$, and $\ell \notin \mathbb{Q}$. Note that `NormalityChecker.Phase83FieldReduction.log_two_irrational` now **kernel-verifies** `Irrational (Real.log 2)` directly by an elementary integral recurrence, so Lindemann (1882) is no longer needed as an external input for A1(e)! Also $\sqrt{2} \notin K_0$ for every $F$ by A1(b).
- **Complementary unions:** Adding one complement $W_{\mathbb{N} \setminus S_x}$ puts $\ell = \Phi(x) + W_{\mathbb{N} \setminus S_x}$ into the field; for that pair, columns are $(1,0)$ and $(0,1)$ with no spare $0$, so $A = \{x_1 + x_2 = \ell\}$ and $T_1 + T_2$ is constant on $A$. Thus A1(b) for such an enlarged field would assert absolute normality of $\ln 2$ (BC-09, Open).
- **Computability variant:** $F_c$ (generated by $\ell$ and all computable reals) is countable. On $\Omega_{F_c}$, $K_0 \cap F_c = \mathbb{Q}$, so no irrational element of $K_0$ is computable. Moreover, if a labeling $\lambda : \mathcal{O} \to \mathbb{N}$ were computable, then since $S_{0^\infty} = \{2^n - 1 : n \ge 0\}$ is decidable and the tail after $M$ is explicitly bounded by $\frac{9}{8} a_{M+2}$, $\Phi(0^\infty) \in K_0$ would be computable; on $\Omega_{F_c}$ it is also irrational (transcendental over $F_c$), a contradiction. Thus **every** partition in $\Omega_{F_c}$ is deterministically noncomputable, while existence of a computable partition in $\Omega_{\mathbb{Q}(\ell)}$ remains **Open**.

**Verdict for A1(e): ACCEPT.**

---

## 2. Adversarial Audit of A2(a)–(d) (`K_1` over `F`)

### 2.1 A2(a) — Rational left inverse, Theorem 2, and dimension of $K_1$ (§3.1)

- **Lemma 3.1 (rational left inverse):** For any $d$-tuple of bounded integer patterns with $k = \dim_{\mathbb{Q}} V$:
  - If $k = 0$, $v_i = v_0$ for all $i$, so $X = \ell v_0 \in F^d$, $A = \{\ell v_0\}$, and every valid rational function evaluates in $F$.
  - If $k \ge 1$, choosing $k$ basis differences $v_{j_s} - v_0$ as columns of $U \in \mathbb{Z}^{d \times k}$ and inverting a nonsingular $k \times k$ row minor $U_R$ produces $B_0 \in \mathbb{Q}^{k \times d}$ with $B_0 U = I_k$ and $U u_i = v_i - v_0$ for every $i \ge 0$, where $u_i = B_0(v_i - v_0)$. Because $B_0$ is a single finite rational matrix, the least common denominator $s$ of the entries of $B_0$ gives a **single** integer $s \ge 1$ such that $s u_i = (s B_0)(v_i - v_0) \in \mathbb{Z}^k$ is integral and uniformly bounded for all $i \ge 0$ (good to state this one-line justification explicitly in Lemma 3.1). Then $X = \ell v_0 + Ut$, $s u_0 = 0$, $s u_{j_r} = s e_r$, so $st$ has difference span $\mathbb{Q}^k$, hence $t$ is algebraically independent over $F$ by LS-30(4) (or LS-31(2)).
- **Theorem 2:** For $x = P(X)/Q(X) \in K_1$ with $Q(X) \ne 0$, setting $g(T) = f(\ell v_0 + UT) = \tilde P(T)/\tilde Q(T) \in F(T_1, \dots, T_k)$ gives $\tilde Q(t) = Q(X) \ne 0$, so $\tilde Q \ne 0$ (equivalently $Q|_A \not\equiv 0$).
  - If $g \in F$ (equivalently $f$ is constant on $A \setminus \{Q=0\}$), then $x = g \in F$.
  - If $g \notin F$, then $x = g(t)$ is transcendental over $F$ (by $F(T) \cong F(t)$ and algebraic closedness of $F$ in $F(T)$), and $f|_A$ is nonconstant with $Q|_A \not\equiv 0$, so LS-31(4) gives $y_0 + x$ absolutely normal for every $y_0 \in C_0$.
- **Transcendence degree & dimension:** $\mathcal{P}_\omega \subseteq K_1 \subseteq \mathbb{R}$ gives $\operatorname{trdeg}_F K_1 = 2^{\aleph_0}$. Because $F$ is countable, stratifying by the coefficient bound $H \ge 1$ as the **outer** index expresses $K_1$ as a countable union of Lipschitz images (Lemma 4.2) of compact sets $\{X \in \mathcal{X}_{d,H} : |Q(X)| \ge \rho\}$ of upper box dimension $0$ (Lemma 4.1). Hence $\dim_H K_1 = \dim_P K_1 = 0$ deterministically for every outcome (with the same bounded-interval-trace box-dimension-$1$ countercheck).
- All four controls in §D.1–D.4 (especially $(x_1^2 - x_2^2)/(x_1 - x_2) = \ell$ on the exhaustive pair: formally nonconstant, denominator nonzero on $A$, yet constant on $A$) work as claimed.

**Verdict for A2(a): ACCEPT.**

### 2.2 A2(b) — Return lattice $\Lambda$ and Theorem 3 (§3.2)

- Placing $x_1, \dots, x_m \in K_1$ over one concatenated pattern tuple $X$ and reducing via Lemma 3.1 writes $x_j = g_j(t)$ with $g_j \in F(T_1, \dots, T_k)$.
- By Theorem 2 applied to $h \cdot x = (\sum_j h_j g_j)(t)$, $\Lambda = \{h \in \mathbb{Z}^m : h \cdot x \in F\} = \{h \in \mathbb{Z}^m : \sum_j h_j g_j \in F\}$.
- $\Lambda$ is a subgroup of $\mathbb{Z}^m$ and is **saturated**: if $N h \in \Lambda$ ($N \in \mathbb{Z} \setminus \{0\}$), then $h \cdot x = N^{-1}(Nh \cdot x) \in F$, so $h \in \Lambda$. Hence $\Lambda$ has a $\mathbb{Z}$-basis $\lambda_1, \dots, \lambda_s$ ($0 \le s \le m$) extending to a basis of $\mathbb{Z}^m$, and $k \mapsto \sum_{i=1}^s k_i \lambda_i$ is a **bijection** $\mathbb{Z}^s \setminus \{0\} \leftrightarrow \Lambda \setminus \{0\}$.
- **Theorem 3:** For $h \notin \Lambda$, $h \cdot x \in K_1 \setminus F$ is absolutely normal by Theorem 2, so its base-$b$ Weyl mean vanishes automatically. For $h = \sum k_i \lambda_i \in \Lambda \setminus \{0\}$, $h \cdot x = k \cdot \gamma$ where $\gamma_i = \lambda_i \cdot x \in F$. By the multidimensional Weyl criterion, joint base-$b$ normality of $(x_1, \dots, x_m)$ is equivalent to joint base-$b$ normality of $(\gamma_1, \dots, \gamma_s)$ (vacuously true if $s = 0$).
- This agrees identically with [A-independent.md](A-independent.md) line 60 (testing every $h \in \Lambda \setminus \{0\}$ for base-$b$ scalar normality, not merely marginal normality of a basis).
- **Minor polish:** In Corollary 4 (line 207), specify that $S$ is **nonempty and proper** for the exhaustive pair $(W_S, W_{\mathbb{N} \setminus S})$ (otherwise $W_S \in \{0, \ell\} \subset F$ and $\Lambda = \mathbb{Z}^2$).

**Verdict for A2(b): ACCEPT.**

### 2.3 A2(c) — Equivalence for $K_1$ and Becher–Slaman counterexample (§3.2 Cor. 5)

- **($\Leftarrow$):** If $1, x_1, \dots, x_m$ are $\mathbb{Q}$-linearly independent, then $1, \gamma_1, \dots, \gamma_s$ are $\mathbb{Q}$-linearly independent (since $\lambda_1, \dots, \lambda_s$ are $\mathbb{Q}$-linearly independent, $q_0 + \sum q_i \gamma_i = 0$ pulls back to $q_0 + (\sum q_i \lambda_i) \cdot x = 0$, forcing $q_0 = q_i = 0$). So the RHS hypothesis gives joint base-$b$ normality of $\gamma$, hence of $x$ by Theorem 3. Conversely, $\mathbb{Q}$-linear dependence of $1, x$ always destroys joint normality in base $b$ by clearing denominators.
- **($\Rightarrow$):** Not only does $(\gamma_1, \dots, \gamma_s) \in F^s \subseteq K_1^s$ directly yield the implication for all tuples of $K_1$, the tuple $(z_1, \gamma_1 - z_1, \dots, z_s, \gamma_s - z_s)$ with $z_i = W_{i-1}$ proves the stronger fact that the $K_0$ equivalence fails even on tuples in $(K_1 \setminus F)^{2s}$ whose every coordinate is individually transcendental over $F$ and absolutely normal: algebraic independence of $(z_1, \dots, z_s)$ over $F$ forces $\Lambda = \operatorname{span}_{\mathbb{Z}}\{e_{2i-1} + e_{2i}\}$, returning $\gamma$, and preserves $\mathbb{Q}$-linear independence with $1$.
- **Right-hand side status & reconciliation with [A-independent.md](A-independent.md):**
  - For $F = \mathbb{Q}(\ell)$, the RHS includes normality of $\ell$ in base $b$ (BC-09) and is properly kept **Open**.
  - For $F$ containing all computable reals (e.g., $F = F_c$), [A-independent.md](A-independent.md) (line 62) supplies an **unconditional counterexample**: by Becher & Slaman (*On the Normality of Numbers in Different Bases*, arXiv:1311.0333v1, Theorem 2 and §4.2, External input), there is a computable $\xi \in F_c$ normal in base $2$ and nonnormal in base $3$. For $u \in \mathcal{P}_\omega$, the pair $(u, u + \xi) \in (K_1 \setminus F_c)^2$ has $1, u, u + \xi$ linearly independent over $\mathbb{Q}$ and $\Lambda = \mathbb{Z}(1, -1)$ returning $-\xi$, so it is jointly normal in base $2$ and **not** jointly normal in base $3$. This unconditionally refutes both the $K_0$ equivalence and base-independence for $K_1$ at $F = F_c$.

**Verdict for A2(c): ACCEPT.**

### 2.4 A2(d) — Strictness and incomparability of $K_1$ and $R_0$ (§3.3)

We specifically audited every claim in §3.3, in particular **$W_0 \in K_1 \setminus R_0$** and **$\sqrt{z} \in R_0 \setminus K_1$**:

1. **$K_0 \subsetneq F(\mathcal{P}_\omega)$:** Holds because $\ell \in F \subseteq F(\mathcal{P}_\omega)$ by the standing hypothesis $\ell \in F$, while $\ell \notin K_0$ by A1(e).
2. **Adversarial verification of $W_0 \in K_1 \setminus R_0$ (TRUE, but proof in line 226 is incomplete):**
   - Clearly $W_0 \in K_1$ (pattern $c_0 = 1$, $c_i = 0$ for $i \ge 1$).
   - Suppose for contradiction that $W_0 \in R_0$, the relative real algebraic closure of $F(\mathcal{P}_\omega)$ in $\mathbb{R}$. Then $W_0$ satisfies a nonzero polynomial equation over $F(\mathcal{P}_\omega)$, whose finitely many coefficients lie in $F(\Phi(x_1), \dots, \Phi(x_d))$ for some $d \ge 0$ distinct paths $x_1, \dots, x_d \in \{0, 1\}^{\mathbb{N}}$. Clearing denominators in $F[\Phi(x_1), \dots, \Phi(x_d)]$ yields a nonzero polynomial $Q \in F[T_0, T_1, \dots, T_d]$ vanishing at $(W_0, \Phi(x_1), \dots, \Phi(x_d))$.
   - **General rank proof for all $d \ge 0$:**
     - If $d = 0$, $W_0$ alone has columns $v_0 = (1)$ and $v_1 = (0)$, so $\dim V = 1$, contradicting LS-30(4).
     - If $d \ge 1$, choose $n \ge 1$ such that the prefixes $x_1|_n, \dots, x_d|_n$ are pairwise distinct and $2^n > d$, and pick a spare length-$n$ string $\tau \notin \{x_1|_n, \dots, x_d|_n\}$. Because $n \ge 1$, the $d + 1$ labels $i_j = \operatorname{lab}(x_j|_n)$ ($1 \le j \le d$) and $i_* = \operatorname{lab}(\tau)$ are all **strictly positive** (distinct from label $0$). For the $(d+1)$-tuple $(W_0, \Phi(x_1), \dots, \Phi(x_d))$:
       - at label $0$: $v_0 = (1, 1, \dots, 1)$ (or $(1, 0, \dots, 0)$ if the empty prefix were omitted);
       - at label $i_j$: $v_{i_j} = (0, e_j)$;
       - at label $i_*$: $v_{i_*} = (0, 0, \dots, 0) = 0$.
       The $d + 1$ differences $v_0 - v_{i_*} = (1, 1, \dots, 1)$ and $v_{i_j} - v_{i_*} = (0, e_j)$ ($1 \le j \le d$) are linearly independent in $\mathbb{Q}^{d+1}$ (if $c_0(1, 1, \dots, 1) + \sum_{j=1}^d c_j (0, e_j) = 0$, coordinate $0$ forces $c_0 = 0$ and then coordinate $j$ forces $c_j = 0$). Hence $\dim V = d + 1$, so by LS-30(4), $(W_0, \Phi(x_1), \dots, \Phi(x_d))$ is algebraically independent over $F$, contradicting $Q(W_0, \Phi(x_1), \dots, \Phi(x_d)) = 0$.
   - Thus $W_0 \in K_1 \setminus R_0$ is **unconditionally true** on $\Omega_F$ (and hence $F(\mathcal{P}_\omega) \subsetneq K_1$ as well).
   - **Required minor revision:** Line 226 writes only "adjoined to any $d$ paths, $W_0$ raises the difference rank to $d+1$ (B.4)," relying on a finite 4-path check instead of stating the 3-line general argument above (including $d = 0$ and $n \ge 1$).
3. **Adversarial verification of $\sqrt{z} \in R_0 \setminus K_1$ ($z \in \mathcal{P}_\omega$):**
   - Since every class $D_i$ is nonempty and $a_m > 0$, every $W_i > 0$, hence $z = \Phi(x) > 0$, so $\sqrt{z} \in \mathbb{R}$ exists and lies in $R_0$.
   - If $\sqrt{z} \in K_1$, adjoin the binary path pattern for $z$ to the pattern tuple representing $\sqrt{z}$ to obtain one bounded pattern tuple $X$ with $X_1 = z$. By Lemma 3.1, $F(X) = F(t) \cong F(T_1, \dots, T_k)$ with $z = a(t)$ where $a(T) \in F[T_1, \dots, T_k]$ is affine of total degree $\le 1$; since $z \notin F$, $a(T)$ is nonconstant, so $\deg_{\mathrm{tot}}(a) = 1$. Writing $\sqrt{z} = p(t)/q(t)$ ($p, q \in F[T]$, $q \ne 0$) gives $p(T)^2 = a(T) q(T)^2$ in $F[T_1, \dots, T_k]$. Since $a, q \ne 0$, $p \ne 0$, and total degree gives $2\deg p = 1 + 2\deg q$, impossible by parity. (Note: "in lowest terms" is not even required.)
4. **$\sqrt{2} \in R_0 \setminus K_1$ unless $\sqrt{2} \in F$:** True, since $\sqrt{2}$ is algebraic over $\mathbb{Q} \subseteq F$ and $K_1 \cap \overline{F} = F$ by Theorem 2.

**Verdict for A2(d): ACCEPT WITH MINOR REVISIONS** (insert the 3-line general proof for $W_0 \in K_1 \setminus R_0$).

---

## 3. A3 Priority Cross-Check and Reconciliation with `Priority/README.md` and `A-independent.md`

Comparing `Fields/README.md` §4 against [notes/phase83/Priority/README.md](../../notes/phase83/Priority/README.md) (G2) and [reviews/phase83/A-independent.md](A-independent.md) identifies three concrete revisions needed in §4 before G integrates Package A:

1. **Direct preprint precedent missed by Wave 1 (Kuba, Dec 2026):** `Fields/README.md` §4.1 (line 232) states that web searches found no source stating a field whose irrational elements are all absolutely normal. [Priority/README.md](../../notes/phase83/Priority/README.md) (line 9) locates Gerald Kuba, *Evasive field extensions* (arXiv:2612.24541v1, 15 December 2026), §6 Theorem 3 & Corollary 2(i)–(ii), which explicitly constructs an uncountable subfield $K \subset \mathbb{R}$ (transcendence degree $\aleph_1$, or $\mathfrak{c}$ under CH / $\operatorname{cov}(\mathcal{N}) = \mathfrak{c}$) whose irrational elements are all absolutely normal, together with an uncountable $\mathbb{Q}$-vector space and nonunital $\mathbb{Q}$-algebra of transcendental absolutely normal numbers.
2. **Ambient continuum + dimension-zero existence verified (Mycielski 1967 / Hirschfeldt–Jockusch–Schupp Thm 2.13):** `Fields/README.md` §4.1 (line 237) and §4.3 Q1 left both the measure statement of Mycielski (1967) and the Hausdorff-dimension-zero refinement *unverified*. Both [Priority/README.md](../../notes/phase83/Priority/README.md) (lines 13–19) and [A-independent.md](A-independent.md) (lines 83–88) verify Hirschfeldt–Jockusch–Schupp, Theorem 2.13 (attributed to Mycielski 1967, Thm 1; also Todorcevic 2010, Thm 6.40) and supply complete proofs of:
   - the null-preimage submersion argument for nonconstant rational functions over countable $F$;
   - even the translated-by-$C_0$ full-measure Borel set via reverse-digit martingales and $b^{-2M}$-nets ([A-independent.md](A-independent.md), line 85); and
   - thinning the resulting perfect set $P$ to a binary subtree with level-$n$ pieces of diameter $\le \exp(-n^2)$ (or $2^{-n^2}$), giving $\overline{\dim}_B(P^d) = 0$ and $\dim_H = \dim_P = 0$ for $\mathbb{Q}(P)$.
   Hence abstract existence of a field satisfying A1(a)–(e) is a **formal corollary not stated** of Borel + Mycielski (1967) / HJS Thm 2.13 (and Kuba Cor. 2 already states the uncountable normal-irrational subfield).
3. **Title and framing for G:** In light of Kuba Cor. 2 and HJS Thm 2.13, the field-headline title suggestions in `Fields/README.md` §4.2 (line 255) should give way to G2's recommended title ***Absolutely normal rational functions of logarithm subsums***, presenting A1 as a **boxed corollary** of LS-30/31. All three notes agree on the genuine fixed-series distinction: the achievement set of odd-$\ln 2$ subsums has Lebesgue measure zero in $\mathbb{R}$ and every finite power, so ambient conull theorems say nothing about it; Package A supplies one fixed partition of $2/(m3^m)$ carrying the **entire prescribed prefix-path family** $\mathcal{P}_\omega$ (with no perfect-subset extraction) AND simultaneously **all post-selected bounded patterns** ($K_1$) with the exact return-lattice joint law (Theorem 3). Priority for this fixed-series conjunction remains **Open** pending the human MathSciNet/zbMATH queries recorded in [Priority/README.md](../../notes/phase83/Priority/README.md).

**Verdict for A3: REVISE.**

---

## 4. Exact Correspondence with `NormalityChecker/Phase83FieldReduction.lean`

Audited against [NormalityChecker/Phase83FieldReduction.lean](../../NormalityChecker/Phase83FieldReduction.lean) (lines 1–488, commit `755676e5`):

| Package A claim | Lean declaration(s) in `Phase83FieldReduction.lean` | Exact formal scope vs. paper premises remaining |
|---|---|---|
| **A1(a)** finite representation & nonvanishing denominators | `finite_fraction` (L45), `denominator_ne_zero` (L71), `ground_field_descent` (L78) | Pure algebra kernel-verified (`finite_fraction` needs no independence; `ground_field_descent` proves $K_0 \cap L = \mathbb{Q}$ from `AlgebraicIndependent L P`). **On paper:** construction of $\mathcal{P}_\omega$, depth-$n$ witnesses, LS-30(4)/(6) algebraic independence, $|\mathcal{P}_\omega| = 2^{\aleph_0}$. |
| **A1(b)** scalar equivalences in $K_0$ | `transcendental_iff_outside` (L103), `outside_iff_nonconstant` (L114), `RationalImages` / `image_of_outside` (L135, L141), `irrational_iff_transcendental` (L150), `scalar_equivalences` (L156) | Formalizes `(Irrational x ↔ Transcendental ℚ x) ∧ (Transcendental ℚ x ↔ IsAbsNormal x)` conditionally on `AlgebraicIndependent ℚ P`, abstract `RationalImages ℚ P IsAbsNormal`, and `hrat : ∀ q : ℚ, ¬ IsAbsNormal q`. **On paper:** LS-30, LS-31(4) discharging `RationalImages` (including $C_0$-translates), non-normality of rationals, simple-normality counterexample. |
| **A1(c)** joint normality in $K_0$ | `independent_iff_irrational_rows` (L319), `independent_iff_transcendental_rows` (L352), `independent_iff_normal_rows` (L362) | Formalizes denominator clearing (`LinearIndependent ℚ (Fin.cons 1 v) ↔ ∀ h ≠ 0, Irrational (∑ h_i v_i)`) and the conditional scalar-row equivalence `↔ ∀ h ≠ 0, IsAbsNormal (∑ h_i v_i)`. **On paper:** multidimensional Weyl criterion (Kuipers–Niederreiter Thm 6.2) connecting scalar rows to joint normality, plus LS-30/31 and `hrat`. |
| **A1(d)** dimension $0$ & interval traces | *None in this file* | Fully on paper (+ finite checks §§G–I). |
| **A1(e)** $\ln 2 \notin K_0$ & computability | `log_two_irrational` (L245), `irrational_not_mem` (L169), `log_two_not_mem` (L309) | **`log_two_irrational` is unconditionally kernel-verified** (via positive moments $\int_0^{\ln 2} e^x (x(\ln 2 - x))^n\,dx$ and infinite descent), eliminating Lindemann as an external input for A1(e)! `log_two_not_mem` and `irrational_not_mem` formalize $\ell \notin K_0$ and $(L \setminus \mathbb{Q}) \cap K_0 = \emptyset$ given `AlgebraicIndependent L P`. **On paper:** LS-30 over $L$ (including $L = F_c$) and computability of $\Phi(0^\infty)$ from a computable partition. |
| **A2(a)–(b)** pattern field $K_1$ & ground-row reduction | `transcendental_iff_outside` (L103), `image_of_outside` (L141), `rows_iff_ground_rows` (L374) | Directly covers `adjoin F P` for an algebraically independent set $P$ (i.e. $F(\mathcal{P}_\omega)$, and **per finite tuple** in $K_1$ once reduced to $F(t)$). **Important scope distinction on paper:** $K_1 = F(\mathcal{X})$ is not generated by a single algebraically independent set $\mathcal{X}$; Lemma 3.1 (rational left inverse $X = \ell v_0 + Ut$), saturation and $\mathbb{Z}$-basis extraction of $\Lambda$ producing $(\gamma_1, \dots, \gamma_s)$, and Weyl's criterion remain on paper (+ checker §§C–E). |
| **A2(c)–(d)** equivalence & catalog | *None in this file* | Fully on paper (+ checker §§B.4, E.2). |
| **Package E** (`Factors`, L388–486) | `product_character`, `additive_character`, `quotient_character`, `quotient_rows_iff_irrational` | Out of Package A scope (belongs to Package E). |

No Lean-to-prose mismatch or overclaim was found; Package A §5 ("No new Lean declaration was written in this wave") should simply be cross-referenced to `Phase83FieldReduction.lean` at integration, upgrading `log_two_irrational` from External input (Lindemann) to Kernel-verified while keeping the paper-proof premises above explicit.

---

## 5. Independent Hail Replay Receipt and Checker Audit

### 5.1 Checker audit (`notes/phase83/Fields/checker.py`)

- **Exactness:** Self-check §A verifies no `assert`, no float literal or `float()` call, no `random`/`cmath`/`decimal`/`statistics` import, only `gcd`/`lcm` from `math`, and LF-only source. Manual inspection of every `/` operator in `checker.py` confirms every division acts on `fractions.Fraction` objects; zero floats are constructed at runtime.
- **Check coverage:** All 39 checks across §§A–I match the claimed finite controls in `Fields/README.md`. Two observations:
  1. In §E (`return_lattice`, lines 535–537), computing `B = [primitive(h) for h in kb]` from an RREF rational kernel basis does not guarantee a saturated $\mathbb{Z}$-basis in general for rank $s \ge 2$; however, lines 584 and 606 explicitly assert `gcd_maximal_minors(B) == 1`, which rigorously certifies saturation on every tested fixture.
  2. In §I (`Lip = 1152`), the 45 grid points of $\{0, 1/6, \dots, 1\}^2$ with $|Q| \ge 1/4$ genuinely span both signs of $Q$ (e.g. $Q(0,0) = 1 > 0$ and $Q(1,1) = -1 < 0$), properly testing pairs separated by the pole curve $\{Q = 0\}$.

### 5.2 Independent Hail replay

Streamed `git show HEAD:notes/phase83/Fields/checker.py` (at `755676e583bed5b22c30b77e54f89aea9c73ea2e`) directly over `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/p83_A_rev.XXXXXX` directory (removed via `trap 'rm -rf "$D"' EXIT`; never touched `~/wave3b-timing`, never used WSL).

- **Environment on Hail:** `Python 3.14.4`, `Linux 7.0.0-43-generic`.
- **Commands executed on Hail:**
  - `python3 -I -B checker.py > plain.txt 2> plain.err` → `exit=0`, `stderr=0 bytes`
  - `python3 -I -B -O checker.py > opt.txt 2> opt.err` → `exit=0`, `stderr=0 bytes`
  - `cmp plain.txt opt.txt` → `exit=0` (byte-identical)
  - `tr -cd '\r' < plain.txt | wc -c` → `0` (strictly LF)
- **Byte-for-byte match against `git show HEAD:notes/phase83/Fields/expected_output.txt`:** `True` (`39` checks, `0` failures, `ALL CHECKS PASSED`).
- **Digests:**
  - `checker.py`: `30978` bytes, SHA-256 `ad23730882aa00bc4f7151c4ae1b14b67050c9083679d22b5b85cda63903d284`
  - `plain.txt` = `opt.txt` = `expected_output.txt`: `6881` bytes, SHA-256 `782bce2f715ad23c4b900b102f6d8bdef41ae265f38f34b7bc7f2a725622326a`
- **Cleanup check on Hail:** `ls -d /tmp/p83_A_rev.* 2>/dev/null | wc -l` returned `0`.
