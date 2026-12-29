# Strictly above one-half star discrepancy for every real quadratic irrational

**Phase 98 Package D · Paper proof.** For every fixed real quadratic irrational $x \in \mathbb{R} \setminus \mathbb{Q}$ and every integer horizon $N \ge 3$, a deterministic polynomial-time algorithm in $N$ emits a single integer base $b_N \ge 3$ of bit length $\ell(b_N) = O_x(N \log N)$ (with zero digit-oracle queries to $x$) satisfying the strict star discrepancy lower bound

~~~math
D_N^\star(x; b_N) \ge \frac{\lfloor N / 2 \rfloor + 1}{N} - \frac{1}{8 N} > \frac{1}{2}
\qquad (\forall N \ge 3).
~~~

More sharply, the proven margin above $1/2$ is at least $3 / (8 N)$ for odd $N \ge 3$ and $7 / (8 N)$ for even $N \ge 4$. We give and compare **two independent complete proofs** of this theorem:

1. **D1 + D2 (Quantitative Weyl-differencing steering + single-frequency trace):** Lemma D1 proves that for any fixed real quadratic irrational $\alpha$, fixed degree $d \in \{2, 4\}$ (in fact any fixed $d \ge 1$), and width $w = 1 / (c N)$ ($c \ge 8$ fixed integer), deterministic exact-integer scanning finds $1 \le q \le M(\alpha, d, c, N) = \mathrm{poly}_{\alpha, d, c}(N)$ with $0 < \{\alpha q^d\} < w$ (and reflection via $-\alpha$ for $1 - w < \{\alpha q^d\} < 1$). Applying D1 with $\alpha = 2 s A^2 x$ ($s = \mathrm{sign}(x - \bar{x})$), $d = 2$, and $w = 1 / (16 N)$ aligns the unpaired $i = 2$ middle term $2 A^2 q^2 x$ of $b_N = A q (u^k + u^{-k})$ onto the exact same edge of $[0, 1)$ as all $\lfloor N / 2 \rfloor$ odd-time conjugate errors, with $k = O_x(N \log N)$ and worst-case deterministic runtime $O_x(N^6 (\log N)^2)$ bit operations.
2. **D0 comparison ([frozen blind first pass](../../../reviews/phase98/D0-blind.md)):** Using a $(2\Delta + 2)$-term odd-frequency symmetric Laurent polynomial $f_N(Z)$ whose square has constant term $[Z^0] f_N(Z)^2 = U_{2m} = \epsilon^{2m} + \epsilon^{-2m}$ (already a norm-$+1$ trace), the $i = 2$ residual is steered directly onto the same edge with **zero search over $q$**, reducing the deterministic generation runtime to $O_x((N \log N)^2)$ bit operations ($O_x((N \log N)^3)$ under general multiplication per recurrence step) while remaining inside $\ell(b_N) = O_x(N \log N)$ bits. D0 does not prove Lemma D1 for $d = 2$ or $d = 4$; D1 + D2 supplies both the simplest two-term base $b_N = A q (u^k + u^{-k})$ and the degree-$4$ steering lemma needed for mixed-norm traces.

Compiled through [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists), either generator yields **one unconditional stateless binary polynomial-time permutation** $\pi$ of $\mathbb{Z}_{\ge 2}$, with binary polynomial-time inverse satisfying $\pi^{-1}(b) \le 2(b - 1)$ for all $b \ge 2$, achieving zero limit first-failure index rate across all four discrepancy scans (star/extreme $\times$ instantaneous/persistent) at the **exact threshold $\varepsilon = 1/2$**:

~~~math
1 \le J_\pi(N, 1/2) \le 2(N - 2) \cdot 2^{\lceil \sqrt{N} \rceil} \quad (\forall N \ge 3),
\qquad
\lim_{N \to \infty} \frac{\ln J_\pi(N, 1/2)}{N} = 0 < \frac{1}{2} \le I(1/2).
~~~

**Finite certificate.** [verify.py](verify.py) replays all numerical claims in zero-float stdlib Python (`Fraction` and exact `isqrt` arithmetic only), matching [expected.txt](expected.txt) byte-for-byte under both `python3 -I -B` and `python3 -I -B -O` with empty `stderr`. It independently checks D1's exact rational inequality chain (`1,000` quadratic irrationality checks and closed-form $d = 2, 4$ bounds), all `18` one-sided D2 finite examples on $\sqrt{2}, \sqrt{3}, -\sqrt{3}/2$, `14` short-horizon ($N = 3, 4$) checks across positive/negative, monic/non-monic, and nonzero-trace quadratic irrationals ($\pm\sqrt{2}, \pm\sqrt{2}/2, \varphi, \bar{\varphi}, (1-\sqrt{3})/2$), all `6` equations (`12` roots) from [D0-blind.md](../../../reviews/phase98/D0-blind.md), a finite instance of the `GF-697 §4` permutation schedule, both `N = 100` height-capped `GF-708` surrogate controls on $\sqrt{2}$ and $\varphi$, and `7` fail-closed negative controls. Every orbit check computes exact floors and full $N$-point outward-bracketed star discrepancy directly from $b^i x$ without relying on the trace formula.

**Strict scope boundaries and open limits.**

1. **No $b \le 2^N$ height cap:** Both D1 + D2 and D0 emit bases of bit length $\Theta_x(N \log N)$ ($b_N \gg 2^N$), so neither solves the $2^N$-capped two-gap search relation of [GF-708 §2.3](../../phase97/NativeSearch/README.md#23-solving-the-height-capped-2n-two-gap-search-relation-when-a--1).
2. **Horizon-dependent strict margin only:** The lower bound $1/2 + \Theta(1/N)$ defeats the exact threshold $\varepsilon = 1/2$ for every $N \ge 3$, and does **not** establish failure at any fixed tolerance $\varepsilon > 1/2$ independent of $N$.
3. **Formal even-power parity barrier (`BA-378`) stays intact:** Neither construction vanishes $[Z^0] f(Z)^2$ (D2 has $[Z^0](Z + Z^{-1})^2 = 2 \ne 0$; D0 has $[Z^0] f_N(Z)^2 = U_{2m} \ge 6 \ne 0$). `BA-378` rules out formal algebraic cancellation of even constant terms; it does not prevent a nonzero even constant term from lying close to an integer on the aligned side modulo $1$.
4. **No fixed-base digit-density theorem and zero benchmark changes:** The base $b_N$ varies with $N$ and diverges superexponentially in $N$. Nothing here constrains fixed-base orbits $\{b_0^i x\}_{i \ge 0}$ or changes any status in `BC-01`…`BC-50`, `BF`, `EOP`, or `OB` (see §5 for the explicit comparison with [Phase 88 SharedFibre.md](../../phase88/Radices/SharedFibre.md)).
5. **Evidence scope:** All asymptotic statements here are **Paper proof** (not yet Lean kernel-verified; if connected to Track C's Lean trace library in a later wave, Lemma D1 remains a paper step unless formalized in Lean). Finite computations in [verify.py](verify.py) are **Finite certificate** only. Cross-model review is not independent human peer review.

---

## 1. Conventions and quadratic data

Represent $\mathbb{R}/\mathbb{Z}$ by $[0, 1)$ with fractional part $\{y\} = y - \lfloor y \rfloor \in [0, 1)$ and distance to the nearest integer $\|y\| = \min(\{y\}, 1 - \{y\}) \in [0, 1/2]$. At integer base $b \ge 2$ and horizon $N \ge 1$, the $N$-point orbit is $y_i = \{b^i x\}$ for $0 \le i < N$ (always including $i = 0$). Star discrepancy and extreme discrepancy are

~~~math
D_N^\star(x; b) = \sup_{0 < u \le 1} \left| \frac{\#\{0 \le i < N : y_i \in [0, u)\}}{N} - u \right|,
\qquad
D_N(x; b) = \sup_{0 \le v < u \le 1} \left| \frac{\#\{0 \le i < N : y_i \in [v, u)\}}{N} - (u - v) \right|.
~~~

Failure at threshold $\varepsilon \in (0, 1)$ is strict inequality $> \varepsilon$ (equality passes). Write $\ell(n) = 1 + \lfloor \log_2 n \rfloor$ for the canonical binary bit length of $n \in \mathbb{Z}_{\ge 1}$.

Let $x \in \mathbb{R} \setminus \mathbb{Q}$ satisfy an irreducible integral quadratic equation $A_0 x^2 + B_0 x + C_0 = 0$ with $A_0 \in \mathbb{Z}_{\ge 1}$, $B_0, C_0 \in \mathbb{Z}$, and non-square discriminant $\Delta_0 = B_0^2 - 4 A_0 C_0 > 0$ ($\Delta_0 \ge 5$). Write $K = \mathbb{Q}(\sqrt{\Delta_0})$ and $\bar{x} = (-B_0 - A_0 x) / A_0$ for its Galois conjugate, so

~~~math
x = \frac{-B_0 + s \sqrt{\Delta_0}}{2 A_0}, \qquad
\bar{x} = \frac{-B_0 - s \sqrt{\Delta_0}}{2 A_0}, \qquad
x - \bar{x} = s \frac{\sqrt{\Delta_0}}{A_0}, \qquad
s := \mathrm{sign}(x - \bar{x}) \in \{+1, -1\}.
~~~

Let $A \in \mathbb{Z}_{\ge 1}$ be any fixed positive integer such that $A x \in \mathcal{O}_K$ is an algebraic integer (taking $A = A_0$ always works because $(A_0 x)^2 + B_0(A_0 x) + A_0 C_0 = 0$; when $x = \pm \sqrt{D}/m$ solves $m^2 x^2 - D = 0$, the smaller denominator $A = m$ already makes $A x = \pm \sqrt{D} \in \mathcal{O}_K$). Fix a norm-$+1$ unit $u \in \mathcal{O}_K^\times$ with $u > 1$ and $u \bar{u} = +1$ (always available via Pell's equation $t^2 - \Delta_0 v^2 = 1$, or more compactly $u_1^2 - \Delta_0 v_1^2 = 4$ with $u_1 \ge 3$). Define the integer Lucas trace sequence

~~~math
T_0 = 2, \qquad T_1 = u + u^{-1} \in \mathbb{Z}_{\ge 3}, \qquad T_{k+1} = T_1 T_k - T_{k-1} = u^k + u^{-k} \quad (k \ge 1).
~~~

Since $u > 1$ and $0 < u^{-k} < 1$, the sequence $(T_k)_{k \ge 1}$ is strictly increasing in $\mathbb{Z}_{\ge 3}$ and obeys $u^k < T_k < u^k + 1$, hence $u^k > T_k - 1$.

---

## 2. D1 · Quantitative steering lemma and comparison with D0

### 2.1 Statement and independent proof (Weyl differencing + triangular tent)

**Lemma D1 (Paper proof).** *Fix a real quadratic irrational $\alpha \in \mathbb{R} \setminus \mathbb{Q}$ solving an irreducible integral quadratic equation $a_2 \alpha^2 + a_1 \alpha + a_0 = 0$ ($a_2 \ge 1$, $\Delta_\alpha = a_1^2 - 4 a_2 a_0 > 0$ non-square), a fixed degree $d \in \mathbb{Z}_{\ge 1}$ (in particular $d \in \{2, 4\}$), and a fixed integer $c \ge 8$. Put $C := a_2 + \lfloor \sqrt{\Delta_\alpha} \rfloor + 1 \in \mathbb{Z}_{\ge 4}$ and $w := 1 / (c N)$ for any integer $N \ge 1$. Then there exists an integer $q$ in $1 \le q \le M(\alpha, d, c, N)$ with*

~~~math
0 < \{\alpha q^d\} < w,
~~~

*where the explicit search ceiling is*

~~~math
M(\alpha, 2, c, N) = 2^{23} C c^6 N^6 = O_{\alpha, c}(N^6),
\qquad
M(\alpha, 4, c, N) = 3 \cdot 2^{125} C c^{24} N^{24} = O_{\alpha, c}(N^{24}).
~~~

*Scanning $q = 1, 2, \dots, M$ with exact integer quadratic arithmetic finds the least such $q$ in deterministic time $O_{\alpha, c}(N^6 (\log N)^2)$ bit operations for $d = 2$ and $O_{\alpha, c}(N^{24} (\log N)^2)$ bit operations for $d = 4$ (schoolbook arithmetic). Applying the same lemma to $-\alpha$ (same $a_2, \Delta_\alpha, C$) yields $1 \le q' \le M(\alpha, d, c, N)$ with $1 - w < \{\alpha (q')^d\} < 1$.*

**Proof.** We verify every constant and step independently.

**Step 1 (Elementary quadratic irrationality bound).** Let $m \in \mathbb{Z}_{\ge 1}$ and let $a \in \mathbb{Z}$ be a nearest integer to $m \alpha$, so $|m \alpha - a| = \|m \alpha\| \le 1/2$ and $|a / m - \alpha| \le 1 / (2 m) \le 1/2$. Because $P(X) = a_2 X^2 + a_1 X + a_0$ is irreducible over $\mathbb{Q}$, $m^2 P(a / m) = a_2 a^2 + a_1 a m + a_0 m^2$ is a nonzero integer, so $|m^2 P(a / m)| \ge 1$. Factoring $P(X) = a_2 (X - \alpha)(X - \bar{\alpha})$ and using $|a / m - \bar{\alpha}| \le |a / m - \alpha| + |\alpha - \bar{\alpha}| \le 1/2 + \sqrt{\Delta_\alpha} / a_2$ gives

~~~math
1 \le |m^2 P(a / m)| = m \|m \alpha\| \cdot a_2 \left| \frac{a}{m} - \bar{\alpha} \right|
\le m \|m \alpha\| \left( \frac{a_2}{2} + \sqrt{\Delta_\alpha} \right)
< C m \|m \alpha\|,
~~~

since $C = a_2 + \lfloor \sqrt{\Delta_\alpha} \rfloor + 1 > a_2 / 2 + \sqrt{\Delta_\alpha}$. Thus $\|m \alpha\| > 1 / (C m)$ for every integer $m \ge 1$ (and for every $m \in \mathbb{Z} \setminus \{0\}$ with $|m|$ in place of $m$). *Remark on leading coefficient:* For a non-monic quadratic $\alpha$ ($a_2 > 1$), the factor $a_2$ in $C$ is essential; for $\alpha = 2 s A^2 x$ in D2, $\alpha = (2 s A)(A x) \in \mathcal{O}_K$ is automatically monic ($a_2 = 1$).

**Step 2 (Triangular tent and exact Fourier tail).** Put $r := w / 2 = 1 / (2 c N) \in (0, 1/16]$. Define the $1$-periodic continuous piecewise-linear tent $T : \mathbb{R}/\mathbb{Z} \to [0, 1]$ on $[0, 1)$ by

~~~math
T(t) = \max\left(0,\ 1 - \frac{|t - r|}{r}\right),
~~~

which is supported on $[0, w]$ with peak $T(r) = 1$ and satisfies $T(t) > 0 \iff 0 < \{t\} < w$. Since $2 r = w < 1$, $T$ is the circular self-convolution $T = r^{-1} (\mathbf{1}_{[0, r]} * \mathbf{1}_{[0, r]})$. Computing $\widehat{\mathbf{1}_{[0, r]}}(h) = r e^{-\pi i h r} \mathrm{sinc}(\pi h r)$ (where $\mathrm{sinc}(u) = \sin(u)/u$ for $u \ne 0$, $\mathrm{sinc}(0) = 1$) gives exact Fourier coefficients

~~~math
\widehat{T}(0) = r, \qquad
\widehat{T}(h) = r e^{-2\pi i h r} \mathrm{sinc}^2(\pi h r) \quad (h \in \mathbb{Z} \setminus \{0\}).
~~~

Because $|\widehat{T}(h)| \le 1 / (\pi^2 r h^2)$, the Fourier series $T(t) = \sum_{h \in \mathbb{Z}} \widehat{T}(h) e(h t)$ ($e(y) := e^{2\pi i y}$) converges absolutely and uniformly on $\mathbb{R}/\mathbb{Z}$. Evaluating at $t = r$, where $\widehat{T}(h) e(h r) = |\widehat{T}(h)| \ge 0$ for every $h \in \mathbb{Z}$, proves the exact $\ell^1$ normalization

~~~math
\sum_{h \in \mathbb{Z}} |\widehat{T}(h)| = T(r) = 1,
\qquad
\sum_{1 \le |h| \le K} |\widehat{T}(h)| \le 1 - r < 1.
~~~

Set $K := \lceil 8 / r^2 \rceil = 32 c^2 N^2$ (exact integer since $1 / r = 2 c N \in \mathbb{Z}$). Using $\sum_{h = K+1}^\infty h^{-2} < \sum_{h=K+1}^\infty \bigl((h-1)^{-1} - h^{-1}\bigr) = 1/K$ and $\pi > 3$ ($\pi^2 > 9$), the Fourier tail past $K$ obeys

~~~math
\sum_{|h| > K} |\widehat{T}(h)|
\le \frac{2}{\pi^2 r} \sum_{h = K+1}^\infty \frac{1}{h^2}
< \frac{2}{\pi^2 r K}
\le \frac{r}{4 \pi^2}
< \frac{r}{36}
< \frac{r}{4}.
~~~

**Step 3 (Weyl differencing / van der Corput Cauchy inequality on subintervals normalized by $M$).** Let $M \ge 1$ be fixed and let $I \subseteq \{1, \dots, M\}$ be any contiguous integer subinterval. For any real phase $f : \mathbb{Z} \to \mathbb{R}$ and any integer $1 \le H \le M$, set $S_j := M^{-1} \sum_{n \in I} e(f(n))$ and zero-extend $z_n := e(f(n))$ on $I$, $z_n := 0$ outside $I$. Shifting by $0 \le h < H$ gives $H M S_j = \sum_{n \in \mathbb{Z}} \sum_{h=0}^{H-1} z_{n+h}$. If $I = [L, R] \cap \mathbb{Z}$ is nonempty, the outer sum over $n$ has support contained in $[L - H + 1, R]$ of size $|I| + H - 1 \le M + H - 1 < 2 M$. By Cauchy–Schwarz,

~~~math
H^2 M^2 |S_j|^2
\le (|I| + H - 1) \sum_{n \in \mathbb{Z}} \sum_{h_1=0}^{H-1} \sum_{h_2=0}^{H-1} z_{n+h_1} \overline{z_{n+h_2}}.
~~~

The $H$ diagonal terms ($h_1 = h_2$) sum to $H |I| \le H M$. For each off-diagonal shift $a = |h_1 - h_2| \in \{1, \dots, H - 1\}$, there are $H - a$ pairs with $h_1 - h_2 = a$ and $H - a$ conjugate pairs with $h_2 - h_1 = a$. For each such pair, shifting $m = n + \min(h_1, h_2)$ yields $M S_{j-1, a}$ (or its conjugate), where $S_{j-1, a} := M^{-1} \sum_{m \in I \cap (I - a)} e(f(m + a) - f(m))$ is again a normalized exponential sum on a contiguous subinterval $I_a = I \cap (I - a) \subseteq \{1, \dots, M\}$. Using $\sum_{a=1}^{H-1} (H - a) = H(H - 1)/2 < H^2/2$ and $|I| + H - 1 < 2 M$, dividing by $H^2 M^2$ gives the sharp van der Corput inequality (and a fortiori the conservative factor-$4$ form):

~~~math
|S_j|^2
\le \frac{2}{H} + \frac{2(H - 1)}{H} \max_{1 \le a < H} |S_{j-1, a}|
\le \frac{2}{H} + 2 \max_{1 \le a < H} |S_{j-1, a}|
\le \frac{2}{H} + 4 \max_{1 \le a < H} |S_{j-1, a}|.
~~~

**Step 4 (Downward parameters, final linear sum, and upward induction).** Put $v_d := r / 4 = 1 / (8 c N)$, and for $j = d, d - 1, \dots, 2$ define recursively

~~~math
H_j := \lceil 4 / v_j^2 \rceil, \qquad v_{j-1} := v_j^2 / 8.
~~~

Because $1 / v_d = 8 c N \in \mathbb{Z}$, every $1 / v_j$ and $H_j = 4 / v_j^2$ is an exact integer (no rounding loss). Take

~~~math
M := \max\left(\max_{2 \le j \le d} H_j,\ \left\lceil \frac{C \, d! \, K \prod_{j=2}^d H_j}{v_1} \right\rceil\right).
~~~

Starting from $f_d(n) = h \alpha n^d$ ($1 \le |h| \le K$) and applying $d - 1$ forward differences with positive integer shifts $1 \le a_j < H_j$ ($j = d, \dots, 2$) reduces $f_d$ to a linear phase $f_1(n) = m \alpha n + \phi$, whose linear coefficient is

~~~math
m = d! \, h \prod_{j=2}^d a_j \in \mathbb{Z} \setminus \{0\},
\qquad
1 \le |m| \le d! \, K \prod_{j=2}^d (H_j - 1) < d! \, K \prod_{j=2}^d H_j.
~~~

On any contiguous subinterval $I_1 \subseteq \{1, \dots, M\}$, the geometric series bound together with $|\sin(\pi \theta)| \ge 2 \|\theta\|$ and Step 1 yields

~~~math
|S_1| \le \frac{1}{M |\sin(\pi m \alpha)|}
\le \frac{1}{2 M \|m \alpha\|}
< \frac{C |m|}{2 M}
< \frac{C \, d! \, K \prod_{j=2}^d H_j}{2 M}
\le \frac{v_1}{2}
< v_1.
~~~

Now induct upward from $j = 1$ to $j = d$: if $|S_{j-1, a}| \le v_{j-1}$ holds uniformly over all subintervals and shifts $1 \le a < H_j$, then Step 3 gives

~~~math
|S_j|^2 \le \frac{2}{H_j} + 4 v_{j-1} \le \frac{v_j^2}{2} + \frac{v_j^2}{2} = v_j^2
\implies |S_j| \le v_j.
~~~

At $j = d$, every low mode $1 \le |h| \le K$ satisfies $|M^{-1} \sum_{n=1}^M e(h \alpha n^d)| \le v_d = r / 4$. Averaging the tent series over $1 \le n \le M$ and applying Step 2 yields

~~~math
\frac{1}{M} \sum_{n=1}^M T(\alpha n^d)
\ge r - \frac{r}{4} \sum_{1 \le |h| \le K} |\widehat{T}(h)| - \sum_{|h| > K} |\widehat{T}(h)|
> r - \frac{r}{4} - \frac{r}{4}
= \frac{r}{2} > 0.
~~~

Hence there exists at least one $q \in \{1, \dots, M\}$ with $T(\alpha q^d) > 0$, i.e. $0 < \{\alpha q^d\} < w$.

**Step 5 (Explicit closed forms, exact quadratic comparison, and bit complexity).** Substituting $1 / r = 2 c N$ gives:

* **$d = 2$:** $K = 2^5 c^2 N^2$, $v_2 = 2^{-3} c^{-1} N^{-1}$, $H_2 = 2^8 c^2 N^2$, $v_1 = 2^{-9} c^{-2} N^{-2}$, so
  $M = 2 C K H_2 / v_1 = 2^{23} C c^6 N^6$ (clearly $\ge H_2$). At $c = 16 = 2^4$, $M = 2^{47} C N^6$.
* **$d = 4$:** $K = 2^5 c^2 N^2$, $H_4 = 2^8 c^2 N^2$, $v_3 = 2^{-9} c^{-2} N^{-2}$, $H_3 = 2^{20} c^4 N^4$, $v_2 = 2^{-21} c^{-4} N^{-4}$, $H_2 = 2^{44} c^8 N^8$, $v_1 = 2^{-45} c^{-8} N^{-8}$, so
  $M = 24 C K H_2 H_3 H_4 / v_1 = 3 \cdot 2^{125} C c^{24} N^{24}$ (clearly $\ge H_2$). At $c = 32 = 2^5$, $M = 3 \cdot 2^{245} C N^{24}$.

To test $0 < \{\beta\} < 1 / W$ ($W = c N$) without floating point for $\beta = \alpha q^d = (P_0 + \sigma \sqrt{D_0}) / Q$ ($Q = 2 a_2 \ge 2$, $P_0 = -a_1 q^d$, $D_0 = \Delta_\alpha q^{2d}$ non-square, $\sigma \in \{+1, -1\}$), compute $S = \lfloor \sqrt{D_0} \rfloor$ by exact integer square root. Since $S < \sqrt{D_0} < S + 1$, the exact integer floor is $k = \lfloor (P_0 + S) / Q \rfloor$ for $\sigma = +1$ and $k = \lfloor (P_0 - S - 1) / Q \rfloor$ for $\sigma = -1$. Putting $R := Q(W k + 1) - W P_0$, the inequality $\beta - k < 1 / W$ is equivalent to $\sigma W \sqrt{D_0} < R$: for $\sigma = +1$, this holds if and only if $R > 0$ and $W^2 D_0 < R^2$; for $\sigma = -1$, it holds if and only if $R \ge 0$ or $W^2 D_0 > R^2$.

Similarly, $1 - 1 / W < \{\beta\} < 1$ is equivalent to $R' := Q(W(k + 1) - 1) - W P_0 < \sigma W \sqrt{D_0}$ (equivalently $0 < \{-\beta\} < 1 / W$ since $\beta \notin \mathbb{Q}$). For $1 \le q \le M = \mathrm{poly}_{\alpha, d, c}(N)$, all integers $q^d, D_0, W^2 D_0, R^2$ have $O_{\alpha, d, c}(\log N)$ bits, so each candidate test takes $O_{\alpha, d, c}((\log N)^2)$ schoolbook bit operations. Scanning $q = 1, 2, \dots$ until the first certified hit therefore terminates in at most $M$ candidates and $O_{\alpha, c}(N^6 (\log N)^2)$ bit operations ($d = 2$) or $O_{\alpha, c}(N^{24} (\log N)^2)$ bit operations ($d = 4$).

*Practicality honesty note:* Although rigorously polynomial in $N$, the worst-case search bounds $2^{47} C N^6$ ($d = 2, c = 16$) and $3 \cdot 2^{245} C N^{24}$ ($d = 4, c = 32$) are far too large to scan exhaustively in practice. Stopping at the first certified hit terminates rapidly on every finite instance tested ($q \le 121$ across all 32 D2 finite cases in §6).

### 2.2 Comparison of D1 + D2 with the frozen blind derivation (`D0-blind.md`)

Prior to inspecting the Weyl-steering method, [D0-blind.md](../../../reviews/phase98/D0-blind.md) independently proved $D_N^\star(x; b_N) > 1/2$ for every real quadratic irrational and every $N \ge 3$ by a completely different mechanism that **avoids any search over $q$**:

* Pick a norm-$+1$ unit $\epsilon = t + v \sqrt{\Delta} > 1$ ($t, v \in \mathbb{Z}_{\ge 1}$, $t^2 - \Delta v^2 = 1$) and the least $m \ge 1$ with $U_{2m} = \epsilon^{2m} + \epsilon^{-2m} = 2(a^2 + \Delta c^2) \ge 8 N \Delta A^2 + 1$ (where $\epsilon^m = a + c \sqrt{\Delta}$).
* Form the odd-frequency symmetric Laurent polynomial $f_N(Z) = a(Z + Z^{-1}) + c \sum_{h=1}^{\Delta} (Z^{2h+1} + Z^{-(2h+1)})$ ($H = A f_N(1) = O_x(\sqrt{N})$). Every odd power has $[Z^0] f_N^{2s+1} = 0$, while $[Z^0] f_N^2 = 2(a^2 + \Delta c^2) = U_{2m}$ is **already** a norm-$+1$ trace, forcing $A^2 [Z^0] f_N^2 \cdot x \in \mathbb{Z} + A^2 (x - \bar{x}) \epsilon^{-2m}$ onto the exact same side as every odd observation without searching for $q$.
* Choosing the least $k \ge 1$ with $U_k \ge 8 N \Delta H^{N-1} + 1$ and $b_N = A f_N(\epsilon^k)$ gives $k = O_x(N \log N)$, $\ell(b_N) = \frac{2\Delta + 1}{2} N \log_2 N + O_x(N) = O_x(N \log N)$, and deterministic runtime $O_x((N \log N)^2)$ bit operations (linear recurrence multiplying by fixed $2 t$; or $O_x((N \log N)^3)$ under general multiplication per step).

| Aspect | D1 + D2 (Weyl steering + single-frequency trace) | D0 ([D0-blind.md](../../../reviews/phase98/D0-blind.md) multi-frequency trace) |
|---|---|---|
| Base structure | $b_N = A q (u^k + u^{-k})$ (2 terms) | $b_N = A\bigl(a U_k + c \sum_{h=1}^\Delta U_{(2h+1)k}\bigr)$ ($2\Delta + 2$ terms) |
| Steering mechanism | Search $1 \le q \le M$ via Lemma D1 ($d = 2$) | Direct Pell identity $[Z^0] f_N^2 = 2(a^2 + \Delta c^2) = U_{2m}$ |
| Worst-case search count | $M = 2^{47} C N^6 = O_x(N^6)$ | `0` (direct arithmetic; no search) |
| Worst-case bit operations | $O_x(N^6 (\log N)^2)$ | $O_x((N \log N)^2)$ ($O_x((N \log N)^3)$ full mul) |
| Output bit length $\ell(b_N)$ | $O_x(N \log N)$ ($\le 6 N \log_2 N + O_x(N)$; small in practice) | $O_x(N \log N)$ ($\approx \frac{2\Delta+1}{2} N \log_2 N + O_x(N)$) |
| Example at $\sqrt{2}, N = 16$ | $147$ bits ($q = 121, k = 55$) | $1,992$ bits ($m = 2, k = 46, \Delta = 8$) |
| Proves general $d = 2, 4$ steering? | **Yes** (transfers directly to $d = 4$) | **No** (specific to quadratic $i = 2$ trace) |

Both proofs are completely rigorous and independent: D0 gives a dramatically faster deterministic algorithm with zero search, whereas D1 + D2 gives a general steering lemma (also covering $d = 4$) and much shorter concrete bases when stopping at the first hit $q$.

---

## 3. D2 · Strictly above `1/2` star discrepancy for every real quadratic irrational

**Theorem D2 (Paper proof).** *Let $x \in \mathbb{R} \setminus \mathbb{Q}$ be any fixed real quadratic irrational with data $(A_0, B_0, C_0, \Delta_0, s, A, u, T_1)$ as in §1. For every integer $N \ge 3$:*

1. *Apply Lemma D1 to $\alpha := 2 s A^2 x$ with $d = 2$ and $w = 1 / (16 N)$ to obtain the least $q \in [1, M(\alpha, 2, 16, N)]$ satisfying $0 < \{2 s A^2 q^2 x\} < 1 / (16 N)$.*
2. *Iterate $T_{j+1} = T_1 T_j - T_{j-1}$ from $(T_0, T_1) = (2, T_1)$ to the least $k \ge 1$ with $A_0 (T_k - 1) > 16 N \sqrt{\Delta_0} (2 A q)^N$ (equivalently the integer inequality $A_0^2 (T_k - 1)^2 > \Delta_0 (16 N (2 A q)^N)^2$, or the simpler sufficient integer threshold $T_k \ge 16 N \Delta_0 (2 A q)^N + 2$), and put $z := u^k$ and $b_N := A q (z + z^{-1}) = A q T_k \in \mathbb{Z}_{\ge 3}$.*
3. *Then $|x - \bar{x}| (2 A q)^N / z < 1 / (16 N)$, $k = O_x(N \log N)$, $\ell(b_N) = O_x(N \log N)$, and*

~~~math
D_N(x; b_N) \ge D_N^\star(x; b_N)
\ge \frac{\lfloor N / 2 \rfloor + 1}{N} - \frac{1}{8 N}
> \frac{1}{2},
~~~

*with explicit lower margin $1/2 + 3 / (8 N)$ for odd $N \ge 3$ and $1/2 + 7 / (8 N)$ for even $N \ge 4$.*

**Proof.** Verify every integer, sign, and horizon parity explicitly.

**Step 1 (Trace pairing and sign alignment).** Because $A x \in \mathcal{O}_K$ and $z^m = u^{k m} \in \mathcal{O}_K^\times$ satisfies $\overline{z^m} = z^{-m}$ (norm $+1$), the field trace $\mathrm{Tr}_{K/\mathbb{Q}}(A x z^m) = A x z^m + A \bar{x} z^{-m}$ is a rational integer for every $m \ge 1$. Hence for every $i \ge 1$ and $m \ge 1$,

~~~math
M_{i, m} := A^{i-1} q^i \mathrm{Tr}_{K/\mathbb{Q}}(A x z^m) = (A q)^i (x z^m + \bar{x} z^{-m}) \in \mathbb{Z}.
~~~

For any $1 \le i \le N - 1$, expand $b_N^i x = (A q)^i \sum_{r=0}^i \binom{i}{r} z^{i - 2r} x$ and pair $r < i / 2$ with $i - r$ ($m = i - 2r \ge 1$):

~~~math
(A q)^i \binom{i}{r} (z^m + z^{-m}) x
= \binom{i}{r} M_{i, m} + \binom{i}{r} (A q)^i (x - \bar{x}) z^{-m}.
~~~

* **Odd indices $i = 2 j + 1 \in \{1, 3, \dots, 2\lfloor N / 2 \rfloor - 1\}$:** There is no $m = 0$ term. Setting $M_i := \sum_{r=0}^j \binom{i}{r} M_{i, i-2r} \in \mathbb{Z}$ gives

~~~math
b_N^i x = M_i + \delta_i, \qquad
\delta_i := (A q)^i (x - \bar{x}) \sum_{r=0}^j \binom{i}{r} z^{-(i - 2r)}.
~~~

Every summand in $\sum_{r=0}^j \binom{i}{r} z^{-(i-2r)}$ is strictly positive, so $\delta_i \ne 0$ and $\mathrm{sign}(\delta_i) = \mathrm{sign}(x - \bar{x}) = s$. Since $z > 1$, $i - 2r \ge 1$, $\sum_{r=0}^j \binom{i}{r} = 2^{i-1}$, and $z = u^k > T_k - 1 > 16 N |x - \bar{x}| (2 A q)^N$,

~~~math
0 < |\delta_i| \le \frac{1}{2} (2 A q)^i |x - \bar{x}| z^{-1}
< |x - \bar{x}| \frac{(2 A q)^N}{z}
< \frac{1}{16 N}.
~~~

* **Retained middle term at $i = 2$ (present for every $N \ge 3$):** Expanding $(z + z^{-1})^2 = z^2 + 2 + z^{-2}$ gives

~~~math
b_N^2 x = M_{2, 2} + 2 A^2 q^2 x + \delta_2, \qquad
M_{2, 2} \in \mathbb{Z}, \qquad
\delta_2 := (A q)^2 (x - \bar{x}) z^{-2}.
~~~

Here $\mathrm{sign}(\delta_2) = s$ and $0 < |\delta_2| = \frac{1}{4} (2 A q)^2 |x - \bar{x}| z^{-2} < |x - \bar{x}| (2 A q)^N / z < 1 / (16 N)$ (since $N \ge 3$, $2 A q \ge 2$, $z > 1$). By Step 1 of the theorem, $0 < \{2 s A^2 q^2 x\} < 1 / (16 N)$.
  * When $s = +1$, $2 A^2 q^2 x = m_2 + \theta_2$ with $m_2 = \lfloor 2 A^2 q^2 x \rfloor \in \mathbb{Z}$ and $0 < \theta_2 < 1 / (16 N)$.
  * When $s = -1$, $0 < \{-2 A^2 q^2 x\} = 1 - \{2 A^2 q^2 x\} < 1 / (16 N)$ (as $2 A^2 q^2 x \notin \mathbb{Q}$), so $2 A^2 q^2 x = m_2 + \theta_2$ with $m_2 = \lceil 2 A^2 q^2 x \rceil \in \mathbb{Z}$ and $-1 / (16 N) < \theta_2 < 0$.

  In both signs, $\mathrm{sign}(\theta_2) = s = \mathrm{sign}(\delta_2)$ and $0 < |\theta_2| < 1 / (16 N)$. Therefore $\eta_2 := \theta_2 + \delta_2$ suffers **no sign cancellation** and satisfies

~~~math
b_N^2 x = (M_{2, 2} + m_2) + \eta_2, \qquad
\mathrm{sign}(\eta_2) = s, \qquad
0 < |\eta_2| = |\theta_2| + |\delta_2| < \frac{1}{16 N} + \frac{1}{16 N} = \frac{1}{8 N}.
~~~

**Step 2 (Star discrepancy for both conjugate directions and all $N \ge 3$).** Since $N \ge 3$, the designated set $I_{\mathrm{des}} := \{2\} \cup \{1, 3, \dots, 2\lfloor N / 2 \rfloor - 1\} \subseteq \{0, 1, \dots, N - 1\}$ is disjoint from $\{0\}$ and has exact cardinality $|I_{\mathrm{des}}| = \lfloor N / 2 \rfloor + 1$. Set $\delta := 1 / (8 N) \in (0, 1/24]$.

* **Positive conjugate direction ($s = +1$, $x > \bar{x}$):** Every $i \in I_{\mathrm{des}}$ satisfies $\{b_N^i x\} \in (0, \delta) \subset [0, \delta)$. Evaluating the star supremum at $u = \delta \in (0, 1]$ gives

~~~math
D_N^\star(x; b_N)
\ge \frac{\#\{0 \le i < N : \{b_N^i x\} \in [0, \delta)\}}{N} - \delta
\ge \frac{\lfloor N / 2 \rfloor + 1}{N} - \frac{1}{8 N}.
~~~

* **Negative conjugate direction ($s = -1$, $x < \bar{x}$):** Every $i \in I_{\mathrm{des}}$ satisfies $\{b_N^i x\} \in (1 - \delta, 1)$, so none of these $\lfloor N / 2 \rfloor + 1$ points lie in the initial complement $[0, 1 - \delta)$. Evaluating the star supremum at $u = 1 - \delta \in (0, 1]$ gives

~~~math
D_N^\star(x; b_N)
\ge (1 - \delta) - \frac{\#\{0 \le i < N : \{b_N^i x\} \in [0, 1 - \delta)\}}{N}
\ge (1 - \delta) - \frac{N - (\lfloor N / 2 \rfloor + 1)}{N}
= \frac{\lfloor N / 2 \rfloor + 1}{N} - \frac{1}{8 N}.
~~~

* **All short horizons $N \ge 3$ (parity check):**
  * For odd $N = 2 m + 1$ ($m \ge 1$, starting at $N = 3$ where $I_{\mathrm{des}} = \{1, 2\}$): $\lfloor N / 2 \rfloor + 1 = (N + 1) / 2$, so the bound equals $1/2 + 1/(2 N) - 1/(8 N) = 1/2 + 3/(8 N) > 1/2$ (at $N = 3$: $2/3 - 1/24 = 5/8 = 0.625$).
  * For even $N = 2 m$ ($m \ge 2$, starting at $N = 4$ where $I_{\mathrm{des}} = \{1, 2, 3\}$): $\lfloor N / 2 \rfloor + 1 = N / 2 + 1$, so the bound equals $1/2 + 1/N - 1/(8 N) = 1/2 + 7/(8 N) > 1/2$ (at $N = 4$: $3/4 - 1/32 = 23/32 = 0.71875$).
  * At $N = 2$, $i = 2$ is absent from $\{0, 1\}$, so $N \ge 3$ is sharp for this mechanism.

**Step 3 (Bit length).** Because $1 \le q \le M = O_x(N^6)$, we have $\log_2(2 A q) = O_x(\log N)$. Minimality of $k$ gives $T_k < T_1 (16 N |x - \bar{x}| (2 A q)^N + 2)$, hence $k = O_x(N \log N)$ and

~~~math
\ell(b_N) = \ell(A q T_k) = N \log_2(2 A q) + O_x(\log N) \le 6 N \log_2 N + O_x(N) = O_x(N \log N).
~~~

---

## 4. Composition with `GF-697 §4` at the exact threshold `1/2`

**Corollary D3 (Paper proof).** *For every fixed real quadratic irrational $x$, compiling the singleton list generator $G(N) = [b_N]$ ($N \ge 3$) and $G(1) = G(2) = []$ (from Theorem D2 or from [D0-blind.md](../../../reviews/phase98/D0-blind.md)) through [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) produces one deterministic stateless binary polynomial-time permutation $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ with binary polynomial-time inverse $\pi^{-1} : \mathbb{Z}_{\ge 2} \to \mathbb{Z}_{\ge 1}$ such that:*

1. *Every base $b \ge 2$ satisfies the linear inverse bound $1 \le \pi^{-1}(b) \le 2(b - 1)$.*
2. *Every trial $j \ge 1$ outputs either an ordinary base $\pi(j) \le 2 j$ ($\ell(\pi(j)) \le \ell(j) + 1$) or an active base $b_N$ at some horizon $N \le \ell(4 j)^2$ with output bit length $\ell(\pi(j)) = O_x(N \log N) = O_x(\ell(j)^2 \log \ell(j))$, polynomial in $\ell(j)$.*
3. *Forward evaluation at $j$ runs in time $O_x(\ell(j)^{14} (\log \ell(j))^2)$ (via D1 + D2) or $O_x(\ell(j)^6 (\log \ell(j))^2)$ (via D0), and inverse evaluation at $b$ runs in the same polynomial bound in $\ell(b)$.*
4. *For all four discrepancy scans (star/extreme $\times$ instantaneous/persistent) at the **exact** threshold $\varepsilon = 1/2$ (and every $0 < \varepsilon \le 1/2$),*

~~~math
1 \le J_\pi(N, 1/2) \le s_{N-2} = 2(N - 2) \cdot 2^{\lceil \sqrt{N} \rceil} \quad (\forall N \ge 3),
\qquad
\lim_{N \to \infty} \frac{\ln J_\pi(N, 1/2)}{N} = 0 < \frac{1}{2} \le I(1/2).
~~~

**Verification of `GF-697 §4` hypotheses.** Each request $u = N - 2 \ge 1$ ($N \ge 3$) receives the strictly increasing even slot $s_u = 2 u \cdot 2^{\lceil \sqrt{N} \rceil}$. Since $\lceil \sqrt{N} \rceil \ge 2$ for $N \ge 3$, $s_u \ge 4 u$ holds everywhere. Generating all slots through $V$ ($V = 4 j$ forward, $V = 2(b - 1)$ inverse) requires running $G(N)$ only for $N \le \ell(V)^2$, because any $N > \ell(V)^2$ has $\lceil \sqrt{N} \rceil \ge \ell(V) + 1$ and hence $s_u \ge 4 \cdot 2^{\ell(V)} > 4 V > V$. Every $b_N$ has $D_N^\star(x; b_N) > 1/2$, which transfers immediately to instantaneous extreme, persistent star, and persistent extreme failure at $\varepsilon = 1/2$. No distinctness promise on $(b_N)$ and no $b_N \le 2^N$ cap are required by `GF-697 §4`. Under the [GF-696](../../phase96/Resources/README.md) plain description machine, one fixed program also achieves $C_x^t(N, 1/2; \lceil c_x N \log_2 N \rceil) = O_x(1)$ for sufficiently large fixed $c_x$ (noting explicitly that the output bit cap is superlinear $\Theta_x(N \log N)$, unlike the linear cap of `GF-708` below $1/2$).

---

## 5. Classification table and fixed-base bridge comparison

### 5.1 Method classification across Package D and its Phase 97 baselines

| Construction | Field / unit | Orbit side | Controlled times | Threshold & convention | Horizon | Base bits $\ell(b_N)$ | Bit complexity | Candidates | Evidence |
|---|---|---|---|---|---|---:|---|---:|---|
| [GF-708 §2.2](../../phase97/NativeSearch/README.md#22-unconditional-polynomial-time-defeat-below-tolerance-12) | Any real quad., norm $+1$ | One-sided ($s$) | $\lfloor N/2 \rfloor$ odd | Any fixed $\varepsilon < 1/2$ ($D_N^\star, D_N$) | $N \ge N_0(x, \varepsilon)$ | $N\log_2(2A) + O_x(\log N)$ | $O_x(N^2)$ | `1` | Paper proof |
| [GF-708 §2.3](../../phase97/NativeSearch/README.md#23-solving-the-height-capped-2n-two-gap-search-relation-when-a--1) | Real quad. $A = 1$, norm $+1$ | One-sided ($s$) | $\lfloor(N - r_0 + 1)/2\rfloor$ odd | Surrogate $> 3/8$, true $> 7/16$ ($D_N$, $b \le 2^N$) | $N \ge N_0(x)$ | $\le N + 1$ ($b \le 2^N$) | $O_x(N^2)$ | `1` | Paper + finite bridge |
| **Package D: D1 + D2** | **Any real quad., norm $+1$** | **One-sided ($s$)** | **$\lfloor N/2 \rfloor$ odd $+ \{2\}$** | **Strict $> 1/2 + \Theta(1/N)$ ($D_N^\star, D_N$)** | **All $N \ge 3$** | **$O_x(N \log N)$ (no $2^N$ cap)** | **$O_x(N^6 (\log N)^2)$** | **$\le 2^{47} C N^6$** | **Paper proof** |
| **Package D: D0** ([D0-blind.md](../../../reviews/phase98/D0-blind.md)) | **Any real quad., norm $+1$** | **One-sided ($s$)** | **$\lfloor N/2 \rfloor$ odd $+ \{2\}$** | **Strict $> 1/2 + \Theta(1/N)$ ($D_N^\star, D_N$)** | **All $N \ge 3$** | **$O_x(N \log N)$ (no $2^N$ cap)** | **$O_x((N \log N)^2)$** | **`1` (no search)** | **Paper proof** |
| Fixed-base [Phase 88](../../phase88/Radices/SharedFibre.md) | $\pi, \log(a/c), \arctan(1/2)$ | Full orbit | All $0 \le i < N$ | Lower gap $1 - D_N \gg \frac{\log N}{\log b} G(N) / N$ | Fixed $b \le N / G(N)$ | Fixed $b$ (not $b_N$) | Non-algorithmic | Fixed $b$ | Paper proof |

### 5.2 Bridge comparison with fixed-base Phase 88 (`SharedFibre.md`)

In every Package D construction, the base $b_N$ **depends on $N$** and grows superexponentially ($\ell(b_N) = \Theta_x(N \log N)$). By contrast, [Phase 88 SharedFibre.md](../../phase88/Radices/SharedFibre.md) analyzes a **single fixed base** $b \ge 2$ (uniformly up to $b \le N / G(N)$ with $G(N) = (\log N)^{3/2} / \log \log N$) across growing horizons $N$, proving a lower bound on $1 - D_N(z; b)$ (and $\gg G(N)$ digit changes) along one fixed orbit $\{b^i z\}_{0 \le i < N}$.

**Exact missing relation and why changing-base trace data impose no fixed-base condition:**

1. *Finite-horizon breakdown at any fixed base $b_0$:* Suppose we fix a single norm-$+1$ trace base $b_0 = A q (u^k + u^{-k})$ and let $N \to \infty$. The odd-index conjugate error $\delta_i$ grows by a factor $(2 A q)^2 \ge 4$ every two steps and satisfies $|\delta_i| = (A q)^i |x - \bar{x}| \sum_{r=0}^{(i-1)/2} \binom{i}{r} u^{-k(i - 2r)}$. Once $i$ exceeds the finite cutoff $N_1(b_0) := \lfloor (k \ln u - \ln |x - \bar{x}|) / \ln(2 A q) \rfloor + 1 = O_x(\log b_0)$, the error bound surpasses $1/2$ and the trace pairing ceases to localize $\{b_0^i x\} \pmod 1$. Thus the trace identity gives information only on an initial prefix $i \le O_x(\log b_0)$ of a fixed base $b_0$, and imposes **no** verifiable necessary condition on the asymptotic tail $\{b_0^i x\}_{i \ge N_1(b_0)}$.
2. *Direction of logical implication on passing ranges:* Exhibiting a horizon-dependent failing base $b_N$ proves only an **upper bound** $F(N, 1/2) \le b_N$ on the least failing base (equivalently, an upper bound on the trial index $J_\pi(N, 1/2)$). Proving fixed-base normality (or even $D_N(x; b_0) \to 0$, or diverging lower passing ranges at a fixed tolerance) requires ruling out failures for **all** large $N$ at a **single** fixed $b_0$, which no sequence $(b_N)$ with $b_N \to \infty$ can imply.
3. *No benchmark transfer:* Consequently, any inference replacing a fixed base $b_0$ by a horizon-dependent sequence $b_N$ is invalid, and zero fixed-base digit-density conclusions or benchmark status changes follow.

---

## 6. Exact independent finite certificate and negative controls

[verify.py](verify.py) executes seven zero-float exact verification stages (using `fractions.Fraction`, `math.isqrt`, and `math.comb` only; zero `float` literals or calls, checked via AST) and matches [expected.txt](expected.txt) byte-for-byte under both `python3 -I -B` and `python3 -I -B -O`:

~~~sh
python3 -I -B notes/phase98/HalfThreshold/verify.py
python3 -I -B -O notes/phase98/HalfThreshold/verify.py
~~~

* **`verify.py`:** `38,187` bytes, `0` CR bytes, SHA-256 `e05ce6afe7f66945a6b5c5625ecee84c17ee2f099c32cabea0195e68a6ce17b7`.
* **`expected.txt`:** `3,621` bytes, `0` CR bytes, SHA-256 `d28f98be3839b3560e33477bc43e8527cc37f06fa2a5eeff9eec80c640c0d93d`.

### 6.1 Summary of verified finite certificates

1. **`[1] D1_INEQUALITIES`:** Checks $\|m \alpha\| > 1 / (C m)$ for $1 \le m \le 200$ across five monic and non-monic quadratic irrationals (`1,000` exact checks), plus exact rational verification of the tent tail bound ($2 / (9 r K) < r / 4$), Cauchy recursion ($2 / H_j + 4 v_{j-1} \le v_j^2$), and exact closed forms $M / C = 2^{23} c^6 N^6$ ($d = 2$: $72$ bits at $c = 16, N = 16$) and $M / C = 3 \cdot 2^{125} c^{24} N^{24}$ ($d = 4$: $343$ bits at $c = 32, N = 16$).
2. **`[2] D2_CANDIDATE_18` (all 18 one-sided examples):** Reproduces every `(q, bits, hits)` triple on $\sqrt{2}$, $\sqrt{3}$, and $-\sqrt{3}/2$ for $N \in \{5, 8, 9, 16, 25, 32\}$ while independently certifying **exact signed orbit floors** (without relying on the trace formula, and without taking `abs(x)` on negative roots), full $N$-point outward-bracketed star discrepancy $D_N^\star(x; b) \ge \frac{\lfloor N / 2 \rfloor + 1}{N} - \frac{1}{8 N} > \frac{1}{2}$, and exact trace-pairing floor identity for $N \le 9$:

| Source $x$ | $(D, A, s)$ | $N = 5$ ($q$ / bits / $D_N^\star$ PPM) | $N = 8$ | $N = 9$ | $N = 16$ | $N = 25$ | $N = 32$ |
|---|---|---:|---:|---:|---:|---:|---:|
| $\sqrt{2}$ | $(2, 1, +1)$ | `13` / `40` / `678670..678671` | `13` / `55` / `753670..753671` | `13` / `60` / `656448..656449` | `121` / `147` / `584505..584506` | `121` / `218` / `519505..519506` | `121` / `274` / `535554..535555` |
| $\sqrt{3}$ | $(3, 1, +1)$ | `31` / `47` / `598347..598348` | `31` / `66` / `623347..623348` | `31` / `72` / `553903..553904` | `31` / `114` / `560847..560848` | `31` / `169` / `518347..518348` | `31` / `211` / `529597..529598` |
| $-\sqrt{3}/2$ | $(3, 2, -1)$ | `31` / `54` / `694872..694873` | `31` / `75` / `644872..644873` | `31` / `82` / `561539..561540` | `31` / `132` / `559195..559196` | `44` / `208` / `518546..518547` | `44` / `260` / `545595..545596` |

3. **`[3] D2_GENERAL_SHORT_HORIZONS` (14 short-horizon checks):** Certifies $N = 3$ (theoretical floor $5/8 = 0.625$) and $N = 4$ (theoretical floor $23/32 = 0.71875$) with exact trace-pairing cross-check across $\pm\sqrt{2}$, non-monic $\pm\sqrt{2}/2$, nonzero-trace $\varphi$ and $\bar{\varphi}$, and negative non-monic $(1 - \sqrt{3})/2$ (all 14 certifying $D_N^\star > 1/2$, with exact reflection symmetry between conjugate roots).
4. **`[4] D0_BLIND_COMPARISON` (6 equations, 12 roots):** Independently reproduces all six rows of [D0-blind.md](../../../reviews/phase98/D0-blind.md) (`x^2 - 2`, `x^2 - x - 1`, `3 x^2 - 2` at $N = 15, 16$, exact bit lengths `1862, 1992, 1656, 1794, 10380, 11029`) and certifies direct-orbit $D_N^\star > \frac{\lfloor N / 2 \rfloor + 1}{N} - \frac{1}{4 N} > \frac{1}{2}$ on both roots.
5. **`[5] GF697_SCHEDULE`:** Verifies the `GF-697 §4` permutation bijection on $1 \le j \le 512$, inverse bound $\pi^{-1}(b) \le 2(b - 1)$, and active slot placement through `max_slot = 96` for the D2 $\sqrt{2}$ singleton schedule $N = 3, \dots, 8$.
6. **`[6] GF708_N100_SURROGATES` (height-capped contrast):** Independently reproduces both $N = 100$ ($b \le 2^{100}$, $p = 9,905$ bits) `GF-708` surrogate checks and additionally certifies their true $D_{100}$ and $D_{100}^\star$ via `9,964`-bit outward enclosures:
   * $\sqrt{2}$: $b = 718626877583933638536009393798$, surrogate floor `49931112` ($\times 10^{-8}$), certified true $D_{100} \in [0.499311, 0.499312] < 1/2$ and $D_{100}^\star \in [0.476436, 0.476437] < 1/2$.
   * $\varphi$: $b = 1242282009792667284144565908482$, surrogate floor `49684819` ($\times 10^{-8}$), certified true $D_{100} \in [0.496848, 0.496849] < 1/2$ and $D_{100}^\star \in [0.484208, 0.484209] < 1/2$.
7. **`[7] NEGATIVE_CONTROLS` (7 fail-closed rejections):** (1) wrong steering sign $+s$ on $-\sqrt{3}/2$ at $N = 5$ $\to$ `right_window_miss`; (2) insufficient $k = 1$ on $\sqrt{2}$ at $N = 8$ $\to$ `left_window_miss`; (3) omitted scaling factor $A = 2$ on non-monic $\varphi / 2$ ($4 x^2 - 2 x - 1 = 0$, odd $q T_k$) at $N = 5$ $\to$ `left_window_miss` (noting that for $\sqrt{2}/2$ with $T_1 = 6$, $2 \mid T_k$ accidentally hides a missing $A = 2$, whereas $\varphi / 2$ with $T_1 = 3$ exposes it cleanly); (4) wrong interval side $[0, 1/(8N))$ on $-\sqrt{3}/2$ $\to$ `left_window_miss`; (5) untuned $q = 1$ on $\sqrt{2}$ at $N = 5$ $\to$ `left_window_miss`; (6) short horizon $N = 2$ rejected by onset guard $\to$ `horizon_ge_3`; (7) tighter wrong endpoint $1/64$ vs. valid $1/24$ on $\{b_3^2 \sqrt{2}\} \approx 0.019336$ at $N = 3$ rejected cleanly.
