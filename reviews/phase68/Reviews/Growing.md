# Independent Verification and Strengthening of the Growing-State Predictor Bound

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Evidence status:** Paper proof (audit and strengthening of the proposed growing-state modification of [Inert.md](../C/Inert.md)). Cross-model review is not independent human peer review; no priority claim is made.

## 1. Verdict and Summary of Findings

The core growing-state impulse decomposition and shifted ramified-$p$ carry descent **is valid** and yields constants completely uniform in $N, S, E$. However, auditing every step non-asymptotically uncovers **one major strengthening** in the exponent and **five technical objections/limitations** (summarized below and detailed as O1–O5 in §3) that materially affect the hypotheses, proof details, and asymptotic consequences:

1. **Exponent strengthening ($(p+1)p^a = \Theta(S)$ improves to $2 + (a+1)(p-1) = O_{b,p}(1 + \log S)$, with $c = 1$).**
   In the $p$-adic descent of [Inert.md](../C/Inert.md#L78-L86), the support of $A^{(i)}$ stays inside $\operatorname{supp}(Y)$ at every stage (it never squares or exponentiates), and the carry-support recurrence $u^{(i+1)} \le (1 + \frac{s_N}{p}\binom{s_N+p-3}{p-2}) u^{(i)} \le (s_N+1)^{p-1} u^{(i)}$ is **linear** in $u^{(i)}$ with multiplicative constant $1$. Moreover, the prefix-shrinking factor $p^{a+1}$ satisfies $p^{a+1} \le 2^{(a+1)(p-1)}$ for every prime $p \ge 2$ and absorbs directly into $C_{x,b}$ without extra powers of $S$. Consequently, for $a = v_p(M)$, the method proves
   $$
   N < N + 1 \le \bigl(C_{x,b}\, S (E + 1)\bigr)^{2 + (a + 1)(p - 1)}
   $$
   with **$c = 1$**. Since $2 + (a + 1)(p - 1) \le (p + 1) p^a$ for all $a \ge 0$ and primes $p \ge 2$, the proposed inequality $N \le [C_{x,b} S^c (E+1)]^{(p+1)p^a}$ holds *a fortiori* (with $c = 1$), while the true exponent is logarithmic rather than linear in $S$: by LTE, $p^a = O_{b,p}(S)$ gives $a \le \lfloor \log_p S \rfloor + O_{b,p}(1)$, so the exponent is $(p - 1)\lfloor \log_p S \rfloor + O_{b,p}(1)$.
2. **Consequence for polylogarithmic errors (`polylog errors iff S small`).**
   - *Direction and one-sidedness:* Small $S$ **excludes** (rather than permits) polylogarithmic errors $E(N) = (\log N)^{O(1)}$, and the theorem is purely a **one-way lower bound** on $(S, E)$ (never an "iff": no low-error predictor construction exists above the threshold).
   - *Sharpness of the breakdown threshold:* Under the proposed exponent $(p+1)p^a = \Theta(S)$, polylogarithmic errors would be excluded **only** for $S(N) = o\bigl(\frac{\log N}{\log \log N}\bigr)$, becoming vacuous (even at $E = 0$) by $S \asymp \frac{\log N}{\log \log N}$. Under the true exponent $2 + (a+1)(p-1) = (p-1)\log_p S + O_{b,p}(1)$, polylogarithmic errors (and even $E(N) = \exp(o(\sqrt{\log N}))$) are ruled out for **all $S(N) = \exp\bigl(o(\sqrt{\log N})\bigr)$**. In particular, every **polylog-state** predictor ($S(N) = (\log N)^A$) must make at least $\exp\bigl(\Omega_{b,p,A}(\frac{\log N}{\log \log N})\bigr)$ errors.
3. **Two $2K$ losses from $D M^2 z^{2K}$, unbounded tail errors $j > N$, and $\ell^1$ vs. $\ell^\infty$ carry control.**
   - Errors for $j > N$ **cannot** be dropped from $Y(z)$ (truncating at $N$ replaces $x$ by a rational and breaks $Y(1/b)^2 = D M^2 b^{-2K}$). Keeping all $j \ge 1$ works because the shift $b^{-K}$ pushes the $j$-th impulse strictly rightward into indices $[j+1, j+K]$ (so $j \ge N$ never touches $Y_0, \dots, Y_N$), while at most $K$ windows overlap at any $n \ge 0$, guaranteeing $|Y_n| \le (b-1)K$ globally even if every $j > N$ errs.
   - One must bound $L_N = \sum_{n \le N} |Y_n|$ by triangle inequality across the $\le E + 1$ active prefix impulses ($L_N \le (b-1)K(E+1)$), **not** via $B \cdot s_N = O(S^2(E+1))$, which would lose a factor of $S^2$ in $u^{(0)}$.
   - Beyond ignoring the $2K$ early carries $U_0, \dots, U_{2K-1}$ in the archimedean cost bound, $z^{2K}$ introduces a **second** loss of $2K$ at the final modulus-$p^2$ step because $\frac{C_a z^{2K}}{1-z} = C_a \sum_{k \ge 2K} z^k$ vanishes on $0 \le k < 2K$, where the prefix has already shrunk to $m = \lfloor(N+1)/p^{a+1}\rfloor - 1$. Tracking this adds $2K p^{a+1} = O_{x,b}(S^2)$ to the upper bound for $N$, which is safely absorbed since the exponent is $\ge p + 1 \ge 3$.
4. **"Ramified prime $p \nmid b$" vs. "$v_p(D) = 1$" (and notation collision on `a`).**
   - If $x \in \mathbb{Q}(\sqrt{d_0})$ ($d_0 > 1$ squarefree) has $d_0 \equiv 3 \pmod 4$ (e.g., $x = \sqrt{3}$ in base $b = 3$), then $p = 2$ **is ramified** in $\mathbb{Q}(x)$ and $2 \nmid b$, yet every integer relation $(2\alpha x + c)^2 = D$ has $D = m^2 d_0$ with $v_2(D) = 2 v_2(m)$ **even**; the method fails here and requires an **odd-valuation prime** $p \mid d_0$ with $p \nmid b$ (i.e., $\operatorname{rad}(d_0) \nmid b$).
   - Conversely, restricting to $v_p(D) = 1$ unnecessarily excludes numbers like $x = 5\sqrt{5}$ where every integer relation $2\alpha x + c = \pm\sqrt{D}$ has $v_5(D) \ge 3$. Allowing arbitrary odd $v_p(D) = 2a_0 + 1$ ($a_0 \ge 0$) fixes this at zero structural cost.
   - The prompt uses `a` both in `2a x + c = √D` and in `a = v_p(M)`; below we write $(2\alpha x + c)^2 = D$ with $\alpha \in \mathbb{Z}\setminus\{0\}$ and reserve $a = v_p(M)$.
5. **LCM vs. product in LTE and scope relative to normality.**
   - Using $\operatorname{lcm}_i(b^{\ell_i} - 1)$ rather than $\prod_i(b^{\ell_i} - 1)$ in $M$ is essential for $p^a = O_{b,p}(S)$ (a product over $S$ length-$1$ cycles would give $v_p = \Theta(S)$ whenever $p \mid b - 1$), and $p = 2$ requires the $v_2(b^2 - 1) - 1$ LTE constant.
   - Because $N^{1/e(S)} \ll N$, the bound proves quantitative non-automaticity rather than digit recurrence or the $(1 - 1/b - o(1))N$ error rate required for normality in Brief.md (archived separately).

---

## 2. Strengthened Theorem and Complete Proof

**Theorem 1 (Growing-state predictor bound).** *Let $b \ge 2$ be an integer, and let $x \in \mathbb{R} \setminus \mathbb{Q}$ satisfy $(2\alpha x + c)^2 = D$ with $\alpha \in \mathbb{Z} \setminus \{0\}$, $c \in \mathbb{Z}$, and $D \in \mathbb{Z}_{>0}$ (replacing $(\alpha, c)$ by $(-\alpha, -c)$ if necessary so that $2\alpha x + c = \sqrt{D} > 0$). Write $x = d_0 + \sum_{j=1}^{\infty} d_j b^{-j}$ with $d_0 = \lfloor x \rfloor$ and $d_j \in \{0, \dots, b-1\}$. Assume there exists a prime $p \nmid b$ such that $v_p(D) = 2 a_0 + 1$ is odd ($a_0 \ge 0$; in particular $a_0 = 0$ when $v_p(D) = 1$).*

*Let $(\Sigma, s_0, g, \delta)$ be any deterministic $S$-state predictor ($S = |\Sigma| \ge 1$, $g : \Sigma \to \{0, \dots, b-1\}$, $\delta : \Sigma \times \{0, \dots, b-1\} \to \Sigma$) driven by the true digits $s_j = \delta(s_{j-1}, d_j)$ ($j \ge 1$), and for $N \ge 1$ let*
$$
E := \#\bigl\{1 \le j \le N : d_j \neq g(s_{j-1})\bigr\}.
$$
*Let $\ell_1, \dots, \ell_m \ge 1$ be the cycle lengths of the correct-transition map $f(s) := \delta(s, g(s))$ on $\Sigma$, set $M := b^S \operatorname{lcm}_{1 \le i \le m}(b^{\ell_i} - 1)$, and put $a := v_p(M)$. Then*
$$
N < N + 1 \le \bigl(C_{x,b}\, S (E + 1)\bigr)^{2 + (a_0 + a + 1)(p - 1)},
\tag{1}
$$
*where the constant*
$$
C_{x,b} := 2 (b + 4)^{1/3} (3 + K_0), \qquad
K_0 := 1 + \left\lceil \log_b \max\bigl(2|\alpha|,\; 2|\alpha|(|d_0| + 1) + |c|\bigr) \right\rceil,
$$
*depends only on $(\alpha, c, d_0, b)$ and is completely uniform in $N, S, E$ (and independent of $p, a_0$). Moreover, $p^a \le p^{a_b} S < b^p S$ and $a \le a_b + \lfloor \log_p S \rfloor$, where*
$$
a_b := \begin{cases}
v_p(b^{\operatorname{ord}_p(b)} - 1) & \text{if } p \ge 3,\\[2pt]
v_2(b^2 - 1) - 1 & \text{if } p = 2.
\end{cases}
\tag{2}
$$
*In particular, when $v_p(D) = 1$ ($a_0 = 0$), the exponent in (1) satisfies $2 + (a + 1)(p - 1) \le (p - 1)\lfloor \log_p S \rfloor + (p - 1)a_b + p + 1 \le (p + 1) p^a$.*

*(Remark on $g$:* If a predictor allowed arbitrary guesses $g : \Sigma \to \mathbb{Z}$, replacing every $g(s) \notin \{0, \dots, b-1\}$ by $0$ leaves the true-digit state trajectory $(s_j)_{j \ge 0}$ untouched and cannot increase $E$; hence $g : \Sigma \to \{0, \dots, b-1\}$ is without loss of generality.)*

### Proof

**Step 1: Impulse telescoping and denominator clearing.**
Because $f : \Sigma \to \Sigma$ has out-degree $1$ on the finite nonempty set $\Sigma$ of size $S$, its directed cycles $C_1, \dots, C_m$ ($m \ge 1$) are vertex-disjoint with $\sum_{i=1}^m \ell_i \le S$, and every state $s \in \Sigma$ enters some cycle $C_i$ after $t(s) \le S - \ell_i \le S - 1$ steps under $f$. Define the autonomous tail value
$$
v(s) := \sum_{k=1}^{\infty} g(f^{k-1}(s))\, b^{-k} \in [0, 1].
$$
For every $s \in \Sigma$, shifting the summation index gives the functional equation
$$
b\, v(s) = g(s) + v(f(s)).
\tag{3}
$$
Separating the first $t = t(s)$ preperiodic steps from the period-$\ell_i$ tail shows that $b^t (b^{\ell_i} - 1) v(s) \in \mathbb{Z}$. Since $t \le S - 1 < S$ and $(b^{\ell_i} - 1) \mid \operatorname{lcm}_r (b^{\ell_r} - 1)$, the integer $M = b^S \operatorname{lcm}_{1 \le i \le m}(b^{\ell_i} - 1)$ satisfies $M v(s) \in \mathbb{Z}$ for every $s \in \Sigma$, as well as
$$
M \le b^S \prod_{i=1}^{m} (b^{\ell_i} - 1) < b^S \prod_{i=1}^{m} b^{\ell_i} = b^{S + \sum_i \ell_i} \le b^{2S}.
$$

Along the true trajectory $s_j = \delta(s_{j-1}, d_j)$, set $\Delta_j := d_j + v(s_j) - b v(s_{j-1})$ for $j \ge 1$. Because $0 \le v(s_J) \le 1$, we have $\sum_{j=1}^J (v(s_j) - b v(s_{j-1})) b^{-j} = v(s_J) b^{-J} - v(s_0) \to -v(s_0)$ as $J \to \infty$, so
$$
x = d_0 + v(s_0) + \sum_{j=1}^{\infty} \Delta_j b^{-j}.
\tag{4}
$$
Whenever step $j$ is predicted correctly ($d_j = g(s_{j-1})$), we have $s_j = \delta(s_{j-1}, g(s_{j-1})) = f(s_{j-1})$, so $\Delta_j = g(s_{j-1}) + v(f(s_{j-1})) - b v(s_{j-1}) = 0$ by (3). For every $j \ge 1$ (including errors at $j > N$), $d_j \in \{0, \dots, b-1\}$ and $v(s_j), v(s_{j-1}) \in [0, 1]$ imply $|\Delta_j| \le b$.

**Step 2: Shifted base-$b$ expansion $Y(z)$ with full infinite tail.**
Using $2\alpha x + c = \sqrt{D}$ and (4), multiply by $M$:
$$
M \sqrt{D} = I_0 + \sum_{j=1}^{\infty} I_j b^{-j}, \qquad
I_0 := M\bigl(2\alpha(d_0 + v(s_0)) + c\bigr) \in \mathbb{Z}, \quad
I_j := 2\alpha M \Delta_j \in \mathbb{Z}.
$$
Put $K := 2S + K_0 \ge 4$ (noting $K_0 \ge 2$). By definition of $K_0$ and $M < b^{2S}$,
$$
|I_0| < b^{2S}\bigl(2|\alpha|(|d_0|+1) + |c|\bigr) \le b^{K-1} < b^K, \qquad
|I_j| \le 2|\alpha| b M < 2|\alpha| b^{2S+1} \le b^K \quad (j \ge 1).
$$
Thus $|I_j| \le b^K - 1$ for every $j \ge 0$, so each $I_j$ expands in signed-magnitude base $b$ of width $K$:
$$
I_j = \sum_{r=0}^{K-1} c_{j,r} b^r, \qquad c_{j,r} \in \{-(b-1), \dots, b-1\},
$$
with $c_{j,r} = 0$ for all $0 \le r < K$ whenever $I_j = 0$ (in particular for every error-free $j \ge 1$). Multiplying by $b^{-K}$ gives
$$
M b^{-K} \sqrt{D} = \sum_{r=0}^{K-1} c_{0,r} b^{-(K-r)} + \sum_{j=1}^{\infty} \sum_{r=0}^{K-1} c_{j,r} b^{-(j+K-r)} = \sum_{n=0}^{\infty} Y_n b^{-n},
$$
where $Y_0 := 0$ and, for $n \ge 1$,
$$
Y_n := \mathbf{1}_{1 \le n \le K}\, c_{0, K-n} + \sum_{j = \max(1,\, n-K)}^{n-1} c_{j,\, j+K-n} \in \mathbb{Z}.
\tag{5}
$$
From (5) we read off three uniform bounds:
1. *Global height:* For $1 \le n \le K$ there are at most $1 + (n - 1) = n \le K$ summands in (5), and for $n > K$ there are at most $K$ summands $j \in [n-K, n-1]$. Hence for **all** $n \ge 0$ (independently of how many errors occur after $N$),
   $$
   |Y_n| \le (b - 1) K =: B.
   $$
2. *Prefix support:* Only $j = 0$ and error indices $1 \le j \le N - 1$ can contribute to $Y_0, \dots, Y_N$ in (5); impulses at $j \ge N$ land entirely on $n \ge j + 1 \ge N + 1$. With at most $E$ error indices in $[1, N-1]$ plus $j = 0$, each contributing at most $K$ nonzero digits,
   $$
   s_N := \#\{0 \le n \le N : Y_n \neq 0\} \le K (E + 1).
   $$
3. *Prefix $\ell^1$-norm:* Applying the triangle inequality directly to (5) before summing overlapping blocks gives
   $$
   L_N := \sum_{n=0}^{N} |Y_n| \le \sum_{r=0}^{K-1} |c_{0,r}| + \sum_{\substack{1 \le j \le N-1 \\ d_j \neq g(s_{j-1})}} \sum_{r=0}^{K-1} |c_{j,r}| \le (b - 1) K (E + 1).
   $$

**Step 3: Carry size past the $2K$ threshold.**
Define the formal series
$$
U(z) := \frac{Y(z)^2 - D M^2 z^{2K}}{1 - bz} = \sum_{n=0}^{\infty} U_n z^n \in \mathbb{Z}[[z]],
$$
whose coefficients are integers because $(1 - bz)^{-1} = \sum_{k \ge 0} b^k z^k \in \mathbb{Z}[[z]]$. Since $|Y_n| \le B$, $Y(z)^2 - D M^2 z^{2K}$ converges absolutely at $z = 1/b$ to $Y(1/b)^2 - D M^2 b^{-2K} = 0$, so $U_n = -\sum_{h \ge 1} b^{-h} [z^{n+h}](../README.md)^2 - D M^2 z^{2K})$. Whenever $n \ge 2K$ and $h \ge 1$, we have $n + h > 2K$, so the $-D M^2 z^{2K}$ term drops out completely:
$$
U_n = -\sum_{h=1}^{\infty} b^{-h} [z^{n+h}] Y(z)^2 \qquad (n \ge 2K).
$$
Splitting $[z^{n+h}] Y^2 = \sum_{i=0}^n Y_i Y_{n+h-i} + \sum_{i=n+1}^{n+h} Y_i Y_{n+h-i}$ as in [Inert.md](../C/Inert.md#L53-L58) yields, for all $n \ge 2K$,
$$
|U_n| \le \frac{B L_n}{b - 1} + \frac{B^2 b}{(b - 1)^2}.
$$
Assume $N \ge 2K$ (the trivial case $N < 2K$ is checked at the end). For every $j \ge 2K + 1$, $[z^j] (Y^2 - D M^2 z^{2K}) = [z^j] Y^2$, so $U_j - b U_{j-1} = [z^j] Y^2$ gives $b |U_{j-1}| \le |U_j| + |[z^j] Y^2|$. Summing over $j = 2K + 1, \dots, N$ and cancelling $\sum_{j=2K+1}^{N-1} |U_j|$ leaves
$$
(b - 1) \sum_{j=2K}^{N-1} |U_j| \le b |U_{2K}| + (b - 1) \sum_{j=2K+1}^{N-1} |U_j| \le |U_N| + \sum_{j=2K+1}^{N} |[z^j] Y^2| \le |U_N| + L_N^2.
$$
Substituting $B = (b-1)K$ and $L_N \le (b-1)K(E+1)$ gives $|U_N| \le (b-1)K^2(E+1) + b K^2 \le (2b-1)K^2(E+1)$. Since $\frac{2b-1}{b-1} \le 3$ for $b \ge 2$ and $2K + 1 \le K^2(E+1)^2$ for $K \ge 4$, the total number of nonzero carries through $N$ satisfies
$$
u^{(0)} := \#\{0 \le j \le N : U_j \neq 0\} \le 2K + 1 + \frac{L_N^2 + |U_N|}{b - 1} \le (b + 3) K^2 (E + 1)^2.
\tag{6}
$$

**Step 4: Non-asymptotic $\tilde{a}$-step $p$-descent with $z^{2K}$.**
Put $\tilde{a} := a_0 + a$, so $v_p(D M^2) = 2\tilde{a} + 1$. Let $\bar{b} \in \{1, \dots, p^{2\tilde{a}+2}-1\}$ satisfy $b \bar{b} \equiv 1 \pmod{p^{2\tilde{a}+2}}$. Let $A^{(0)}, V^{(0)} \in \mathbb{Z}[[z]]$ have canonical coefficients in $\{0, \dots, p^{2\tilde{a}+2}-1\}$ congruent to $\bar{b}^k Y_k$ and $\bar{b}^k U_k$ modulo $p^{2\tilde{a}+2}$, respectively, and set $C_0 := D M^2 \bar{b}^{2K}$ (so $v_p(C_0) = 2\tilde{a} + 1$). Then
$$
(A^{(0)})^2 \equiv C_0 z^{2K} + d V^{(0)} \pmod{p^{2\tilde{a}+2}}, \qquad d := 1 - z,
$$
with $\operatorname{supp}(A^{(0)}) \subseteq \operatorname{supp}(Y)$ and $\#\{0 \le k \le N : V_k^{(0)} \not\equiv 0 \pmod{p^{2\tilde{a}+2}}\} \le u^{(0)}$.

Define $N_0 := N$ and $N_{i+1} := \lfloor (N_i + 1)/p \rfloor - 1$ for $0 \le i \le \tilde{a}$. By induction, suppose at stage $i \in \{0, \dots, \tilde{a}\}$ we have $A^{(i)}, V^{(i)} \in \mathbb{Z}[[z]]$ and $C_i \in \mathbb{Z}$ with $v_p(C_i) = 2(\tilde{a}-i) + 1$, $\operatorname{supp}(A^{(i)}) \subseteq \operatorname{supp}(Y)$, and $(A^{(i)})^2 \equiv C_i z^{2K} + d V^{(i)} \pmod{p^{2(\tilde{a}-i)+2}}$. Put $u^{(i)} := \#\{0 \le k \le N_i : V_k^{(i)} \not\equiv 0 \pmod{p^{2(\tilde{a}-i)+2}}\}$. Let $H_k^{(i)} \in \{0, \dots, p-1\}$ be the canonical residue of $\sum_{j=0}^k A_j^{(i)} \bmod p$, with $H_{-1}^{(i)} := 0$.
- If $Y_k = 0$, then $A_k^{(i)} = 0$, so $H_k^{(i)} = H_{k-1}^{(i)}$ and $[z^k](../README.md)}) = 0$ in $\mathbb{Z}$. Since $A^{(i)} - d H^{(i)} \equiv 0 \pmod p$, the quotient $A^{(i+1)} := (A^{(i)} - d H^{(i)})/p \in \mathbb{Z}[[z]]$ again satisfies $\operatorname{supp}(A^{(i+1)}) \subseteq \operatorname{supp}(Y)$.
- Modulo $p$, $C_i z^{2K} \equiv 0$, so $(A^{(i)})^2 \equiv d V^{(i)} \pmod p$ and
  $$
  (A^{(i)})^{p-2} V^{(i)} \equiv \frac{(A^{(i)})^p}{1 - z} \equiv (1 - z)^{p-1} (H^{(i)})^p \equiv (1 + z + \dots + z^{p-1}) H^{(i)}(z^p) \pmod p.
  $$
  Each $0 \le j \le N_{i+1}$ with $H_j^{(i)} \neq 0$ forces all $p$ coefficients $pj, \dots, pj + p - 1 \le N_i$ on the left to be nonzero modulo $p$. Counting multisets of $p - 2$ indices from $\operatorname{supp}(A^{(i)}) \cap [0, N_i]$ (size $\le s_N$) gives, for $h^{(i)} := \#\{0 \le j \le N_{i+1} : H_j^{(i)} \neq 0\}$,
  $$
  p\, h^{(i)} \le \binom{s_N + p - 3}{p - 2} u^{(i)}
  $$
  (interpreting the binomial factor as $1$ for $p = 2$, and $0$ if $s_N = 0, p \ge 3$).
- If $i < \tilde{a}$, then $v_p(C_i) \ge 3$, so in $p^2 (A^{(i+1)})^2 = (A^{(i)})^2 - d(2A^{(i)} - d H^{(i)}) H^{(i)}$ the series $d\bigl(V^{(i)} - (2A^{(i)} - d H^{(i)}) H^{(i)}\bigr)$ is divisible coefficientwise by $p^2$; since $d^{-1} \in \mathbb{Z}[[z]]$, both $C_{i+1} := C_i / p^2$ and $V^{(i+1)} := \bigl(V^{(i)} - (2A^{(i)} - d H^{(i)}) H^{(i)}\bigr)/p^2$ lie in $\mathbb{Z}$ and $\mathbb{Z}[[z]]$. Because $\operatorname{supp}(2A^{(i)} - d H^{(i)}) \subseteq \operatorname{supp}(Y)$, the product $(2A^{(i)} - d H^{(i)}) H^{(i)}$ has at most $s_N h^{(i)}$ nonzero coefficients through $N_{i+1}$. Using $\binom{s_N+p-3}{p-2} = \prod_{r=1}^{p-2} (1 + \frac{s_N-1}{r}) \le s_N^{p-2}$ (for $s_N \ge 1$, $p \ge 3$) and setting $s := s_N + 1$, we obtain for all primes $p \ge 2$ and all $s_N \ge 0$:
  $$
  u^{(i+1)} \le u^{(i)} + s_N h^{(i)} \le \left(1 + \frac{s_N}{p}\binom{s_N + p - 3}{p - 2}\right) u^{(i)} \le \left(1 + \frac{s_N^{p-1}}{p}\right) u^{(i)} \le s^{p-1} u^{(i)}.
  $$
  Thus after $\tilde{a}$ steps, $u^{(\tilde{a})} \le s^{\tilde{a}(p-1)} u^{(0)}$.

At the final stage $i = \tilde{a}$ (modulus $p^2$, $v_p(C_{\tilde{a}}) = 1$), put $m := N_{\tilde{a}+1}$. Repeated floor division satisfies $m + 1 = \lfloor (N + 1)/p^{\tilde{a}+1} \rfloor$. Modulo $p^2$,
$$
\frac{C_{\tilde{a}} z^{2K}}{1 - z} \equiv (2 A^{(\tilde{a})} - d H^{(\tilde{a})}) H^{(\tilde{a})} - V^{(\tilde{a})} \pmod{p^2}.
\tag{7}
$$
On the left-hand side of (7), coefficients $0 \le k < 2K$ vanish, while **every** coefficient $k \ge 2K$ equals $C_{\tilde{a}} \not\equiv 0 \pmod{p^2}$. Hence on $[0, m]$ at least $\max(0, m + 1 - 2K)$ coefficients on the right are nonzero modulo $p^2$, giving
$$
m + 1 - 2K \le u^{(\tilde{a})} + s_N h^{(\tilde{a})} \le s^{p-1} u^{(\tilde{a})} \le s^{(\tilde{a}+1)(p-1)} u^{(0)}.
\tag{8}
$$
Since $\frac{N+1}{p^{\tilde{a}+1}} - 1 < \lfloor \frac{N+1}{p^{\tilde{a}+1}} \rfloor = m + 1$, combining (6) and (8) for $N \ge 2K$ with $e := 2 + (\tilde{a}+1)(p-1) \ge 3$, $2K + 1 \le K^2(E+1)^2$, $K = 2S + K_0 \le (2+K_0)S$, and $s \le K(E+1) + 1 \le (3+K_0)S(E+1)$ yields
$$
N + 1 \le p^{\tilde{a}+1}\bigl(2K + 1 + s^{e-2} u^{(0)}\bigr)
\le p^{\tilde{a}+1} (b + 4) K^2 (E + 1)^2 s^{e-2}
\le p^{\tilde{a}+1} (b + 4) \bigl((3 + K_0) S (E + 1)\bigr)^e.
$$
For every prime $p \ge 2$ we have $p \le 2^{p-1}$, so $p^{\tilde{a}+1} \le 2^{(\tilde{a}+1)(p-1)} = 2^{e-2}$, and $\frac{b+4}{4} \le (b+4)^{e/3}$ because $e \ge 3$. Thus $p^{\tilde{a}+1}(b+4) \le \bigl(2(b+4)^{1/3}\bigr)^e$, proving (1) for $N \ge 2K$. If $N < 2K$, then $N + 1 \le 2K \le 2(2+K_0)S < \bigl(C_{x,b} S(E+1)\bigr)^3 \le \bigl(C_{x,b} S(E+1)\bigr)^e$, so (1) holds for all $N \ge 1$.

**Step 5: Lifting the exponent (LTE) bound on $a = v_p(M)$.**
Since $p \nmid b$, $v_p(b^S) = 0$, so $a = v_p\bigl(\operatorname{lcm}_i(b^{\ell_i} - 1)\bigr) = \max_{1 \le i \le m} v_p(b^{\ell_i} - 1)$ with $1 \le \ell_i \le S$.
- If $p \ge 3$, let $r_0 = \operatorname{ord}_p(b) \le p - 1$. Either $r_0 \nmid \ell_i$ (so $v_p(b^{\ell_i} - 1) = 0$) or $\ell_i = r_0 k$ with $1 \le k \le S$, in which case LTE gives $v_p(b^{\ell_i} - 1) = v_p(b^{r_0} - 1) + v_p(k) \le a_b + \lfloor \log_p S \rfloor$ and $p^{v_p(b^{\ell_i}-1)} = p^{a_b} p^{v_p(k)} \le p^{a_b} S < b^p S$.
- If $p = 2$ (so $b$ is odd), either $\ell_i$ is odd (giving $v_2(b^{\ell_i} - 1) = v_2(b - 1) \le v_2(b^2 - 1) - 1 = a_b$) or $\ell_i \ge 2$ is even, where LTE at $p = 2$ gives $v_2(b^{\ell_i} - 1) = v_2(b - 1) + v_2(b + 1) + v_2(\ell_i) - 1 = a_b + v_2(\ell_i) \le a_b + \lfloor \log_2 S \rfloor$ and $2^{v_2(b^{\ell_i}-1)} \le 2^{a_b} S < b^2 S$.

Finally, for $a_0 = 0$, $p^a \ge 1 + a(p - 1)$ implies $(p + 1)p^a \ge (p + 1) + a(p + 1)(p - 1) \ge p + 1 + a(p - 1) = 2 + (a + 1)(p - 1)$. $\blacksquare$

---

## 3. Detailed Objections and Structural Audit

### O1. Exponential overestimate in the proposed $p$-descent exponent
The prompt's exponent $(p+1)p^a$ treats each $p$-descent step as composing power bounds ($s \mapsto s^p$), which would give exponent $\Theta_{b,p}(S)$ via $p^a = O_{b,p}(S)$. As shown in Step 4 (matching the fixed-$a$ exponent $2 + (a+1)(p-1)$ already noted in [Inert.md](../C/Inert.md#L80)), `supp(2A - dH) ⊆ supp(Y)` keeps the first factor in $(2A - dH)H$ of fixed support size $\le s_N$ throughout all $a$ iterations, making the carry recurrence linear in $u^{(i)}$ rather than polynomial of degree $p$. This exponential reduction in the exponent ($O(\log S)$ vs. $\Theta(S)$) is decisive for growing $S(N)$: at $S = \lceil \log_b N \rceil$, the exponent $(p+1)p^a$ already collapses to triviality ($[C S(E+1)]^{C' S} \ge N$ holds at $E = 0$), whereas $2 + (a+1)(p-1)$ remains nontrivial all the way to $S = \exp(c\sqrt{\log N})$.

### O2. Why $\operatorname{lcm}_i(b^{\ell_i} - 1)$ (not $\prod_i$) is indispensable, plus $p = 2$ and $S = 1$
- **LCM vs. product:** Although $\prod_{i=1}^m (b^{\ell_i} - 1) < b^S$ satisfies the same archimedean bound $M < b^{2S}$, replacing $\operatorname{lcm}_i(b^{\ell_i} - 1)$ by $\prod_i(b^{\ell_i} - 1)$ would give $v_p(M) = \sum_i v_p(b^{\ell_i} - 1)$. For a predictor with $S$ disjoint self-loops ($\ell_1 = \dots = \ell_S = 1$) in a base with $p \mid (b - 1)$, the product would have $v_p = S \cdot v_p(b-1) = \Theta(S)$ and $p^a = p^{\Theta(S)}$, breaking LTE completely. Using $\operatorname{lcm}_i$ turns $\sum_i$ into $\max_i$ and is essential.
- **$p = 2$ and $S = 1$ edge cases:** At $p = 2$, naive odd-prime LTE $v_2(b^\ell - 1) = v_2(b - 1) + v_2(\ell)$ is **false** for even $\ell$ when $b \equiv 3 \pmod 4$ (e.g., $b = 3, \ell = 2$: $v_2(3^2 - 1) = 3 \neq 1 + 1$); formula (2) uses $a_b = v_2(b^2 - 1) - 1$, which is exact. At $S = 1$, $\log_p S = 0$ while $a = v_p(b - 1)$ can be positive (e.g., $b = 6, p = 5 \implies a = 1$), so asymptotic forms of the exponent must be written $O_{b,p}(1 + \log S)$, never $O_{b,p}(\log S)$.

### O3. Ramification vs. odd valuation $v_p(D)$
Let $d_0 > 1$ be the squarefree kernel of $\mathbb{Q}(x) = \mathbb{Q}(\sqrt{d_0})$.
- **Ramified $p = 2$ without odd $v_2(D)$:** When $d_0 \equiv 3 \pmod 4$ (e.g., $x = \sqrt{3}$ in base $b = 3$), the prime $p = 2$ ramifies in $\mathbb{Q}(\sqrt{3})$ ($\Delta = 12$) and $2 \nmid 3$, yet every integer representation $(2\alpha x + c)^2 = D$ has $D = m^2 \cdot 3$ and $v_2(D) = 2 v_2(m)$ even. The proof fails because $C_{\tilde{a}}$ never reaches valuation $1$ modulo $p^2$. The precise arithmetic hypothesis is $\operatorname{rad}(d_0) \nmid b$ (existence of a prime $p \mid d_0$ with $p \nmid b$), not merely existence of a ramified prime $p \nmid b$.
- **Odd valuation $v_p(D) > 1$:** For $x = 5\sqrt{5}$, every integer representation $2\alpha x + c = \sqrt{D}$ has $c = 0$ and $D = 500\alpha^2$, so $v_5(D) = 3 + 2v_5(\alpha) \ge 3$ cannot equal $1$. Allowing general odd $v_p(D) = 2a_0 + 1$ in Theorem 1 covers every $x \in \mathbb{Q}(\sqrt{d_0}) \setminus \mathbb{Q}$ whenever $\operatorname{rad}(d_0) \nmid b$.
- **Excluded bases:** When $\operatorname{rad}(d_0) \mid b$ (e.g., $\varphi$ in base $5$ or $10$; $\sqrt{2}$ in base $2$ or $6$; $\sqrt{3}$ in base $3$ or $6$), no prime satisfies the hypothesis, for the same reason noted in [Inert.md](../C/Inert.md#L138).

### O4. Three delicate points in the series construction and carry descent
1. **Non-truncation past $N$:** One cannot drop error impulses at $j > N$; keeping the full infinite sum is harmless on $[0, N]$ *only* because the shift $K \ge 2S + K_0$ makes $n = j + K - r \ge j + 1$ strictly exceed $j$, while bounding $|Y_n| \le (b-1)K$ globally for all $n \ge 0$ controls the convergent tail series for $U_N$.
2. **Avoiding $L_N \le B s_N$:** Because up to $K$ width-$K$ impulses overlap, $\max_n |Y_n|$ is $O_b(S)$ rather than $O(b)$. Bounding $L_N$ via $B s_N$ would give $O(S^2(E+1))$ and force $c = 2$ (or $5/3$); triangle-inequality summation over the $E + 1$ active impulses keeps $L_N = O_b(S(E+1))$ and achieves $c = 1$.
3. **Second $2K$ loss in (7):** Replacing $D$ by $D M^2 z^{2K}$ kills the first $2K$ coefficients of $\frac{C_{\tilde{a}} z^{2K}}{1-z} \bmod p^2$ on the compressed prefix $[0, m]$ ($m \approx N/p^{\tilde{a}+1}$), not merely the first $2K$ archimedean carries in $u^{(0)}$. Both losses must be included, as done in (6) and (8).

### O5. Scope relative to digit recurrence and normality
Even at $S = 1$, Theorem 1 yields $E(N) \ge \Omega_{x,b}(N^{1/(p+1+a(p-1))}) \ll N$. As noted in Brief.md (archived separately), a ternary sequence in $\{0, 2\}^{\mathbb{N}}$ omitting digit $1$ permanently can still carry full $1$-bit/trit entropy and force $E(N) \sim N/2$ against *every* $S$-state predictor (including constant guess $1$, which errs $N$ times, and constant guesses $0$ or $2$, which err $\sim N/2$ times). Thus Theorem 1 establishes **quantitative deterministic non-automaticity / approximation hardness** (ruling out sparse perturbations of growing-state automata), not digit recurrence or the $E(N) \ge (1 - 1/b - o(1))N$ threshold characterizing normality.

---

## 4. Consequences Checked

### C1. Polylogarithmic-error regime (`polylog errors iff S small`)
Set $e(S) := (p - 1)\lfloor \log_p S \rfloor + (p - 1)(a_0 + a_b + 1) + 2$. Theorem 1 rewrites as the lower bound
$$
E + 1 \ge \frac{(N + 1)^{1/e(S)}}{C_{x,b}\, S}.
\tag{9}
$$
- **No "iff" for actual digits of $x$:** Inequality (9) is strictly a one-way lower bound. When $S$ is small, polylogarithmic errors are **impossible** (the opposite of "polylog errors when $S$ is small"); when $S$ is large (save the trivial $S \ge N - E$ counter lookup on a single prefix $[1, N]$), (9) provides no upper-bound construction of a low-error predictor.
- **Exact regime where Theorem 1 excludes $E(N) \le (\log N)^A$:** Taking logarithms in (1) gives
  $$
  \log(N + 1) \le e(S)\,\bigl(\log C_{x,b} + \log S + \log(E + 1)\bigr).
  $$
  If $E(N) \le (\log N)^A$ (or even $E(N) \le \exp(o(\sqrt{\log N}))$), then $\log(E + 1) = o(\sqrt{\log N})$, so $\log N \le O_{x,b,p}\bigl((1 + \log S)(\log S + o(\sqrt{\log N}))\bigr)$, which forces $\log S \ge \Omega_{x,b,p}(\sqrt{\log N})$. Therefore:
  - **Theorem 1 rules out polylogarithmic errors if and only if $S(N) \le \exp\bigl(c_0 \sqrt{\log N}\bigr)$** for sufficiently small $c_0 = c_0(x, b, p) > 0$ (in particular, for **every** $S(N) = \exp(o(\sqrt{\log N}))$).
  - At **polylogarithmic state counts** $S(N) = (\log N)^A$ ($A > 0$ fixed), $e(S) = O_{x,b,p,A}(\log \log N)$, and (9) forces super-polylogarithmic errors:
    $$
    E(N) \ge \exp\left(\Omega_{x,b,p,A}\!\left(\frac{\log N}{\log \log N}\right)\right).
    $$
  - By contrast, the unsharpened exponent $(p + 1)p^a = \Theta(S)$ would only have ruled out polylogarithmic errors for $S(N) = o\bigl(\frac{\log N}{\log \log N}\bigr)$.

### C2. Forecasting via fixed $r$ (all three formulations)

1. **$r$-step-ahead horizon forecasting (predicting $d_{j+r-1}$ after seeing $d_1, \dots, d_{j-1}$, fixed $r \ge 1$).**
   Suppose an $S$-state machine $(\Sigma, s_0, g, \delta)$ with true-digit transitions $s_j = \delta(s_{j-1}, d_j)$ emits at time $j - 1$ a forecast $\hat{d}_{j+r-1} := g(s_{j-1})$ for the digit $r$ steps ahead ($r = 1$ is Theorem 1), making $E_r := \#\{1 \le j \le N - r + 1 : d_{j+r-1} \neq g(s_{j-1})\}$ errors on $[r, N]$. Build a standard $1$-step predictor on $\Sigma' := \Sigma \times \{0, \dots, b-1\}^{r-1}$ ($S' = b^{r-1} S$ states) by buffering the FIFO queue $(q_1, \dots, q_{r-1})$ of pending forecasts (initialized to $0^{r-1}$): at step $k \ge 1$, output $\hat{d}_k = q_1$ (or $g(s_0)$ if $r = 1$) and on observing $d_k$ transition $(s, q_1, \dots, q_{r-1}) \mapsto (\delta(s, d_k), q_2, \dots, q_{r-1}, g(s))$. All transitions read only the true digit $d_k$, and errors on $[1, N]$ are at most $E' \le E_r + (r - 1) \le r(E_r + 1) - 1$. Applying Theorem 1 to $\Sigma'$ gives, for every $r \ge 1$,
   $$
   N + 1 \le \bigl(C_{x,b}\, r b^{r-1} S (E_r + 1)\bigr)^{2 + (a_0 + a' + 1)(p - 1)}, \qquad
   a' \le a_b + \bigl\lfloor \log_p(b^{r-1} S) \bigr\rfloor.
   $$
   For **fixed $r$**, $r b^{r-1}$ and $(r-1)\log_p b$ absorb into the uniform constants; in fact, thanks to the $O(1 + \log S')$ exponent, nontrivial bounds persist even for **growing lookahead $r(N) = o(\sqrt{\log N})$** when $S = \exp(o(\sqrt{\log N}))$. *(Note:* If instead an $S$-state forecaster predicts aligned $r$-digit blocks, since $p \nmid b \implies p \nmid b^r$, applying Theorem 1 directly in base $B = b^r$ requires **no** $b^{r-1}$ state blowup.)

2. **Memory-$r$ history forecasters — causal and Rauzy reverse-direction (Brief.md §B1 (archived separately)).**
   - *Causal memory $r$:* Any rule $\hat{d}_j = g(d_{j-r}, \dots, d_{j-1})$ mapping the last $r$ digits to one guess is a de Bruijn deterministic predictor with $S = b^r$ states and at most $E + r$ total errors on $[1, N]$ (including the $r$ startup positions). Theorem 1 gives $E(N) \ge \Omega_{x,b,r}(N^{1/e(b^r)})$ for every fixed $r \ge 0$, and remains super-polylogarithmic for growing memory $r(N) = o(\sqrt{\log N})$.
   - *Rauzy reverse-direction memory $r$ ($\hat{d}_j = g(d_{j+1}, \dots, d_{j+r})$):* Although non-causal left-to-right, the backward de Bruijn map $G(u_1, \dots, u_r) := (g(u_1, \dots, u_r), u_1, \dots, u_{r-1})$ on $\{0, \dots, b-1\}^r$ has out-degree $1$, so its cycle lengths $\ell_i$ sum to $\le b^r$. On each of the $\le E + 1$ maximal reverse-error-free intervals in $[1, N]$, $(d_j, \dots, d_{j+r-1}) = G^{w-r+1-j}(d_{w-r+1}, \dots, d_w)$ follows a backward orbit of $G$: trimming at most $b^r$ right-end preperiodic steps leaves a purely periodic block $[u_q, w_q']$ of period $\ell_{i_q}$ whose contribution $\sum_{j=u_q}^{w_q'} d_j b^{-j} = v_q b^{-(u_q-1)} - v_q' b^{-w_q'}$ clears to two integer endpoint impulses after multiplying by $\tilde{M} := \operatorname{lcm}_i(b^{\ell_i} - 1) < b^{b^r}$ (keeping $\tilde{M} d_j b^{-j}$ verbatim at the $\le (b^r + r)(E + 1)$ non-block prefix positions and at all $j > N$). Shifting by $\tilde{K} = b^r + O_{x,b}(1)$ therefore yields $E(N) \ge \Omega_{x,b,r}(N^{1/e(b^r)})$ for fixed $r$ (and super-polylogarithmic errors for $r(N) = o(\sqrt{\log N})$) in Rauzy's reverse direction as well.

3. **Fixed rational affine scalings $y = r x + t$ ($r \in \mathbb{Q}^\times, t \in \mathbb{Q}$, [Inert.md §Fixed multipliers](../C/Inert.md#L87)).**
   Writing $r = u/q$ and $t = u'/q$ ($q \in \mathbb{Z}_{>0}$, $u \in \mathbb{Z}\setminus\{0\}$, $u' \in \mathbb{Z}$), we have $\bigl(2\alpha q y + (u c - 2\alpha u')\bigr)^2 = u^2 D$, where $v_p(u^2 D) = 2(a_0 + v_p(u)) + 1$ is still odd. Theorem 1 therefore applies verbatim to every fixed nonzero rational affine image $r x + t$ (replacing $a_0$ by $a_0 + v_p(u)$).
