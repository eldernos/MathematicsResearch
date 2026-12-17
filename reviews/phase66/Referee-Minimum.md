# Referee Review: Minimum-Term & Lower-Tail Strengthening of `Q.md` Theorem 1.1

**Verdict:** **ACCEPT THE MATHEMATICAL ARGUMENT; REQUIRE A 2-LINE ENCLOSURE FIX IN `moment.py` BEFORE FINAL CERTIFICATION.**

All analytic steps of the strengthening (Phase 65 Q–H §1 setup, off-diagonal pointwise bound, factor-of-three rotation averaging, weak-limit / diagonal / portmanteau passage, $\min \ge \text{product}$, lower-tail averaging for $\mathbb{E}[Z^2]$, and monotonicity in $(m, \ell)$) are **sound**, and the conclusion $\ell > 1.9862$ (hence $\liminf_{n\to\infty} W_*(n)/n^{1/3} > 1.9862$, and $> 0.9931$ per switch orientation under eventual ternary `1`-omission) **holds unconditionally** with exact margin $> 0.00153$.

However, **the first failure** occurs in the rational certificate script [moment.py](moment.py#L25-L33), which has two linked interval-direction gaps (using a lower bound `a` on a positive term and checking monotonicity with an upper bound `slope`). Both are trivially repairable without changing $\ell > 1.9862$.

---

## Step-by-Step Verification

### 1. Phase 65 Q–H §1 Setup — **PASS**
Checked against [w2-ex-qh-sol.md](README.md):
- For $1 \le j + h \le 2i$ and $k = i + \lfloor(j+h-1)/2\rfloor < n$, we have $k/2 < i \le k \le n - 1$, $j + h \le k + 1 \le n$, $2i \ge j + h$, and $F(i/n, j/n, h/n) - k/n \in \{1/(2n), 1/n\}$, so every selected triple in $\Lambda_n$ lies in $\{0,\dots,n\}^3$ with $F \le 1$.
- Along a realizing subsequence for $\ell = \liminf W(n)/n^{1/3} < \infty$, $\nu_n \to \nu$ on $[0, 1]$ ($\nu([0,1]) = \ell$), $\mu_n = \nu_n^{\otimes 3} \to \mu = \nu^{\otimes 3}$, $\Lambda_n \to \Lambda \le \mu$ with $F_*\Lambda \ge 4\,dt|_{[0,1]}$, and closed-set portmanteau on $[0, y]$ followed by $y \uparrow s$ gives $\nu([0, s)) \ge \ell s^{1/3}$ for all $s \in (0, 1]$ (in particular $\nu(\{1\}) = 0$).
- Setting $P = \nu/\ell$, $X \sim P$, $Z = X^p$ ($p = 2/3$), $m = \mathbb{E}[Z] \in [0, 1]$ (in fact $m \le 1/3$ from $P(Z<u)\ge \sqrt{u}$), and $a = 2^{-2/3}$, Q–H (7) / `Q.md` (1.4) reads $4 \le \frac{2}{3}\ell^3 - a \ell^3 m$, forcing $\ell \ge 6^{1/3}$ and $m \le (\frac{2}{3} - 4/\ell^3)/a$.

### 2. Off-Diagonal Pointwise Inequality — **PASS**
Let $C = C_* = (5^{2/3} + 4^{2/3})/(4^{2/3} + 2^{2/3})$ and sort any off-diagonal triple $(x, y, z) \in [0, 1]^3 \setminus D$ as $x_1 \ge x_2 \ge x_3 \ge 0$ ($x_1 > x_3$, so $x_1 > 0$). We verify
$$S_{\mathrm{elig}}(x, y, z) \le C(x^p + y^p + z^p) - (C - 1)\sum_{\mathrm{rot}} \mathbf{1}_{u > 2\max(v, w)}\, u^p - 0.69 \min(x^p, y^p, z^p)$$
across all three off-diagonal regimes:
1. **1-eligible triples ($x_1 > 2 x_2 - x_3$):** Only $x_1$ satisfies $2u \ge v + w$. By subadditivity of $t \mapsto t^{2/3}$ on $[0, \infty)$,
   $$S_{\mathrm{elig}} = \left(x_1 + \frac{x_2 + x_3}{2}\right)^p \le x_1^p + 2^{-2/3} x_2^p + 2^{-2/3} x_3^p.$$
   Because $2^{-2/3} < 0.63 < C - 0.69$ (certified in `moment.py` line 22 by $0.63^3 > 1/4$ and $C_{\mathrm{lo}} - 0.63 > 0.69$) and $2^{-2/3} < C$:
   - On the open sector $x_1 > 2 x_2 = 2\max(x_2, x_3)$, the RHS is $x_1^p + C x_2^p + (C - 0.69) x_3^p \ge S_{\mathrm{elig}}$.
   - On the intermediate 1-eligible strip $2 x_2 - x_3 < x_1 \le 2 x_2$, the sector indicator vanishes, so the RHS is $C x_1^p + C x_2^p + (C - 0.69) x_3^p \ge S_{\mathrm{elig}}$ with extra slack $(C - 1)x_1^p$.
   (Note: dropping $(x_2^p + x_3^p)$ from the sector penalty—retaining only $(C-1)u^p$ instead of $(C-1)(u^p+v^p+w^p)$—is essential so the $x_3^p$ coefficient stays $C - 0.69 > 2^{-2/3}$ rather than $1 - 0.69 = 0.31$.)
2. **2-eligible triples ($x_1 \le 2 x_2 - x_3$):** None of the three rotations satisfies $u > 2\max(v, w)$. With $s = x_1 + x_2 > 0$, $u = x_1/s \in [1/2, (2-t)/3] \subseteq [1/2, 2/3]$, $t = x_3/s \in [0, 1/2]$, $a_0 = (1+u)/2 \ge b_0 = (2-u)/2 \ge 2/3$, concavity of $w \mapsto w^p$ gives
   $$\left(a_0 + \frac{t}{2}\right)^p + \left(b_0 + \frac{t}{2}\right)^p \le a_0^p + b_0^p + \frac{p}{2}(a_0^{p-1} + b_0^{p-1}) t \le a_0^p + b_0^p + \frac{2}{3}\left(\frac{3}{4}\right)^{1/3} t^p.$$
   Line 23 of `moment.py` certifies $(2/3)^3(3/4) = 2/9 < 0.63^3$, so the $t$-cost is $\le 0.63 t^p$. Strict concavity of $h(u) = C(u^p + (1-u)^p) - a_0^p - b_0^p$ on $[1/2, 2/3]$ with $h(2/3) = 0$ and $h(1/2) = 2^{1/3}(C - (3/2)^{2/3}) > 0$ (certified by `cl**3 > 9/4` in `moment.py` line 21; note a minor unrelated typo in existing `Q.md` line 82 writing $36^{1/3}+9^{1/3}$ instead of $72^{1/3}+18^{1/3}$) gives $a_0^p + b_0^p \le C(u^p + (1-u)^p)$. Hence $S_{\mathrm{elig}} \le C(x_1^p + x_2^p + x_3^p) - (C - 0.63)x_3^p \le C(x_1^p + x_2^p + x_3^p) - 0.69 x_3^p$.
3. **3-eligible triples:** $2 x_3 \ge x_1 + x_2$ forces $x_1 = x_2 = x_3$, i.e. the full diagonal $D$.

### 3. Factor-of-Three Averaging & Weak-Limit Steps — **PASS**
In the finite cube $\{0,\dots,n\}^3$, reindexing $I_n = \int F^p\,d\Lambda_n$ over the three cyclic rotations gives
$$I_n = \frac{1}{3} \int_{[0,1]^3} \Bigl[E_n(x,y,z)F(x,y,z)^p + E_n(y,z,x)F(y,z,x)^p + E_n(z,x,y)F(z,x,y)^p\Bigr] d\mu_n.$$
Checking the factor of $1/3$ on every term off the full diagonal $D$:
- $\frac{1}{3}\int C(x^p + y^p + z^p)\,d\mu_n = C \int x^p\,d\mu_n$ (3 equal coordinate integrals cancel $1/3$).
- $-\frac{1}{3}\int (C-1)\sum_{\mathrm{rot}}\mathbf{1}_{u>2\max(v,w)} u^p\,d\mu_n = -(C-1)\int_{\{x>2\max(y,z)\}} x^p\,d\mu_n$ (3 equal rotated integrals cancel $1/3$).
- $-\frac{1}{3}\int 0.69 \min(x^p, y^p, z^p)\,d\mu_n = -0.23 \int \min(x^p, y^p, z^p)\,d\mu_n$ (**single** symmetric term, NOT summed over 3 rotations, so $0.69/3 = 0.23$ is exact).

**Diagonal and weak-limit rigor (including possible atoms of $\nu$):**
- On the full diagonal $D = \{(x,x,x)\}$, $\mu_n(D) = n^{-1}\sum_{i=0}^n u_i^3 = W(n)/n = O(n^{-2/3}) \to 0$. On $D$, the LHS integrand is $\le 3\cdot 2^p$, $\mathbf{1}_{u>2\max(v,w)} = 0$, and $0.69\min(x^p,y^p,z^p) \le 0.69$, so extending the off-diagonal inequality to all of $[0,1]^3$ before passing to the limit incurs an additive error at most $(2^p + 0.23)W(n)/n \to 0$. Because the diagonal correction vanishes *before* taking $n \to \infty$, possible atoms of the limit measure $\nu$ (giving $\mu(D) > 0$) cause no obstruction.
- $F^p$, $x^p$, and $\min(x^p, y^p, z^p)$ are continuous and bounded on compact $[0, 1]^3$, so their integrals converge identically under $\Lambda_n \to \Lambda$ and $\mu_n \to \mu$.
- $U = \{(x, y, z) \in [0, 1]^3 : x > 2\max(y, z)\}$ is open in $[0, 1]^3$, so $\mathbf{1}_U x^p$ is nonnegative and lower semicontinuous on $[0, 1]^3$. By portmanteau, $\liminf_{n\to\infty} \int_U x^p\,d\mu_n \ge \int_U x^p\,d\mu$, which reverses under $-(C-1) < 0$.
- By Tonelli's theorem and $\nu([0, x/2)) \ge \ell(x/2)^{1/3}$ ($x > 0$; at $x=0$ the slice is empty),
  $$\int_U x^p\,d\mu = \int_{(0,1]} x^p \nu([0, x/2))^2\,d\nu(x) \ge 2^{-2/3}\ell^2 \int_{[0,1]} x^{2p}\,d\nu(x) = a\ell^3 \mathbb{E}[Z^2].$$
- For i.i.d. $Z_1, Z_2, Z_3 \in [0, 1]$ with $Z_i \sim Z$, $\min(Z_1, Z_2, Z_3) \ge Z_1 Z_2 Z_3$ pointwise, so $\int \min(x^p, y^p, z^p)\,d\mu = \ell^3\mathbb{E}[\min(Z_1,Z_2,Z_3)] \ge \ell^3 m^3$.

Combining with $\int F^p\,d\Lambda \ge 4\int_0^1 t^{2/3}\,dt = 12/5$ yields the exact target inequality:
$$\frac{12}{5} \le \ell^3\Bigl[C m - (C - 1)a\,\mathbb{E}[Z^2] - 0.23 m^3\Bigr].$$

### 4. Lower-Tail Averaging for $\mathbb{E}[Z^2]$ — **PASS**
For any $u \in (0, 1]$, $P(Z < u) = P(X < u^{3/2}) = \nu([0, u^{3/2}))/\ell \ge (u^{3/2})^{1/3} = u^{1/2}$.
For any $r \in [0, 1]$, set $t = r^2 \in [0, 1]$. Pointwise on $[0, 1]$,
$$Z^2 = 2 t Z - t^2 + (Z - t)^2 \ge 2 t Z - t^2 + (t - Z)_+^2, \qquad (t - Z)_+^2 = \int_0^t 2(t - u)\mathbf{1}_{Z < u}\,du.$$
Taking expectations via Tonelli's theorem (nonnegative integrand) gives
$$\mathbb{E}[Z^2] \ge 2 t m - t^2 + \int_0^t 2(t - u)u^{1/2}\,du = 2 t m - t^2 + \frac{8}{15} t^{5/2} = 2 r^2 m - r^4 + \frac{8}{15} r^5.$$
Exact, atom-safe, and sharp (attained when $P(Z < u) = \sqrt{u}$ on $(0, r^2)$ with an atom $1-r$ at $r^2$).

---

## First Failure Identified: Two Enclosure Gaps in `moment.py` (Lines 25–33)

Let $A := (C_* - 1) 2^{-2/3}$ and write the true bracket function as
$$B(m) := (C_* - 2 r^2 A) m + A\bigl(r^4 - \tfrac{8}{15} r^5\bigr) - 0.23 m^3.$$
At $r = 16/25$, we have $r^4 - \frac{8}{15}r^5 = \frac{247}{375} r^4 > 0$, while `moment.py` defines `a = (cl - 1) * al < A` and `slope = ch - 2*r*r*a > C_* - 2*r^2*A`.

1. **Wrong-direction bound in monotonicity check (`moment.py` lines 26–27):**
   `need(slope > F(69, 100))` checks that an **upper bound** on $C_* - 2 r^2 A$ exceeds $0.69$. To certify $B'(m) = (C_* - 2 r^2 A) - 0.69 m^2 > 0$ on $[0, 1]$ (needed to replace $m \le m_{\mathrm{up}}$ by $m_{\mathrm{up}}$ and to justify monotonicity in $\ell \le \ell_0$), the script must check a **lower bound** `cl - 2*r*r*Ah > F(69, 100)`, where `Ah = (ch - 1) * ah > A` uses an upper bound `ah > 2^{-2/3}`.
2. **Wrong-direction bound on the positive constant term (`moment.py` line 32):**
   In `upper = ell**3 * (slope*m + a*(r**4 - 8*r**5/15) - F(23,100)*m**3)`, the lower bound `a < A` is substituted into the **positive** term $+A(r^4 - \frac{8}{15}r^5)$. As a function of $m$, this expression is *not* a global upper bound on $B(m)$ (it lies strictly below $B(m)$ near $m = 0$). Evaluated specifically at $m = m_{\mathrm{up}}$, it happens to dominate $B(m_{\mathrm{up}})$ only because the grouped coefficient $2 r^2 m_{\mathrm{up}} - (r^4 - \frac{8}{15}r^5) \approx +0.09258 > 0$, a positivity check that `moment.py` omits.

### Exact Repair (Verified)
Introduce `ah = F(62997, 10**5)` (or reuse `F(63, 100)` already certified on line 22) with `need(ah**3 > F(1, 4))` and `Ah = (ch - 1) * ah`:
- Replace line 27 with `need(cl - 2*r*r*Ah > F(69, 100))` (gives $1.15748\dots > 0.69$, certifying $B'(m) > 0$ and $B(m) > 0$ on $[0, 1]$).
- Replace `a*(r**4 - 8*r**5/15)` in line 32 with `Ah*(r**4 - 8*r**5/15)` (or add `need(2*r*r*m > r**4 - 8*r**5/15)` before line 32).

With the global-majorant fix (`Ah` on the constant term, `ah = 62997/100000`), exact rational evaluation at $\ell_0 = 1.9862$ still passes cleanly:
- $m_{\mathrm{up}} \approx 0.247908 \in (0, 1)$,
- $\frac{12}{5} - \mathrm{upper}_{\mathrm{global}} \approx 0.001531 > 0$ (and monotonicity in $\ell \in [6^{1/3}, \ell_0]$ holds because $m_{\mathrm{up}}(\ell)$ increases with $\ell$ and $B(m) > 0$ increases on $[0, m_{\mathrm{up}}(\ell_0)]$).

**Bottom line:** The mathematical strengthening $\liminf_{n\to\infty} W_*(n)/n^{1/3} > 1.9862$ is **accepted**; fix the two enclosure checks in `moment.py` lines 25–33 before using it as the final rational certificate.
