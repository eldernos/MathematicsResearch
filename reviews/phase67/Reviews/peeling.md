# Review of Candidate F (Peeling, Exact Order, and R4 Audit)

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

## 1. Verdict on the General Claim: **PROVED (Unconditionally)**

The claim is **true in full generality** for every real number $x \in \mathbb{R}$, every integer base $b \ge 2$, and every earliest match $(i,j)$ of length $n \ge 0$ (using the floor-defined base-$b$ fractional digits). No irrationality assumption, Diophantine overshoot bound, or cofactor threshold $Q' > G$ is needed.

### Setup and Conventions

Fix an integer base $b \ge 2$ with prime factorization $b = \prod_{\ell \mid b} \ell^{\beta_\ell}$, and fix $x \in \mathbb{R}$. Define the fractional base-$b$ digits of $x$ for $m \ge 1$ by
$$
d_m := \lfloor b^m x \rfloor - b \lfloor b^{m-1} x \rfloor = \lfloor b\{b^{m-1} x\} \rfloor \in \{0, 1, \dots, b-1\},
$$
where $\{y\} := y - \lfloor y \rfloor \in [0, 1)$. By induction on $n \ge 0$, for every $m \ge 0$,
$$
\lfloor b^n \{b^m x\} \rfloor = \sum_{k=1}^n d_{m+k} b^{n-k}.
$$
Hence for any $0 \le i < j$ and any $n \ge 0$, the match-length condition $L(i,j) := \sup\{k \ge 0 : d_{i+1}\cdots d_{i+k} = d_{j+1}\cdots d_{j+k}\} \ge n$ holds **if and only if** $\{b^i x\}$ and $\{b^j x\}$ lie in the same half-open $b$-adic cylinder $[a b^{-n}, (a+1)b^{-n})$ for some integer $0 \le a < b^n$. *(Convention note: for a $b$-adic rational $x$, the floor definition produces the terminating expansion; the non-terminating trailing-$(b-1)$ expansion does not satisfy $p = \lfloor b^j x \rfloor - \lfloor b^i x \rfloor \equiv d_j - d_i \pmod b$.)*

Let $(i,j)$ be an **earliest match** of length $n \ge 0$: that is, $0 \le i < j$, $L(i,j) \ge n$, and no pair $(i',j')$ with $0 \le i' < j' < j$ satisfies $L(i',j') \ge n$. Set
$$
r := j - i \ge 1, \qquad p := \lfloor b^j x \rfloor - \lfloor b^i x \rfloor \in \mathbb{Z}, \qquad q := b^j - b^i = b^i(b^r - 1) > 0.
$$
Write $p/q = P/Q$ in lowest terms with $Q \ge 1$ and $\gcd(|P|, Q) = 1$, so $p = gP$ and $q = gQ$ where $g = \gcd(|p|, q) \ge 1$ (if $p = 0$, then $P = 0$, $Q = 1$, $g = q$). Factor $Q = Q^{(b)} Q'$ uniquely with $\operatorname{rad}(Q^{(b)}) \mid b$ and $\gcd(Q', b) = 1$. Define
$$
\iota_b(Q) := \min\{k \ge 0 : Q^{(b)} \mid b^k\} = \max_{\ell \mid b} \left\lceil \frac{v_\ell(Q)}{\beta_\ell} \right\rceil,
$$
and let $\operatorname{ord}_{Q'}(b)$ be the multiplicative order of $b \bmod Q'$ for $Q' > 1$, with the convention $\operatorname{ord}_1(b) := 1$.

---

### Theorem (Exact Preperiod, Convex Combination, and Exact Period)

1. **(Exact initial offset)** $i = \iota_b(Q)$, and $b \nmid g$.
2. **(Intermediate cylinder lemma)** For any integer $d$ with $0 < d < r$ and $Q \mid b^i(b^d - 1)$,
   $$
   p' := p\,\frac{b^d - 1}{b^r - 1} \in \mathbb{Z},
   $$
   and with $\lambda := \frac{b^d - 1}{b^r - 1} \in (0, 1)$, we have $\lfloor b^{i+d} x \rfloor - \lfloor b^i x \rfloor = p'$ and
   $$
   \{b^{i+d} x\} = (1 - \lambda)\{b^i x\} + \lambda \{b^j x\}.
   $$
   In particular, $\{b^{i+d} x\}$ lies in the same base-$b$ cylinder of length $L(i,j)$ as $\{b^i x\}$ and $\{b^j x\}$, so $L(i, i+d) \ge L(i,j)$.
3. **(Exact period)** $r = \operatorname{ord}_{Q'}(b)$ (including $r = 1$ when $Q' = 1$).

*(Conceptually: at every earliest match $(i,j)$ of any real $x$, the reduced rational $P/Q = p/q$ has exact base-$b$ preperiod $i$ and exact minimal base-$b$ period $r = j - i$.)*

### Proof

**Part 1 ($i = \iota_b(Q)$ and $b \nmid g$).**
Since $Q^{(b)} \mid Q \mid q = b^i(b^r - 1)$ and $\gcd(Q^{(b)}, b^r - 1) = 1$, we have $Q^{(b)} \mid b^i$, hence $i \ge \iota_b(Q)$.

- If $i = 0$, then $0 \ge \iota_b(Q) \ge 0$, so $i = \iota_b(Q) = 0$; also $\gcd(q, b) = \gcd(b^r - 1, b) = 1$, so $\gcd(g, b) = 1$ and $b \nmid g$.
- Suppose $i \ge 1$. Then $j > i \ge 1$, and
  $$
  p = \lfloor b^j x \rfloor - \lfloor b^i x \rfloor = b(\lfloor b^{j-1} x \rfloor - \lfloor b^{i-1} x \rfloor) + (d_j - d_i).
  $$
  Since $|d_j - d_i| \le b - 1$, we have $b \mid p \iff d_i = d_j$. If $d_i = d_j$, then $L(i-1, j-1) = 1 + L(i,j) \ge n + 1 \ge n$ with $0 \le i - 1 < j - 1 < j$, contradicting that $(i,j)$ is an earliest match of length $n$. Hence $b \nmid p = gP$, which forces $b \nmid g$. Therefore some prime $\ell \mid b$ satisfies $v_\ell(g) \le \beta_\ell - 1$. Since $\ell \nmid b^r - 1$, comparing $\ell$-adic valuations in $gQ = b^i(b^r - 1)$ gives
  $$
  i\beta_\ell = v_\ell(g) + v_\ell(Q) \le \beta_\ell - 1 + v_\ell(Q) < \beta_\ell + v_\ell(Q),
  $$
  so $i - 1 < v_\ell(Q)/\beta_\ell$. As $i \in \mathbb{Z}$, this implies $i \le \lceil v_\ell(Q)/\beta_\ell \rceil \le \iota_b(Q)$. Thus $i = \iota_b(Q)$.

**Part 2 (Integrality of $p'$ and convex combination).**
Let $0 < d < r$ satisfy $Q \mid b^i(b^d - 1)$. Set $q' := b^{i+d} - b^i = b^i(b^d - 1)$ and $\lambda := \frac{b^d - 1}{b^r - 1} = \frac{q'}{q} \in (0, 1)$. Then
$$
p' = p\,\frac{b^d - 1}{b^r - 1} = \frac{p}{q}\,q' = \frac{P}{Q}\,b^i(b^d - 1) \in \mathbb{Z}
$$
because $Q \mid b^i(b^d - 1)$. Using $q x - p = (b^j x - \lfloor b^j x \rfloor) - (b^i x - \lfloor b^i x \rfloor) = \{b^j x\} - \{b^i x\}$ and $q' x - p' = \lambda(q x - p)$, we rewrite $q' x - p'$ as
$$
q' x - p' = \bigl(\lfloor b^{i+d} x \rfloor - \lfloor b^i x \rfloor - p'\bigr) + \bigl(\{b^{i+d} x\} - \{b^i x\}\bigr).
$$
Let $M := \lfloor b^{i+d} x \rfloor - \lfloor b^i x \rfloor - p' \in \mathbb{Z}$. Rearranging yields
$$
\{b^{i+d} x\} + M = (1 - \lambda)\{b^i x\} + \lambda \{b^j x\}.
$$
Because $\{b^i x\}, \{b^j x\} \in [0, 1)$ and $0 < \lambda < 1$, the right-hand side lies in $[0, 1)$. Since $\{b^{i+d} x\} \in [0, 1)$ as well, their difference $M$ lies in $(-1, 1) \cap \mathbb{Z} = \{0\}$. Therefore $M = 0$, i.e., $\lfloor b^{i+d} x \rfloor - \lfloor b^i x \rfloor = p'$ and
$$
\{b^{i+d} x\} = (1 - \lambda)\{b^i x\} + \lambda \{b^j x\}.
$$
For every finite $L \le L(i,j)$, both $\{b^i x\}$ and $\{b^j x\}$ lie in the same half-open $b$-adic cylinder $[a b^{-L}, (a+1) b^{-L})$, which is convex; hence $\{b^{i+d} x\}$ lies in $[a b^{-L}, (a+1) b^{-L})$ as well. (If $L(i,j) = \infty$, then $\{b^i x\} = \{b^j x\}$, so $\{b^{i+d} x\} = \{b^i x\}$ and $L(i, i+d) = \infty$.) Thus $L(i, i+d) \ge L(i,j)$.

**Part 3 ($r = \operatorname{ord}_{Q'}(b)$).**
Since $Q' \mid Q \mid b^i(b^r - 1)$ and $\gcd(Q', b) = 1$, we have $Q' \mid b^r - 1$. Set $d_0 := \operatorname{ord}_{Q'}(b) \ge 1$ (with $d_0 = 1$ if $Q' = 1$). Then $d_0 \mid r$ (trivially if $Q' = 1$), so $r \ge d_0$. On the other hand, $Q^{(b)} \mid b^i$ (by Part 1) and $Q' \mid b^{d_0} - 1$ (including $1 \mid b - 1$ at $Q' = 1$), and $\gcd(Q^{(b)}, Q') = 1$, so $Q = Q^{(b)} Q' \mid b^i(b^{d_0} - 1)$. If $r > d_0$, then $0 < d_0 < r$ and Part 2 gives $L(i, i+d_0) \ge L(i,j) \ge n$ with $0 \le i < i + d_0 < i + r = j$, contradicting that $(i,j)$ is an earliest match of length $n$. Hence $r = d_0 = \operatorname{ord}_{Q'}(b)$. $\square$

### Edge-Case Verification
- **$n = 0$:** Unique earliest match is $(0,1)$, so $i = 0$, $r = 1$, $q = b - 1$. Then $Q \mid b - 1$, giving $Q^{(b)} = 1$ ($\iota_b(Q) = 0$) and $Q' = Q \mid b - 1$ ($\operatorname{ord}_{Q'}(b) = 1$).
- **$p = 0$:** $P = 0, Q = 1, Q^{(b)} = Q' = 1$. Part 1 rules out $i \ge 1$ (since $b \mid 0$), so $i = 0 = \iota_b(1)$; Part 3 rules out $r > 1$ via $d = 1$ ($p' = 0$), so $r = 1 = \operatorname{ord}_1(b)$.
- **$Q' = 1$, $i \ge 1$** (e.g. $x = 1/10$ in base $10$, earliest match $(1,2)$ for $n \ge 1$; or $Q_2 = 7$ in base $7$): $Q = Q^{(b)} \mid b^i \mid b^i(b - 1)$, forcing $r = 1 = \operatorname{ord}_1(b)$.
- **$x < 0$ ($p < 0$):** Both $d_m \in \{0, \dots, b-1\}$ and $\{b^m x\} \in [0, 1)$ remain identical; $M \in (-1, 1) \cap \mathbb{Z} = \{0\}$ is unaffected by the sign of $p$ or $p'$.
- **Non-uniqueness of $i$ at fixed $j$:** The proof never assumes $i$ is extremal for a given $j$; both $(i-1, j-1)$ and $(i, i+d_0)$ have strictly smaller second index ($j - 1 < j$ and $i + d_0 < j$).

---

## 2. Audit of `../R4/proof.md`

### Critical Finding 1: The Non-Unit Gap in Proposition 4.2 $\to$ Theorem 5.1 (Now Repaired)

In [proof.md:70-80](../R4/proof.md), Proposition 4.2 proves $r = \operatorname{ord}_{Q'_t}(b)$ (hence $j = j_t := \iota_b(t) + \operatorname{ord}_{Q'_t}(b)$) **only under the extra hypothesis $Q'_t > G_t := (b^K / c_t)^{1/2}$**. Line 80 explicitly concedes that when $Q'_t \le G_t$, Proposition 4.2 does not pin $j$ to $j_t$ ("In a unit base this happens only for finitely many $t$, since $Q'_t = Q_t$").

However, in §5 ([proof.md:88-93](../R4/proof.md)), R4 silently drops the $Q'_t > G_t$ condition when claiming Theorem 5.1 "For every $b \ge 2$ and $K \ge 0$":
1. **Unproved for all non-unit bases.** In a non-unit base (any $b$ divisible by a non-unit prime such as $7, 11, 13, 31, \dots$), $Q_t$ can have a large $b$-supported factor $Q_t^{(b)}$, so $Q'_t$ is not bounded below by $Q_t$. R4 offers no proof that $Q'_t \le G_t$ occurs only finitely often (or even rarely) when $b$ is non-unit. Thus, as written in `R4/proof.md`, Case 3 (line 88) and Theorem 5.1 (line 90) are **not proved for non-unit bases**.
2. **Even for unit bases at large $K$.** The finite cutoff $q_0 < Q_{385}$ (line 86) does not imply $Q_{t_0} > G_{t_0}$ when $K$ is large relative to $Q_{385}$: one can have $Q_{t_0} \le G_{t_0}$ while $q_0 = g Q_{t_0} \ge Q_{385}$. R4's argument would have needed $A_{b,K}$ to absorb all $t$ with $Q_t \le G_t$ (still finite in a unit base), not just $q_0 < Q_{385}$.
3. **Self-contradicting example.** R4's own non-unit example on line 113 ($b = 7$, $Q_2 = 7$, pair $(1,2)$ with $g = 6$) has $Q'_2 = 1 \le G_2$, violating the hypothesis of Proposition 4.2.

**Repair:** Replacing Proposition 4.2 by the unconditional theorem in §1 above **completely closes the non-unit gap**. Every earliest coincident witness $(i_0, j_0)$ with $p_0/q_0 = E_{t_0}/Q_{t_0}$ automatically satisfies $i_0 = \iota_b(t_0)$ and $j_0 = j_{t_0} = \iota_b(t_0) + \operatorname{ord}_{Q'_{t_0}}(b)$ (with $\operatorname{ord}_1(b) = 1$) for **every** $b \ge 2$, $K \ge 0$, and $t_0 \ge 0$, without any $Q'_t > G_t$ or $L \ge j - K$ assumption.

---

### Critical Finding 2: Unpopulated Certificate Section (`the missing receipt marker`)

Line 143 of [proof.md:143](../R4/proof.md) literally contains the unfilled token `the missing receipt marker`. None of the promised outputs, exit codes, hashes, zero classes for non-unit primes, or the zero-coincidence certificate ($2 \le b \le 16$, $K \le 2$, $3 \le t < 1500$) appear in `proof.md`.

Independent checks performed during this review:
- **Lemma 2.2 (primes $\le 150$):** Independently recomputed; all 24 Padé-unit primes (`2, 3, 5, 17, ..., 149`) and all 11 non-unit primes (`7, 11, 13, 31, 41, 71, 79, 97, 101, 103, 107`) with periods $2\ell$ are **exact**.
- **Audit of [r4_arith.py](../R4/r4_arith.py):** The restricted search window in `part_d` (lines 145–160) is mathematically sound (including $Q'_t = 1$). However, in `part_e` line 244, `EK = [sum(1 for n, jj in jn.items() if n <= X and jj <= n + K) for K in KS]` only iterates over $n$ with $j(n) \le X$; for $K > 0$ and $n \in (X - K, X]$ with $X < j(n) \le n + K$, those $K$-exceptional lengths are missed (so `EK` computes $\#\{n \le X : j(n) \le \min(X, n+K)\}$, undercounting $E_b(X,K)$ near $X$ for $K > 0$).

---

### Major Finding 3: Audit of the Weighted Sum, Allowance $K$, and Interval Accounting (§5–§6)

1. **Allowance $K$ is superfluous in $m_I$ and in the §6 hinge (lines 80, 105, 121).**
   R4 defines a canonical coincidence "at allowance $K$" via $g^2 c_t < b^K$ and puts $\sqrt{(2t+2)b^K}$ into the open hinge (line 121). Yet in Theorem 5.1, only coincidences with **positive overshoot** $w_t = (L(\iota_b(t), j_t) - j_t)^+ \ge 1$ contribute anything $> 0$ to $m_I$. Whenever a coincident witness $(i_0, j_0)$ has $d_0 \ge 1$, we have
   $$
   g^2 c_{t_0} = C(q_0) < b^{-d_0} \le b^{-1} < 1 \implies g < \sqrt{(2t_0 + 2)/b},
   $$
   **independent of $K$**. Moreover, for every $q_t = b^{\iota_b(t)}(b^{r_t} - 1) \ge 2$ (all $t \ge 1$), $g_t^2 c_t < b^{-1}$ implies $|q_t e - g_t E_t| = g_t^2 c_t / q_t < 1/(2b) \le 1/4$, so $w_t \ge 1$ automatically forces $p_t = g_t E_t$. *(By contrast, R4's line 80 definition omits checking $p_t = g_t E_t$, which can fail for small $q_t \le 2 b^K$ when $K$ is large.)*
   - **Strengthened consequence:** With the non-unit gap repaired, the **single $K$-independent sum** $\Sigma_b(X)$ (using only $g_t^2 c_t < b^{-1}$) upper-bounds $E_b(X, K)$ for **every** fixed $K \ge 0$:
     $$
     E_b(X, K) \le 33(K + H) + A_{b,K} + \sum_I \bigl(K + 2 + m_I^{(0)}\bigr).
     $$
     Hence $E_b(X, 0) = o(\log^2 X) \iff \Sigma_b(X) = o(\log^2 X) \iff \forall K \ge 0,\ E_b(X, K) = o(\log^2 X)$ (and likewise for $O(\log X)$), and the §6 hinge needs only $g < \sqrt{(2t+2)/b}$, with no $b^K$ factor.

2. **What actually improves in the weighted sum (lines 107–113).**
   - **Misattribution on line 111:** "only the *first* earliest offset in each $9/8$-interval is charged" comes from Phase 66's `cluster`, **not** from Candidate F.
   - **Raw vs. clustered weighted sums:** Before Candidate F, the unclustered sum over all pairs $(i,j)$ with $b^j - b^i = g Q_t$ and $g < G_t$ allowed up to $(\log_b G_t + 2)^2$ pairs per $t$. Shifting $(i,j) \mapsto (i+u, j+u)$ multiplies $g$ by $b^u$ and drops the overshoot by $2u$, giving a raw per-$t$ weighted sum $\sum_u (w_t - 2u)^+ \asymp w_t^2 / 4$ (up to $\Theta(\log^2 t)$ from a single $t$), plus higher period multiples $r = m \operatorname{ord}_{Q'_t}(b)$ when $Q'_t \le G_t$. Note, however, that Phase 66's `cluster` **already** collapsed shifted pairs within a $9/8$-interval (since $u \le w_t/2 = O(\log j) \ll j/8$).
   - **Genuine improvement of repaired Candidate F:** It collapses each $t$ unconditionally (for all $b \ge 2$, including $Q'_t \le G_t$) to the **single explicit pair** $(\iota_b(t), j_t)$ with weight
     $$
     w_t \le \bigl(\log_b(1/c_t) - 2\log_b g_t\bigr)^+ < \bigl(\log_b(2t+2) - 2\log_b g_t\bigr)^+,
     $$
     where $g_t := b^{\iota_b(t)}(b^{\operatorname{ord}_{Q'_t}(b)} - 1) / Q_t$. In particular, the natural upper bound on $\Sigma_b(X)$ is the **weighted** sum $\sum_{t:\, j_t \le X,\, g_t^2 c_t < b^{-1}} (\log_b(2t+2) - 2\log_b g_t)$, not the cruder unweighted count $\times \log_b X$ of line 104: near $g_t \asymp \sqrt{t}$, each coincidence contributes only $O(1)$, not $\log_b X$. Conversely, the two-sided equivalence in Theorem 5.1 holds for the interval-maxima sum $\Sigma_b(X) = \sum_I m_I$, not directly for $\sum_t w_t$.

3. **Inexact order inequality (lines 110 and 123).**
   Line 110 writes that in a unit base, $b^{j_t} - 1 = g Q_t$ with $g < G_t$ "is the event $\operatorname{ord}_{Q_t}(b) < \log_b(G_t Q_t) + 1$." In fact, $g < G_t \iff b^{j_t} - 1 < G_t Q_t \iff \operatorname{ord}_{Q_t}(b) < \log_b(G_t Q_t + 1)$; putting $+1$ outside the logarithm loosens $g$ by a factor of $b$. (Similarly, for positive overshoot $g_t^2 c_t < b^{-1}$, the exact threshold is $\operatorname{ord}_{Q_t}(b) < \log_b(Q_t\sqrt{(2t+2)/b} + 1)$.)

4. **Boundary and notation slips in Theorem 5.1 & Corollary 5.2 (lines 90–105).**
   - **Upper-bound straddling interval:** The last interval $I_{k_{\max}}$ intersecting $[32S, Y]$ extends past $Y$ up to $\frac{9}{8}Y$; $m_I$ should restrict to $j_t \in I \cap [32S, Y]$ (still differs from $\Sigma_b(X)$ by at most one interval $\le H = O_b(\log X)$).
   - **Lower-bound error sign:** Dropping boundary intervals between $I \subset [1, X]$ and $I \subset [1, X - H]$ loses at most $2H = O_b(\log X)$, giving $\frac{1}{2}\Sigma_b(X) - O_b(\log X) \le E_b(X, 0) \le \Sigma_b(X) + O_b(\log X)$. Writing "$E_b(X, 0) = \Theta(\Sigma_b(X)) + O_b(\log X)$" is slightly imprecise when $\Sigma_b(X) = O_b(\log X)$.
   - **Moving partition:** The intervals $I_k = [32S(9/8)^k, 32S(9/8)^{k+1})$ depend on $X$ through $S = K + H(X)$; this does not invalidate fixed-$X$ bounds or Corollary 5.2, but fixing $I_k = [(9/8)^k, (9/8)^{k+1})$ (restricted to $\min I_k \ge 32S$) avoids an $X$-dependent definition of $\Sigma_b(X)$.
   - **Line 104:** "$m_I \le \log_b X$" holds asymptotically ($m_I \le \log_b X + O_b(1)$, or $m_I < H$), not literally for every $X$.

---

### Minor Findings

- **Lemma 2.1(c) proof at $t = 1$ ([proof.md:40](../R4/proof.md)):** Claims $0 < q_{n-1}/q_n < 1$ for $t \ge 1$ ($n = 3t - 2$). At $t = 1$, $q_0/q_1 = 1/1 = 1$, not $< 1$. The stated bound $1/(2t+2) < c_t < 1/(2t + 1/2)$ remains true at $t = 1$ ($c_1 = 3 - e \approx 0.2817 \in (0.25, 0.4)$, since $\alpha_2 = [2; 1, 1, 4, \dots] < 2 + 2/3$ gives $\alpha_2 + q_0/q_1 < 4$).
- **$b \nmid g$ scope ([proof.md:7](../R4/proof.md), [proof.md:64](../R4/proof.md)):** R4 states $b \nmid g$ for prime $b$. In fact $b \nmid g$ holds for **every** base $b \ge 2$ (Part 1 above); what is specific to prime $b$ is $\gcd(g, b) = 1$.
- **§6 Control sharpening ([proof.md:117](../R4/proof.md)):** Because the §1 theorem holds for **all** real numbers $x$, the shortened Phase 66 `Controls.md` §3 word automatically satisfies both $i = \iota_b(Q)$ and $r = \operatorname{ord}_{Q'}(b)$ at every earliest match. This reinforces R4's conclusion: no argument relying solely on peeling, exact preperiod/period, `cluster`, and the overshoot ceiling can beat $O_b(\log^2 X)$ without using arithmetic properties specific to the Padé denominators $Q_t$.
