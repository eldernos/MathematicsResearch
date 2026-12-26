# The exact lower discrepancy constant and minimax profile of binary Champernowne

**Paper proof and finite rational certificate.** Let $x = 0.11011100101\ldots$ in base two be obtained by concatenating the positive binary integers $1, 2, 3, \ldots$ without leading zeros. For the first $N$ binary shifts $\{2^n x\}$ ($0 \le n < N$), let $C_N(z)$ count shifts in $[0, z)$, let $H_N(z) = C_N(z) - N z$ be the signed residual, let $D_N^* = \sup_{0 \le z \le 1} |H_N(z)| / N$ denote star discrepancy, and let $D_N = (\sup_{0 \le z \le 1} H_N(z) - \inf_{0 \le z \le 1} H_N(z)) / N$ denote extreme interval discrepancy.

For $t, y, u, z \in [0, 1]$, write $\|y\| = \min(\{y\}, 1 - \{y\})$ for distance to the nearest integer, $(x)_+ = \max(x, 0)$, and define

~~~math
c_t(y) = \|y\| - \min(t, (2y - 1)_+) + t y, \qquad
K(u, z) = \min(u, z) - u z,
~~~

~~~math
A(t, z) = \sum_{i \ge 0} 2^{-i} \bigl( c_t(\{2^i z\}) - K(\{2^i t\}, z) \bigr), \qquad
H(t, z) = \frac{A(t, z)}{1 + t}.
~~~

Then both scaled discrepancies $(\log_2 N) D_N^*$ and $(\log_2 N) D_N$ share the exact limit set $[M, 2/3]$ and common lower limit

~~~math
\liminf_{N \to \infty} (\log_2 N) D_N^*
= \liminf_{N \to \infty} (\log_2 N) D_N
= M
= \min_{0 \le t \le 1} \max_{0 \le z \le 1} H(t, z),
~~~

and the exact integer/rational minimax verifier [certify_minimax.py](certify_minimax.py) (frozen output [certify_minimax_expected.txt](certify_minimax_expected.txt)) discovers and certifies the strict rational enclosure $l < M < h < 1/3$ with

~~~math
l = \frac{218690017774546328641196581967999048619271325156667}{659786475055970105160224199809619973047623874510848},
~~~

~~~math
h = \frac{11271197691640026056858642171909171658477884743957685618780843}{34005135992502139309097510750440808641707290797385074652217344}.
~~~

In decimal form,

~~~math
0.33145574521817034173 < l < M < h < 0.33145574521817042755,
~~~

with enclosure width $h - l < 8.59 \times 10^{-17}$ (strictly below $10^{-16}$, fixing the 15-digit prefix $0.331455745218170$ and narrowing the 16th decimal digit to $\{3, 4\}$) and strict margin below one third

~~~math
\frac{1}{3} - M > \frac{1}{3} - h > 0.001877588115 > 0.
~~~

## Scope and evidence labels

- Base commit: `f519356f63835d3eddab59d200c8699a36070ed0` (strictly blind Package A1 reconstruction from [GF-639](../../phase89/Persistence/Profile.md), [GF-564](../../phase65/w1-x-wildcard-opus.md), [Sharp review](../../../reviews/phase89/Sharp.md), and [CH-final review](../../../reviews/phase89/CH-final.md); zero external input).
- Cross-model or agent review is **not** independent human peer review. Finite digit evaluations at concrete cutoffs $N$ are finite falsification measurements only and are never used as asymptotic evidence.

| Assertion | Scope and quantifiers | Evidence label |
| --- | --- | --- |
| Identity $A(t, z) = -F(t, z)$, time factor $1 + t$, whole-sum sign $A(t, z) \ge 0$ | $\forall (t, z) \in [0, 1]^2$ | Paper proof |
| Common limit set $[M, 2/3]$ and common $\liminf = M$ for $(\log_2 N) D_N^*$ and $(\log_2 N) D_N$ | Limit as $N \to \infty$ over integers $N \ge 1$ | Paper proof |
| Wrap continuity, sharp tail bound $H - H_n \le (2/3) 2^{-n}$, sharp $t$-Lipschitz constant $L_{n, t} = n + 2 - 2^{1-n}$, orbit-constrained $z$-Lipschitz upper bound $L_{n, z}$ | $\forall n \ge 1,\; \forall (t, z) \in [0, 1]^2$ | Paper proof |
| Two-sided rational minimax enclosure $l < M < h < 1/3$ | Explicit finite dyadic partitions of $[0, 1]$ | Paper proof + Finite certificate |
| Strict minimax duality gap $\max_{0 \le z \le 1} \min_{0 \le t \le 1} H(t, z) \le h' < l < M$ | Explicit finite dyadic partitions of $[0, 1]$ | Paper proof + Finite certificate |
| Six-level strict cascade $\Psi(1/3) = 1/3 > \Psi(10/31) > \cdots > \Psi(t^{(4)}) > H(t^{(4)}, z^{(4)}) > \Psi(t^{(5)})$, exact $z$-slope refutation $H(t^{(4)}, z^{(4)}) < \Psi(t^{(4)})$, and Sturmian $t$-drift lemma / unique-maximizer corollary | Exact rational periodic orbits, closed 15-line Level-0 cover, and global $z$-covers | Paper proof + Finite certificate |
| Irrationality / Sturmian aperiodicity of the exact global minimax pair $(t^*, z^*)$ and of $M$ | Global minimizer of $\Psi$ on $[0, 1]$ | Open |

---

## 1. Profile identity, exact time normalization, and whole-sum sign proof

### 1.1 Verification of $A(t, z) = -F(t, z)$ against equation (1) of GF-639

In [GF-639, equation (1)](../../phase89/Persistence/Profile.md), the signed partial-width profile on $[0, 1]^2$ is

~~~math
F(t, z) = -T(z) + \sum_{d \ge 0} 2^{-d} B(t, \{2^d z\}) + \sum_{j \ge 0} 2^{-j} K(\{2^j t\}, z),
~~~

where $T(z) = \sum_{i \ge 0} 2^{-i} \|2^i z\|$ is the Takagi function and $B(t, y) = \min(t, (2y - 1)_+) - t y$. Since $\|\cdot\|$ has period $1$, $\|2^i z\| = \|\{2^i z\}\|$ for every $i \ge 0$ and every $z \in [0, 1]$. For every $t, y \in [0, 1]$,

~~~math
\|y\| - B(t, y) = \|y\| - \min(t, (2y - 1)_+) + t y = c_t(y).
~~~

On $[0, 1]^2$ the summands satisfy $0 \le \|y\| \le 1/2$, $|B(t, y)| \le 1/2$, and $0 \le K(u, z) \le 1/4$, so all three geometric series in $F(t, z)$ converge absolutely and uniformly. Re-indexing all three sums by $i \ge 0$ and combining termwise yields

~~~math
-F(t, z)
= \sum_{i \ge 0} 2^{-i} \bigl( \|\{2^i z\}\| - B(t, \{2^i z\}) - K(\{2^i t\}, z) \bigr)
= \sum_{i \ge 0} 2^{-i} \bigl( c_t(\{2^i z\}) - K(\{2^i t\}, z) \bigr)
= A(t, z)
~~~

identically on $[0, 1]^2$. Checking all four boundary edges with $\{x\} = x - \lfloor x \rfloor \in [0, 1)$:

- At $z = 0$ and $z = 1$, $\{2^i z\} = 0$, $c_t(0) = 0$, $K(\{2^i t\}, 0) = 0$, and $K(\{2^i t\}, 1) = \{2^i t\} - \{2^i t\} = 0$, so $A(t, 0) = A(t, 1) = 0 = -F(t, 0) = -F(t, 1)$.
- At $t = 0$, $c_0(y) = \|y\|$ and $K(0, z) = 0$, so $A(0, z) = T(z) = -F(0, z)$ and $H(0, z) = T(z)$.
- At $t = 1$, $\{2^i \cdot 1\} = 0$ gives $K(0, z) = 0$; on $0 \le y \le 1/2$ one has $c_1(y) = y - 0 + y = 2\|y\|$, and on $1/2 \le y < 1$ one has $c_1(y) = (1 - y) - (2y - 1) + y = 2(1 - y) = 2\|y\|$. Hence $A(1, z) = 2 T(z) = -F(1, z)$ and

~~~math
H(1, z) = \frac{A(1, z)}{1 + 1} = T(z) = H(0, z).
~~~

### 1.2 Preservation of the exact time normalization $1 + t$

Let $T_s = (s - 1) 2^s + 1$ ($s \ge 0$) be the cumulative binary digit count through complete bit-width $s$, with $T_0 = 0$. Every integer cutoff $N \ge 1$ lies in a unique width $r \ge 1$ with $T_{r-1} \le N < T_r$. Put $L = 2^{r-1}$. Writing $N - T_{r-1} = r A + f$ with integers $0 \le A < L$ and $0 \le f < r$, set $t_N = A / L \in [0, 1)$. (In [GF-564, §2](../../phase65/w1-x-wildcard-opus.md), the integer containing digit $N + 1$ is $2^{r-1} + A = L(1 + t_N)$, so the normalized block parameter is $y_N = 1 + t_N \in [1, 2)$.) Then

~~~math
N = T_{r-1} + r A + f = (r - 2) L + 1 + r L t_N + f = L \bigl( r (1 + t_N) - 2 \bigr) + 1 + f.
~~~

Because the leading residual amplitude is $H_N(z) = -L A(t_N, z) + O(r^2)$ while the elapsed shift count is $N \sim r L (1 + t_N)$ ($r L$ digits from completed widths $1, \ldots, r - 1$ plus $r L t_N$ digits from the first $A = t_N L$ integers of width $r$) and $\log_2 N = r + O(\log r)$, multiplying $-H_N(z) / N$ by $\log_2 N$ cancels $r L$ and leaves the exact denominator $1 + t_N$ in $H(t, z) = A(t, z) / (1 + t)$. This denominator also ensures continuous width transition $H(1, z) = H(0, z) = T(z)$ as $t_N \to 1^-$ at the end of width $r$ and resets to $t_N = 0$ at the start of width $r + 1$.

### 1.3 Why the whole-sum sign proof $A(t, z) \ge 0$ is required

1. **Failure of termwise sign estimates.** Pointwise nonpositivity of $B(t, y)$ is false: at $(t, y) = (1/2, 3/4)$,

~~~math
B\left(\frac{1}{2}, \frac{3}{4}\right) = \min\left(\frac{1}{2}, \frac{1}{2}\right) - \frac{3}{8} = \frac{1}{8} > 0.
~~~

Even more strongly, a single combined summand $a_i(t, z) = c_t(\{2^i z\}) - K(\{2^i t\}, z)$ of $A(t, z)$ can be strictly negative: at $(t, z) = (3/4, 7/8)$ and $i = 0$, one has $c_{3/4}(7/8) = 1/32$ and $K(3/4, 7/8) = 3/32$, so $a_0(3/4, 7/8) = -1/16 < 0$. The positive contributions at $i = 1$ ($+1/8$) and $i = 2$ ($+7/32$) along the doubling orbit restore $A(3/4, 7/8) = 9/32 > 0$.

2. **Whole-sum quadratic Lyapunov proof.** Put $g(y) = 2 y (1 - y)$ on $[0, 1]$, noting $g(0) = g(1) = 0$ so $g(\{x\})$ is continuous across all integers.
   - For $0 \le y \le 1/2$: $c_t(y) = (1 + t) y \ge y$ and $g(y) - g(2y)/2 = 2y(1 - y) - 2y(1 - 2y) = 2y^2$, so

~~~math
c_t(y) + \frac{1}{2} g(\{2y\}) - g(y) \ge y - 2y^2 = y(1 - 2y) \ge 0.
~~~

   - For $1/2 \le y \le 1$: $\min(t, 2y - 1) - t y$ is affine on $t \le 2y - 1$ (slope $1 - y \ge 0$) and on $t \ge 2y - 1$ (slope $-y < 0$), so its maximum over $t \in [0, 1]$ occurs at $t = 2y - 1$ and equals $(2y - 1)(1 - y)$. Hence $c_t(y) \ge (1 - y) - (2y - 1)(1 - y) = 2(1 - y)^2$. Since $\{2y\} = 2y - 1$ on $[1/2, 1)$ (and $g(\{2\}) = 0 = g(1)$ at $y = 1$), $g(y) - g(\{2y\})/2 = 2y(1 - y) - (2y - 1)(2 - 2y) = 2(1 - y)^2$, giving

~~~math
c_t(y) + \frac{1}{2} g(\{2y\}) - g(y) \ge 0.
~~~

Summing $2^{-i} c_t(\{2^i z\}) \ge 2^{-i} g(\{2^i z\}) - 2^{-i-1} g(\{2^{i+1} z\})$ for $0 \le i < m$ telescopes to $g(z) - 2^{-m} g(\{2^m z\}) \to g(z)$ as $m \to \infty$. Meanwhile $K(u, z) \le z(1 - z)$ for all $u \in [0, 1]$ implies $\sum_{i \ge 0} 2^{-i} K(\{2^i t\}, z) \le 2 z(1 - z) = g(z)$. Subtracting proves $A(t, z) \ge 0$ (equivalently $F(t, z) \le 0$) on all of $[0, 1]^2$.

3. **Collapse of star and extreme discrepancy onto one profile.** In general, the scaled star discrepancy tracks $\max_{0 \le z \le 1} |H(t, z)|$, whereas the scaled extreme discrepancy tracks the oscillation $\max_{0 \le z \le 1} H(t, z) - \min_{0 \le z \le 1} H(t, z)$. Only because $A(t, z) \ge 0$ everywhere and $A(t, 0) = 0$ do we have $\min_{0 \le z \le 1} H(t, z) = 0$, collapsing both functionals onto the common profile

~~~math
\Psi(t) = \max_{0 \le z \le 1} H(t, z).
~~~

### 1.4 Exact decomposition and closed-form lower slice at $z = 1/2$

Define the upper-half excess $E(t, y) = 0$ for $0 \le y < 1/2$ and $E(t, y) = K(t, 2y - 1)$ for $1/2 \le y \le 1$ (note $E(t, 1/2) = K(t, 0) = 0$, so $E$ is continuous on $[0, 1]^2$). Direct algebra on $y \le 1/2$ and $y \ge 1/2$ gives

~~~math
c_t(y) = (1 + t) \|y\| - E(t, y),
~~~

and therefore

~~~math
H(t, z) = T(z) - \frac{1}{1 + t} \sum_{i \ge 0} 2^{-i} \bigl( E(t, \{2^i z\}) + K(\{2^i t\}, z) \bigr).
~~~

Since every term in the sum is nonnegative and $T(z) \le 2/3$ with equality at $z = 1/3$, we have $H(t, z) \le 2/3$ everywhere, $\Psi(0) = \Psi(1) = 2/3$, and $\Psi(t) < 2/3$ for $0 < t < 1$ (since $H(t, 0) = H(t, 1) = 0$ and $K(t, z) > 0$ for $0 < z < 1$). At $z = 1/2$, $K(u, 1/2) = \|u\| / 2$ for all $u \in [0, 1]$, so

~~~math
H\left(t, \frac{1}{2}\right) = \frac{1}{2} - \frac{T(t)}{2(1 + t)}.
~~~

For $0 \le t \le 1/3$, $T(t) = t + T(2t)/2 \le t + 1/3 \le (1 + t)/2$; for $1/3 \le t \le 1$, $T(t) \le 2/3 \le (1 + t)/2$, with unique equality at $t = 1/3$. Thus $\Psi(t) \ge H(t, 1/2) \ge 1/4$ for all $t \in [0, 1]$, already sharpening the preliminary hand bound $1/6$.

---

## 2. Common lower limit, limit set, uniform residual error, integer cutoffs, and non-interchangeability of quantifiers

### 2.1 Explicit uniform residual error

Let $N \in [T_{r-1}, T_r)$ with $L = 2^{r-1}$ and $N = T_{r-1} + r A + f$ ($0 \le A < L$, $0 \le f < r$, $t_N = A / L$). Two independent routes bound $\sup_{0 \le z \le 1} |H_N(z) + L A(t_N, z)|$:

1. **Mesh-free bound ([GF-564, Lemma 1](../../phase65/w1-x-wildcard-opus.md) at $b = 2$).** With $y_N = 1 + t_N$, $\Phi_{2, 1+t_N}(z) = F(t_N, z) = -A(t_N, z)$ and $H_N(1) = 0 = A(t_N, 1)$, so for every $N \ge 1$ and every $z \in [0, 1]$,

~~~math
\bigl| H_N(z) + L A(t_N, z) \bigr| < r^2 + 3r.
~~~

2. **Dyadic grid plus monotonicity ([GF-639, equation (2)](../../phase89/Persistence/Profile.md)).** Choosing $k = \lfloor r / 2 \rfloor$ and $u = k - 1$ ($Q = 2^k$, $r \ge 4$), equation (2) gives $|H_N(m/Q) - \Delta(m/Q) + L A(t_N, m/Q)| \le Q + 3r + 2$ with $|\Delta|_\infty \le T_u + (2/3) 2^u$. Monotonicity of $C_N(z)$ between adjacent grid points adds at most $N / Q$ plus $L \sup_{|z - z'| \le 1/Q} |A(t_N, z) - A(t_N, z')|$, yielding an independent $O(r 2^{r/2})$ uniform bound.

Using the sharper mesh-free error $E_N < r^2 + 3r$ together with $A(t_N, z) \ge 0$ and $A(t_N, 0) = 0$:

- $\sup_{0 \le z \le 1} |L A(t_N, z)| = L (1 + t_N) \Psi(t_N)$, so $|N D_N^* - L (1 + t_N) \Psi(t_N)| \le E_N < r^2 + 3r$.
- $\sup_{0 \le z \le 1} H_N(z) \in [0, E_N]$ and $\inf_{0 \le z \le 1} H_N(z) \in [-L(1 + t_N)\Psi(t_N) - E_N, -L(1 + t_N)\Psi(t_N) + E_N]$, so $|N D_N - L (1 + t_N) \Psi(t_N)| \le 2 E_N < 2 r^2 + 6r$.

Now observe that for every $N \in [T_{r-1}, T_r)$ with $r \ge 4$,

~~~math
N - (r - 2) L (1 + t_N) = 2 L t_N + 1 + f \ge 1 > 0,
~~~

and $2^{r-1}(r - 2) < N \le 2^r r$, whence $r - 1 + \log_2(r - 2) < \log_2 N \le r + \log_2 r$ and $|r - \log_2 N| \le \log_2 r$. Therefore

~~~math
\bigl| N - L (1 + t_N) \log_2 N \bigr|
\le L (1 + t_N) |r - \log_2 N| + |-2 L + 1 + f|
\le L (1 + t_N) (\log_2 r + 2).
~~~

Dividing by $N > (r - 2) L (1 + t_N)$ and using $\Psi(t_N) \le 2/3$ yields, uniformly for all $N \in [T_{r-1}, T_r)$ ($r \ge 4$) and for both $D_N^{(*)} \in \{D_N^*, D_N\}$,

~~~math
\bigl| (\log_2 N) D_N^{(*)} - \Psi(t_N) \bigr|
< \frac{2}{3} \cdot \frac{\log_2 r + 2}{r - 2}
  + \frac{(r + \log_2 r)(2 r^2 + 6r)}{(r - 2) 2^{r-1}}
=: \varepsilon_r \to 0 \quad (r \to \infty).
~~~

### 2.2 Genuine integer cutoffs approaching any requested $t \in [0, 1]$ and limit-set proof

Section 3 proves that $A$ (hence $H$) is jointly continuous on $[0, 1]^2$. Because $[0, 1]$ is compact, $\Psi(t) = \max_{0 \le z \le 1} H(t, z)$ is well-defined and continuous on $[0, 1]$: for all $t, t' \in [0, 1]$,

~~~math
|\Psi(t) - \Psi(t')| \le \max_{0 \le z \le 1} |H(t, z) - H(t', z)|.
~~~

With $M = \min_{0 \le t \le 1} \Psi(t)$ and $\max_{0 \le t \le 1} \Psi(t) = \Psi(0) = \Psi(1) = 2/3$, the image $\Psi([0, 1])$ is the closed interval $[M, 2/3]$.

Given any requested $t \in [0, 1]$, define for each width $r \ge 2$ ($L_r = 2^{r-1}$) and any $f_r \in \{0, \ldots, r - 1\}$:

~~~math
A_r(t) = \min\bigl( \lfloor L_r t \rfloor, L_r - 1 \bigr) \in \{0, 1, \ldots, L_r - 1\}, \qquad
N_r(t) = T_{r-1} + r A_r(t) + f_r.
~~~

Then $N_r(t)$ is a genuine integer in $[T_{r-1}, T_r)$ whose relative cut $t_{N_r(t)} = A_r(t) / L_r$ satisfies $0 \le t - t_{N_r(t)} < 2^{-(r-1)}$ when $0 \le t < 1$, and $t_{N_r(1)} = 1 - 2^{-(r-1)}$ when $t = 1$. Thus $|t_{N_r(t)} - t| \le 2^{-(r-1)} \to 0$ for every $t \in [0, 1]$. By continuity of $\Psi$ and $\varepsilon_r \to 0$, $(\log_2 N_r(t)) D_{N_r(t)}^{(*)} \to \Psi(t)$, so every value in $[M, 2/3]$ is a limit point of both scaled discrepancies. Conversely, any sequence of integers $N_j \to \infty$ has widths $r_j \to \infty$ and bounded cuts $t_{N_j} \in [0, 1)$; passing to a convergent subsequence $t_{N_{j_q}} \to t_\infty \in [0, 1]$ forces $(\log_2 N_{j_q}) D_{N_{j_q}}^{(*)} \to \Psi(t_\infty) \in [M, 2/3]$ (using $\Psi(1^-) = \Psi(1) = 2/3$ when $t_\infty = 1$). Hence both limit sets equal $[M, 2/3]$ and both lower limits equal $M$.

### 2.3 Strict minimax duality gap: $\min$ and $\max$ cannot be interchanged

The quantifiers in $M = \min_{0 \le t \le 1} \max_{0 \le z \le 1} H(t, z)$ are never interchanged above, and in fact interchanging them yields a **strictly smaller** constant. Because $z \mapsto H(t, z)$ has multiple competing Takagi peaks that trade dominance as $t$ varies, $(t, z) \mapsto H(t, z)$ has no global pure-strategy saddle point. Define the reversed-quantifier value

~~~math
M' = \max_{0 \le z \le 1} \min_{0 \le t \le 1} H(t, z).
~~~

In `[CHECK 08]`, [certify_minimax.py](certify_minimax.py) constructs an explicit 50-leaf dyadic $z$-partition of $[0, 1]$ assigning each $z$-subinterval $J_{d, m}$ a single dyadic witness $t_{d, m} \in 2^{-15} \mathbb{Z} \cap [0, 1]$ with $\max_{z \in J_{d, m}} H(t_{d, m}, z) \le h'$, together with an 85-leaf 1D $t$-partition lower bound $l'$ at the dyadic witness $z' = \lfloor 123 \cdot 2^{20} / 224 \rfloor / 2^{20} = 575780 / 2^{20}$, yielding the exact rational bounds

~~~math
l' = \frac{1010902532380423781}{3050426411402919936}, \qquad
h' = \frac{5517349}{16646016},
~~~

~~~math
0.331397121 < l' \le M' \le h' < 0.331451622 < 0.331455745 < l < M.
~~~

Using only the lower certificate $M > l$ and the upper certificate $M' \le h'$, this certifies the strict duality gap

~~~math
M - M' > l - h' > 0.00000412340067 > 4.1234 \times 10^{-6} > 0.
~~~

---

## 3. Exact truncation bounds, continuity at wraps, and partial-sum Lipschitz constants

For integer $n \ge 0$ and $(t, z) \in [0, 1]^2$, define the $n$-term partial sum and tail remainder

~~~math
A_n(t, z) = \sum_{i=0}^{n-1} 2^{-i} \bigl( c_t(\{2^i z\}) - K(\{2^i t\}, z) \bigr), \qquad
R_n(t, z) = A(t, z) - A_n(t, z), \qquad
H_n(t, z) = \frac{A_n(t, z)}{1 + t}.
~~~

### 3.1 Continuity across fractional-part wraps

For fixed $t \in [0, 1]$, $c_t(y)$ is continuous and piecewise affine on $y \in [0, 1]$ across its three subintervals $[0, 1/2]$, $[1/2, (1 + t)/2]$, and $[(1 + t)/2, 1]$:

- on $0 \le y \le 1/2$, $c_t(y) = (1 + t) y$;
- on $1/2 \le y \le (1 + t)/2$, $c_t(y) = 2 - (3 - t) y$;
- on $(1 + t)/2 \le y \le 1$, $c_t(y) = (1 - t)(1 - y)$.

At the wrap endpoints, $c_t(0) = 0$ and $\lim_{y \to 1^-} c_t(y) = (1 - t)(1 - 1) = 0$ because $0 \le t \le 1$ gives $\min(t, 1) = t$. (By contrast, for out-of-domain $t > 1$, $\min(t, 1) = 1$ gives $\lim_{y \to 1^-} c_t(y) = t - 1 \ne 0$, creating genuine jumps at interior dyadic rationals $z = m / 2^i$, tested as a negative control in `[CHECK 05]`.) Likewise, for fixed $z \in [0, 1]$, $K(u, z) = (1 - z) u$ on $0 \le u \le z$ and $K(u, z) = z(1 - u)$ on $z \le u \le 1$, so $K(0, z) = 0 = \lim_{u \to 1^-} K(u, z)$. Because both kernels vanish at $0$ and $1^-$, the $1$-periodic compositions $x \mapsto c_t(\{x\})$ and $x \mapsto K(\{x\}, z)$ are continuous across all integers $x \in \mathbb{Z}$. Consequently every $A_n(t, z)$ is jointly continuous across all dyadic wraps in $t$ and $z$, and uniform geometric convergence makes $A(t, z)$ and $H(t, z)$ jointly continuous on $[0, 1]^2$.

### 3.2 Exact asymmetric truncation and tail bounds

Re-indexing $i = n + j$ ($j \ge 0$) gives

~~~math
R_n(t, z) = 2^{-n} \Bigl( C(t, \{2^n z\}) - S(\{2^n t\}, z) \Bigr),
~~~

where $C(t, w) = \sum_{j \ge 0} 2^{-j} c_t(\{2^j w\})$ and $S(v, z) = \sum_{j \ge 0} 2^{-j} K(\{2^j v\}, z)$. Since $0 \le c_t(y) \le (1 + t) \|y\|$ and $0 \le K(u, z) \le z(1 - z) \le 1/4$, one has $0 \le C(t, w) \le (1 + t) T(w) \le \frac{2}{3}(1 + t)$ (attained at $t \in \{0, 1\}$, $w = 1/3$, and vanishing at $w = 0$) and $0 \le S(v, z) \le 2 z(1 - z) \le 1/2$ (vanishing at $v = 0$). Therefore, for all $n \ge 0$ and all $(t, z) \in [0, 1]^2$,

~~~math
-2^{1 - n} z (1 - z) \le A(t, z) - A_n(t, z) \le \frac{2}{3} (1 + t) 2^{-n},
~~~

and after dividing by $1 + t$ (noting $2 z(1 - z) / (1 + t) \le 1/2 < 2/3$),

~~~math
-\frac{2 z(1 - z)}{1 + t} 2^{-n} \le H(t, z) - H_n(t, z) \le \frac{2}{3} \cdot 2^{-n}, \qquad
\| H - H_n \|_\infty = \frac{2}{3} \cdot 2^{-n},
~~~

with exact upper equality attained for every $n \ge 0$ at $t \in \{0, 1\}$ and $z = \frac{1}{3 \cdot 2^n}$ (where $A_n$ and $A$ agree on $i < n$ while $\{2^n z\} = 1/3$ gives $R_n / (1 + t) = 2^{-n} T(1/3) = (2/3) 2^{-n}$).

### 3.3 Exact Lipschitz constants of $A_n(t, z)$ in $t$ and in $z$

Fix $n \ge 1$. Because $A_n$ is continuous across all dyadic wraps and piecewise affine in each variable with the other fixed, its Lipschitz constant in each variable equals the supremum of its piecewise slope magnitude.

1. **Sharp Lipschitz constant in $t$.** For fixed $y \in [0, 1)$, $t \mapsto c_t(y)$ has slope $+y$ when $y \le 1/2$ or $t > 2y - 1$, and slope $-(1 - y) \in (-1/2, 0)$ when $y > 1/2$ and $t < 2y - 1$. For fixed $z \in [0, 1]$, $t \mapsto -2^{-i} K(\{2^i t\}, z)$ has chain-rule slope $2^{-i} \cdot 2^i \cdot (-(1 - z)) = -(1 - z)$ when $\{2^i t\} < z$ and $+z$ when $\{2^i t\} > z$. Summing $0 \le i < n$:
   - Positive slope is at most $\sum_{i=0}^{n-1} 2^{-i} \{2^i z\} + n z \le (2 - 2^{1-n}) + n$.
   - Negative slope magnitude is at most $\sum_{i=0}^{n-1} 2^{-i} (1/2) + n(1 - z) \le (1 - 2^{-n}) + n < n + 2 - 2^{1-n}$.

   Taking $z = 1 - 2^{-2n - q}$ and any $t \in (1 - 2^{-3n - q}, 1)$ ($q \to \infty$) places every $y_i = \{2^i z\} = 1 - 2^{i - 2n - q} \to 1$ in the regime $t > 2 y_i - 1$ and satisfies the strict lower bound $\{2^i t\} = 1 - 2^i(1 - t) > 1 - 2^{i - 3n - q} \ge 1 - 2^{-(2n + 1 + q)} > z$ for all $0 \le i < n$, so $\partial_t A_n(t, z) \to n + 2 - 2^{1-n}$. Thus for all $z, t_1, t_2 \in [0, 1]$,

~~~math
\bigl| A_n(t_2, z) - A_n(t_1, z) \bigr| \le \bigl(n + 2 - 2^{1-n}\bigr) |t_2 - t_1|,
~~~

   and the constant $L_{n, t} = n + 2 - 2^{1-n}$ is exact.

2. **Lipschitz upper bounds in $z$.** For fixed $t \in [0, 1]$, $z \mapsto 2^{-i} c_t(\{2^i z\})$ has chain-rule slope $2^{-i} \cdot 2^i c_t'(\{2^i z\}) = c_t'(\{2^i z\})$, while $z \mapsto -\sum_{i=0}^{n-1} 2^{-i} K(\{2^i t\}, z)$ has slope in $[-(2 - 2^{1-n}), 2 - 2^{1-n}]$.
   - Since $|c_t'(y)| \le 3 - t$ for $t > 0$ (and $1$ for $t = 0$), an immediate global upper bound is $|A_n(t, z_2) - A_n(t, z_1)| \le ((3 - t)n + 2 - 2^{1-n}) |z_2 - z_1| \le (3n + 2 - 2^{1-n}) |z_2 - z_1|$. Notice at $n = 1$ and $t \to 0^+$, the steep middle branch $y \in (1/2, (1+t)/2)$ has slope $-(3 - t) \to -3$, refuting any naive slope-$2$ assumption.
   - **Sharper doubling-orbit upper bound for $n \ge 2$.** Positive slopes satisfy $c_t'(y) \le 1 + t \le 2$ everywhere, so $\sum_{i=0}^{n-1} c_t'(\{2^i z\}) \le 2n$ on every affine piece. For negative slopes, put $a = 1 - t \in [0, 1]$ and compare $c_t'$ against baseline $-2$: on $(0, 1/2)$ the slope is $1 + t = 2 - a \ge 1$ (recovering $4 - a \ge +3$ relative to $-2$); on $((1 + t)/2, 1)$ the slope is $-(1 - t) = -a \ge -1$ (recovering $2 - a \ge +1$ relative to $-2$); and on the steep middle branch $U_t = (1/2, (1 + t)/2)$ ($0 < t < 1$) the slope is $-(3 - t) = -(2 + a)$, losing $a$ per step below $-2$. A maximal contiguous run of $k \ge 1$ iterates in $U_t$ requires $y_0 > 1 - 2^{-k}$ and $y_0 < (1 + t)/2 = 1 - a/2$, forcing $a < 2^{1-k}$ and bounding the run's deficit below $-2k$ by $k a < k 2^{1-k} \le 1$. If the run terminates before $i = n - 1$, its last iterate $y \in U_t = (1/2, (1 + t)/2)$ maps to $\{2y\} = 2y - 1 \in (0, t)$, and maximality of the run excludes $\{2y\}$ from $U_t$ (so $\{2y\} \in (0, t) \setminus U_t$, which away from breakpoints puts $\{2y\} \in (0, 1/2)$ since $t < (1 + t)/2$), recovering at least $+3$ relative to $-2$ — enough to pay both for the preceding deficit ($\le 1$) and for any possible terminal deficit ($\le 1$). If a terminal run has length $k < n$, at least one earlier step lies outside $U_t$ and recovers at least $2 - a$, which also dominates $k a$ (since $(2 - a) - a = 2(1 - a) \ge 0$ when $k = 1$, while $a < 2^{1-k} \le 1/2$ gives $(2 - a) - k a > 3/2 - 1 = 1/2 > 0$ when $k \ge 2$). Thus only a single steep run occupying all $n$ steps ($k = n$) can leave a net deficit below $-2n$, of size $n a < n 2^{1-n}$. Extending from affine pieces to $[0, 1]$ by continuity yields $\bigl|\sum_{i=0}^{n-1} c_t'(\{2^i z\})\bigr| \le 2n + n 2^{1-n}$ and the global $z$-Lipschitz upper bound (with no claim of optimality) $L_{n, z} = 2n + n 2^{1-n} + 2 - 2^{1-n}$:

~~~math
\bigl| A_n(t, z_2) - A_n(t, z_1) \bigr| \le \bigl(2n + n 2^{1-n} + 2 - 2^{1-n}\bigr) |z_2 - z_1|.
~~~

---

## 4. Exact dyadic-convexity minimax certification and controls

Brute-force 2D Lipschitz meshing cannot reach an enclosure width below $10^{-16}$ because the required mesh count scales like $(10^{16})^2 = 10^{32}$. Instead, [certify_minimax.py](certify_minimax.py) exploits two exact cell-convexity properties of $A(t, z)$ so that width $h - l < 8.59 \times 10^{-17}$ requires only **151** dyadic $t$-intervals and **227** dyadic $z$-intervals.

### 4.1 Upper-bound certificate via dyadic $z$-cell convexity

Fix $t \in [0, 1]$, depth $d \ge 1$, and any dyadic cell $J_{d, m} = [z_L, z_R] = [m / 2^d, (m + 1) / 2^d]$ ($0 \le m < 2^d$). Split

~~~math
A(t, z) = \tilde{A}_d(t, z) + \sum_{i \ge d} 2^{-i} c_t(\{2^i z\}), \qquad
\tilde{A}_d(t, z) = \sum_{i=0}^{d-1} 2^{-i} c_t(\{2^i z\}) - S(t, z).
~~~

- For each $0 \le i < d$, $2^i z$ traverses $[m / 2^{d-i}, (m + 1) / 2^{d-i}]$ of even denominator $2^{d-i} \ge 2$, whose open interior contains neither an integer nor a half-integer. Thus $\{2^i z\}$ moves affinely either wholly inside $[0, 1/2]$ (where $c_t(y) = (1 + t)y$ is affine) or wholly inside $[1/2, 1]$ (where $c_t(y) = (1 - y) - \min(t, 2y - 1) + t y$ is convex because $-\min(t, 2y - 1)$ is convex).
- For every $u \in [0, 1]$, $z \mapsto -K(u, z) = u z - \min(u, z)$ is convex on $[0, 1]$, so $-S(t, z)$ is convex on $[0, 1]$.

Hence $z \mapsto \tilde{A}_d(t, z)$ is **convex** on $J_{d, m}$ and attains its maximum over $J_{d, m}$ at $\{z_L, z_R\}$. At the dyadic endpoints $z_L, z_R \in 2^{-d} \mathbb{Z}$, $\{2^i z_L\} = \{2^i z_R\} = 0$ for all $i \ge d$, so $\tilde{A}_d(t, z_L) = A(t, z_L)$ and $\tilde{A}_d(t, z_R) = A(t, z_R)$ literally. Bounding $\sum_{i \ge d} 2^{-i} c_t(\{2^i z\}) \le \frac{2}{3}(1 + t) 2^{-d}$ yields the exact cell bound

~~~math
\max_{z \in J_{d, m}} H(t, z) \le \frac{\max\bigl(A(t, z_L), A(t, z_R)\bigr)}{1 + t} + \frac{2}{3} \cdot 2^{-d}.
~~~

Partitioning $[0, 1]$ into contiguous cells $\{J_{d_s, m_s}\}$ at an explicit dyadic witness $t_w \in [0, 1]$ certifies $M \le \Psi(t_w) < h$.

### 4.2 Lower-bound certificate via dyadic $t$-cell supporting lines

Fix a dyadic cell $I_{k, a} = [t_0, t_1] = [a / 2^k, (a + 1) / 2^k]$ ($0 \le a < 2^k$) and any finite set $\mathcal{Z}$ of dyadic witnesses $z = m / 2^d \in [0, 1]$. Pointwise restriction gives $\max_{0 \le z \le 1} H(t, z) \ge \max_{z \in \mathcal{Z}} H(t, z)$ for every $t \in I_{k, a}$ without interchanging $\min$ and $\max$. For each $z = m / 2^d \in \mathcal{Z}$ and all $t \in I_{k, a}$,

~~~math
A(t, z) \ge G_{k, z}(t) = \sum_{i=0}^{d-1} 2^{-i} c_t(\{2^i z\}) - \sum_{i=0}^{k-1} 2^{-i} K(2^i t - q_i, z) - 2^{1 - k} z(1 - z),
~~~

where $q_i = \lfloor a / 2^{k-i} \rfloor$ so $2^i t - q_i \in [0, 1]$ on $I_{k, a}$ (matching $K(\{2^i t_1\}, z) = 0 = K(1, z)$ when $2^i t_1 - q_i = 1$). Every term in $G_{k, z}(t)$ satisfies two unconditional affine lower bounds directly from $\min(X, Y) \le X$ and $\min(X, Y) \le Y$:

- For $y = \{2^i z\} \le 1/2$, $c_t(y) = y + y t$; for $y > 1/2$, $c_t(y) \ge (1 - y) - (1 - y) t$ and $c_t(y) \ge (2 - 3y) + y t$.
- For $u(t) = 2^i t - q_i$, $-2^{-i} K(u(t), z) \ge 2^{-i}(1 - z) q_i - (1 - z) t$ and $-2^{-i} K(u(t), z) \ge -2^{-i} z (q_i + 1) + z t$.

Selecting the tighter branch at the cell endpoints $\tau \in \{t_0, t_1\}$ produces explicit rational pairs $(\alpha_j, \beta_j)$ such that $\max_{z \in \mathcal{Z}} H(t, z) \ge \psi(t) = \max_j \frac{\alpha_j + \beta_j t}{1 + t}$ for all $t \in [t_0, t_1]$. Because each rational linear-fractional function $\frac{\alpha_j + \beta_j t}{1 + t}$ is monotone on $[t_0, t_1]$, $\psi(t)$ attains its exact minimum on $[t_0, t_1]$ over the finite candidate set consisting of $\{t_0, t_1\}$ and all pairwise intersections $\frac{\alpha_{j'} - \alpha_j}{\beta_j - \beta_{j'}} \in (t_0, t_1)$ ($\beta_j \ne \beta_{j'}$). Verifying $\min_{t \in I_{k, a}} \psi(t) > l$ on every leaf of a contiguous partition of $[0, 1]$ certifies $M > l$.

**Discovery versus verification separation.** In `certify_minimax.py`, the adaptive discovery solver evaluates $A$ using $2^{204}$-scaled integer arithmetic (`eval_A_3Q_scaled`, `maximize_z_dyadic`), whereas `verify_minimax_certificate` verifies the upper cover (`Part B`) via a separate pure-`Fraction` dyadic series evaluator (`evaluate_A_dyadic_pair_q`) and contiguous cursor checks from $0$ to $1$. On the lower cover (`Part A`), discovery and verification share the exact rational supporting-line builder `build_support_line_q` and linear-fractional minimizer `min_max_linear_fractional`; `verify_minimax_certificate` enforces `Fraction` type guards on all supplied rational fields (`l`, `h`, `tau`, `alpha`, `beta`, `tail`), checks contiguous $[0, 1]$ coverage without gaps or overlaps, and recomputes every supporting line from scratch with mandatory $K$-tail subtraction.

### 4.3 Positive and negative controls verified by `certify_minimax.py`

1. **`[CHECK 01]` AST self-audit:** Parses its own source, verifying LF-only bytes, zero `ast.Assert` nodes (guaranteeing identical execution under `-O`), zero `ast.Div` (`/`) true-division operators (excluding `int / int -> float` syntactically; all rationals use `Fraction(num, den)`), zero `float`/`complex` constants or calls, and zero floating/random imports.
2. **`[CHECK 02]` GF-639 identity and time normalization:** Checks $A(t, z) = -F(t, z)$ across $90$ exact periodic rational pairs, edge conditions $A(t, 0) = A(t, 1) = 0$, $H(0, z) = H(1, z) = T(z)$, $H(0, 1/3) = H(1, 1/3) = 2/3$, and $H(t, 1/2) = 1/2 - T(t)/(2(1 + t)) \ge 1/4$ with unique equality at $t = 1/3$.
3. **`[CHECK 03]` Sign counterexample and Lyapunov telescoping:** Verifies $B(1/2, 3/4) = 1/8 > 0$, single-term negativity $a_0(3/4, 7/8) = -1/16 < 0$ vs whole-sum positivity $A(3/4, 7/8) = 9/32 > 0$, and $297$ exact checks of $c_t(y) + g(\{2y\})/2 - g(y) \ge y(1 - 2y)_+ \ge 0$.
4. **`[CHECK 04]` Genuine finite cutoffs and two-sided residuals:** Generates literal binary Champernowne shifts through width $r = 9$ and checks $50$ genuine cutoffs $N_r(t)$ ($t \in \{0, 10/31, 1/3, 1/2, 1\}$, $f \in \{0, r - 1\}$) using the rigorous two-sided interval difference $\max(D_{\rm hi} - B_{\rm lo}, B_{\rm hi} - D_{\rm lo})$ across both model endpoints $[B_{\rm lo}, B_{\rm hi}]$: pointwise Lemma 1 residuals ($< 0.0688$ of $r^2 + 3r$), star discrepancy against $r^2 + 3r$ ($< 0.1052$, specifically $< 0.105112$), and extreme discrepancy against $2r^2 + 6r$ ($< 0.0729$, specifically $< 0.072851$).
5. **`[CHECK 05]` Wrap continuity and discontinuity negative control:** Verifies Lipschitz continuity across interior dyadic wraps at scale $2^{-70}$ ($105$ checks), and verifies that out-of-domain $t = 5/4 > 1$ produces an explicit jump discontinuity $> 1/9$ across $z = 1/2$.
6. **`[CHECK 06]` Exact tail and Lipschitz sharpness:** Checks $450$ two-sided tail enclosures, verifies exact attainment $H(t, z) - H_n(t, z) = (2/3) 2^{-n}$ at $t \in \{0, 1\}, z = 1 / (3 \cdot 2^n)$, verifies $L_{n, t} = n + 2 - 2^{1-n}$ is approached within $2^{-20}$ for $n = 1, \ldots, 5$, and verifies $|\partial_z A_1| > 2.999999$ on $(1/2, (1+t)/2)$ near $t = 0^+$.
7. **`[CHECK 07]` Certified minimax enclosure $l < M < h < 1/3$:** Blind discovery plus certificate verification across $151$ $t$-leaves and $227$ $z$-leaves, directly guarding $h - l < 8.59 \times 10^{-17} < 10^{-16}$.
8. **`[CHECK 08]` Reversed-quantifier duality gap:** Certifies $M' \in [l', h'] \subset [0.331397121, 0.331451622]$ ($85$ $t$-leaves at $z' = 575780 / 2^{20}$ and $50$ $z$-leaves) and $M - M' > l - h' > 4.1234 \times 10^{-6} > 0$.
9. **`[CHECK 09]` Deliberate corrupt-certificate rejections (10/10 rejected + 2/2 type guards):** Mutates the valid certificate and confirms `CertificateError` rejection — matching each corruption's specific failure reason — on (i) interior $t$-gap, (ii) left boundary $t$-gap, (iii) right boundary $t$-gap, (iv) overlapping duplicate $t$-leaf, (v) interior $z$-gap, (vi) omitted $-2^{1-k} z(1-z)$ $K$-tail in lower bound, (vii) omitted $(2/3) 2^{-d}$ $c_t$-tail in upper bound, (viii) supporting-line intercept inflated by $2^{-60}$, (ix) reversed-quantifier enclosure $[l', h']$ substituted for $[l, h]$ (passing `0 < l' < h'` and all $151$ lower $t$-leaves, and failing specifically on Part B's upper-cover leaf check `leaf_ub < h`), and (x) out-of-domain witness $t_w = 5/4 > 1$, plus two rational type-guard negative controls rejecting non-`Fraction` `tau` and `tail` values.
10. **`[CHECK 10]` Optimizer cascade, Level-4 $z$-slope refutation, and Sturmian drift:** Verifies the exact 15-line Level-0 proof $\Psi(1/3) = 1/3$, the strict 6-level cascade, the exact $z$-slope-drift refutation $H(t^{(4)}, z^{(4)}) < \Psi(t^{(4)})$ ($D_{27909} > 0$), the exact Level-4 $t$-drift numerator $-2573485501354569 / 4611686018427387903$ and $C$-kink threshold witness, and the unconditional Level-5 gain $\Psi(t^{(5)}) < H(t^{(4)}, z^{(4)}) - 2^{-750} < \Psi(t^{(4)}) - 2^{-750}$.

---

## 5. Candidate time cascade, Level-4 endpoint refutation, and Sturmian drift analysis

### 5.1 Six-level descending cascade and exact Level-0 proof $\Psi(1/3) = 1/3$

Zooming our exact solver across $t \in [0, 1]$ uncovered a six-level descending hierarchy of periodic binary rationals $t^{(0)}, \ldots, t^{(5)}$. Write the binary words $b_5$ for `01010`, $b_7$ for `0101010`, $b_9$ for `010101010`, $B_{51} = b_9 (b_7)^6$ (length $51$), and $B_{58} = b_9 (b_7)^7$ (length $58$):

| Level | Binary form of $t^{(j)}$ | Exact rational $t^{(j)}$ | Lower witness / maximizer status | Certified $\Psi(t^{(j)}) = \max_{0 \le z \le 1} H(t^{(j)}, z)$ |
| --- | --- | --- | --- | --- |
| $0$ | $(0.\overline{01})_2$ | $1 / 3$ | $2/7$ and $4/7 = (0.\overline{100})_2$ (exact global maximizers, tied) | $1/3 = 0.33333333333333333333333\ldots$ |
| $1$ | $(0.\overline{b_5})_2$ | $10 / 31$ | Near $1019 / 1792 = (0.100100\,01\,\overline{100})_2$ | $0.33145665573467782077427\ldots$ |
| $2$ | $(0.b_5 b_5 \overline{b_7})_2$ | $1311 / 4064$ | Near $1019 / 1792$ | $0.33145575619233227075853\ldots$ |
| $3$ | $(0.b_5 b_5 b_9 \overline{b_7})_2$ | $167809 / 520192$ | $w = 1019 / 1792 - 2^{-80}$ beats $1019 / 1792$ ($\Psi(t^{(3)}) \in (l, h)$) | $0.33145574521817040482924\ldots$ |
| $4$ | $(0.b_5 b_5 \overline{B_{51}})_2$ | $23245095652971679 / 72057594037927904$ | Lower witness $z^{(4)} = (0.\overline{(100)^2\,01\,(100)^{18}})_2$ ($H(t^{(4)}, z^{(4)}) < \Psi(t^{(4)})$) | $0.3314557452181704048292393379446975\ldots$ |
| $5$ | $(0.b_5 b_5 (B_{51})^{13} \overline{B_{58}})_2$ | Prefix $673$ bits, period $58$ bits | Full closed $z$-cover of $[0, 1]$ | $< H(t^{(4)}, z^{(4)}) - 2^{-750} < \Psi(t^{(4)}) - 2^{-750}$ |

**Exact finite proof that $\Psi(1/3) = 1/3$ (zero tolerance).** At $t = 1/3$, direct evaluation gives $H(1/3, 2/7) = H(1/3, 4/7) = 1/3$, so $\Psi(1/3) \ge 1/3$. For the reverse inequality $H(1/3, z) \le 1/3$, multiplying by $9(1 + 1/3) = 12$ converts the bound into $9 C(1/3, z) \le 4 + 9 S(1/3, z)$ on $[0, 1]$. Because $\{2^i (1/3)\}$ alternates between $1/3$ (total geometric weight $4/3$) and $2/3$ (total weight $2/3$), $4 + 9 S(1/3, z) = 4 + 12 K(1/3, z) + 6 K(2/3, z)$ is affine on each closed third $I_j = [j/3, (j+1)/3]$ ($j \in \{0, 1, 2\}$), given by $10z + 4$ on $I_0$, $-2z + 8$ on $I_1$, and $-8z + 12$ on $I_2$. Consider the finite collection of $15$ candidate affine upper bounds $s z + b$ on $I_j$:

- $\mathcal{L}_0 = \{(-2, 8), (10, 4), (10, 6), (16, 4), (22, 2), (34, 6)\}$ on $I_0 = [0, 1/3]$;
- $\mathcal{L}_1 = \{(-14, 16), (-8, 12), (-2, 8), (10, 4)\}$ on $I_1 = [1/3, 2/3]$;
- $\mathcal{L}_2 = \{(-26, 32), (-20, 24), (-14, 16), (-8, 12), (-2, 8)\}$ on $I_2 = [2/3, 1]$.

Split each $I_j$ into its two sixths $J_h = [h/6, (h+1)/6]$ ($h \in \{2j, 2j+1\}$), on which $9 c_{1/3}(z) = r_h z + g_h$ is affine with $(r_h, g_h) = (12, 0)$ for $h < 3$, $(-24, 18)$ for $h = 3$, and $(-6, 6)$ for $h \in \{4, 5\}$ (using $C(1/3, 1) = C(1/3, 0) = 0$ at wraps). Writing $q = \lfloor h/3 \rfloor \in \{0, 1\}$, $j' = h \bmod 3$, and $w = 2z - q \in I_{j'}$ for $z \in J_h$, the doubling identity $C(1/3, z) = c_{1/3}(z) + \frac{1}{2} C(1/3, \{2z\})$ gives

~~~math
9 C(1/3, z) - (s z + b) = \frac{1}{2} \Bigl( 9 C(1/3, w) - (s' w + b') \Bigr), \qquad
s' = s - r_h, \quad b' = 2(b - g_h) + q s'.
~~~

In all $15 \times 2 = 30$ sixth-transitions (verified in `[CHECK 10]`), either $(s', b') \in \mathcal{L}_{j'}$ or $s' w + b' \ge 8$ at both endpoints of $I_{j'}$, which dominates $9 C(1/3, w) \le 12 T(w) \le 8$. Consequently the maximum excess $E = \max_{j} \max_{(s, b) \in \mathcal{L}_j} \max_{z \in I_j} [9 C(1/3, z) - (s z + b)]$ satisfies $E \le \frac{1}{2} \max(E, 0)$, forcing $E \le 0$. Since $(10, 4) \in \mathcal{L}_0$, $(-2, 8) \in \mathcal{L}_1$, and $(-8, 12) \in \mathcal{L}_2$, we obtain $9 C(1/3, z) \le 4 + 9 S(1/3, z)$ everywhere and $\Psi(1/3) = 1/3$ exactly.

**Precision scope across Levels $1$–$5$.** Perturbing $t$ downward from $1/3$ to $10/31$ drops $\Psi$ strictly below $1/3$. By Level $3$, $\Psi(t^{(3)})$ already lies inside the certified global interval $(l, h)$, so $\Psi(t^{(3)}), \Psi(t^{(4)}), \Psi(t^{(5)})$ all agree with $M$ on the certified 15-digit prefix `0.331455745218170` (and $\Psi(t^{(3)})$ agrees with $\Psi(t^{(4)})$ to 22 decimal places, while $H(t^{(3)}, 1019/1792 - 2^{-80}) > H(t^{(3)}, 1019/1792)$ excludes $1019/1792$ as the exact Level-3 maximizer). Although the candidate upper bounds $\Psi(t^{(4)})$ and $\Psi(t^{(5)})$ differ only below $2^{-673}$, close agreement between candidate upper bounds carries **no** matching global lower bound beyond $l$ and therefore implies neither $> 16$-digit localization of $M$ nor localization of a global minimizer $t^*$.

### 5.2 Exact $z$-slope-drift refutation of the Level-4 endpoint: $H(t^{(4)}, z^{(4)}) < \Psi(t^{(4)})$

At Level $4$, $t^{(4)}$ has binary preperiod $5$ and minimal period $51$, while $z^{(4)} = 2622381725880305956 / 4611686018427387903$ is purely periodic of minimal period $62$. Although $H(t^{(4)}, z^{(4)})$ agrees with $\Psi(t^{(4)})$ across the 34 decimal digits displayed above, **$z^{(4)}$ is not a maximizer (and not even a local maximum) of $z \mapsto H(t^{(4)}, z)$**:

Write $t = t^{(4)}$, $z = z^{(4)}$, and $D_n = 2^n \bigl(A(t, z + 2^{-n}) - A(t, z)\bigr)$. Integer comparison along the $62$ cyclic shifts $\{2^i z\}$ ($0 \le i < 62$) verifies that they visit the three open affine branches $(0, 1/2)$, $(1/2, (1 + t)/2)$, and $((1 + t)/2, 1)$ of $c_t$ respectively $41$, $20$, and $1$ times, and that all $62$ points lie at distance strictly greater than $1/32 = 2^{-5}$ from the four branch cuts $\{0, 1/2, (1 + t)/2, 1\}$. Summing the branch slopes over one $62$-period gives a strictly positive drift:

~~~math
41(1 + t^{(4)}) + 20(t^{(4)} - 3) + (t^{(4)} - 1)
= 62 t^{(4)} - 20
= \frac{22024862843009}{36028797018963952} > 0.
~~~

Meanwhile, all $56$ distinct iterates $\{2^i t^{(4)}\}$ lie at distance $> 1/100$ from $z^{(4)}$, so $z' \mapsto S(t^{(4)}, z')$ is strictly affine on $[z^{(4)}, z^{(4)} + 2^{-7}]$. For $n = 62 q + 4$ ($q \ge 1$), the first $62 q$ iterates shift by $2^{i - n} \le 1/32$ without crossing any branch cut of $c_t$ (contributing $q(62 t^{(4)} - 20)$ to $D_n$), the last $4$ moving $c_t$ terms lose at worst $-12$ by $3$-Lipschitz continuity, all terms $i \ge n$ coincide ($2^{i - n} \in \mathbb{Z}$), and $-S$ costs at worst $-2$; thus $D_{1860004} \ge 30000(62 t^{(4)} - 20) - 14 > 0$. Even more directly, exact rational evaluation at $n = 71$ gives $D_{71} \in (-0.274346, -0.274345)$, and prepending $449$ intact $62$-periods ($n = 71 + 449 \cdot 62 = 27909$, verified both by period-shift invariance and by direct $27909$-term integer summation in `[CHECK 10]`) yields

~~~math
D_{27909} = D_{71} + 449\bigl(62 t^{(4)} - 20\bigr) > 0.00013379 > 0,
~~~

proving $H(t^{(4)}, z^{(4)}) < H(t^{(4)}, z^{(4)} + 2^{-27909}) \le \Psi(t^{(4)})$. Thus $H(t^{(4)}, z^{(4)})$ serves solely as an exact rational lower bound for $\Psi(t^{(4)})$.

### 5.3 Sturmian $t$-orbit drift: fixed-endpoint lemma, unique-maximizer corollary, and Level-5 global gain

We separate the eventual fixed-endpoint expansion from the extra uniqueness/tie hypotheses required to lower the maximum $\Psi(t) = \max_{0 \le z \le 1} H(t, z)$.

**Lemma 5.1 (Fixed-endpoint Sturmian drift).** *Let $(t_0, z_0) \in (0, 1)^2 \cap \mathbb{Q}^2$ be a rational pair such that $t_0$ is non-dyadic with binary preperiod $p_0 \ge 0$ and minimal period $P \ge 1$, and $\{2^i t_0\} \notin \{0, z_0\}$ for all $i \ge 0$. Let $\mathcal{B}_C(z_0) = \{(2\{2^j z_0\} - 1)_+ : j \ge 0\}$ be the finite set of $C$-breakpoints of $z_0$, define*

~~~math
\eta_C(t_0, z_0) = \min\Bigl(\{1\} \cup \bigl\{ |t_0 - b| : b \in \mathcal{B}_C(z_0),\; b \ne t_0 \bigr\}\Bigr) > 0,
~~~

~~~math
\eta_S(t_0, z_0) = \min_{0 \le i < p_0 + P} \min\bigl(\{2^i t_0\},\; 1 - \{2^i t_0\},\; |\{2^i t_0\} - z_0|\bigr) > 0,
~~~

*and choose an integer $m_0 \ge 1$ such that **both** $2^{-(p_0 + m_0 P)} < \eta_C(t_0, z_0)$ and $2^{-m_0 P} < \eta_S(t_0, z_0)$. Set $N_<(z_0) = \#\{p_0 \le i < p_0 + P : \{2^i t_0\} < z_0\}$. Then there exist constants $\kappa_+, \kappa_- \in \mathbb{Q}$ independent of $m$ such that for every integer $m > m_0$, with $d = 2^{-(p_0 + m P)}$,*

~~~math
(1 + t_0 \pm d) \bigl( H(t_0 \pm d, z_0) - H(t_0, z_0) \bigr)
= d \Bigl( \kappa_\pm \mp m \bigl(N_<(z_0) - P z_0\bigr) \Bigr).
~~~

*Proof.* Put $n = p_0 + m P$ and $d = 2^{-n}$ with $m > m_0$. First, because $d < 2^{-(p_0 + m_0 P)} < \eta_C(t_0, z_0)$, no $C$-breakpoint $b \in \mathcal{B}_C(z_0) \setminus \{t_0\}$ lies in $[t_0 - d, t_0 + d]$, so $t \mapsto C(t, z_0)$ is strictly affine on $[t_0, t_0 + d]$ and on $[t_0 - d, t_0]$ with constant one-sided slopes $\gamma_+, \gamma_-$ independent of $m$. (Omitting $\eta_C$ fails when a $C$-kink lies closer than $\eta_S$: at $t_0 = 1/3$ with $p_0 = 0, P = 2$ and $z_0 = 1283/1536$, the $S$-only bound admits $m_0 = 2$, yet the $C$-breakpoint $131/384 = 1/3 + 2^{-7} \in \mathcal{B}_C(z_0)$ causes $(1 + t_0 + d)[H(t_0 + d, z_0) - H(t_0, z_0)]/d + m(2 - 2 z_0)$ to jump from $563/4608$ at $m = 3$ to $-589/4608$ for $m \ge 4$, verified in `[CHECK 10]`.) Second, for $S(t_0 \pm d, z_0) - S(t_0, z_0)$: for $i \ge n$, $2^i d \in \mathbb{Z}$ leaves $\{2^i(t_0 \pm d)\} = \{2^i t_0\}$ unchanged; for $0 \le i < p_0 + (m - m_0) P$, $2^i d \le 2^{-m_0 P} < \eta_S(t_0, z_0)$ keeps $\{2^i(t_0 \pm d)\} = \{2^i t_0\} \pm 2^i d$ on the same linear branch of $K(\cdot, z_0)$, contributing $\pm d (\chi_i - z_0)$ per index (where $\chi_i = 1$ if $\{2^i t_0\} < z_0$ and $\chi_i = 0$ if $\{2^i t_0\} > z_0$), which sums to a constant preperiod contribution over $0 \le i < p_0$ plus $\pm (m - m_0) d (N_<(z_0) - P z_0)$ over the $m - m_0$ intact cycles; and for the final $m_0 P$ indices $i = p_0 + (m - m_0) P + r$ ($0 \le r < m_0 P$), periodicity $\{2^i t_0\} = \{2^{p_0 + r} t_0\}$ and $2^{-i} / d = 2^{m_0 P - r}$ make their $d$-scaled difference (including wraps) completely independent of $m$. Adding the normalization term $\mp d H(t_0, z_0)$ from $(1 + t_0 \pm d)[H(t_0 \pm d, z_0) - H(t_0, z_0)] = A(t_0 \pm d, z_0) - A(t_0, z_0) \mp d H(t_0, z_0)$ yields the formula. $\square$

**Corollary 5.2 (Minimax drift at a unique global $z$-maximizer).** *Let $t_0 \in (0, 1) \cap \mathbb{Q}$ be non-dyadic with binary preperiod $p_0$ and minimal period $P \ge 1$. Suppose $z_0 \in (0, 1)$ is the **unique** global maximizer of $z \mapsto H(t_0, z)$ on $[0, 1]$, satisfying $\{2^i t_0\} \notin \{0, z_0\}$ for all $i \ge 0$ and $N_<(z_0) - P z_0 \ne 0$. Choose $\sigma \in \{+1, -1\}$ so that $-\sigma(N_<(z_0) - P z_0) < 0$. Then $\Psi(t_0 + \sigma 2^{-(p_0 + m P)}) < \Psi(t_0)$ for all sufficiently large integers $m$; in particular, $t_0$ is not a local minimizer of $\Psi$.*

*Proof.* Lowering $H(\cdot, z_0)$ at a single point does not by itself lower $\Psi$, so we control a uniform neighborhood of $z_0$ and its compact complement separately. Because $\{ \{2^i t_0\} : 0 \le i < p_0 + P \}$ is finite and misses $\{0, 1, z_0\}$ while $N_<(z_0) - P z_0 \ne 0$, choose $\varepsilon > 0$ so that on the closed neighborhood $U = [z_0 - \varepsilon, z_0 + \varepsilon] \cap [0, 1]$: (a) $\min_{z \in U} \min_{0 \le i < p_0 + P} |\{2^i t_0\} - z| \ge \eta_0 > 0$ (so every $z \in U$ has the same indicators $\chi_i$ and the same cycle count $N_<(z) = N_<(z_0)$), and (b) $-\sigma(N_<(z_0) - P z) \le -\delta_0 < 0$ for a uniform constant $\delta_0 > 0$. Fix an integer $m_0 \ge 1$ with $2^{-m_0 P} < \min\bigl(\eta_0, \min_{0 \le i < p_0 + P} \min(\{2^i t_0\}, 1 - \{2^i t_0\})\bigr)$. For $m > m_0$, put $d = 2^{-(p_0 + m P)}$ and $t_m = t_0 + \sigma d \in (0, 1)$. Uniformly for all $z \in U$:

- In $-(S(t_m, z) - S(t_0, z))$, indices $i \ge p_0 + m P$ vanish; indices $0 \le i < p_0$ contribute at most $p_0 d$; the $m - m_0$ intact cycles $p_0 \le i < p_0 + (m - m_0) P$ stay on a single branch of $K(\cdot, z)$ and contribute $-\sigma(m - m_0) d (N_<(z_0) - P z) \le -(m - m_0) \delta_0 d$; and each of the last $m_0 P$ indices satisfies $2^{-i} |K(\{2^i t_m\}, z) - K(\{2^i t_0\}, z)| \le 2^{-i} \cdot 2^i d = d$ (as $x \mapsto K(\{x\}, z)$ is globally $1$-Lipschitz on $\mathbb{R}$), contributing at most $m_0 P d$.
- Since $t \mapsto c_t(y)$ has slopes in $[-1/2, 1]$, $|C(t_m, z) - C(t_0, z)| \le \sum_{j \ge 0} 2^{-j} d = 2 d$, and the normalization term $-\sigma d H(t_0, z)$ has magnitude at most $\frac{2}{3} d$.

Using $H(t_0, z) \le \Psi(t_0)$ gives, uniformly for all $z \in U$,

~~~math
(1 + t_m)\bigl(H(t_m, z) - \Psi(t_0)\bigr)
\le d \Bigl( -(m - m_0)\delta_0 + p_0 + m_0 P + \frac{8}{3} \Bigr) < 0
~~~

for all $m > m_0 + (p_0 + m_0 P + 8/3)/\delta_0$. Meanwhile, on the compact complement $K = [0, 1] \setminus (z_0 - \varepsilon, z_0 + \varepsilon)$, uniqueness of the global maximizer $z_0$ implies $\mu = \Psi(t_0) - \max_{z \in K} H(t_0, z) > 0$ (when $K \ne \emptyset$), and uniform continuity of $H$ gives $\max_{z \in K} H(t_m, z) \le \Psi(t_0) - \mu / 2 < \Psi(t_0)$ for all sufficiently large $m$. Hence $\Psi(t_m) = \max_{z \in U \cup K} H(t_m, z) < \Psi(t_0)$. *(Remark on tied peaks:* if $H(t_0, \cdot)$ has finitely many tied global maximizers $z_0^{(1)}, \ldots, z_0^{(s)}$ all avoiding $\{2^i t_0\}$, applying the same neighborhood estimate around each peak lowers $\Psi(t_m)$ whenever all active peaks share a **compatible** drift sign $-\sigma(N_<(z_0^{(r)}) - P z_0^{(r)}) < 0$ — as occurs at Level $0$, $t_0 = 1/3$, where $z = 2/7$ and $z = 4/7$ have $N_< - 2 z = -4/7 < 0$ and $-1/7 < 0$ so $\sigma = -1$ lowers both peaks — whereas opposite-sign ties block single-direction first-order descent.) $\square$

**Application at Level $4$ and unconditional Level-$5$ global certificate.** For $(t^{(4)}, z^{(4)})$, $t^{(4)}$ has preperiod $p_0 = 5$ and period $P = 51$, while $z^{(4)}$ has pure period $62$ and nontrivial odd denominator dividing $2^{62} - 1$; because $\gcd(2^{51} - 1, 2^{62} - 1) = 2^{\gcd(51, 62)} - 1 = 1$ (and direct check covers the $5$-step preperiod), $\{2^i t^{(4)}\} \notin \{0, z^{(4)}\}$ for all $i \ge 0$. Exactly $N_< = 29$ of the $51$ cycle iterates of $t^{(4)}$ lie below $z^{(4)}$, yielding the exact fixed-endpoint Sturmian drift (verified in `[CHECK 10]`):

~~~math
N_< - 51 z^{(4)}
= 29 - 51 z^{(4)}
= -\frac{2573485501354569}{4611686018427387903}
= -\frac{857828500451523}{1537228672809129301}
\approx -0.0005580357 < 0,
~~~

whose decreasing single-dyadic direction in Lemma 5.1 is negative ($\sigma = -1$). Because $H(t^{(4)}, z^{(4)}) < \Psi(t^{(4)})$ (§5.2), Corollary 5.2 is **not** invoked at $(t^{(4)}, z^{(4)})$, nor is $t^{(5)} = (0.b_5 b_5 (B_{51})^{13} \overline{B_{58}})_2$ (a $673$-bit prefix followed by repeating $58$-bit period $B_{58}$, whose first differing binary bit from $t^{(4)}$ is bit $732$) a single dyadic perturbation of $t^{(4)}$. Instead, `[CHECK 10]` certifies $t^{(5)}$ directly by a full closed dyadic $z$-cover of $[0, 1]$ ($2678$ branch-and-bound splits to depth $744$), proving $\Psi(t^{(5)}) < H(t^{(4)}, z^{(4)}) - 2^{-750}$. Combining this global upper bound with the strict lower-witness inequality $H(t^{(4)}, z^{(4)}) < \Psi(t^{(4)})$ of §5.2 establishes

~~~math
\Psi(t^{(5)}) < H(t^{(4)}, z^{(4)}) - 2^{-750} < \Psi(t^{(4)}) - 2^{-750}
~~~

strictly and unconditionally *a fortiori*.

### 5.4 First unresolved implication

**Open problem (arithmetic nature of $M$ and global minimax optimizers).** While the upper limit $\limsup_{N \to \infty} (\log_2 N) D_N^{(*)} = 2/3$ is rational and attained at $t \in \{0, 1\}$, $z = 1/3$, Corollary 5.2 shows that no non-dyadic rational $t_0$ with a **unique** global $z$-maximizer $z_0$ avoiding $\{2^i t_0\}$ can minimize $\Psi$ unless $z_0 = N_<(z_0) / P$ (and any rational minimizer with finitely many tied global maximizers avoiding $\{2^i t_0\}$ must either hit $z_0^{(r)} = N_<(z_0^{(r)}) / P$ at an active peak or balance opposite-sign drifts across tied peaks). Whether the global minimum $M = \min_{0 \le t \le 1} \Psi(t)$ is attained at an irrational aperiodic parameter $t^*$ (potentially making $M$ irrational) or at a high-period rational resonance or multi-peak tie beyond bit $750$ remains open.

---

## 6. Executable replay commands

From the repository root, run in both standard and optimized (`-O`) isolated modes:

### Linux / macOS (`sh`)

~~~sh
python3 -I -B notes/phase90/Profile/certify_minimax.py > /tmp/certify_minimax.normal.out
python3 -I -B -O notes/phase90/Profile/certify_minimax.py > /tmp/certify_minimax.opt.out
cmp notes/phase90/Profile/certify_minimax_expected.txt /tmp/certify_minimax.normal.out
cmp notes/phase90/Profile/certify_minimax_expected.txt /tmp/certify_minimax.opt.out
~~~

### Windows (`PowerShell`)

~~~powershell
python -I -B -c "import pathlib, subprocess, sys; exp = pathlib.Path('notes/phase90/Profile/certify_minimax_expected.txt').read_bytes(); r1 = subprocess.run([sys.executable, '-I', '-B', 'notes/phase90/Profile/certify_minimax.py'], capture_output=True, check=True); r2 = subprocess.run([sys.executable, '-I', '-B', '-O', 'notes/phase90/Profile/certify_minimax.py'], capture_output=True, check=True); sys.exit(0 if (r1.stderr == b'' and r2.stderr == b'' and r1.stdout == exp and r2.stdout == exp) else 1)"
~~~

### Artifact hashes (LF)

| File | Bytes | SHA-256 |
| --- | --- | --- |
| [certify_minimax.py](certify_minimax.py) | `62109` | `f3a08a8faa616855d5bf40950ca5a4c58614558d0b15956e6cf2db0e06dfa763` |
| [certify_minimax_expected.txt](certify_minimax_expected.txt) | `1642` | `b6b7a7781839779fdf7a8d0c3df8877fabeda7b0eebd52988b95ce7446be5f5e` |
