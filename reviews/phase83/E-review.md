# Phase 83 · Wave 2 · Independent Adversarial Review of Package E

Reviewed commit `162fcf6de6cc08b56c1e3ac6b3cefdf0a47d57b0` (tree `7a011df69aec4fdac73ecade8a4126a93388f448`), verified with `git rev-parse HEAD` and `git rev-parse HEAD^{tree}` on a clean worktree before writing this file. Exclusive write scope: `reviews/phase83/E-review.md` only. No child agents, no push.

**Notice.** This is an independent cross-model adversarial review of [notes/phase83/Factors/README.md](../../notes/phase83/Factors/README.md), [checker.py](../../notes/phase83/Factors/checker.py), and [expected_output.txt](../../notes/phase83/Factors/expected_output.txt) against [docs/phase83-dispatch.md](../../docs/phase83-dispatch.md) (§E and §Independent review), [docs/phase83-fields.md](../../docs/phase83-fields.md) (§E), [notes/phase82/Independence/README.md](../../notes/phase82/Independence/README.md) (LS-30), and [notes/phase82/Nonlinear/README.md](../../notes/phase82/Nonlinear/README.md) (LS-31). **Cross-model review is not independent human peer review.** No benchmark status changes. Nothing in Package E or this review proves normality or nonnormality of any classical benchmark constant.

**Overall verdict: ACCEPT** (Paper proof for §§1–4; Finite certificate for §5). Earliest faulty step: **None**. Three minor optional editorial polishes (no mathematical gap) are listed in §7 for integration/manuscript use.

---

## 0. Claim-by-claim verdicts

| # | Claim & locator in `notes/phase83/Factors/README.md` | Evidence label | Verdict | Earliest faulty step | Key check |
|---|---|---|---|---|---|
| E1 | Common field $F$ fixed before draw, common LS-30/31 event under schedule (S), real arithmetic before mod 1 (Theorem L3–9; §1 L24–62) | Paper proof | **ACCEPT** | None | $F$ is countable with zero independence assumed among `BC-01`–`BC-50`; LS-30 and LS-31 share one law and intersect to one probability-one event; `0 < z < ln 2` and `A = R` for every nonempty proper union. |
| E2a | Multiplicative factorization $a = z(a/z)$ jointly absolutely normal for all $a \in F \setminus \{0\}$, with $a=0$ control (Theorem L11–12; §1 L66, L70–73) | Paper proof | **ACCEPT** | None | $ht + ka/t \equiv c \iff ht^2 - ct + ka \equiv 0 \implies h=k=0$ for $a \neq 0$; pole at $0$ avoided by $z > 0$; countable cutoffs in LS-31 §6.1 cover all post-selected unions. |
| E2b | Additive decomposition $a = z + (a-z)$ jointly normal in base $b$ iff $a$ is normal in base $b$, for all $a \in F$ (Theorem L13–14; §1 L67, L75–80) | Paper proof | **ACCEPT** | None | $(h-k)t + ka$ is nonconstant affine over $F$ for $h \neq k$; diagonal rows $h = k \neq 0$ cancel $z$ identically and equal the scalar Weyl tests for $a$ (valid at $a=0$ as well). |
| E2c | Quotient representation $a = (az)/z$ jointly absolutely normal for irrational $a \in F$, obstructed in every base for rational $a \in F$, normal marginals for $a \neq 0$ (Theorem L17–18; §1 L68, L82–86) | Paper proof | **ACCEPT** | None | $(ha+k)t$ nonconstant for all $(h,k)\neq(0,0)$ iff $a\notin\mathbb Q$; for $a=p/q$ ($q>0$, including $0/1$), row $(q,-p)$ gives character identically $1$ in every base. |
| E2d | Multi-target cofactor lists $(a_1/z,\dots,a_m/z)$ and $(z,a_1/z,\dots,a_m/z)$ jointly absolutely normal iff $\{a_1,\dots,a_m\}$ is $\mathbb Q$-linearly independent; triple $\{1,\sqrt{2},1+\sqrt{2}\}$ control (§2 L133–142) | Paper proof | **ACCEPT** | None | $h_0 t + (\sum_j k_j a_j)/t$ is nonconstant iff $h_0 \neq 0$ or $\sum_j k_j a_j \neq 0$; appending $z$ once preserves the exact equivalence. |
| E3 | Exact fields $F(z,y)=F(z)$ and $\mathbb Q(z,y)=\mathbb Q(a,z)$, transcendence degrees $1$ and $1+\operatorname{trdeg}_{\mathbb Q}\mathbb Q(a)$, and principal relation ideals for all three pairs with $a \in F \setminus \{0\}$ (Theorem L20–22; §2 L88–131) | Paper proof | **ACCEPT** | None | Laurent localization $K[X,X^{-1},Y]=K[T][X,X^{-1}]$ + transcendence of $z$ over $F$ + UFD contraction via $g(0,Y)\neq 0$ is airtight; $a=0$ properly excluded. |
| E4 | Exact subsequential empirical-measure pushforward $\nu_{N_j}\Rightarrow\Phi_*(\lambda\otimes\mu)$, diagonal recovery $s(x,y)=x+y$, bijection of limit sets, uniform marginals, and all three controls (§3 L144–210) | Paper proof | **ACCEPT** | None | Off-diagonal $h \neq k$ uses LS-31 on the full mixed affine polynomial $(h-k)t+ka$ (not merely $(h-k)z$); diagonal $h=k$ equals $\widehat{\mu_N(a;b)}(k)$; Stone–Weierstrass on $\mathbb T^2$ gives uniqueness; all three controls verified. |
| E5 | Lebesgue-generic comparison, priority honesty, and manuscript example + invalid strengthening for G (§4 L211–243) | Paper proof | **ACCEPT** | None | $L^2$/Chebyshev/Borel–Cantelli + $C^1$ local-inverse null pullback is sound; §§1–2 honestly labeled direct corollaries of LS-30/31; $W_0\cdot(\pi/W_0)=\pi$ and $(2z,z)$ at row $(1,-2)$ are spotless. |
| E6 | Finite exact-arithmetic certificate (`checker.py` vs `expected_output.txt`) (§5 L244–266) | Finite certificate | **ACCEPT** | None | Replayed independently on Hail under both `python3 -I -B` and `python3 -I -B -O`; exit 0, empty stderr, byte-identical LF output; zero floats or `assert`s. |

---

## 1. Common field, quantifier order, and common LS-30/31 event

1. **Field fixed before the draw.** The benchmark roster `BC-01`–`BC-50` in `docs/benchmarks/classical-constants.toml` consists of 50 strictly positive real constants (with `BC-09` already being $\ell = \ln 2$). The subfield of $\mathbb R$ generated by these constants (or any prescribed countable superset) is automatically countable because it is the union of images of rational functions over $\mathbb Q$ in finitely many generators; zero algebraic independence among the constants is assumed or used.
2. **Schedule and law compatibility.** Section 1 fixes a nonempty compact background $C \subset \mathbb R$ of upper box dimension zero with $0 \in C_0 = C \cup \{0\}$ before drawing, and uses the LS-29 block-permutation law under schedule (S): $N = 3^r$, $K_r$ nondecreasing, $K_r \to \infty$, $K_r \le r/4$ eventually, $K_r(H_r + \log N + 1) = o(N)$, and $w_r = \max(1, \lfloor K_r/3 \rfloor)$. As verified in `reviews/phase82/ABC-combined-review.md` §1, LS-30 and LS-31 share the exact same law (determined solely by $(w_r)$ with identical full blocks, remainder labels, and $\lambda(1) = 0$). Schedule (S) implies $w_r$ is nondecreasing, $w_r \to \infty$, and $w_r^2 = O(r^2) = o(3^r)$, meeting LS-30 §7 verbatim. With $F \ni \ell$, $F(\ell) = F$, so intersecting the LS-30 event $\Omega_A$ and the LS-31 event $\Omega_B$ on this common law yields a single probability-one event $\Omega_E$. (In fact $\Omega_B$ alone already implies transcendence of $z$ over $F$ via LS-31 §6 degree descent, so invoking $\Omega_A \cap \Omega_B$ is both consistent and noncircular.)
3. **Real algebra before mod 1 and sign handling.** All multiplications, additions, and divisions take place in $\mathbb R$ before reducing to $\mathbb T = \mathbb R/\mathbb Z$. Because $t \mapsto [t]$ is a group homomorphism $\mathbb R \to \mathbb T$ and $e(m) = 1$ for $m \in \mathbb Z$, the character identities $e(b^n(hx + ky)) = e(h[b^n x] + k[b^n y])$ and $[b^n z] + [b^n(a - z)] = [b^n a]$ hold unconditionally for negative targets $a < 0$ or negative complements $a - z < 0$.
4. **Nonempty proper union geometry.** Under schedule (S), $w_r \to \infty$ and $q_r = \lfloor 3^r / w_r \rfloor \ge 1$ eventually, so for **every** outcome every label class $D_i$ is infinite. Since $a_m = 2/(m 3^m) > 0$ for all odd $m \ge 1$ and $\sum_{m \in \mathcal O} a_m = 2 \operatorname{artanh}(1/3) = \ell$, any nonempty proper $S \subsetneq \mathbb N$ has witnesses $u \in S$, $v \notin S$, giving:
   - indicator columns taking both $0$ and $1$, hence difference space $V = \mathbb R$ and attainable affine space $A = \mathbb R$;
   - strict bounds $0 < W_u \le z = \sum_{i \in S} W_i \le \ell - W_v < \ell$, so $z > 0$ strictly (avoiding the pole at $0$ deterministically).

---

## 2. Character tests, obstructions, and multi-target cofactor lists

By Kuipers–Niederreiter (1974, Ch. 1 §6, Theorem 6.2, cited in LS-31 §6), joint base-$b$ normality of $(x_1, \dots, x_m) \in \mathbb R^m$ holds iff $\frac{1}{N} \sum_{n=0}^{N-1} e(b^n \sum_{j=1}^m h_j x_j) \to 0$ for every nonzero integer row $(h_1, \dots, h_m) \in \mathbb Z^m \setminus \{0\}$. On $\Omega_E$, LS-31 §6.1 guarantees absolute normality of $R(z)$ (and hence vanishing of its frequency-1 Weyl average in every integer base $b \ge 2$) for every rational function $R = P/Q \in F(t)$ with $Q \not\equiv 0$ and $R$ nonconstant on $A = \mathbb R$; because LS-31 §6.1 already intersects over all countable $(P, Q)$ and rational denominator cutoffs $\rho > 0$ before the draw, post-selecting $S$ and $a \in F$ requires no uncountable intersection.

1. **Multiplication $a = z \cdot (a/z)$, $a \in F \setminus \{0\}$.** For $(h, k) \in \mathbb Z^2 \setminus \{(0, 0)\}$, $R_{h,k}(t) = ht + ka/t = (ht^2 + ka)/t \in F(t)$. Its denominator $t$ is nonzero at $z > 0$. If $R_{h,k}(t) \equiv c$ for some constant $c$, then $ht^2 - ct + ka \equiv 0$ in $F[t]$, forcing $h = 0$, $c = 0$, and $ka = 0$; since $a \neq 0$, $k = 0$, contradiction. Thus every nonzero row passes LS-31 §6.1 in every integer base $b \ge 2$, proving joint absolute normality of $(z, a/z)$. At the negative control $a = 0$, row $(0, 1)$ gives $0$ identically, so $(z, 0)$ fails in every base.
2. **Addition $a = z + (a - z)$, $a \in F$.** For $(h, k) \in \mathbb Z^2 \setminus \{(0, 0)\}$, $R_{h,k}(t) = (h - k)t + ka \in F[t]$.
   - If $h \neq k$: $R_{h,k}$ is nonconstant affine over $F$, so LS-31 gives vanishing in every integer base $b \ge 2$.
   - If $h = k \neq 0$: $z$ cancels and $R_{k,k}(z) = ka$, so the $(k, k)$ Weyl average of $(z, a-z)$ in base $b$ equals the scalar $k$-th Weyl average of $a$ in base $b$.
   Hence $(z, a - z)$ is jointly normal in base $b$ iff $a$ is normal in base $b$. This holds for $a = 0$ as well (row $(1, 1)$ gives $0$; neither $0$ nor $(z, -z)$ is normal). For rational $a = p/q$ ($q > 0$), row $(q, q)$ gives $qa = p \in \mathbb Z$ with character identically $1$.
3. **Quotient $a = (az)/z$, $a \in F$.** For $(h, k) \in \mathbb Z^2 \setminus \{(0, 0)\}$, $R_{h,k}(t) = (ha + k)t \in F[t]$.
   - If $a \notin \mathbb Q$: $ha + k \neq 0$ for every $(h, k) \neq (0, 0)$, so $R_{h,k}$ is nonconstant linear over $F$ and $(az, z)$ is jointly absolutely normal.
   - If $a = p/q \in \mathbb Q$ in lowest terms with $q > 0$ (including $a = 0 = 0/1$): $(q, -p) \neq (0, 0)$ satisfies $qa - p = 0$, so the character is identically $1$ in every base $b \ge 2$, obstructing joint normality in all bases. When $a \neq 0$, rows $(1, 0)$ and $(0, 1)$ still give nonconstant linear functions $at$ and $t$, so both marginals remain individually absolutely normal.
4. **Multi-target cofactor lists.** Let $a_1, \dots, a_m \in F$.
   - For $(a_1/z, \dots, a_m/z)$ and a nonzero row $(k_1, \dots, k_m) \in \mathbb Z^m \setminus \{0\}$, the character is $A/z$ where $A = \sum_{j=1}^m k_j a_j \in F$. This is nonconstant iff $A \neq 0$, and identically $0$ (character $1$ in every base) iff $A = 0$. Clearing denominators shows that every nonzero integer row has $A \neq 0$ iff $\{a_1, \dots, a_m\}$ is $\mathbb Q$-linearly independent (which automatically excludes $0$ and duplicate targets). Thus joint absolute normality (and indeed joint normality in any single base) is equivalent to $\mathbb Q$-linear independence of $a_1, \dots, a_m$.
   - Appending $z$ itself **once** gives $(z, a_1/z, \dots, a_m/z)$. For $(h_0, k_1, \dots, k_m) \in \mathbb Z^{m+1} \setminus \{0\}$, the character is $R(z) = h_0 z + A/z$. Now $h_0 t + A/t \equiv c \iff h_0 t^2 - ct + A \equiv 0 \iff h_0 = c = A = 0$. Hence $R$ is nonconstant iff $h_0 \neq 0$ **or** $A \neq 0$.
     - If $\{a_1, \dots, a_m\}$ is $\mathbb Q$-linearly independent, then $(h_0, k_1, \dots, k_m) \neq 0$ implies either $h_0 \neq 0$ or $(k_1, \dots, k_m) \neq 0 \implies A \neq 0$; thus every nonzero row is nonconstant and $(z, a_1/z, \dots, a_m/z)$ is jointly absolutely normal.
     - If $\{a_1, \dots, a_m\}$ is $\mathbb Q$-linearly dependent, taking $h_0 = 0$ and a nonzero integer dependence $(k_1, \dots, k_m)$ yields $R \equiv 0$, failing in every base.
   - The example $\{1, \sqrt{2}, 1+\sqrt{2}\}$ (with $\sqrt{2} = \text{BC-01} \in F$) has every singleton and pair $\mathbb Q$-linearly independent (hence individually and pairwise jointly absolutely normal), while row $(1, 1, -1)$ annihilates the triple.

---

## 3. Exact algebraic rank, transcendence degree, and relation ideals

Fix $a \in F \setminus \{0\}$ and coordinate order $(z, y)$ with $y \in \{a/z, a-z, az\}$.

1. **Fields and transcendence degrees.** Clearly $y \in F(z)$ so $F(z, y) = F(z)$; since $z$ is transcendental over $F$, $\operatorname{trdeg}_F F(z, y) = 1$. Over $\mathbb Q$, $a$ is recovered rationally as $zy$, $z + y$, or $y/z$ (using $z \neq 0$), so $\mathbb Q(z, y) = \mathbb Q(a, z)$. Since $\mathbb Q(a) \subseteq F$, $z$ is transcendental over $\mathbb Q(a)$, and the tower law gives $\operatorname{trdeg}_{\mathbb Q} \mathbb Q(z, y) = 1 + \operatorname{trdeg}_{\mathbb Q} \mathbb Q(a)$: equal to $1$ for rational or algebraic irrational $a$, and $2$ for transcendental $a$. Moreover $z$ is rational in $(a, y)$ ($a/y$, $a-y$, $y/a$ for $a \neq 0$), so $F(y) = F(z)$ and $y$ is itself transcendental over $F$ (and $\mathbb Q$).
2. **Principal relation ideals.** Let $K \in \{F, \mathbb Q\}$ and $I_K = \ker(\mathrm{ev}: K[X, Y] \to \mathbb R)$ at $(z, y)$. Localizing at $X$ (valid since $z \neq 0$) gives $K[X, X^{-1}, Y] = K[T][X, X^{-1}]$ under $T = XY$, $X + Y$, or $Y/X$ (with inverses $Y = X^{-1}T$, $T - X$, or $XT$). For $P = \sum_n c_n(T) X^n$, evaluating at $(X, T) = (z, a)$ and multiplying by $z^M$ forces $c_n(a) = 0$ for every $n$ by transcendence of $z$ over $F \supseteq K(a)$. Thus $\ker(\widetilde{\mathrm{ev}}) \subset K[X, X^{-1}, Y]$ is $(T - a)$ over $F$, $(m(T))$ over $\mathbb Q$ when $a$ is algebraic with monic minimal polynomial $m$ of degree $d \ge 1$, and $(0)$ over $\mathbb Q$ when $a$ is transcendental. In every nonzero case, the listed polynomial $g \in K[X, Y]$ ($XY - a$, $X + Y - a$, $Y - aX$; or $m(XY)$, $m(X+Y)$, $X^d m(Y/X)$) equals a power of $X$ times $T - a$ or $m(T)$, so $g$ generates $\ker(\widetilde{\mathrm{ev}})$ in $K[X, X^{-1}, Y]$. Checking $g(0, Y) \in K[Y]$:
   - Multiplication: $-a \neq 0$ over $F$; $m(0) \neq 0$ over $\mathbb Q$ (since $m$ is irreducible and $a \neq 0$, so $T \nmid m$).
   - Addition: $Y - a$ over $F$; $m(Y)$ over $\mathbb Q$ (monic of degree $d \ge 1$).
   - Quotient: $Y$ over $F$; $Y^d$ over $\mathbb Q$ (since $m$ is monic of degree $d$, the $X^0$ term of $X^d m(Y/X)$ is $Y^d$).
   In every case $g(0, Y) \neq 0$, so the prime $X$ does not divide $g$ in the UFD $K[X, Y]$. Hence $X^k P = g Q$ in $K[X, Y]$ forces $X^k \mid Q$, so $P \in (g)$ already in $K[X, Y]$. The proof is complete and exact.
3. **Negative controls.**
   - $a = 0$ (properly excluded from §2): for $(z, a/z) = (z, 0)$, $XY - 0 = XY$ fails to generate $I_F = (Y)$ because $X \mid XY$, and $y = 0$ is algebraic rather than transcendental.
   - Improper unions $S = \varnothing$ ($z = 0$) and $S = \mathbb N$ ($z = \ell$): excluded by the hypothesis "nonempty proper union". At $S = \mathbb N$, $A = \{\ell\}$ is a point, $\operatorname{trdeg}_F F(\ell) = 0$, every rational function restricts constantly to $F$, LS-31 does not apply, and at $a = \ell$ the pair $(\ell, 1)$ fails normality in every base. (Package E does not explicitly list the improper-union controls in prose; see §7.)

---

## 4. Empirical-measure pushforward, diagonal recovery, and three controls

1. **2D Fourier proof of weak-* convergence.** Fix $b \ge 2$, $a \in F$, and a subsequence $N_j \to \infty$ with $\mu_{N_j}(a; b) \Rightarrow \mu$ on $\mathbb T$. With $\widehat{\sigma}(k) = \int_{\mathbb T} e(kt)\,d\sigma(t)$ and the matching 2D convention on $\mathbb T^2$,
   $$\widehat{\nu_N}(h, k) = \frac{1}{N}\sum_{n=0}^{N-1} e(h[b^n z] + k[b^n(a - z)]) = \frac{1}{N}\sum_{n=0}^{N-1} e(b^n((h-k)z + ka)).$$
   - **Off-diagonal ($h \neq k$):** Crucial check: vanishing does **not** follow from normality of $(h-k)z$ alone, because the twist $e(k b^n a)$ varies with $n$ and cannot be factored out of the sum. Package E handles this accurately by applying LS-31 to the **full mixed affine polynomial** $(h - k)t + ka \in F[t]$ (lines 161–162, 174–175), which is nonconstant because $h - k \neq 0$ and has coefficients in the pre-fixed field $F$. Hence $\widehat{\nu_{N_j}}(h, k) \to 0$.
   - **Diagonal ($h = k$, including $k = 0$):** $\widehat{\nu_N}(k, k) = \frac{1}{N}\sum_{n=0}^{N-1} e(k b^n a) = \widehat{\mu_N(a; b)}(k)$ identically for every $N \ge 1$. Since $t \mapsto e(kt)$ is continuous on $\mathbb T$, $\widehat{\nu_{N_j}}(k, k) \to \widehat{\mu}(k)$.
   - **Target measure $\sigma = \Phi_*(\lambda \otimes \mu)$ with $\Phi(u, v) = (u, v - u)$:** By change of variables, Fubini, and character orthogonality on $\mathbb T$,
     $$\widehat{\sigma}(h, k) = \int_{\mathbb T^2} e((h-k)u + kv)\,d(\lambda \otimes \mu)(u, v) = \mathbf 1_{h=k}\,\widehat{\mu}(k).$$
   - **Weak convergence and uniqueness:** By Stone–Weierstrass, trigonometric polynomials are uniformly dense in $C(\mathbb T^2, \mathbb C)$. Approximating any $f \in C(\mathbb T^2)$ uniformly within $\varepsilon/3$ by a finite trigonometric polynomial $T$ shows $\int f\,d\nu_{N_j} \to \int f\,d\sigma$, proving $\nu_{N_j} \Rightarrow \sigma$ and uniqueness on the subsequence.
2. **Diagonal recovery and limit-set bijection.** For the continuous map $s(x, y) = x + y$ on $\mathbb T^2$, $s_* \nu_N = \mu_N(a; b)$ at every finite $N$, and $s \circ \Phi = \mathrm{pr}_2$, so $s_*(\Phi_*(\lambda \otimes \mu)) = \mu$. Conversely, if $\nu_{N_j} \Rightarrow \nu$, continuity of $s$ gives $\mu_{N_j}(a; b) = s_* \nu_{N_j} \Rightarrow s_* \nu =: \mu$, and the forward theorem on the same subsequence gives $\nu = \Phi_*(\lambda \otimes \mu)$. Thus $\Phi_*(\lambda \otimes \cdot)$ and $s_*$ are mutually inverse bijections between the weak-* limit sets of $(\mu_N(a; b))$ and $(\nu_N)$. Checking marginals: $\widehat{\sigma}(h, 0) = \mathbf 1_{h=0}$ and $\widehat{\sigma}(0, k) = \mathbf 1_{k=0}$, so both marginals equal $\lambda$ for every $\mu$. No benchmark normality is claimed; the transfer identity is stated cleanly.
3. **Verification of all three controls.**
   - *Rational ($a = 1/3$, $b = 2$):* Orbit cycles $1/3, 2/3, \dots$, so $\mu = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$, paired limit is uniform with mass $1/2$ each on $x+y=1/3$ and $x+y=2/3$, and $\widehat{\mu}(3) = \frac{1}{2}(e(1)+e(2)) = 1$. Exact.
   - *Normal:* Choosing a base-$b$ normal $a \in F$ before the draw (existence proved in §4) gives $\mu = \lambda$, $\widehat{\sigma}(h, k) = \mathbf 1_{(h,k)=(0,0)}$ (Haar measure on $\mathbb T^2$), and uniform $s_*\sigma = \lambda$. Exact.
   - *Multi-limit ($b = 3$, alternating blocks of $0$s and $1$s):* With $N_0 = 0$, $L_j = 2^j(1 + N_{j-1})$, $N_j = N_{j-1} + L_j$, odd $j$ has blocks of $0$s and even $j$ has blocks of $1$s; since digit $2$ never appears, the ternary expansion is unique. For fixed $d$ and $L_j \ge d$, all $L_j - d + 1$ shifts $n \in [N_{j-1}, N_j - d]$ begin with $d$ repeated digits of block $j$:
     - odd $j$: $0 \le \{3^n a\} \le \sum_{m > d} 3^{-m} = \frac{1}{2} 3^{-d} \le 3^{-d}$;
     - even $j$: $\frac{1}{2} - \frac{1}{2} 3^{-d} = \sum_{m=1}^d 3^{-m} \le \{3^n a\} \le \frac{1}{2}$, so $|\{3^n a\} - \frac{1}{2}| \le \frac{1}{2} 3^{-d} \le 3^{-d}$.
     Since $N_{j-1}/N_j < 2^{-j} \to 0$, letting $j \to \infty$ by parity and then $d \to \infty$ gives $\mu_{N_j} \Rightarrow \delta_0$ (odd $j$) and $\mu_{N_j} \Rightarrow \delta_{1/2}$ (even $j$). The paired limits are uniform on $x + y = 0$ and $x + y = 1/2$, with $(1, 1)$ Fourier coefficients $e(0) = 1$ and $e(1/2) = -1$. Exact.

---

## 5. Priority control, Lebesgue-generic comparison, and G example

1. **Lebesgue-generic comparison (§4).**
   - For fixed $b \ge 2$, $k \in \mathbb Z \setminus \{0\}$, the frequencies $kb^n$ ($0 \le n < N$) are pairwise distinct integers, so $\int_{\mathbb T} |\frac{1}{N}\sum_{n<N} e(kb^n t)|^2\,d\lambda(t) = 1/N$. Chebyshev + Borel–Cantelli along $N = j^2$ ($\sum j^{-2} < \infty$) and the block gap $(j+1)^2 - j^2 = 2j + 1 = o(j^2)$ give convergence to $0$ along all $N$ for $\lambda$-a.e. $t$, hence absolute normality for Lebesgue-a.e. $t \in \mathbb R$ by countable intersection and $\mathbb Z$-periodicity.
   - Each nonconstant rational character function in §1 has finitely many poles and critical points (for $ht + ka/t$, at most $2$ real critical points off $0$; for affine functions, none). On each complementary open interval $I$, $f$ is a $C^1$-diffeomorphism onto $f(I)$, and covering $f(I)$ by countably many compact subintervals on which $(f|_I)^{-1}$ is Lipschitz shows $f^{-1}$ preserves Lebesgue null sets. Intersecting over countably many $(a, h, k)$ yields a single generic $z$ for any prescribed countable target set.
2. **Priority honesty.** Package E accurately identifies §§1–2 as direct corollaries of LS-30/31 and elementary algebra, §3 as the Fourier deduction from the affine tests, makes no priority claim, and contrasts the Lebesgue-generic existence with the constrained odd log-series partition law guaranteeing all post-selected nonempty proper unions simultaneously.
3. **Manuscript example and invalid strengthening for G.**
   - Taking $z = W_0$ ($S = \{0\}$, nonempty proper, $z > a_1 = 2/3 > 0$) and $a = \pi$ (`BC-08` $\in F \setminus \{0\}$) gives $\pi = W_0 \cdot (\pi / W_0)$ with $(W_0, \pi / W_0)$ jointly absolutely normal on the common event. Spotless.
   - Invalid strengthening: allowing rational targets in the quotient claim $(az, z)$. At $a = 2$, $(2z, z)$ fails row $(1, -2)$ in every base ($1 \cdot 2z - 2 \cdot z = 0$) despite both coordinates being individually absolutely normal. Spotless.

---

## 6. Independent Hail replay and audit of `checker.py`

**Code audit.** `notes/phase83/Factors/checker.py` uses standard-library exact `int`/`Fraction` arithmetic only, zero floating-point operations, and explicit `require(...)` checks (no `assert`, so `-O` disables nothing).
- `check_characters()` verifies exact symbolic Laurent expansions of all character rows in $[-2, 2]^2$ across $a = 3/2$, $a = \sqrt{2}$, and formal indeterminate $a$, plus exact rational proportionality obstruction $(q, -p)$ for $a \in \{-7/5, -2, 1/3, 3/2, 0\}$.
- `check_algebra()` verifies vanishing of all listed relation generators over $F$ and $\mathbb Q$ and uses exact `Fraction` Gaussian elimination (`rank`) to certify that the relation nullity in $\mathbb Q[X, Y]_{\le B}$ matches $\binom{B - \deg(g) + 2}{2}$ for all $0 \le B \le 5$ (and $0$ for indeterminate $a$), certifying no extra relations exist through degree 5.
- `check_cofactors()` verifies the dependent triple $\{1, \sqrt{2}, 1+\sqrt{2}\}$ with independent pairs on $[-2, 2]^3$.
- `verify_measures()` and `check_controls()` check exact finite orbit recovery and character histograms with $z = 2/7$, exact product-grid pushforward on the prime-modulus-$7$ cyclic grid (where $7 \nmid (h - k)$ for $h \neq k \in [-2, 2]$, so nontrivial rotational invariance forces exact zero Fourier sum without trig/floats), the rational $1/3$ base-2 two-cycle, an order-4 cyclic binary de Bruijn sequence (`"0000100110101111"`) hitting all 16 dyadic cells once, and a 3-block rational truncation of the base-3 alternating-block construction at horizons $N_2 = 14$ (near $1/2$) and $N_3 = 134$ (near $0$).

**Hail replay receipt.** Executed on 21 December 2026 via `ssh -o BatchMode=yes hail` (never WSL; `~/wave3b-timing` untouched), streaming `git show HEAD:notes/phase83/Factors/checker.py` directly into a private `mktemp -d /tmp/p83_E_rev.XXXXXX` cleaned via `trap 'rm -rf "$d"' EXIT`:

- **Environment:** `Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:25:25 UTC 2026 x86_64 GNU/Linux`, `Python 3.14.4`.
- **Streamed input `checker.py`:** `9203` bytes, LF-only (`hasCR=False`), SHA-256 `63c8bdbae5a1d65eec7f7f484510e4a12061be039b490134267e384aff5988d2` (matched locally and on Hail).
- **`python3 -I -B checker.py`:** exit code `0`, stderr `0` bytes, stdout `391` bytes, LF-only (`hasCR=False`), SHA-256 `265420dd446835228818ed738b00ea4c6663e97c50c077afb3e40b6c20ccb752`.
- **`python3 -I -B -O checker.py`:** exit code `0`, stderr `0` bytes, stdout `391` bytes, `cmp plain.out opt.out` identical, SHA-256 `265420dd446835228818ed738b00ea4c6663e97c50c077afb3e40b6c20ccb752`.
- **Fixture match:** `git show HEAD:notes/phase83/Factors/expected_output.txt` is `391` bytes, LF-only (`hasCR=False`), SHA-256 `265420dd446835228818ed738b00ea4c6663e97c50c077afb3e40b6c20ccb752` — exact byte-for-byte match.

---

## 7. Minor optional editorial notes (no mathematical defect)

None of the items below affects correctness or blocks admission:

1. **Theorem header & schedule (S) (L5):** The opening theorem invokes "schedule (S)" before §1 (L26–30) specifies the fixed nonempty compact upper-box-zero background $C$ (with $0 \in C_0$; $C = \{0\}$ suffices). Adding a short parenthetical in the theorem statement makes the header fully self-contained.
2. **Improper-union negative controls (§1/§2):** Alongside the explicit $a = 0$ control, adding one sentence noting that $S = \varnothing$ gives $z = 0$ (undefined quotients, constant zero coordinate) and $S = \mathbb N$ gives $z = \ell$ (point affine space $A = \{\ell\}$, where LS-31 does not apply and $(\ell, \ell/\ell) = (\ell, 1)$ fails normality) makes the negative-control coverage complete.
3. **Domain vs. image referent in §4 (L216–217):** "by covering the interval with countably many compact subintervals on which the inverse is Lipschitz" refers to the complementary open interval $I$ in the domain whereas the inverse acts on $f(I)$. Writing "covering the image interval with countably many compact subintervals on which the inverse is Lipschitz" (or covering $I$ by compact subintervals whose images carry a Lipschitz inverse) removes the minor referent slip.

**Editorial recommendation for G:** **ADMIT** the theorem, proof, and the $\pi = W_0(\pi/W_0)$ + $(2z, z)$ manuscript pair without mathematical narrowing; apply optional polishes 1–3 only if convenient during integration.
