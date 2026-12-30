# C1 · Strict three-quarter extreme and one-sided star discrepancy for √3 via norm-−2 coupled traces (blind first pass)

**Dated first pass: 30 December 2026.**
**Evidence level: `Paper proof` with inline zero-float `Finite certificate` controls (`C1`–`C6`), independent blind first pass.** Not Lean-verified, not cross-model reviewed, and not independently human peer-reviewed (cross-model review is not independent human peer review). Finite controls verify only their explicitly stated finite inputs and are never used as asymptotic evidence. No priority claim is made over primary literature, and **zero fixed-base normality verdicts and zero benchmark status changes** follow for `BC-02` ($\sqrt{3}$), `BC-01` ($\sqrt{2}$), `BC-04` ($\varphi$), or any entry of `BC-01`…`BC-50`, `BF`, `EOP`, or `OB`.

- **Base receipt verified before starting:** `git rev-parse HEAD` returned `c6f2d20bc2556c0b878c7ab413f9f6dca94cfe67` (Phase 98 closeout receipt) on a clean checkout.
- **Allowed inputs used:**
  - [Phase 98 MixedTraces (`GF-715`, `BA-381`)](../../notes/phase98/MixedTraces/README.md) and its frozen blind pass ([E0-blind.md](../phase98/E0-blind.md)) and review ([E-review.md](../phase98/E-review.md));
  - [Phase 98 HalfThreshold (`GF-714`, Lemma D1)](../../notes/phase98/HalfThreshold/README.md);
  - [Phase 97 NativeSearch (`GF-708`, `BA-378`)](../../notes/phase97/NativeSearch/README.md);
  - [Phase 96 BinarySearch (`GF-697 §4`)](../../notes/phase96/BinarySearch/README.md) and [Phase 96 Resources (`GF-696`)](../../notes/phase96/Resources/README.md);
  - [Phase 88 SharedFibre](../../notes/phase88/Radices/SharedFibre.md);
  - [Standing objectives](../../docs/research-objectives.md) and [classical-constants.toml](../../docs/benchmarks/classical-constants.toml);
  - Standard primary facts: algebraic integers and norm forms in real quadratic fields, local Hilbert symbols at $p \in \{2, 3\}$, elementary Beta/Wallis integrals, Fourier inversion / Paley–Wiener analyticity of exponentially decaying characteristic functions, and Dirichlet's box principle.
- **Excluded inputs:** No Phase 99 dispatch, candidate proof, sibling review, nested task, shared edit, external file, or external outreach was consulted or used.

---

## Headline Verdict

**YES — strictly above $3/4$ extreme discrepancy (and, in fact, strictly above $3/4$ one-sided star discrepancy) is unconditionally achievable for $\sqrt{3}$ (and every real irrational $x \in \mathbb{Q}(\sqrt{3})$) by deterministic polynomial-time generation of changing integer bases $b_N$ for every horizon $N \ge 5$, without contradicting the Phase 98 norm-$+1$-only unit-trace obstruction (`BA-381`).**

Specifically, although $\mathcal{O}_{\mathbb{Q}(\sqrt{3})} = \mathbb{Z}[\sqrt{3}]$ has fundamental unit $u = 2 + \sqrt{3}$ of norm $+1$, $\mathbb{Q}(\sqrt{3})$ contains **no element of norm $-1$ at all**, unit-only Laurent traces remain strictly obstructed at $\lfloor N / 2 \rfloor / N \le 1/2$ (`BA-381`), and **decoupled** mixed-norm trace sums in $\mathbb{Z}[\sqrt{3}]$ are also strictly obstructed from $3/4$ formal constant-term vanishing (Theorem 5), the **ramified norm-$-2$ algebraic integer $\pi = 1 + \sqrt{3} \in \mathbb{Z}[\sqrt{3}]$** satisfies the exact ramification identity $\pi^2 = 2 u$. Combining this $\mathbb{Z}/2\mathbb{Z}$-graded norm-$-2$ lattice $w := \pi / \sqrt{2} = \sqrt{u}$ with the **coupled Pythagorean / autocorrelation polynomial**

~~~math
\tilde{h}(W_1, W_2) := (W_1 + W_1^{-1})(W_2 + W_2^{-1}) - \sqrt{2}(W_1 - W_1^{-1})
~~~

at decoupled odd scale $W_1 = w^r$, $W_2 = w^{r m}$ ($r \ge 1$ odd, $m \ge N + 3$ odd) produces an explicit closed-form integer base

~~~math
b_N = A q \bigl(T_{r(m+1)/2} + T_{r(m-1)/2} - S_r\bigr) \in \mathbb{Z}_{\ge 14},
\qquad
T_t := \mathrm{Tr}(u^t),\quad S_r := \mathrm{Tr}\bigl(\pi u^{(r-1)/2}\bigr),
~~~

whose $i$-th Laurent power ($0 \le i < N$) satisfies $[Z^0]\,\tilde{f}_m^i = 0$ **if and only if $4 \nmid i$** (with $[Z^0]\,\tilde{f}_m^{4q} = +\binom{4q}{2q}\binom{2q}{q} > 0$, notably **$+12$** at $i = 4$), **without** $4$-fold distributional symmetry on $\mathbb{C}$ (its torus image fills the aspect-ratio-$\sqrt{2}$ ellipse $x^2/16 + y^2/8 \le 1$). Even more remarkably, because the leading conjugate-error coefficients across all four residue classes $i \bmod 4$ share the **exact same sign** (period-$4$ uniform one-sidedness, unlike the period-$8$ $3/8 + 3/8$ split of Phase 98's norm-$-1$ base on $\sqrt{2}, \varphi$), steering the $i = 4$ central term $12 A^4 q^4 x$ via Phase 98 Lemma D1 ($d = 4$, $c = 32$) places all $H = N - \lceil N / 4 \rceil + 1$ controlled observations **on the same single side of zero** with zero sign cancellation:

- **Unsteered ($q = 1$, $N \ge 2$):** $\ell(b_N) = N^2 \log_2(7A) + O_x(N \log N)$ ($\approx 2.807 N^2$ bits on $\sqrt{3}$), $O_x(N^4)$ bit ops by linear recurrence iteration, zero oracle queries to $x$, certifying **one-sided star and extreme discrepancy**
  ~~~math
  D_N(x; b_N) \ge D_N^\star(x; b_N) > \frac{\lfloor 3N / 4 \rfloor}{N} - \frac{1}{32 N} \ge \frac{3}{4} - \frac{25}{32 N}
  ~~~
  (eventually defeating every fixed tolerance $0 < \varepsilon < 3/4$ across all four scans `S`, `E`, `PS`, `PE`).
- **Steered ($d = 4$ via Lemma D1, every $N \ge 5$):** $\ell(b_N) = O_x(N^2 \log N)$ bits, $O_x(N^{24} \log^2 N)$ worst-case deterministic bit ops, zero oracle queries to $x$, certifying **strict $> 3/4$ one-sided star discrepancy and extreme discrepancy simultaneously**
  ~~~math
  D_N(x; b_N) \ge D_N^\star(x; b_N) > \frac{N - \lceil N / 4 \rceil + 1}{N} - \frac{1}{16 N} \ge \frac{3}{4} + \frac{3}{16 N} > \frac{3}{4} + \frac{1}{8 N} > \frac{3}{4}.
  ~~~
- **Binary polynomial-time permutation defeat at $\varepsilon = 3/4$ across all four scans:** Compiling $N \mapsto [b_N]$ ($N \ge 5$) through [GF-697 §4](../../notes/phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) yields one unconditional stateless binary polynomial-time permutation $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ ($\pi^{-1}(b) \le 2(b - 1)$) with
  ~~~math
  1 \le J_{\mathrm{PE},\pi}(x; N, 3/4) \le J_{\mathrm{E},\pi}(x; N, 3/4) \le J_{\mathrm{S},\pi}(x; N, 3/4) \le 2(N - 4) \cdot 2^{\lceil \sqrt{N} \rceil} \quad (\forall N \ge 5),
  ~~~
  and zero limit first-failure index rate across all four scans (`S`, `E`, `PS`, `PE`).

### Summary Regime Table for $\sqrt{3}$ (`BC-02`)

| Construction / regime on $\sqrt{3}$ | Circular / extreme $D_N$ | One-sided / star $D_N^\star$ | Bit length $\ell(b_N)$ | Status & exact boundary |
|---|---|---|---|---|
| **Unit-only Laurent traces** $f(u^k)$ (`BA-381`, `E0 Thm 4(d)`) | Formal collapse capped at $\lfloor N / 2 \rfloor / N \le 1/2$ (`D1+D2` reaches $1/2 + 3/(8N)$) | Same ($\lfloor N / 2 \rfloor / N \le 1/2$; steered $1/2 + 3/(8N)$) | $O(N \log N)$ | **Obstructed at $1/2$** for formal cancellation (symmetric $f(Z^{-1}) = f(Z)$) |
| **Decoupled mixed-norm sums** $\sum c_j(W_j + W_j^{-1}) + \sum d_k(V_k - V_k^{-1})$ in $\mathbb{Z}[\sqrt{3}]$ | **Obstructed from $3/4$** (`Theorem 5`: Hilbert symbol $(d, 3)_3$ forbids matching $\kappa_{4q+2}$) | **Obstructed** (same barrier; $f_0$ kills $i = 2$ but fails at $i = 6$ with $c_{6,0} = -480$) | Any | **Obstructed** (requires coupled autocorrelation) |
| **Norm-$-2$ coupled unsteered** $q = 1$, $\tilde{f}_m(w^r)$ (`Theorem 2`) | **$> 3/4 - 25/(32N)$** ($N \ge 2$; defeats every fixed $\varepsilon < 3/4$) | **$> 3/4 - 25/(32N)$** (all $\lfloor 3N/4 \rfloor$ hits on $0^+$!) | $N^2 \log_2 7 + O(N \log N)$ | **FOUND (`Paper proof`)**; leaves $b \le 2^N$ linear cap |
| **Norm-$-2$ coupled steered** $d = 4$, $\tilde{f}_m(w^r)$ (`Theorem 3`) | **$> 3/4 + 3/(16N)$** ($\forall N \ge 5$) | **$> 3/4 + 3/(16N)$** ($\forall N \ge 5$, zero sign cancellation!) | $O(N^2 \log N)$ | **FOUND (`Paper proof`)**; shrinking $\Theta(1/N)$ margin |
| **Linear bit cap** $\ell(b_N) = O(N)$ (incl. $b_N \le 2^N$) | Two-scale decoupling **obstructed** ($\ell = \Omega(N^2)$ by Dirichlet box); non-trace **Open** | Same | $\le C N$ | **Obstructed** for decoupled two-scale traces (`Theorem 6(a)`) |
| **Fixed gain $> 3/4 + \delta$** ($\delta > 0$ indep. of $N$) in $\mathrm{poly}(N)$ bits | Paired $\mathcal{R}_2$ family **obstructed at exact $\lfloor 3N / 4 \rfloor$** (`Theorem 6(b)`); general **Open** | Same | $N^{O(1)}$ | **Open** in general; obstructed for all paired $\mathcal{R}_2$ sums |
| **Fixed base** $b_0 \ge 2$ (`BC-02` normality / discrepancy) | **Unchanged (`Open`)** | **Unchanged (`Open`)** | Fixed $b_0$ | **Zero transfer** (`SharedFibre.md`; quantifier reversal) |

---

## 1. Arithmetic of $\mathbb{Q}(\sqrt{3})$, Norm-$-1$ Obstruction, and the Norm-$-2$ Lattice

### 1.1 Ring of integers, fundamental unit, and global absence of norm $-1$

Let $K = \mathbb{Q}(\sqrt{3})$ with nontrivial Galois automorphism $\sigma(a + b\sqrt{3}) = \overline{a + b\sqrt{3}} = a - b\sqrt{3}$ and field norm $N(\alpha) = \alpha \bar{\alpha}$.

**Proposition 1 (`Paper proof` · Arithmetic structure of $\mathbb{Q}(\sqrt{3})$).**

1. **Ring of integers:** $\mathcal{O}_K = \mathbb{Z}[\sqrt{3}]$.
   *Proof.* Every $\alpha \in \mathcal{O}_K$ has the form $(a + b\sqrt{3})/2$ with $a, b \in \mathbb{Z}$ and $N(\alpha) = (a^2 - 3b^2)/4 \in \mathbb{Z}$, so $a^2 \equiv 3b^2 \equiv -b^2 \pmod 4$, i.e., $a^2 + b^2 \equiv 0 \pmod 4$. Since squares modulo $4$ lie in $\{0, 1\}$, both $a$ and $b$ must be even, hence $\alpha \in \mathbb{Z}[\sqrt{3}]$. $\square$
2. **Fundamental unit of norm $+1$:** $u := 2 + \sqrt{3} \in \mathbb{Z}[\sqrt{3}]^\times$ satisfies $N(u) = 2^2 - 3 \cdot 1^2 = +1$ ($\bar{u} = u^{-1} = 2 - \sqrt{3}$), and $\mathcal{O}_K^\times = \{\pm u^k : k \in \mathbb{Z}\}$.
   *Proof.* For $a, b \in \mathbb{Z}_{\ge 1}$, $a^2 - 3b^2 = 1$ has minimal solution $(a, b) = (2, 1)$ (since $b = 1 \implies a^2 = 4 \implies a = 2$), while $a^2 - 3b^2 = -1$ has no solution (part 3 below). Any unit $\eta > 1$ lies in $[u^k, u^{k+1})$ for some $k \ge 0$; then $1 \le \eta u^{-k} < u$ is a unit $a + b\sqrt{3}$ with $a, b \ge 0$ (since $a - b\sqrt{3} = (\eta u^{-k})^{-1} \in (0, 1]$ forces $2a > 1$ and $2b\sqrt{3} \ge 0$), hence $b = 0$ and $\eta = u^k$. $\square$
3. **Global absence of norm-$-1$ elements in $\mathbb{Q}(\sqrt{3})$:** There is **no** $\alpha \in \mathbb{Q}(\sqrt{3})$ with $N(\alpha) = -1$. Consequently, for no positive rational $d > 0$ are both $+d$ and $-d$ norms from $\mathbb{Q}(\sqrt{3})^\times$.
   *Proof.* Suppose $(a/c)^2 - 3(b/c)^2 = -1$ with $a, b, c \in \mathbb{Z}$ not all zero and $\gcd(a, b, c) = 1$. Then $a^2 + c^2 = 3 b^2$. Modulo $3$, squares lie in $\{0, 1\}$, so $a^2 + c^2 \equiv 0 \pmod 3$ forces $3 \mid a$ and $3 \mid c$, whence $9 \mid 3 b^2 \implies 3 \mid b$, contradicting $\gcd(a, b, c) = 1$. (Equivalently, the local Hilbert symbols satisfy $(-1, 3)_3 = -1$ and $(-1, 3)_2 = -1$.) If $N(\alpha_1) = +d$ and $N(\alpha_2) = -d$, then $N(\alpha_2 / \alpha_1) = -1$, impossible. $\square$
4. **Ramified norm-$-2$ element and exact square relation:** The algebraic integer $\pi := 1 + \sqrt{3} \in \mathbb{Z}[\sqrt{3}]$ has conjugate $\bar{\pi} = 1 - \sqrt{3} < 0$, norm
   ~~~math
   N(\pi) = \pi \bar{\pi} = 1^2 - 3 \cdot 1^2 = -2,
   ~~~
   and satisfies the **exact ramification identity**
   ~~~math
   \pi^2 = (1 + \sqrt{3})^2 = 4 + 2\sqrt{3} = 2(2 + \sqrt{3}) = 2 u,
   \qquad
   \bar{\pi}^2 = 2 u^{-1}.
   ~~~
   *(Algebraically, $2$ is ramified in $\mathbb{Q}(\sqrt{3})$ with $(2) = (\pi)^2$, so $\pi^2 / 2 = u$ is a unit.)*

### 1.2 The $\mathbb{Z}/2\mathbb{Z}$-graded norm-$-2$ Laurent ring $\mathcal{R}_2(Z)$ and exact trace pairing

Set $w := \pi / \sqrt{2} = \sqrt{u} = \sqrt{2 + \sqrt{3}} > 1$ (real and positive; note $w^2 = u > 3 > 2$, so $w > \sqrt{2}$). Define the two integer trace sequences associated with $u$ and $\pi$:

~~~math
T_t := \mathrm{Tr}_{K/\mathbb{Q}}(u^t) = u^t + u^{-t} = w^{2t} + w^{-2t} \in \mathbb{Z} \qquad (t \ge 0),
~~~
~~~math
S_{2k+1} := \mathrm{Tr}_{K/\mathbb{Q}}(\pi u^k) = \pi u^k + \bar{\pi} u^{-k} = \sqrt{2}\bigl(w^{2k+1} - w^{-(2k+1)}\bigr) \in \mathbb{Z} \qquad (k \ge 0).
~~~

Because $u^2 - 4 u + 1 = 0$, **both** sequences obey the exact constant-coefficient linear recurrence $X_{n+1} = 4 X_n - X_{n-1}$:

~~~math
(T_0, T_1, T_2, T_3) = (2, 4, 14, 52), \qquad T_{t+1} = 4 T_t - T_{t-1},
~~~
~~~math
(S_1, S_3, S_5, S_7) = (2, 10, 38, 142), \qquad S_{2k+3} = 4 S_{2k+1} - S_{2k-1}.
~~~

Notice the sharp elementary size enclosures for all $t \ge 1$ and all odd $r = 2k + 1 \ge 1$:

~~~math
w^{2t} < T_t < w^{2t} + 1,
\qquad
w^r < S_r < \sqrt{2}\, w^r.
~~~

*(Proof of $w^r < S_r$: $S_r / w^r = \sqrt{2}(1 - w^{-2r}) \ge \sqrt{2}(1 - u^{-1}) = \sqrt{2}(\sqrt{3} - 1) > 1$, since $2(4 - 2\sqrt{3}) = 8 - 4\sqrt{3} > 1 \iff 49 > 48$. Proof of $S_r < \sqrt{2}\, w^r$: immediate from $w^{-r} > 0$.)*

Now define the $\mathbb{Z}/2\mathbb{Z}$-graded, $\tau$-invariant Laurent subring $\mathcal{R}_2(Z) \subset \mathbb{Z}[\sqrt{2}][Z, Z^{-1}]$ (where $\tau(Z) = -Z^{-1}$ fixes $\sqrt{2}$):

~~~math
\mathcal{R}_2(Z) := \left\{ \sum_{E = -D}^{D} c_E Z^E : c_{2t} \in \mathbb{Z},\ c_{2t+1} \in \sqrt{2}\mathbb{Z},\ c_{-E} = (-1)^E c_E\ (\forall E) \right\}.
~~~

**Proposition 2 (`Paper proof` · Ring closure and exact trace-error decomposition in $\mathcal{R}_2(Z)$).**

1. *$\mathcal{R}_2(Z)$ is a commutative unital subring of $\mathbb{Z}[\sqrt{2}][Z, Z^{-1}]$.*
2. *For every $f(Z) \in \mathcal{R}_2(Z)$ and every odd integer $r = 2k + 1 \ge 1$, the evaluation $f(w^r)$ is a rational integer:*
   ~~~math
   f(w^r) = c_0 + \sum_{t \ge 1} c_{2t} T_{r t} + \sum_{t \ge 0} d_{2t+1} S_{r(2t+1)} \in \mathbb{Z}
   \qquad (c_{2t+1} = d_{2t+1}\sqrt{2},\ d_{2t+1} \in \mathbb{Z}).
   ~~~
3. *Let $x \in \mathbb{Q}(\sqrt{3}) \setminus \mathbb{Q}$ have conjugate $\bar{x}$, let $A \in \mathbb{Z}_{\ge 1}$ satisfy $A x \in \mathbb{Z}[\sqrt{3}]$ (for $x = \sqrt{3}$, $A = 1$), let $q \in \mathbb{Z}_{\ge 1}$, let $f(Z) \in \mathcal{R}_2(Z)$ have $\ell^1$ norm $\|f\|_1 := \sum_E |c_E|$, and put $b := A q f(w^r) \in \mathbb{Z}$. For every integer $i \ge 1$, write $f(Z)^i = \sum_{E = -i D}^{i D} c_{i, E} Z^E \in \mathcal{R}_2(Z)$ with $c_{i, 2t} \in \mathbb{Z}$ and $c_{i, 2t+1} = d_{i, 2t+1}\sqrt{2}$ ($d_{i, 2t+1} \in \mathbb{Z}$). Then*
   ~~~math
   b^i x - M_i = (A q)^i c_{i, 0} x + \delta_i,
   ~~~
   *where $M_i \in \mathbb{Z}$ is the exact integer trace sum*
   ~~~math
   M_i := A^{i-1} q^i \left(\sum_{\substack{E \ge 1 \\ E\text{ even}}} c_{i, E}\,\mathrm{Tr}\bigl(u^{r E/2} (A x)\bigr) + \sum_{\substack{E \ge 1 \\ E\text{ odd}}} d_{i, E}\,\mathrm{Tr}\bigl(\pi u^{(r E - 1)/2} (A x)\bigr)\right) \in \mathbb{Z},
   ~~~
   *and the conjugate remainder $\delta_i$ involves only negative powers of $w^r$:*
   ~~~math
   \delta_i = (A q)^i (x - \bar{x}) \sum_{E = 1}^{i D} (-1)^E c_{i, E} w^{-r E},
   \qquad
   |\delta_i| \le \frac{1}{2} |x - \bar{x}| \bigl(A q \|f\|_1\bigr)^i w^{-r}.
   ~~~
   *Moreover, if $E_*(i) := \min\{E \ge 1 : c_{i, E} \ne 0\}$ exists and $w^r \ge \frac{1}{2}\|f\|_1^i$, then $\delta_i \ne 0$ and its exact sign is*
   ~~~math
   \mathrm{sgn}(\delta_i) = \mathrm{sgn}(x - \bar{x}) \cdot \mathrm{sgn}\Bigl((-1)^{E_*(i)} c_{i, E_*(i)}\Bigr).
   ~~~

**Proof.**
(1) Parity addition modulo $2$ checks closure of the $\sqrt{2}$-grading: $(\mathbb{Z})(\mathbb{Z}) \subseteq \mathbb{Z}$, $(\mathbb{Z})(\sqrt{2}\mathbb{Z}) \subseteq \sqrt{2}\mathbb{Z}$, and $(\sqrt{2}\mathbb{Z})(\sqrt{2}\mathbb{Z}) = 2\mathbb{Z} \subseteq \mathbb{Z}$. Since $\tau(Z) = -Z^{-1}$ is a ring automorphism fixing $\sqrt{2}$, $c_{-E} = (-1)^E c_E$ is preserved under multiplication.

(2)–(3) Since $r$ is odd, for even $E = 2t \ge 2$ we have $w^{r E} = u^{r t} \in \mathbb{Z}[\sqrt{3}]^\times$ with $\overline{u^{r t}} = u^{-r t} = w^{-r E}$, giving
~~~math
c_{i, E}\bigl(w^{r E} + w^{-r E}\bigr)(A x)
= c_{i, E}\,\mathrm{Tr}\bigl(u^{r t}(A x)\bigr) + c_{i, E} A (x - \bar{x}) w^{-r E}.
~~~
For odd $E = 2t + 1 \ge 1$, $r E$ is odd, so $\sqrt{2}\, w^{r E} = \pi u^{(r E - 1)/2} \in \mathbb{Z}[\sqrt{3}]$ with Galois conjugate $\bar{\pi} u^{-(r E - 1)/2} = -\sqrt{2}\, w^{-r E}$, giving
~~~math
c_{i, E}\bigl(w^{r E} - w^{-r E}\bigr)(A x)
= d_{i, E}\bigl(\pi u^{(r E - 1)/2} + \overline{\pi u^{(r E - 1)/2}}\bigr)(A x)
= d_{i, E}\,\mathrm{Tr}\bigl(\pi u^{(r E - 1)/2}(A x)\bigr) + d_{i, E} A (x - \bar{x})\bigl(-\sqrt{2}\, w^{-r E}\bigr),
~~~
and $-d_{i, E}\sqrt{2} = (-1)^E c_{i, E}$. Because $A x, u^{r t}, \pi u^{(r E - 1)/2} \in \mathbb{Z}[\sqrt{3}]$, every trace lies in $\mathbb{Z}$; multiplying by $A^{i-1} q^i$ yields $M_i \in \mathbb{Z}$ and the stated formula for $\delta_i$. By convolution, $\sum_{E = -i D}^{i D} |c_{i, E}| \le \|f\|_1^i$, and symmetry $|c_{i, -E}| = |c_{i, E}|$ implies $\sum_{E \ge 1} |c_{i, E}| \le \frac{1}{2}\|f\|_1^i$, yielding the bound on $|\delta_i|$. Finally, at $E_* = E_*(i)$, every nonzero coefficient satisfies $|c_{i, E_*}| \ge 1$ (being $\ge 1$ for even $E_*$ and $\ge \sqrt{2} > 1$ for odd $E_*$), while the tail past $E_*$ satisfies
~~~math
\left|\sum_{E = E_* + 1}^{i D} (-1)^E c_{i, E} w^{-r(E - E_*)}\right|
\le w^{-r}\left(\frac{1}{2}\|f\|_1^i - |c_{i, E_*}|\right)
< \frac{\frac{1}{2}\|f\|_1^i}{w^r} \le 1 \le |c_{i, E_*}|
~~~
whenever $w^r \ge \frac{1}{2}\|f\|_1^i$, proving strict dominance of the $E_*$ term. $\square$

---

## 2. Exact Laurent Identities and Period-4 Uniform One-Sidedness

Define the two-variable coupled polynomial and its decoupled odd-scale one-variable specialization:

~~~math
\tilde{h}(W_1, W_2) := (W_1 + W_1^{-1})(W_2 + W_2^{-1}) - \sqrt{2}(W_1 - W_1^{-1}),
~~~
~~~math
\tilde{f}_m(Z) := \tilde{h}(Z, Z^m) = \bigl(Z^{m+1} + Z^{-(m+1)}\bigr) + \bigl(Z^{m-1} + Z^{-(m-1)}\bigr) - \sqrt{2}\bigl(Z - Z^{-1}\bigr).
~~~

For every **odd** integer $m \ge 3$, both $m + 1$ and $m - 1$ are even, so $\tilde{f}_m \in \mathcal{R}_2(Z)$ with $\ell^1$ norm

~~~math
\|\tilde{f}_m\|_1 = 4 + 2\sqrt{2} < 7
\qquad \bigl((4 + 2\sqrt{2})^2 = 24 + 16\sqrt{2} < 49\bigr),
~~~

and its integer evaluation at $Z = w^r$ ($r \ge 1$ odd) is

~~~math
\tilde{f}_m(w^r) = T_{r(m+1)/2} + T_{r(m-1)/2} - S_r \in \mathbb{Z}.
~~~

*(Positivity and size enclosure:* For $m \ge 3$ odd and $r \ge 1$ odd, $r(m-1)/2 \ge r$, so $T_{r(m-1)/2} > w^{r(m-1)} \ge w^{2r} > \sqrt{2}\, w^r > S_r \ge 2$ and $T_{r(m-1)/2} - S_r < w^{r(m-1)} + 1 - 2 < w^{r(m-1)}$, while $w^{r(m+1)} < T_{r(m+1)/2} < w^{r(m+1)} + 1$. Since $T_{r(m+1)/2} \ge T_2 = 14$ and $1 + w^{r(m-1)} < w^{r(m+1)}$, we have $14 \le w^{r(m+1)} < \tilde{f}_m(w^r) < 2 w^{r(m+1)}$.)

**Theorem 1 (`Paper proof` · Exact constant terms and uniform positive leading error coefficients of $\tilde{f}_m$).** *Let $N \ge 2$ and let $m \ge 3$ be odd.*

1. **Exact $3/4$ constant-term vanishing ($m \ge N$ odd):** *For every integer $0 \le i < N$, the constant term $c_{i, 0} = [Z^0]\bigl(\tilde{f}_m(Z)^i\bigr)$ obeys*
   ~~~math
   c_{i, 0} = \begin{cases}
   0 & \text{if } 4 \nmid i, \\
   +\dbinom{4q}{2q} \dbinom{2q}{q} > 0 & \text{if } i = 4q \quad (q \ge 0).
   \end{cases}
   ~~~
   *In particular, $c_{4, 0} = +12$ whenever $N \ge 5$, and exactly $\lfloor 3N / 4 \rfloor$ indices $i \in \{0, 1, \dots, N - 1\}$ satisfy $c_{i, 0} = 0$.*
2. **Exact leading low-frequency coefficients and uniform positive sign ($m \ge N + 3$ odd):** *For every integer $1 \le i < N$, the lowest positive surviving exponent $E_*(i) = \min\{E \ge 1 : c_{i, E} \ne 0\}$ and its signed weight $(-1)^{E_*(i)} c_{i, E_*(i)}$ are given in closed form across all four residues modulo $4$ by:*
   - *$i = 4q + 1$: $E_*(4q + 1) = 1$,*
     ~~~math
     (-1)^1 c_{4q+1, 1} = +\sqrt{2}\dbinom{4q + 1}{2q} \dbinom{2q}{q} > 0;
     ~~~
   - *$i = 4q + 2$: $c_{4q+2, 1} = 0$, $E_*(4q + 2) = 2$,*
     ~~~math
     (-1)^2 c_{4q+2, 2} = +\dbinom{4q + 2}{2q + 1} \dbinom{2q + 2}{q + 1} > 0;
     ~~~
   - *$i = 4q + 3$: $c_{4q+3, 1} = c_{4q+3, 2} = 0$, $E_*(4q + 3) = 3$,*
     ~~~math
     (-1)^3 c_{4q+3, 3} = +\sqrt{2}\dbinom{4q + 4}{2q + 3} \dbinom{2q + 2}{q + 1} > 0;
     ~~~
   - *$i = 4q$ ($q \ge 1$): $c_{4q, 1} = 0$, $E_*(4q) = 2$,*
     ~~~math
     (-1)^2 c_{4q, 2} = +\dbinom{4q}{2q + 1} \dbinom{2q}{q} > 0.
     ~~~
   *Consequently, whenever $w^r \ge \frac{1}{2} \cdot 7^{N - 1}$, **every** observation $1 \le i < N$ (all $\lfloor 3N / 4 \rfloor$ collapsed indices AND every multiple of $4$, including $i = 4$) satisfies $\delta_i \ne 0$ with the **identical** sign $\mathrm{sgn}(\delta_i) = \mathrm{sgn}(x - \bar{x})$.*

**Proof.**
**Step 1 (No-aliasing reduction to $\tilde{h}(W_1, W_2)$).** In $\tilde{h}(W_1, W_2)^i$, every monomial $W_1^a W_2^b$ satisfies $|a| \le i$ and $|b| \le i$ (each term of $\tilde{h}$ changes $a$ by $\pm 1$ and $b$ by $0$ or $\pm 1$). Under $W_1 = Z, W_2 = Z^m$, the $Z$-exponent is $E = a + m b$. Whenever $b \ne 0$, $|E| \ge m|b| - |a| \ge m - i$. Thus:
- If $m \ge N$, then $m - i \ge 1$ for all $0 \le i < N$, so $E = 0$ forces $b = 0$ and $a = 0$, giving $c_{i, 0} = [W_1^0 W_2^0]\,\tilde{h}^i$.
- If $m \ge N + 3$, then $m - i \ge 4$ for all $0 \le i < N$, so every $E \in \{0, 1, 2, 3\}$ forces $b = 0$ and $a = E$, giving $c_{i, E} = [W_1^E W_2^0]\,\tilde{h}^i$.

**Step 2 (Torus integration over $W_2$ and the master generating polynomial $P_s(t)$).** On $W_1 = e^{\mathrm{i}\theta_1}, W_2 = e^{\mathrm{i}\theta_2}$, $\tilde{h}(e^{\mathrm{i}\theta_1}, e^{\mathrm{i}\theta_2}) = 4\cos\theta_1 \cos\theta_2 - 2\sqrt{2}\mathrm{i}\sin\theta_1$. Expanding in powers of $2\cos\theta_2$ and integrating over $\theta_2$ retains only even powers $2k$ (each with average $\binom{2k}{k}$):

~~~math
\mathbb{E}_{\theta_2}\bigl[\tilde{h}^i\bigr]
= \sum_{k = 0}^{\lfloor i / 2 \rfloor} \binom{i}{2k} \binom{2k}{k} (2\cos\theta_1)^{2k} (-2\sqrt{2}\mathrm{i}\sin\theta_1)^{i - 2k}.
~~~

Recall the elementary Beta/Wallis integral (proved by integration by parts $I(k, m) = \frac{2k - 1}{2(k + m)} I(k - 1, m)$):

~~~math
I(k, m) := \frac{1}{2\pi} \int_0^{2\pi} \cos^{2k}\theta \sin^{2m}\theta\, d\theta
= \frac{\binom{2k}{k} \binom{2m}{m}}{2^{2(k + m)} \binom{k + m}{k}} \qquad (k, m \ge 0).
~~~

For any integer $s \ge 0$, define the polynomial $P_s(t) := \sum_{k = 0}^{s} \binom{s}{k}\binom{2k}{k}(-2)^{s - k} t^k$. Substituting $\binom{2k}{k} = [v^0]\bigl((v + v^{-1})^{2k}\bigr) = [v^0]\bigl((v^2 + 2 + v^{-2})^k\bigr)$ yields the closed identity

~~~math
P_s(t) = [v^0]\Bigl(t(v^2 + 2 + v^{-2}) - 2\Bigr)^s.
~~~

Evaluating $P_s$ and its derivative $P'_s$ at $t = 1$ gives immediately (with $P_0(1) = 1, P'_0(1) = 0$):

~~~math
P_s(1) = [v^0]\bigl(v^2 + v^{-2}\bigr)^s = \begin{cases} 0 & (s \text{ odd}), \\ \dbinom{s}{s/2} & (s \text{ even}), \end{cases}
~~~
~~~math
P'_s(1) = s [v^0]\Bigl((v^2 + 2 + v^{-2})(v^2 + v^{-2})^{s - 1}\Bigr) = s P_s(1) + 2 s P_{s - 1}(1) \qquad (s \ge 1).
~~~

**Step 3 (Even powers $i = 2s$: $E = 0, 1, 2$).** For $i = 2s$, $\mathbb{E}_{\theta_2}[\tilde{h}^{2s}] = \sum_{k=0}^s \binom{2s}{2k}\binom{2k}{k}(-1)^{s-k} 2^{3s - k} \cos^{2k}\theta_1 \sin^{2(s-k)}\theta_1$ is real, even, and $\pi$-periodic in $\theta_1$. Hence $[W_1^E W_2^0]\,\tilde{h}^{2s} = 0$ for every odd $E$ (in particular $c_{2s, 1} = 0$). Using the factorial identity

~~~math
\binom{2s}{2k}\binom{2k}{k} \cdot 2^{3s - k} \cdot \frac{\binom{2k}{k}\binom{2s - 2k}{s - k}}{2^{2s}\binom{s}{k}}
= 2^{s - k} \binom{2s}{s} \binom{s}{k} \binom{2k}{k},
~~~

multiplying by $e^{-\mathrm{i} E \theta_1}$ and integrating over $\theta_1$ yields:
- At $E = 0$: $c_{2s, 0} = \binom{2s}{s} P_s(1)$, which vanishes for odd $s$ ($i \equiv 2 \pmod 4$) and equals $+\binom{4q}{2q}\binom{2q}{q}$ for $s = 2q$ ($i = 4q$).
- At $E = 2$ ($\cos(2\theta_1) = \cos^2\theta_1 - \sin^2\theta_1$): since $I(k+1, s-k) - I(k, s-k+1) = \frac{(2k+1) - (2(s-k)+1)}{2(s+1)} I(k, s-k) = \frac{2k - s}{s + 1} I(k, s-k)$, we obtain
  ~~~math
  c_{2s, 2} = \frac{\binom{2s}{s}}{s + 1}\bigl(2 P'_s(1) - s P_s(1)\bigr)
  = \frac{\binom{2s}{s}}{s + 1}\bigl(s P_s(1) + 4 s P_{s - 1}(1)\bigr).
  ~~~
  For $s = 2q + 1$ ($i = 4q + 2$), $P_{2q+1}(1) = 0$ and $P_{2q}(1) = \binom{2q}{q}$, giving $c_{4q+2, 2} = \binom{4q+2}{2q+1} \frac{2(2q+1)}{q+1}\binom{2q}{q} = \binom{4q+2}{2q+1}\binom{2q+2}{q+1} > 0$. For $s = 2q$ ($i = 4q \ge 4$), $P_{2q-1}(1) = 0$ and $P_{2q}(1) = \binom{2q}{q}$, giving $c_{4q, 2} = \frac{2q}{2q+1}\binom{4q}{2q}\binom{2q}{q} = \binom{4q}{2q+1}\binom{2q}{q} > 0$.

**Step 4 (Odd powers $i = 2s + 1$: $E = 0, 1, 2, 3$).** For $i = 2s + 1$,
~~~math
\mathbb{E}_{\theta_2}\bigl[\tilde{h}^{2s+1}\bigr]
= -\mathrm{i}\sqrt{2} \sum_{k = 0}^{s} \binom{2s + 1}{2k}\binom{2k}{k} (-1)^{s - k} 2^{3s - k + 1} \cos^{2k}\theta_1 \sin^{2(s - k) + 1}\theta_1
~~~
is purely imaginary, odd in $\theta_1$, and negates under $\theta_1 \mapsto \theta_1 + \pi$. Hence $c_{2s+1, E} = 0$ for every even $E$ (in particular $c_{2s+1, 0} = c_{2s+1, 2} = 0$), and for odd $E$ only $-\mathrm{i}\sin(E\theta_1)$ survives with $(-\mathrm{i}\sqrt{2})(-\mathrm{i}) = -\sqrt{2}$. Using the factorial identity

~~~math
\binom{2s + 1}{2k}\binom{2k}{k} \cdot 2^{3s - k + 1} \cdot \frac{\binom{2k}{k}\binom{2s - 2k + 2}{s - k + 1}}{2^{2s + 2}\binom{s + 1}{k}}
= 2^{s - k} \binom{2s + 1}{s} \binom{s}{k} \binom{2k}{k},
~~~

we evaluate $E = 1$ and $E = 3$:
- At $E = 1$ (integral $I(k, s - k + 1)$): $c_{2s+1, 1} = -\sqrt{2}\binom{2s+1}{s} P_s(1)$. For $s = 2q$ ($i = 4q + 1$), $(-1)^1 c_{4q+1, 1} = +\sqrt{2}\binom{4q+1}{2q}\binom{2q}{q} > 0$. For $s = 2q + 1$ ($i = 4q + 3$), $P_{2q+1}(1) = 0 \implies c_{4q+3, 1} = 0$.
- At $E = 3$ ($\sin(3\theta) = \sin\theta(3\cos^2\theta - \sin^2\theta)$): $3 I(k+1, s-k+1) - I(k, s-k+2) = \frac{3(2k+1) - (2(s-k+1)+1)}{2(s+2)} I(k, s-k+1) = \frac{4k - s}{s + 2} I(k, s-k+1)$, so
  ~~~math
  c_{2s+1, 3} = -\sqrt{2}\frac{\binom{2s+1}{s}}{s + 2}\bigl(4 P'_s(1) - s P_s(1)\bigr).
  ~~~
  For $s = 2q + 1$ ($i = 4q + 3$), $P_{2q+1}(1) = 0$ and $4 P'_{2q+1}(1) = 8(2q+1)\binom{2q}{q} = 4(q+1)\binom{2q+2}{q+1}$, while $\frac{4(q+1)}{2q+3}\binom{4q+3}{2q+1} = \binom{4q+4}{2q+3}$, giving $(-1)^3 c_{4q+3, 3} = +\sqrt{2}\binom{4q+4}{2q+3}\binom{2q+2}{q+1} > 0$.

Finally, Proposition 2(3) supplies $\mathrm{sgn}(\delta_i) = \mathrm{sgn}(x - \bar{x})$ for all $1 \le i < N$ whenever $w^r \ge \frac{1}{2} \cdot 7^{N - 1} > \frac{1}{2}\|\tilde{f}_m\|_1^{N - 1}$. $\square$

---

## 3. Unsteered and Steered Polynomial-Time Constructions, Margin Analysis, and Permutation Compilation

Fix any real irrational $x \in \mathbb{Q}(\sqrt{3}) \setminus \mathbb{Q}$ with $A \in \mathbb{Z}_{\ge 1}$ such that $A x \in \mathbb{Z}[\sqrt{3}]$ ($A = 1$ for $x = \sqrt{3}$; $A = 2$ for $-\sqrt{3}/2$ or $(1 - \sqrt{3})/2$), conjugate sign $s := \mathrm{sgn}(x - \bar{x}) \in \{+1, -1\}$, and fixed integer $B > \max(1, |x - \bar{x}|)$ (for $x = \sqrt{3}$, $|x - \bar{x}| = 2\sqrt{3} < 4$, so $B = 4$).

**Theorem 2 (`Paper proof` · Unsteered one-sided $< 3/4$ defeat for every irrational in $\mathbb{Q}(\sqrt{3})$).** *For every integer $N \ge 2$, put $m_N := 2\lfloor (N + 1) / 2 \rfloor + 3 \in \{N + 3, N + 4\}$ (odd), set $q = 1$, advance the linear recurrence $S_{2k+3} = 4 S_{2k+1} - S_{2k-1}$ from $(S_1, S_3) = (2, 10)$ to the least odd $r_N \ge 1$ satisfying $S_{r_N} \ge 32 N B (7 A)^{N - 1}$ (for $x = \sqrt{3}$, $S_{r_N} \ge 96 N \cdot 7^{N - 1}$ already suffices since $96 / \sqrt{2} > 64 > 16 \cdot 2\sqrt{3}$), and emit*

~~~math
b_N := A \bigl(T_{r_N(m_N + 1)/2} + T_{r_N(m_N - 1)/2} - S_{r_N}\bigr) \in \mathbb{Z}_{\ge 14}.
~~~

*Then:*
1. *$w^{r_N} > S_{r_N} / \sqrt{2} > 16 N |x - \bar{x}| (7 A)^{N - 1} > \frac{1}{2} \cdot 7^{N - 1}$, so every $1 \le i < N$ with $4 \nmid i$ ($H_0 = N - \lceil N / 4 \rceil = \lfloor 3N / 4 \rfloor$ indices) has $0 < |\delta_i| < \frac{1}{32 N}$ and $\mathrm{sgn}(\delta_i) = s$.*
2. *Evaluating the star discrepancy supremum on $[0, \delta)$ (if $s = +1$) or on $[0, 1 - \delta)$ (if $s = -1$) with strict finite shrinking below $\delta = 1 / (32 N)$ certifies*
   ~~~math
   D_N(x; b_N) \ge D_N^\star(x; b_N) > \frac{\lfloor 3N / 4 \rfloor}{N} - \frac{1}{32 N} \ge \frac{3}{4} - \frac{25}{32 N}
   ~~~
   *(defeating every fixed tolerance $0 < \varepsilon < 3/4$ for all $N > (3/4 - \varepsilon)^{-1}$ across all four scans `S`, `E`, `PS`, `PE`).*
3. *Minimality of $r_N$ gives $w^{r_N} < S_{r_N} < 5 \cdot 32 N B (7 A)^{N - 1}$, so $r_N = \frac{2 N \log_2(7 A)}{\log_2 u} + O_x(\log N)$,*
   ~~~math
   \ell(b_N) = \frac{1}{2} r_N (m_N + 1) \log_2 u + O_x(1) = N^2 \log_2(7 A) + O_x(N \log N) = O_x(N^2),
   ~~~
   *and linear recurrence iteration runs in $O_x(N^4)$ bit operations ($O_x(N^2 \log N)$ via Lucas doubling with fast multiplication), with zero oracle queries to $x$.*

**Theorem 3 (`Paper proof` · Steered strict $> 3/4$ one-sided star and extreme discrepancy for every $N \ge 5$).** *For every integer $N \ge 5$:*

1. *Set $\alpha := 12 s A^4 x \in \mathbb{Z}[\sqrt{3}] \setminus \mathbb{Z}$ (monic quadratic irrational; for $x = \sqrt{3}$, $\alpha = 12\sqrt{3}$ solves $\alpha^2 - 432 = 0$ with $\Delta_\alpha = 1728$ and irrationality constant $C_\alpha = 1 + \lfloor\sqrt{1728}\rfloor + 1 = 43$). Apply [Phase 98 Lemma D1](../../notes/phase98/HalfThreshold/README.md#21-statement-and-independent-proof-weyl-differencing--triangular-tent) with degree $d = 4$ and $c = 32$ ($w_{\mathrm{guard}} = 1 / (32 N)$) to find the least integer $q$ in $1 \le q \le M(\alpha, 4, 32, N) = 3 \cdot 2^{245} C_\alpha N^{24} = O_x(N^{24})$ satisfying*
   ~~~math
   0 < \{12 s A^4 q^4 x\} < \frac{1}{32 N}.
   ~~~
2. *Put $m_N := 2\lfloor (N + 1) / 2 \rfloor + 3 \in \{N + 3, N + 4\}$ (odd), advance the $S$-recurrence to the least odd $r_N \ge 1$ with $S_{r_N} \ge 32 N B (7 A q)^{N - 1}$ ($S_{r_N} \ge 96 N (7 q)^{N - 1}$ on $\sqrt{3}$), and emit*
   ~~~math
   b_N := A q \bigl(T_{r_N(m_N + 1)/2} + T_{r_N(m_N - 1)/2} - S_{r_N}\bigr) \in \mathbb{Z}_{\ge 14}.
   ~~~
3. **Zero-cancellation one-sided alignment at $i = 4$:** *By Theorem 1(2) and Proposition 2(3), $b_N^4 x - M_4 = 12 A^4 q^4 x + \delta_4$ with $\mathrm{sgn}(\delta_4) = s$ and $0 < |\delta_4| < \frac{1}{32 N}$. Writing $12 A^4 q^4 x = m_4 + \theta_4$ with $m_4 \in \mathbb{Z}$ and $\mathrm{sgn}(\theta_4) = s$, $0 < |\theta_4| < \frac{1}{32 N}$ (exactly as in Package D Theorem D2), the sum $\eta_4 := \theta_4 + \delta_4$ suffers **zero sign cancellation** and obeys $\mathrm{sgn}(\eta_4) = s$ and $0 < |\eta_4| = |\theta_4| + |\delta_4| < \frac{1}{16 N}$.*
4. **Sharp one-sided margin above $3/4$ across all four residues $N \bmod 4$:** *All $H := N - \lceil N / 4 \rceil + 1$ designated observations $\{1 \le i < N : 4 \nmid i\} \cup \{4\}$ lie strictly inside $(0, \frac{1}{16 N})$ (when $s = +1$) or strictly inside $(1 - \frac{1}{16 N}, 1)$ (when $s = -1$). By finite shrinking of the open endpoint $u = \frac{1}{16 N}$ (resp. $u = 1 - \frac{1}{16 N}$),*
   ~~~math
   D_N(x; b_N) \ge D_N^\star(x; b_N) > \frac{N - \lceil N / 4 \rceil + 1}{N} - \frac{1}{16 N} \ge \frac{3}{4} + \frac{3}{16 N} > \frac{3}{4} + \frac{1}{8 N} > \frac{3}{4}.
   ~~~
   *Here is the exact four-residue check ($N = 4a + \rho$, margin of the middle expression above $3/4$ in units of $1 / (16 N)$):*

   | $\rho = N \bmod 4$ | First $N \ge 5$ | $H = N - \lceil N / 4 \rceil + 1$ | $4 H - 3 N$ | Margin above $3/4$ (units of $\frac{1}{16 N}$) |
   |---:|---:|---:|---:|---:|
   | 0 | 8 | $3a + 1$ | 4 | 15 |
   | 1 | 5 | $3a + 1$ | 1 | **3** |
   | 2 | 6 | $3a + 2$ | 2 | 7 |
   | 3 | 7 | $3a + 3$ | 3 | 11 |

   *Notice that one-sidedness doubles the margin efficiency compared to a circular guard (costing length $\frac{1}{16 N}$ instead of $\frac{1}{8 N}$), raising the tightest residue-$1$ margin from $\frac{1}{8 N}$ to $\frac{3}{16 N}$.*
5. **Bit length, bit complexity, and `GF-697 §4` compilation:** *Because $q \le O_x(N^{24})$, $\log_2(7 A q) \le 24 \log_2 N + O_x(1)$, giving $r_N = O_x(N \log N)$, output bit length*
   ~~~math
   \ell(b_N) = \frac{1}{2} r_N (m_N + 1) \log_2 u + \log_2(A q) + O(1) \le 24 N^2 \log_2 N + O_x(N^2) = O_x(N^2 \log N),
   ~~~
   *and deterministic runtime $O_x(N^{24} \log^2 N)$ bit operations (dominated by D1's worst-case scan; the trace loop through $r_N(m_N + 1)/2 = O_x(N^2 \log N)$ costs only $O_x(N^4 \log^2 N)$ bit operations under linear iteration). Compiling the singleton list $G(N) = [b_N]$ ($N \ge 5$, empty for $N < 5$) through [GF-697 §4](../../notes/phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) (with slot $s_{N-4} = 2(N - 4) \cdot 2^{\lceil\sqrt{N}\rceil}$) produces one stateless binary polynomial-time permutation $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ with binary polynomial-time inverse $\pi^{-1}(b) \le 2(b - 1)$ defeating $x$ at the **exact threshold $\varepsilon = 3/4$** across all four scans (`S`, `E`, `PS`, `PE`):*
   ~~~math
   1 \le J_{\mathrm{PE}, \pi}(x; N, 3/4) \le J_{\mathrm{E}, \pi}(x; N, 3/4) \le J_{\mathrm{S}, \pi}(x; N, 3/4) \le 2(N - 4) \cdot 2^{\lceil \sqrt{N} \rceil} \quad (\forall N \ge 5),
   ~~~
   *with limit first-failure index rate $0 < I(3/4)$.*

*(Circular-only variant:* If one requires only $D_N(x; b_N) > 3/4 + 1/(8N)$ without proving star discrepancy, $m_N := 2\lfloor N / 2 \rfloor + 1 \in \{N, N + 1\}$ already suffices and Theorem 1(2) is not even needed—only Theorem 1(1) and the triangle inequality on $\mathbb{T}$.)

---

## 4. Formal Symmetries Required — and Why Decoupled / Unit-Only Traces Are Obstructed

### 4.1 Exact catalogue of the four formal symmetries used by $\tilde{f}_m$

To delineate precisely what enables strict $> 3/4$ discrepancy on $\sqrt{3}$, our proof depends on **four distinct symmetries** (none of which is $4$-fold distributional symmetry on $\mathbb{C}$!):

1. **Norm-$-2$ ramification and $\mathbb{Z}/2\mathbb{Z}$-graded $\tau$-involution ($\mathcal{R}_2(Z)$):**
   Because $\pi = 1 + \sqrt{3}$ has $N(\pi) = -2$ and $\pi^2 = 2u$, odd powers of $w = \sqrt{u}$ carry a single factor of $\sqrt{2}$ and conjugate with a minus sign ($\bar{\pi} = -2/\pi$), while even powers carry no $\sqrt{2}$ and conjugate with a plus sign ($\bar{u} = +u^{-1}$). This replaces the norm-$-1$ ring $\mathbb{Z}[Z, Z^{-1}]^\tau$ (unavailable in $\mathbb{Q}(\sqrt{3})$) with the graded ring $\mathcal{R}_2(Z)$, where every power stays integral on traces and pairs $+E$ with $-E$.
2. **Odd-power involution $(W_1, W_2) \mapsto (W_1^{-1}, -W_2)$ plus decoupling $m \ge N$ odd:**
   Under $(W_1, W_2) \mapsto (W_1^{-1}, -W_2)$, $\tilde{h}$ negates ($\tilde{h}(W_1^{-1}, -W_2) = -\tilde{h}(W_1, W_2)$), killing all odd moments $[W_1^0 W_2^0]\,\tilde{h}^{2s+1} = 0$. In one variable, $\tilde{f}_m(-Z) = \overline{\tilde{f}_m(Z)}$ on $|Z| = 1$ (conjugation, not negation), so decoupling $m \ge N$ is required even to prevent odd-power aliasing (see `Control C5.1`).
3. **Coupled Pythagorean / autocorrelation symmetry ($\cos^2\theta_1 + \sin^2\theta_1 = 1$) matching the central binomial shift $2$:**
   On the torus, $\tilde{h}(e^{\mathrm{i}\theta_1}, e^{\mathrm{i}\theta_2}) = 4\cos\theta_1\cos\theta_2 - 2\sqrt{2}\mathrm{i}\sin\theta_1$. Its real and imaginary parts are **coupled** through the shared angle $\theta_1$ via the autocorrelation identity $(W_1 + W_1^{-1})^2 - (W_1 - W_1^{-1})^2 = 4$, so its support is the **non-circular ellipse** $\frac{x^2}{16} + \frac{y^2}{8} \le 1$ (breaking $4$-fold rotational symmetry $\tilde{h} \stackrel{d}{=} \mathrm{i}\tilde{h}$). Crucially, this coupling anti-correlates $\mathrm{Re}(\tilde{h})^2$ and $\mathrm{Im}(\tilde{h})^2$ (halving $\mathbb{E}[R^2 I^2]$ relative to independent variables) and converts the $2s$-th holomorphic moment into
   ~~~math
   \mathbb{E}[\tilde{h}^{2s}] = \binom{2s}{s} [v^0]\Bigl((v^2 + 2 + v^{-2}) - d\Bigr)^s \Big|_{d = 2}
   = \binom{2s}{s} [v^0](v^2 + v^{-2})^s.
   ~~~
   The cancellation $(v^2 + 2 + v^{-2}) - d = v^2 + v^{-2}$ **uniquely selects $d = 2$** (norm $-2$!). Notice that the resulting holomorphic moments $\mathbb{E}[\tilde{h}^i]$ match those of $e^{\mathrm{i}\pi/4}((U + U^{-1}) + (V - V^{-1}))$ for **every** $i \ge 0$ (producing $+B_q = +\binom{4q}{2q}\binom{2q}{q}$ at $i = 4q$ instead of $(-1)^q B_q$), even though their 2D distributions on $\mathbb{C}$ are distinct ($\mathbb{E}[|\tilde{h}|^4] = 76$ vs. $\mathbb{E}[|\sqrt{2} g|^4] = 80$).
4. **Period-$4$ uniform leading-error sign symmetry ($m \ge N + 3$ odd and minus sign on $\sqrt{2}(Z - Z^{-1})$):**
   Choosing $-S_r$ (which replaces $Z \mapsto -Z$ in $f_m(Z) = (Z^{m+1}+Z^{-(m+1)}) + (Z^{m-1}+Z^{-(m-1)}) + \sqrt{2}(Z - Z^{-1})$) flips the signs of odd-$E$ leading terms ($E_* = 1, 3$ at $i \equiv 1, 3 \pmod 4$) from negative to positive while leaving even-$E$ leading terms ($E_* = 2$ at $i \equiv 2, 0 \pmod 4$) positive, collapsing the period-$4$ split into **100% one-sided alignment** across all $1 \le i < N$ (`Control C3`).

### 4.2 Sharply delimited obstructions

**Theorem 4 (`Paper proof` · Unit-only traces remain capped at $1/2$).** *Every nonconstant Laurent polynomial $h(Z) \in \mathbb{Z}[Z, Z^{-1}]$ whose evaluation at infinitely many powers of $u = 2 + \sqrt{3}$ is an integer satisfies $h(Z^{-1}) = h(Z)$, so $[Z^0]\, h^{2s} = \sum_t ([Z^t]\, h^s)^2 \ge 1$ for every $s \ge 0$, capping formal cancellation at the $\lfloor N / 2 \rfloor$ odd indices (`BA-381`, `E0 Theorem 4(d)`).*

**Theorem 5 (`Paper proof` · Global obstruction for decoupled mixed-norm trace sums in $\mathbb{Z}[\sqrt{3}]$).** *Consider **any** decoupled sum of real and imaginary single-mode trace polynomials built from **arbitrary** nonzero elements $\alpha_j, \beta_k \in \mathbb{Z}[\sqrt{3}]$ of positive norms $N(\alpha_j) = +d_j > 0$ and negative norms $N(\beta_k) = -e_k < 0$ ($j = 1, \dots, p$; $k = 1, \dots, q$, not all zero) on independent torus variables:*

~~~math
Z(\vec{\theta}, \vec{\phi}) := R(\vec{\theta}) + \mathrm{i} I(\vec{\phi}),
\qquad
R(\vec{\theta}) = \sum_{j = 1}^{p} 2 a_j \sqrt{d_j} \cos\theta_j,
\qquad
I(\vec{\phi}) = \sum_{k = 1}^{q} 2 b_k \sqrt{e_k} \sin\phi_k
\qquad (a_j, b_k \in \mathbb{Z} \setminus \{0\}).
~~~

*Then it is **impossible** for $\mathbb{E}[Z^{4m + 2}] = 0$ to hold for all $m \ge 0$.*

*More generally, for **any** two independent bounded symmetric real random variables $R, I$, $\mathbb{E}[(R + \mathrm{i} I)^{4m + 2}] = 0$ for all $m \ge 0$ holds if and only if $\kappa_{4m + 2}(R) = \kappa_{4m + 2}(I)$ for all $m \ge 0$, which forces $\|R\|_\infty = \|I\|_\infty$.*

**Proof.**
Because $R$ and $I$ are independent and symmetric, the entire moment-generating functions $\phi_R(t) = \mathbb{E}[e^{t R}]$ and $\phi_I(t) = \mathbb{E}[e^{t I}]$ are even, and $\mathbb{E}[e^{t(R + \mathrm{i} I)}] = \phi_R(t) \phi_I(\mathrm{i} t)$. Vanishing of $\mathbb{E}[(R + \mathrm{i} I)^{4m+2}]$ for all $m \ge 0$ is equivalent to invariance of $\phi_R(t) \phi_I(\mathrm{i} t)$ under $t \mapsto \mathrm{i} t$, i.e.,

~~~math
\phi_R(t) \phi_I(\mathrm{i} t) = \phi_R(\mathrm{i} t) \phi_I(t) \qquad (\forall t \in \mathbb{C}).
~~~

Taking logarithms near $t = 0$ gives $\log\phi_R(t) - \log\phi_R(\mathrm{i} t) = \log\phi_I(t) - \log\phi_I(\mathrm{i} t)$, i.e. $\kappa_{4m+2}(R) = \kappa_{4m+2}(I)$ for all $m \ge 0$.

- *Sup-norm equality (general independent bounded $R, I$):* Suppose $M_R := \|R\|_\infty > M_I := \|I\|_\infty$, and put $\delta = (M_R - M_I)/2 > 0$. For all $t > 0$, $|\phi_R(\mathrm{i} t)| \le 1$, $\phi_I(t) \le e^{M_I t}$, and $\phi_R(t) \ge \mathbb{P}(R \ge M_R - \delta/2) e^{(M_R - \delta/2) t}$, so $|\phi_I(\mathrm{i} t)| = \frac{\phi_I(t)}{\phi_R(t)} |\phi_R(\mathrm{i} t)| \le C e^{-\delta |t|}$ for all $t \in \mathbb{R}$. By Fourier inversion, the law of $I$ has a density $p_I(x) = (2\pi)^{-1}\int_{\mathbb{R}} e^{-\mathrm{i} t x} \phi_I(\mathrm{i} t)\,dt$ that extends holomorphically to the strip $|\mathrm{Im}\, z| < \delta$; since $p_I(x) = 0$ for all $|x| > M_I$, the identity theorem gives $p_I \equiv 0$, contradiction. By symmetry, $M_R = M_I$.
- *Hilbert-symbol obstruction for decoupled single-mode $\mathbb{Z}[\sqrt{3}]$ traces:* For $R$ and $I$ as above, additivity of independent cumulants gives $\kappa_{4m+2}(R) = \kappa_{4m+2}(2\cos\theta)\sum_{j=1}^p (a_j^2 d_j)^{2m+1}$ and $\kappa_{4m+2}(I) = \kappa_{4m+2}(2\cos\theta)\sum_{k=1}^q (b_k^2 e_k)^{2m+1}$. Since $\kappa_{4m+2}(2\cos\theta) \ne 0$ for infinitely many $m$ (indeed, $\log I_0(2t)$ is not a function of $t^4$ alone because $I_0(2t)$ has real zeros on $\mathrm{i}\mathbb{R}$ and no zeros on $\mathbb{R}$, so $\phi(t)/\phi(\mathrm{i} t)$ is nonconstant), $\sum_{j=1}^p (a_j^2 d_j)^{2m+1} = \sum_{k=1}^q (b_k^2 e_k)^{2m+1}$ holds for infinitely many $m$. Taking $(2m+1)$-th roots forces $\max_j (a_j^2 d_j) = \max_k (b_k^2 e_k)$, so there exist $j, k$ with $d_j / e_k = (b_k / a_j)^2 \in (\mathbb{Q}^\times)^2$. Multiplying norms gives
  ~~~math
  N\left(\frac{a_j \alpha_j}{b_k \beta_k}\right) = \frac{a_j^2 (+d_j)}{b_k^2 (-e_k)} = -1,
  ~~~
  contradicting Proposition 1(3) (equivalently, the local Hilbert symbol satisfies $(d_j, 3)_3 = +1 \ne -1 = (e_k, 3)_3$). $\square$

*(Remark:* Theorem 5 explains precisely why the naive decoupled candidate $f_0 = (W_2 + W_2^{-1}) + (W_3 + W_3^{-1}) - \sqrt{2}(W_1 - W_1^{-1})$ cancels $i = 2$ yet fails at $i = 6$ with $c_{6,0} = -480$: its amplitudes are $\{1, 1\}$ vs. $\{\sqrt{2}\}$, which cannot match.)*

**Theorem 6 (`Paper proof` · Remaining sharp obstructions around Theorem 3).**

1. **Linear-cap $\Omega(N^2)$ bit-length obstruction:** *By the identical Dirichlet box-principle argument of [E0 Theorem 4(b)](../phase98/E0-blind.md), any two-scale base built from $W_1 = w^{R_1}, W_2 = w^{R_2}$ avoiding cross-resonance and low-exponent leakage across $|u''|, |v''| < N$ ($|u'' R_1 + v'' R_2| \ge \kappa N$) requires $\max(R_1, R_2) \ge \frac{\kappa}{2} N(N + 1)$, hence $\ell(b_N) = \Omega(\kappa N^2)$. Theorem 3 therefore leaves `GF-705`'s $b \le 2^N$ linear cap.*
2. **Paired-family $3/4$ ceiling in $\mathcal{R}_2$:** *Let $\tilde{X}_j = (U_j + U_j^{-1})(V_j + V_j^{-1}) - \sqrt{2}(U_j - U_j^{-1})$ on disjoint variable pairs $(U_j, V_j)$ ($1 \le j \le p$), and let $W_j$ be real symmetric Laurent weights on additional even-parity variables disjoint from all $(U_j, V_j)$. For $P = \sum_{j=1}^p W_j \tilde{X}_j$, conditioning on $W$ and using Theorem 1(1) ($B_h := \binom{4h}{2h}\binom{2h}{h} > 0$, **all positive**!) gives*
   ~~~math
   \mathbb{E}\bigl[P^{4r} \mid W\bigr]
   = (4r)! \sum_{h_1 + \cdots + h_p = r} \prod_{j = 1}^{p} \frac{B_{h_j} W_j^{4 h_j}}{(4 h_j)!} > 0
   ~~~
   *on a set of positive measure whenever $P \not\equiv 0$, while all powers $4 \nmid i$ vanish. Thus **exact** $\lfloor 3N / 4 \rfloor$ zero density is an unconditional ceiling across this entire paired $\mathcal{R}_2$ family. (Notice also that because $B_1 = +12 > 0$ has the same sign as $B_1^2 = +144 > 0$, even the Phase 98 E4 coupled product trick $\tilde{X}_1 \tilde{X}_2 + \sum \tilde{X}_j$ adds rather than cancels at $i = 4$.)*
3. **Arithmetic field boundary (fields lacking both norm $-1$ and norm $-2$):** *Our norm-$-2$ construction extends verbatim to every real quadratic field $K$ containing a norm-$-2$ integer $\pi \in \mathcal{O}_K$ with $\pi^2 = 2u$ (ramified $2$: e.g. $\mathbb{Q}(\sqrt{3})$, $\mathbb{Q}(\sqrt{6})$ with $\pi = 2 + \sqrt{6}$, $\mathbb{Q}(\sqrt{11})$ with $\pi = 3 + \sqrt{11}$, $\mathbb{Q}(\sqrt{19})$ with $\pi = 13 + 3\sqrt{19}$ — see `Control C6`), and with an extra factor of $2$ (forming $2\tilde{h}(W_1, W_2) = (\pi^2 u^{k_1+k_2} + \bar{\pi}^2 u^{-(k_1+k_2)}) + 2(u^{k_2-k_1} + u^{-(k_2-k_1)}) - 2(\pi u^{k_1} + \bar{\pi} u^{-k_1}) \in \mathbb{Z}$, where every summand lies in $\mathcal{O}_K$) whenever $\mathcal{O}_K$ contains any norm-$-2$ element. By contrast, real quadratic fields containing **neither** norm $-1$ **nor** norm $-2$ in $\mathcal{O}_K$—such as $\mathbb{Q}(\sqrt{7})$, where $a^2 - 7b^2 \equiv a^2 \in \{0, 1, 2, 4\} \pmod 7$ misses both $-1 \equiv 6$ and $-2 \equiv 5 \pmod 7$, or $\mathbb{Q}(\sqrt{21})$—remain outside both Phase 98 Package E and Theorem 3. Likewise, norm $-3$ ($\sqrt{3}$ in $\mathbb{Z}[\sqrt{3}]$) fails to match the central shift $d = 2$ in $(v^2 + 2 + v^{-2}) - d$ (and exhaustive 2-variable degree-$\le 2$ search over $\mathcal{R}_3$ found zero solutions to $c_1 = c_2 = c_3 = c_5 = c_6 = 0$).*
4. **Fixed-base bridge and benchmark neutrality:** *As documented in [Phase 88 SharedFibre.md](../../notes/phase88/Radices/SharedFibre.md) and [Phase 98 MixedTraces](../../notes/phase98/MixedTraces/README.md#fixed-base-bridge), a horizon-dependent base $b_N \to \infty$ ($\ell(b_N) = \Theta(N^2 \log N)$) yields only an upper bound on the least failing base $F(N, 3/4) \le b_N$ and first failing rank $J_\pi(N, 3/4)$, never a lower bound on passing ranges at any fixed base $b_0$. Fixing $b_0$ causes $|\delta_i|$ to cross $1/2$ past $i = O(\log b_0)$. Zero fixed-base normality verdicts and zero benchmark status changes follow for `BC-02` ($\sqrt{3}$).*

---

## 5. Strongest Objections and Resolutions

1. **Objection 1 (Apparent contradiction with Phase 98 `BA-381` / `E0 Theorem 4(d)` on $\mathbb{Q}(\sqrt{3})$).**
   *Objection:* Phase 98 explicitly cited $\mathbb{Q}(\sqrt{3})$ as the canonical norm-$+1$-only obstruction capping formal cancellation at $1/2$. How can a polynomial-time trace base achieve $> 3/4$ on $\sqrt{3}$?
   *Resolution:* `BA-381` and `E0 Theorem 4(d)` are strictly theorems about **unit-power traces** $f(u^k)$ ($u \in \mathcal{O}_K^\times$). They remain 100% true as stated (`Theorem 4`, `Control C5.3`). Theorem 3 leaves $\mathcal{O}_K^\times$ by introducing the non-unit ramified prime $\pi = 1 + \sqrt{3}$ of norm $-2$ ($\pi^2 = 2u$), which keeps all trace terms in $\mathbb{Z}[\sqrt{3}]$ while multiplying odd exponents by $\sqrt{2}$ and flipping their conjugation sign.

2. **Objection 2 (Non-unit denominator blow-up when powering a norm-$-2$ element).**
   *Objection:* Since $|\pi \bar{\pi}| = 2 > 1$, does raising a norm-$-2$ element $\alpha = \pi u^k$ to the $i$-th power multiply the conjugate error $\bar{\alpha}^E$ by $2^{i/2}$ and destroy smallness of $\delta_i$?
   *Resolution:* The factor $2^{i/2}$ is fully absorbed into the **constant** $\ell^1$ norm $\|\tilde{f}_m\|_1 = 4 + 2\sqrt{2} < 7$! Specifically, every factor of $\sqrt{2}$ in $\mathcal{R}_2(Z)$ raises the per-step growth rate only from $4$ (in Phase 98 Package E) to $4 + 2\sqrt{2} < 7$, so $|\delta_i| < \frac{1}{2}|x - \bar{x}|(7 A q)^{N - 1} w^{-r}$ is still exponentially suppressed by a single linear-in-$N$ (or $N \log N$) choice of $r$, keeping $\ell(b_N) = O_x(N^2)$ (unsteered) or $O_x(N^2 \log N)$ (steered).

3. **Objection 3 (Sign cancellation at $i = 4$ and aliasing of $E_*(i) = 3$ in the star-discrepancy upgrade).**
   *Objection:* In Phase 98 Package E, $D_N^\star$ dropped below $1/2$ because of sign oscillation; moreover, if $\theta_4$ and $\delta_4$ have opposite signs, $\theta_4 + \delta_4$ can wrap across $0 \equiv 1$, and at $m = N + 1$ odd, unbalanced $W_2$-steps can leak into $E = 2$ at $i = N - 1$ (`Control C5.2` shows $c_{7,2} = +931 \ne 0$ when $m = 9, N = 8$).
   *Resolution:* Choosing $m_N \ge N + 3$ odd guarantees $m_N - i \ge 4 > 3$ for all $1 \le i < N$, completely isolating $E \in \{0, 1, 2, 3\}$ (`Control C5.2`: $c_{7, 2} = 0$ at $m = 11$). Choosing the minus sign $-S_r$ makes $(-1)^{E_*(i)} c_{i, E_*(i)} > 0$ across **all four** residue classes $i \bmod 4$, including $i = 4$, so steering $0 < \{12 s A^4 q^4 x\} < 1/(32N)$ aligns $\theta_4$ and $\delta_4$ on the **exact same side** $s$ with zero sign cancellation. (Even if the $+S_r$ sign were used instead, extreme discrepancy $D_N > 3/4 + 1/(8N)$ still holds unconditionally at $m \ge N$ odd, while star discrepancy drops to $\approx 1/2$; see `Control C3`.)

4. **Objection 4 (Impractical worst-case constant in Lemma D1 at $d = 4$, and whether zero-search `D0`-style steering works).**
   *Objection:* Lemma D1's worst-case ceiling $M = 3 \cdot 2^{245} C_\alpha N^{24}$ ($C_\alpha = 43$ on $\sqrt{3}$) is astronomically large, so the theorem only certifies theoretical deterministic polynomial time, not fast worst-case exhaustive search.
   *Resolution:* This honesty caveat (already explicit in Phase 98 Packages D and E) is fully preserved here. In practice, stopping at the first certified hit finds $q = 47$ across the entire range $5 \le N \le 32$ (`{12 * 47^4 * sqrt(3)} in [742, 743] ppm < 1/(32 * 32)`). Attempting a `D0`-style zero-search replacement via $[Z^0] P^4 = 12 \sum_{j=1}^p a_j^4 = 12 T_M$ would require Waring's four-power decomposition ($p = 19$ pairs, blowing up degree to $O(N^{37})$ and adding external Waring machinery); Lemma D1 keeps the base at two variables and $O_x(N^2 \log N)$ bits.

---

## 6. Exact Zero-Float Finite Controls (`C1`–`C6`)

**Finite certificate (exact integer `isqrt` and `Fraction` arithmetic only; zero floating-point operations; certifies only the listed finite inputs).** Every orbit below brackets $x = (P_0 + s\sqrt{D_0}) / Q$ strictly at precision $P = (N + 1)\ell(b) + 128$ bits, propagates both endpoints directly via $b^i x$ (without using the trace formula), asserts identical integer floors at every step $0 \le i < N$, and computes outward-rounded PPM intervals (`[floor, ceil]`) for both $D_N$ and $D_N^\star$ alongside exact hit counts in $(0, \frac{1}{16N})$ (`pos`) and $(1 - \frac{1}{16N}, 1)$ (`neg`).

- **Control `C1` (Steered one-sided $> 3/4 + \frac{3}{16N}$ on `BC-02` $\sqrt{3}$ across $N \in \{5, 6, 7, 8, 9, 12, 16, 24, 32\}$):**
  Using $m_N = 2\lfloor(N+1)/2\rfloor + 3$, least $q$ with $0 < \{12 q^4 \sqrt{3}\} < 1/(32N)$ ($q = 47$ throughout, since $\{12 \cdot 47^4 \sqrt{3}\} \in [742, 743]$ ppm), least odd $r_N$ with $S_{r_N} \ge 96 N (7 q)^{N-1}$, and $b_N = q(T_{r_N(m_N+1)/2} + T_{r_N(m_N-1)/2} - S_{r_N})$:

  | $N$ | $q$ | $m_N$ | $r_N$ | $\ell(b_N)$ | `pos` / `neg` | Certified $D_N$ (PPM) | Certified $D_N^\star$ (PPM) | Proven floor $\frac{3}{4} + \frac{3}{16N}$ (PPM) |
  |---:|---:|---:|---:|---:|---|---:|---:|---:|
  | 5 | 47 | 9 | 45 | 434 | `4` / `0` | **`799,257..799,258`** | **`799,257..799,258`** | `787,500` |
  | 6 | 47 | 9 | 55 | 529 | `5` / `0` | **`832,591..832,592`** | **`832,591..832,592`** | `781,250` |
  | 7 | 47 | 11 | 63 | 724 | `6` / `0` | **`856,400..856,401`** | **`856,400..856,401`** | `776,785` |
  | 8 | 47 | 11 | 73 | 838 | `7` / `0` | **`874,257..874,258`** | **`874,257..874,258`** | `773,437` |
  | 9 | 47 | 13 | 81 | 1,083 | `7` / `0` | **`799,765..799,766`** | **`799,765..799,766`** | `770,833` |
  | 12 | 47 | 15 | 109 | 1,663 | `10` / `0` | **`832,591..832,592`** | **`832,591..832,592`** | `765,625` |
  | 16 | 47 | 19 | 143 | 2,723 | `13` / `0` | **`811,757..811,758`** | **`811,757..811,758`** | `761,718` |
  | 24 | 47 | 27 | 215 | 5,725 | `19` / `0` | **`790,924..790,925`** | **`790,924..790,925`** | `757,812` |
  | 32 | 47 | 35 | 285 | 9,753 | `25` / `0` | **`780,507..780,508`** | **`780,507..780,508`** | `755,859` |

- **Control `C2` (Unsteered $q = 1$ on $\sqrt{3}$ across $N \in \{2, 3, 4, 5, 8, 16, 24\}$):**
  With $q = 1$ and $S_{r_N} \ge 96 N \cdot 7^{N-1}$, all $\lfloor 3N/4 \rfloor$ collapsed indices land in $(0, \frac{1}{32N})$ (`neg = 0` throughout), while $i = 4$ misses because $\{12\sqrt{3}\} \in [784{,}609,\ 784{,}610]$ ppm (floor $20$, distance $> 0.215$ from $\mathbb{Z}$):
  - $N = 2$ ($m = 5, r = 11$, `63` bits): `pos = 1`, $D_2 \in [728{,}548,\ 728{,}549]$, $D_2^\star \in [496{,}497,\ 496{,}498]$;
  - $N = 4$ ($m = 7, r = 19$, `145` bits): `pos = 3`, $D_4 = D_4^\star \in [749{,}981,\ 749{,}982]$;
  - $N = 8$ ($m = 11, r = 31$, `354` bits): `pos = 6`, $D_8 = D_8^\star \in [749{,}999,\ 750{,}000]$;
  - $N = 16$ ($m = 19, r = 55$, `1,045` bits): `pos = 12`, $D_{16} = D_{16}^\star \in [749{,}999,\ 750{,}000]$;
  - $N = 24$ ($m = 27, r = 81$, `2,155` bits): `pos = 18`, $D_{24} = D_{24}^\star \in [749{,}999,\ 750{,}000]$.

- **Control `C3` (Sign-flip comparison $-S_r$ vs. $+S_r$ at $N = 16$, $m = 19$):**
  - Unsteered $q = 1, r = 55$: $-S_r$ ($\tilde{f}_{19}$) gives `pos = [1,2,3,5,6,7,9,10,11,13,14,15]`, `neg = []`, $D_{16} = D_{16}^\star \in [749{,}999,\ 750{,}000]$ ppm; $+S_r$ ($f_{19}$) splits period-$4$ into `pos = [2,6,10,14]` and `neg = [1,3,5,7,9,11,13,15]`, keeping $D_{16} \in [749{,}999,\ 750{,}000]$ while dropping $D_{16}^\star \in [499{,}999,\ 500{,}000]$ ppm.
  - Steered $q = 47, r = 143$: $-S_r$ puts `pos = [1..7,9..11,13..15]` (`13/16`), `neg = []`, $D_{16} = D_{16}^\star \in [811{,}757,\ 811{,}758]$ ppm; $+S_r$ puts `pos = [2,4,6,10,14]` (`5/16`) and `neg = [1,3,5,7,9,11,13,15]` (`8/16`), keeping $D_{16} \in [811{,}757,\ 811{,}758]$ while dropping $D_{16}^\star \in [499{,}999,\ 500{,}000]$ ppm.
  - Sparse Laurent expansion of $\tilde{f}_{31}(Z)^i$ across all $1 \le i \le 24$ confirms every closed-form identity of Theorem 1(1)–(2) identically.

- **Control `C4` (Negative and non-monic $\mathbb{Q}(\sqrt{3})$ irrationals, $A = 2, s = -1$):**
  - $x = -\sqrt{3}/2$: at $N = 5$ ($q = 47, m = 9, r = 49$, `473` bits), `pos = 0, neg = 4`, $D_5 \in [860{,}088,\ 860{,}089]$, $D_5^\star \in [794{,}063,\ 794{,}064]$ ppm ($> 787{,}500$); at $N = 8$ ($q = 170, m = 11, r = 93$, `1,069` bits), `pos = 0, neg = 7`, $D_8 = D_8^\star \in [873{,}207,\ 873{,}208]$ ppm ($> 773{,}437$).
  - $x = (1 - \sqrt{3})/2$: at $N = 5$ ($q = 47$, `473` bits), `pos = 0, neg = 4`, $D_5 = D_5^\star \in [794{,}063,\ 794{,}064]$ ppm; at $N = 8$ ($q = 170$, `1,069` bits), `pos = 0, neg = 7`, $D_8 = D_8^\star \in [873{,}207,\ 873{,}208]$ ppm.

- **Control `C5` (Six fail-closed structural & aliasing controls):**
  1. *Aliasing at $m < N$:* At $N = 8, m = 7$ (odd), $[Z^0]\,\tilde{f}_7(Z)^i = (1, 0, 0, 0, 12, 0, 0, 1862, 420)$ for $0 \le i \le 8$, losing the $i = 7$ zero.
  2. *Insufficient $m = N + 1$ for $E_* = 3$:* At $N = 8, i = 7$, $m = 9$ leaks an unbalanced $W_2$-step into $c_{7, 2} = +931 \ne 0$ (alongside $c_{7, 3} = -336\sqrt{2}$), whereas $m = 11 = N + 3$ gives $c_{7, 0} = c_{7, 1} = c_{7, 2} = 0$ and $c_{7, 3} = -336\sqrt{2}$.
  3. *Unit-only trace control (`BA-381`):* $b = T_{21} + T_{189}$ on $\sqrt{3}$ at $N = 8$ hits only the $4$ odd indices (`pos = [1,3,5,7], neg = []`), with $D_8 \in [607{,}050,\ 607{,}051]$ and $D_8^\star \in [499{,}999,\ 500{,}000]$ ppm ($\le 1/2$).
  4. *Decoupled norm-$-2$ + norm-$+1$ control (`Theorem 5`):* $f_0 = (W_2 + W_2^{-1}) + (W_3 + W_3^{-1}) - \sqrt{2}(W_1 - W_1^{-1})$ has exact constant terms $(1, 0, 0, 0, -36, 0, -480, 0, 3780)$ for $0 \le i \le 8$, failing at $i = 6$.
  5. *Cross-source specificity:* Evaluating $b_{16}(\sqrt{3})$ (`2,723` bits) on `BC-01` ($\sqrt{2}$) gives `pos = 0, neg = 0`, $D_{16} \in [286{,}559,\ 286{,}560]$, $D_{16}^\star \in [212{,}265,\ 212{,}266]$ ppm; on `BC-04` ($\varphi$) gives `pos = 0, neg = 0`, $D_{16} \in [201{,}132,\ 201{,}133]$, $D_{16}^\star \in [118{,}033,\ 118{,}034]$ ppm.
  6. *Norm-$-3$ search negative control:* Exhaustive search over 2-variable coupled degree-$\le 2$ polynomials in $\mathcal{R}_3$ ($R + \sqrt{3} I$ with coefficients in $\{-2, \dots, 2\}$ and $d_{1,0} = 1$) returned `0` polynomials with $c_1 = c_2 = c_3 = c_5 = c_6 = 0$.

- **Control `C6` (Second norm-$+1$-only field check: $\sqrt{6}$ with $\pi = 2 + \sqrt{6}$, $u = 5 + 2\sqrt{6}$, $\pi^2 = 2u$):**
  - $N = 5$ ($q = 39, m = 9, r = 27$, `452` bits): `pos = 4, neg = 0`, $D_5 = D_5^\star \in [799{,}591,\ 799{,}592]$ ppm ($> 787{,}500$);
  - $N = 8$ ($q = 39, m = 11, r = 41$, `819` bits): `pos = 7, neg = 0`, $D_8 = D_8^\star \in [874{,}591,\ 874{,}592]$ ppm ($> 773{,}437$).

---

## 7. Remaining Dependencies and Open Boundaries

1. **Dependencies on earlier repository paper results:**
   - Theorem 3 (strict $> 3/4$ for all $N \ge 5$) depends on [Phase 98 Lemma D1](../../notes/phase98/HalfThreshold/README.md#21-statement-and-independent-proof-weyl-differencing--triangular-tent) ($d = 4$, $c = 32$, `Paper proof`, not yet Lean-verified) to supply $q = O_x(N^{24})$ in deterministic polynomial time. Theorem 2 (unsteered $< 3/4$ one-sided defeat for every fixed $\varepsilon < 3/4$) has **zero** dependency on Lemma D1 and is completely self-contained.
   - Binary polynomial-time permutation compilation depends on [GF-697 §4](../../notes/phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) (stateless sparse-swap bijection kernel-verified in `Phase96SlotScheduler`, end-to-end bit-complexity accounting `Paper proof`).
2. **Formalization status:** None of Theorems 1–6 is yet formalized in Lean 4. Theorem 1(1)–(2)'s binomial identities, Proposition 1(1)–(4), and Proposition 2(1)–(3) are purely finite algebraic/combinatorial statements directly amenable to Lean 4 formalization (mirroring Phase 98 Track C / `Phase98QuadraticTrace.lean`).
3. **Open boundaries (explicitly not resolved here):**
   - **Fixed positive gain $> 3/4 + \delta$** ($\delta > 0$ independent of $N$) for $\sqrt{3}$ in $\mathrm{poly}(N)$ bits remains **Open** (obstructed across the paired $\mathcal{R}_2$ family by Theorem 6(2)).
   - **Linear bit cap $\ell(b_N) = O(N)$ / $b_N \le 2^N$** for $> 3/4$ (or $> 1/2$) on $\sqrt{3}$ remains **Open** outside two-scale decoupled traces (Theorem 6(1)).
   - **Real quadratic fields lacking both norm $-1$ and norm $-2$** (e.g. $\mathbb{Q}(\sqrt{7})$): whether higher-norm coupled identities (norm $-3$, $-6$, etc.) or non-trace mechanisms achieve $> 3/4$ in $\mathrm{poly}(N)$ bits remains **Open**.
   - **Fixed-base normality and discrepancy of `BC-02` ($\sqrt{3}$)** remain completely **Open**; zero benchmark statuses change.
