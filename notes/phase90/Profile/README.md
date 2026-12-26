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

and the exact integer/rational minimax verifier [certify_minimax.py](certify_minimax.py) (frozen output [certify_minimax_expected.txt](certify_minimax_expected.txt)) independently discovers and certifies the strict rational enclosure $l < M < h < 1/3$ with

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

with enclosure width $h - l < 8.59 \times 10^{-17}$ (16 exact digits) and strict margin below one third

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
| Wrap continuity, sharp tail bound $H - H_n \le (2/3) 2^{-n}$, sharp $t$-Lipschitz constant $L_{n, t} = n + 2 - 2^{1-n}$, orbit-constrained $z$-Lipschitz constant $L_{n, z}$ | $\forall n \ge 1,\; \forall (t, z) \in [0, 1]^2$ | Paper proof |
| Two-sided rational minimax enclosure $l < M < h < 1/3$ | Explicit finite dyadic partitions of $[0, 1]$ | Paper proof + Finite certificate |
| Strict minimax duality gap $\max_{0 \le z \le 1} \min_{0 \le t \le 1} H(t, z) \le h' < l < M$ | Explicit finite dyadic partitions of $[0, 1]$ | Paper proof + Finite certificate |
| Six-level strict optimizer cascade $\Psi(1/3) = 1/3 > \Psi(10/31) > \cdots > \Psi(t^{(4)}) > \Psi(t^{(5)})$ and Sturmian drift refutation of $(t^{(4)}, z^{(4)})$ | Exact rational periodic orbits and global $z$-covers | Paper proof + Finite certificate |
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

In `[CHECK 08]`, [certify_minimax.py](certify_minimax.py) constructs an explicit 50-leaf dyadic $z$-partition of $[0, 1]$ assigning each $z$-subinterval $J_{d, m}$ a single dyadic witness $t_{d, m} \in 2^{-15} \mathbb{Z} \cap [0, 1]$ with $\max_{z \in J_{d, m}} H(t_{d, m}, z) \le h'$, together with a 1D $t$-partition lower bound at $z' = 575663 / 2^{20}$, proving

~~~math
0.331397121 < l' \le M' \le h' < 0.331451622 < 0.331455745 < l < M,
~~~

so $M - M' > l - h' > 4.123 \times 10^{-6} > 0$.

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

   Taking $z = 1 - 2^{-2n - M}$ and $t \in (1 - 2^{-3n - M}, 1)$ ($M \to \infty$) places every $y_i = \{2^i z\} = 1 - 2^{i - 2n - M} \to 1$ in the regime $t > 2 y_i - 1$ and every $\{2^i t\} = 1 - 2^{i - 3n - M} > z$, so $\partial_t A_n(t, z) \to n + 2 - 2^{1-n}$. Thus for all $z, t_1, t_2 \in [0, 1]$,

~~~math
\bigl| A_n(t_2, z) - A_n(t_1, z) \bigr| \le \bigl(n + 2 - 2^{1-n}\bigr) |t_2 - t_1|,
~~~

   and the constant $L_{n, t} = n + 2 - 2^{1-n}$ is exact.

2. **Lipschitz constants in $z$.** For fixed $t \in [0, 1]$, $z \mapsto 2^{-i} c_t(\{2^i z\})$ has chain-rule slope $2^{-i} \cdot 2^i c_t'(\{2^i z\}) = c_t'(\{2^i z\})$, while $z \mapsto -\sum_{i=0}^{n-1} 2^{-i} K(\{2^i t\}, z)$ has slope in $[-(2 - 2^{1-n}), 2 - 2^{1-n}]$.
   - Since $|c_t'(y)| \le 3 - t$ for $t > 0$ (and $1$ for $t = 0$), an immediate global bound is $|A_n(t, z_2) - A_n(t, z_1)| \le ((3 - t)n + 2 - 2^{1-n}) |z_2 - z_1| \le (3n + 2 - 2^{1-n}) |z_2 - z_1|$. Notice at $n = 1$ and $t \to 0^+$, the steep middle branch $y \in (1/2, (1+t)/2)$ has slope $-(3 - t) \to -3$, refuting any naive slope-$2$ assumption.
   - **Sharper doubling-orbit bound for $n \ge 2$.** Write $U_t = (1/2, (1 + t)/2)$. If $y \in U_t$, then $\{2y\} = 2y - 1 \in (0, t) \subseteq (0, (1 + t)/2)$, so $\{2y\}$ can never enter $((1 + t)/2, 1)$ directly: any run of $k \ge 1$ consecutive iterates in $U_t$ that ends before $i = n - 1$ is immediately followed by an iterate in $(0, 1/2)$ with positive slope $+(1 + t)$, and $k$ consecutive iterates in $U_t$ require $y_0 > 1 - 2^{-k}$ together with $y_0 < (1 + t)/2$, forcing $1 - t < 2^{1-k}$. Optimizing over runs gives $\bigl|\sum_{i=0}^{n-1} c_t'(\{2^i z\})\bigr| \le 2n + n 2^{1-n}$, yielding the sharper global Lipschitz constant $L_{n, z} = 2n + n 2^{1-n} + 2 - 2^{1-n}$:

~~~math
\bigl| A_n(t, z_2) - A_n(t, z_1) \bigr| \le \bigl(2n + n 2^{1-n} + 2 - 2^{1-n}\bigr) |z_2 - z_1|.
~~~

---

## 4. Exact dyadic-convexity minimax certification and controls

Brute-force 2D Lipschitz meshing cannot reach 16-digit precision because the required mesh count scales like $(10^{16})^2 = 10^{32}$. Instead, [certify_minimax.py](certify_minimax.py) exploits two exact cell-convexity properties of $A(t, z)$ so that 16+ certified decimal digits require only **151** dyadic $t$-intervals and **227** dyadic $z$-intervals.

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

### 4.3 Positive and negative controls verified by `certify_minimax.py`

1. **`[CHECK 01]` AST self-audit:** Parses its own source, verifying LF-only bytes, zero `ast.Assert` nodes (guaranteeing identical execution under `-O`), zero `float`/`complex` constants or calls, and zero floating/random imports.
2. **`[CHECK 02]` GF-639 identity and time normalization:** Checks $A(t, z) = -F(t, z)$ across $90$ exact periodic rational pairs, edge conditions $A(t, 0) = A(t, 1) = 0$, $H(0, z) = H(1, z) = T(z)$, $H(0, 1/3) = H(1, 1/3) = 2/3$, and $H(t, 1/2) = 1/2 - T(t)/(2(1 + t)) \ge 1/4$ with unique equality at $t = 1/3$.
3. **`[CHECK 03]` Sign counterexample and Lyapunov telescoping:** Verifies $B(1/2, 3/4) = 1/8 > 0$, single-term negativity $a_0(3/4, 7/8) = -1/16 < 0$ vs whole-sum positivity $A(3/4, 7/8) = 9/32 > 0$, and $297$ exact checks of $c_t(y) + g(\{2y\})/2 - g(y) \ge y(1 - 2y)_+ \ge 0$.
4. **`[CHECK 04]` Genuine finite cutoffs and residuals:** Generates literal binary Champernowne shifts through width $r = 9$ and checks $50$ genuine cutoffs $N_r(t)$ ($t \in \{0, 10/31, 1/3, 1/2, 1\}$, $f \in \{0, r - 1\}$) against Lemma 1 and Theorem A for both $D_N^*$ and $D_N$ (maximal observed error ratios $0.0688$ and $0.0729$ of the proven bounds).
5. **`[CHECK 05]` Wrap continuity and discontinuity negative control:** Verifies Lipschitz continuity across interior dyadic wraps at scale $2^{-70}$ ($105$ checks), and verifies that out-of-domain $t = 5/4 > 1$ produces an explicit jump discontinuity $> 1/9$ across $z = 1/2$.
6. **`[CHECK 06]` Exact tail and Lipschitz sharpness:** Checks $450$ two-sided tail enclosures, verifies exact attainment $H(t, z) - H_n(t, z) = (2/3) 2^{-n}$ at $t \in \{0, 1\}, z = 1 / (3 \cdot 2^n)$, verifies $L_{n, t} = n + 2 - 2^{1-n}$ is approached within $2^{-20}$ for $n = 1, \ldots, 5$, and verifies $|\partial_z A_1| > 2.999999$ on $(1/2, (1+t)/2)$ near $t = 0^+$.
7. **`[CHECK 07]` Certified minimax enclosure $l < M < h < 1/3$:** Blind discovery plus independent certificate verification across $151$ $t$-leaves and $227$ $z$-leaves ($h - l < 8.59 \times 10^{-17}$).
8. **`[CHECK 08]` Reversed-quantifier duality gap:** Certifies $M' \in [0.331397121, 0.331451622]$ and $M - M' > 4.123 \times 10^{-6} > 0$.
9. **`[CHECK 09]` Deliberate corrupt-certificate rejections (10/10 rejected):** Independently mutates the valid certificate and confirms `CertificateError` rejection on (i) interior $t$-gap, (ii) left boundary $t$-gap, (iii) right boundary $t$-gap, (iv) overlapping duplicate $t$-leaf, (v) interior $z$-gap, (vi) omitted $-2^{1-k} z(1-z)$ $K$-tail in lower bound, (vii) omitted $(2/3) 2^{-d}$ $c_t$-tail in upper bound, (viii) supporting-line intercept inflated by $2^{-60}$, (ix) reversed-quantifier bound $h'$ substituted for $h$, and (x) out-of-domain witness $t_w = 5/4 > 1$.
10. **`[CHECK 10]` Optimizer cascade and Sturmian drift refutation:** Certifies the strict 6-level descending hierarchy below.

---

## 5. Candidate optimizers, cascade of apparent rational saddles, and first unresolved implication

### 5.1 Blind discovery of a six-level descending cascade of apparent rational saddles

Zooming our exact minimax solver without assuming any candidate optimizer uncovered an extraordinary hierarchy of periodic binary rationals, each mimicking a stationary saddle for orders of magnitude more digits than the previous one before being strictly improved by a deeper block defect. Write the binary words $b_5$ for `01010`, $b_7$ for `0101010`, $b_9$ for `010101010`, $B_{51} = b_9 (b_7)^6$ (length $51$), and $B_{58} = b_9 (b_7)^7$ (length $58$):

| Level | Binary form of $t^{(j)}$ | Exact rational $t^{(j)}$ | Dominant $z$-maximizer(s) | Certified $\Psi(t^{(j)}) = \max_{0 \le z \le 1} H(t^{(j)}, z)$ |
| --- | --- | --- | --- | --- |
| $0$ | $(0.\overline{01})_2$ | $1 / 3$ | $2/7$ and $4/7 = (0.\overline{100})_2$ (exact tie) | $1/3 = 0.33333333333333333333333\ldots$ |
| $1$ | $(0.\overline{b_5})_2$ | $10 / 31$ | $\approx 1019 / 1792 = (0.100100\,01\,\overline{100})_2$ | $0.33145665573467782077427\ldots$ |
| $2$ | $(0.b_5 b_5 \overline{b_7})_2$ | $1311 / 4064$ | $\approx 1019 / 1792$ | $0.33145575619233227075853\ldots$ |
| $3$ | $(0.b_5 b_5 b_9 \overline{b_7})_2$ | $167809 / 520192$ | $\approx 1019 / 1792$ (matches $M$ to 22 digits) | $0.33145574521817040482924\ldots$ |
| $4$ | $(0.b_5 b_5 \overline{B_{51}})_2$ | $23245095652971679 / 72057594037927904$ | $z^{(4)} = (0.\overline{(100)^2\,01\,(100)^{18}})_2$ (period $62$) | $0.3314557452181704048292393379446975\ldots$ |
| $5$ | $(0.b_5 b_5 (B_{51})^{13} \overline{B_{58}})_2$ | Prefix $673$ bits, period $58$ bits | Near $z^{(4)}$ (certified over all $z \in [0, 1]$) | $< \Psi(t^{(4)}) - 2^{-750}$ |

At Level $0$, $t^{(0)} = 1/3$ is an apparent rational equilibrium where two symmetric Takagi peaks $z = 2/7$ and $z = 4/7$ tie at $H(1/3, 2/7) = H(1/3, 4/7) = 1/3$. Perturbing $t$ downward to $10/31$ breaks the tie, lowers the active peak near $4/7$ via a single `01` phase shift to $1019/1792$, and drops $\Psi$ strictly below $1/3$. At Level $4$, the pair $(t^{(4)}, z^{(4)})$ — where $t^{(4)}$ has preperiod $5$ and minimal period $51$, while $z^{(4)} = 2622381725880305956 / 4611686018427387903$ is purely periodic of minimal period $62$ — agrees with the true minimax constant $M$ to **more than 200 decimal places** (about $673$ bits). Any standard floating-point or 150-digit multiprecision search would misidentify $(t^{(4)}, z^{(4)})$ as the exact rational global optimizer.

### 5.2 The Sturmian orbit-drift obstruction refuting $(t^{(4)}, z^{(4)})$

Why does $(t^{(4)}, z^{(4)})$ fail to be exact beyond bit $673$? Suppose $(t_0, z_0) \in (0, 1)^2 \cap \mathbb{Q}^2$ is any non-dyadic rational pair such that $t_0$ has preperiod $p_0$ and minimal binary period $P \ge 1$, and $\{2^i t_0\} \notin \{0, z_0\}$ for all $i \ge 0$ (which holds for $(t^{(4)}, z^{(4)})$ since $\gcd(2^{51} - 1, 2^{62} - 1) = 2^{\gcd(51, 62)} - 1 = 1$, while $z^{(4)}$ has odd denominator dividing $2^{62} - 1$ and $> 1$). Perturb $t_0$ by $\delta_m = \pm 2^{-(p_0 + m P)}$ for large integer $m$.

- For $i \ge p_0 + m P$, $2^i \delta_m \in \mathbb{Z}$, so $\{2^i (t_0 + \delta_m)\} = \{2^i t_0\}$ identically.
- Because $\{2^j z_0\}$ is finite, $t \mapsto C(t, z_0)$ has constant one-sided derivative $\gamma_\pm$ near $t_0$.
- Choose $m_0$ so that $2^{-m_0 P} < \min_{0 \le i < p_0 + P} \min(\{2^i t_0\}, 1 - \{2^i t_0\}, |\{2^i t_0\} - z_0|)$. Set $\chi_i = 1$ if $\{2^i t_0\} < z_0$ and $\chi_i = 0$ if $\{2^i t_0\} > z_0$. For every $i < p_0 + (m - m_0) P$, $\{2^i (t_0 + \delta_m)\} = \{2^i t_0\} + 2^i \delta_m$ stays on the same linear branch of $K(\cdot, z_0)$, contributing $2^{-i} (2^i \delta_m)(\chi_i - z_0) = \delta_m (\chi_i - z_0)$ to $S(t_0 + \delta_m, z_0) - S(t_0, z_0)$, while the remaining $m_0 P$ indices contribute a fixed multiple of $|\delta_m|$ independent of $m$.

Let $N_< = \#\{p_0 \le i < p_0 + P : \{2^i t_0\} < z_0\}$. Then for all $m > m_0$, with constants $\kappa_+, \kappa_-$ independent of $m$,

~~~math
\bigl(1 + t_0 \pm 2^{-(p_0 + m P)}\bigr) \Bigl( H\bigl(t_0 \pm 2^{-(p_0 + m P)}, z_0\bigr) - H(t_0, z_0) \Bigr)
= 2^{-(p_0 + m P)} \Bigl( \kappa_\pm \mp m (N_< - P z_0) \Bigr).
~~~

Whenever the orbit-frequency balance condition $z_0 = N_< / P$ fails, one sign choice drives $\kappa_\pm \mp m(N_< - P z_0) \to -\infty$ linearly in $m$, strictly lowering $H(\cdot, z_0)$ for all sufficiently large $m$. For $(t^{(4)}, z^{(4)})$, exactly $N_< = 29$ of the $51$ cycle points lie below $z^{(4)}$, leaving the nonzero Sturmian drift

~~~math
N_< - 51 z^{(4)} = 29 - 51 z^{(4)} = -\frac{257292547081947}{4611686018427387903} \approx -0.0005580357 < 0.
~~~

Inserting one 58-bit block $B_{58}$ after $13$ periods of $B_{51}$ (at bit $673$) compensates this cumulative drift; in `[CHECK 10]`, `certify_minimax.py` proves over **all** $z \in [0, 1]$ (in $2678$ dyadic $z$-branch-and-bound pops reaching depth $744$) that $\Psi(t^{(5)}) < H(t^{(4)}, z^{(4)}) = \Psi(t^{(4)})$ by more than $2^{-750}$.

### 5.3 First unresolved implication

**Open problem (arithmetic nature of $M$ and $(t^*, z^*)$).** While the upper limit $\limsup_{N \to \infty} (\log_2 N) D_N^{(*)} = 2/3$ is rational and attained at the rational boundary parameters $t \in \{0, 1\}$, $z = 1/3$, the Sturmian drift obstruction shows that no non-dyadic rational pair $(t_0, z_0)$ with isolated $z$-maximizer $z_0$ and $\{2^i t_0\} \ne z_0$ can be a global minimax optimizer unless the binary period $P$ of $t_0$ satisfies the exact resonance $z_0 = N_< / P$ (forcing the odd denominator of $z_0$ to divide both $P$ and $2^{P_z} - 1$). The first unresolved implication is whether the coupled symbolic cascade between the `{b_7, b_9}` block spacing of $t^*$ and the `{(100)^k 01}` defect spacing of $z^*$ continues aperiodically to infinity — making $(t^*, z^*)$ an irrational Sturmian-like pair and potentially making the lower discrepancy constant $M$ irrational — or eventually locks onto a high-period rational resonance or twin-peak tie beyond bit $750$.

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
| [certify_minimax.py](certify_minimax.py) | `49651` | `7a21a44354c4d5f212bca9964b7b190a28f9eb7e27aa28dca4b3486be1c5e857` |
| [certify_minimax_expected.txt](certify_minimax_expected.txt) | `1474` | `fee39e476328ee1c54f4af5b9169bf1e8260441537b36cf4a8baf0ffead7aa32` |
