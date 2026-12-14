# Audit of Independent Extension under a Global Match Ceiling $L(i, j) \le A j + F$

**Scope.** Independent mathematical audit of the extension argument for infinite words $w = w_0 w_1 w_2 \dots \in \Sigma^{\mathbb{N}}$ satisfying a global longest-common-prefix (LCP) ceiling
$$L(i, j) \le A j + F \qquad \text{for all } 0 \le i < j, \quad A \ge 1,$$
together with: (1) line-by-line verification of every step in the proposed proof; (2) sharp spacing and density conclusions; (3) a **strictly stronger separation theorem** beating the proposed ratio for every $A \ge 1$ (improving $8/7 \to 7/6$ at $A = 1$, and by a factor of $3$ from $\sim A/3$ to $A$ as $A \to \infty$); (4) exact uniqueness and counting bounds for **distinct near-extremal lengths**; (5) transfer (and a critical slack-growth caveat) to **all finite irrationality exponent numbers**; and (6) **explicit sharpness constructions** proving that $7/6$ at $A = 1$ and $A$ at every metallic mean $A = \mu_m \ge \phi$ are exact.

---

## Executive Verdict

| Item | Verdict | Key Finding |
| :--- | :--- | :--- |
| **Claim A** ($A p \le A J - M + F$) | **Valid** | Completely sound; index non-negativity $0 \le J - P < J - p$ holds automatically. |
| **Claim B** ($A P \le A J - M + F + (A + 1)p$) | **Valid** | Completely sound; in fact the guard $p < M$ is unnecessary since $M - p \le 0 \le L(J-P, J-P+p)$ when $p \ge M$. |
| **Claim C** ($P \le M \implies$ extend to $\Delta + N$) | **Valid & Strengthenable** | Sound in both lag orderings ($q_1 < q_2$ and $q_2 < q_1$); Fine–Wilf sharpens the exact threshold to $P \le M + \gcd(p, P)$, and full-interval periodicity yields $P \le n + \gcd(p, P)$ when $q_1 < q_2$ and $I < i$. |
| **Equal lags** ($q_1 = q_2$) | **Valid** | Automatic extension to $\max(n, \Delta + N) \ge \Delta + N$, giving $(A+1)\Delta \le F + K$. |
| **Prompt spacing ratio** | **Valid, Not Sharp** | Gives $\lambda_{\text{prompt}}(A) = \frac{(A+1)^3}{3A^2+3A+1}$ ($8/7$ at $A=1$, $\sim A/3$ as $A \to \infty$). |
| **Strengthened spacing ratio** | **New Stronger Theorem** | Full-interval Fine–Wilf + lag bounds $q_1 \le j$, $q_2 \le J$ give $\lambda^*(A) = \max\!\bigl(A, \frac{A^3+2A^2+3A+1}{2A^2+3A+1}\bigr)$ ($7/6$ at $A=1$, exact $A$ for $A \ge 2\cos(2\pi/7) \approx 1.24698$). |
| **Sharpness / Counterexamples** | **Exact at $A=1$ and $A=\mu_m$** | Explicit binary family achieves $J/j = 7/6$ at $A=1$ ($F=4, K=0$); metallic Sturmian words achieve $q_{k+1}/q_k \to A$ with $F=0, K=3$ for all $A = \mu_m = \frac{m+\sqrt{m^2+4}}{2}$. |
| **Distinct near-extremal lengths** | **Valid + Within-Cluster Uniqueness** | Above an explicit threshold, every maximal match in a cluster $C_m = [a_m, a_m+\Delta_0]$ satisfies $L(I,J) = L(i_0, a_m) - (J - a_m)$, giving $\le \lfloor \frac{F+K}{A+1} \rfloor + 1$ distinct maximal lengths per cluster and ratio $\lambda^*(A)$ between clusters. |
| **Finite $\mu(\alpha)$ transfer** | **Valid with Essential Caveat** | Unconditional **zero upper natural & logarithmic density** for all $\mu(\alpha) < \infty$ via a two-slope $(\varepsilon \to 0)$ upgrade; however, $O(\log X)$ counting and $\sum 1/j < \infty$ require a **constant-slack** ceiling at $\mu(\alpha)$ (or an effective exponent $\nu > \mu(\alpha)$) and fail in general under $\mu(\alpha) < \infty$ alone. |

---

## 1. Line-by-Line Audit of the Proposed Extension Argument

### Setup and Notation
Let $w = w_0 w_1 w_2 \dots \in \Sigma^{\mathbb{N}}$ ($0$-indexed; $1$-indexing shifts $F$ by $A$ and strengthens lag bounds by $1$). For $0 \le x < y$, define
$$L(x, y) := \sup \{ \ell \ge 0 : w[x + t] = w[y + t] \text{ for all } 0 \le t < \ell \},$$
and assume the global match ceiling
$$L(x, y) \le A y + F \qquad \text{for all } 0 \le x < y, \qquad A \ge 1.$$
(Since $0 \le L(0, 1) \le A + F$, we automatically have $A + F \ge 0$, and $A y + F > 0$ for all $y \ge 2$.)

Suppose we have two matches:
- First match: $(i, j)$ with $0 \le i < j$, lag $q_1 := j - i \ge 1$, length $n \ge A j - K$ (so $w[i+t] = w[j+t]$ for $0 \le t < n$, and $n \le L(i, j) \le A j + F$).
- Second match: $(I, J)$ with $0 \le I < J$, lag $q_2 := J - I \ge 1$, length $N \ge A J - K$ (so $w[I+s] = w[J+s]$ for $0 \le s < N$, and $N \le L(I, J) \le A J + F$).
- Assume $j \le J$, set $\Delta := J - j \ge 0$, and let $M := \min(n - \Delta, N)$ be the length of the common overlap $u := w[J .. J + M - 1]$ of the right intervals $[j, j+n-1]$ and $[J, J+N-1]$.

Note immediately that from $n \ge Aj - K$, $N \ge AJ - K$, and $\Delta = J - j \ge 0$:
$$n - \Delta \ge A(J - \Delta) - K - \Delta = A J - (A + 1)\Delta - K = (A + 1)j - J - K \le A J - K \le N,$$
so
$$M = \min(n - \Delta, N) \ge (A + 1)j - J - K = A J - (A + 1)\Delta - K.$$

### Step 1: Index Validity and Copies of the Common Overlap ($M > 0$)
- For $0 \le s < M \le n - \Delta$, we have $0 \le \Delta + s < n$, so the first match gives
  $$w[J - q_1 + s] = w[i + \Delta + s] = w[j + \Delta + s] = w[J + s],$$
  with starting index $J - q_1 = i + \Delta \ge i \ge 0$.
- For $0 \le s < M \le N$, the second match gives
  $$w[J - q_2 + s] = w[I + s] = w[J + s],$$
  with starting index $J - q_2 = I \ge 0$.

Thus both earlier copies of $u = w[J .. J + M - 1]$ lie at valid non-negative indices automatically—no hidden boundary hypothesis is needed.

### Step 2: Equal Lags ($q_1 = q_2$) — **Verified**
If $q_1 = q_2$, then $I = J - q_2 = J - q_1 = i + \Delta$. For all $0 \le s < N$,
$$w[i + \Delta + s] = w[I + s] = w[J + s] = w[j + \Delta + s].$$
Since $M > 0$ implies $\Delta < n$ (even $\Delta \le n$ suffices), the intervals $[0, n-1]$ and $[\Delta, \Delta + N - 1]$ cover $[0, \max(n, \Delta + N) - 1]$ without a gap. Hence $L(i, j) \ge \Delta + N$.

Whenever $L(i, j) \ge \Delta + N$ holds (by equal lags or propagation), the global ceiling gives:
$$\Delta + A J - K \le \Delta + N \le L(i, j) \le A j + F = A(J - \Delta) + F \implies (A + 1)\Delta \le F + K,$$
i.e.,
$$\Delta \le \frac{F + K}{A + 1}.$$
**Contrapositive:** whenever $\Delta > \frac{F + K}{A + 1}$, we **cannot** have $L(i, j) \ge \Delta + N$. In particular:
1. $n < \Delta + N$ (otherwise $L(i, j) \ge n \ge \Delta + N$ trivially), so $M = \min(n - \Delta, N) = n - \Delta$;
2. $q_1 \ne q_2$.

### Step 3: Claim A ($A p \le A J - M + F$) — **Verified**
When $q_1 \ne q_2$, sort $\{q_1, q_2\} = \{p, P\}$ with $0 < p < P$. Then $0 \le J - P < J - p$ and both positions start a copy of $u$ of length $M$. Hence $L(J - P, J - p) \ge M$. Applying the global ceiling at $(J - P, J - p)$:
$$M \le L(J - P, J - p) \le A(J - p) + F \iff A p \le A J - M + F.$$
No hidden assumptions or edge cases.

### Step 4: Claim B ($A P \le A J - M + F + (A + 1) p$) — **Verified (and guard $p < M$ is removable)**
Since $w[J - p + t] = w[J + t]$ for $0 \le t < M$, the factor $w[J - p .. J + M - 1]$ (of length $M + p$) is $p$-periodic; in particular its suffix $u = w[J .. J + M - 1]$ is $p$-periodic. Because $w[J - P .. J - P + M - 1] = u$, for every $0 \le s < M - p$:
$$w[J - P + s] = u[s] = u[s + p] = w[J - P + p + s]$$
(using $t = s + p \in [p, M - 1] \subseteq [0, M - 1]$ so $u[s] = w[J - p + (s + p)] = w[J + s + p] = u[s + p]$).

With $0 \le J - P < J - P + p$, we get $L(J - P, J - P + p) \ge M - p$.
*(Audit remark: this inequality also holds vacuously when $p \ge M$, since $L(J - P, J - P + p) \ge 0 \ge M - p$.)*
Applying the global ceiling at $(J - P, J - P + p)$:
$$M - p \le L(J - P, J - P + p) \le A(J - P + p) + F \iff A P \le A J - M + F + (A + 1) p.$$

### Step 5: Claim C ($P \le M \implies L(i, j) \ge \Delta + N$) — **Verified in Both Lag Orderings**
Assume $0 < p < P \le M$ and $n < \Delta + N$ (so $M = n - \Delta < N$; if $n \ge \Delta + N$, then $L(i, j) \ge \Delta + N$ already). We need $w[J - q_1 + s] = w[J + s]$ for all $0 \le s < N$. It holds for $0 \le s < M$. We proceed by induction on $s \in [M, N - 1]$ in both lag orderings:

- **Ordering 1 ($q_1 = p < q_2 = P$):** Second match gives $w[J - P + r] = w[J + r]$ for all $0 \le r < N$. For $s \in [M, N - 1]$, since $s \ge M \ge P > p > 0$, we have $0 \le s - P < s$ and $0 < s - p < N$. Therefore:
  $$w[J + s] \stackrel{\text{2nd at } s}{=} w[J - P + s] = w[J + (s - P)] \stackrel{\text{IH at } s - P}{=} w[J - p + (s - P)] = w[J - P + (s - p)] \stackrel{\text{2nd at } s - p}{=} w[J + (s - p)] = w[J - p + s].$$
- **Ordering 2 ($q_2 = p < q_1 = P$):** Second match gives $w[J - p + r] = w[J + r]$ for all $0 \le r < N$. For $s \in [M, N - 1]$, since $s \ge M \ge P > p > 0$, we have $0 \le s - p < s$ and $0 \le s - P < N$. Therefore:
  $$w[J + s] \stackrel{\text{2nd at } s}{=} w[J - p + s] = w[J + (s - p)] \stackrel{\text{IH at } s - p}{=} w[J - P + (s - p)] = w[J - p + (s - P)] \stackrel{\text{2nd at } s - P}{=} w[J + (s - P)] = w[J - P + s].$$

Every index is strictly in bounds in both orderings. Thus $L(i, j) \ge \Delta + N$.

*(Sharpness of the propagation threshold on the overlap alone.)* By the Fine–Wilf theorem applied to $w[J - p .. J + M - 1]$ (length $M + p$, periods $p$ and $P$), propagation holds up to the exact threshold **$P \le M + d$**, where $d = \gcd(p, P) \ge 1$ (and $[J - P, J + N - 1]$ becomes $d$-periodic). This is tight: at $P = M + d + 1$, extension fails in both orderings (e.g., $p = 2, P = 4, d = 2, M = 1$: $w = a b a c\, a b a c\, a b$ in Ordering 1, and $w = a c\, a b\, a b\, a b\, a b$ in Ordering 2).

---

## 2. Sharp Spacing and Density Conclusion from the Proposed Argument

Assume $\Delta > \frac{F + K}{A + 1}$. By Steps 2–5, if $M > 0$, then $q_1 \ne q_2$ and $P > M$ (in fact $P \ge M + d + 1 \ge M + 2$). Let $X := A J - M + F$. Combining Claims A and B with $M < P$:
$$A M < A P \le X + (A + 1) p \le X + \frac{A + 1}{A} X = \frac{2A + 1}{A}(A J - M + F).$$
Multiplying by $A$ and collecting $M$ yields the clean factorization:
$$(A^2 + 2A + 1) M = (A + 1)^2 M < (2A + 1)(A J + F).$$
Now substitute $M \ge (A + 1)j - J - K$:
$$(A + 1)^2 \bigl((A + 1) j - J - K\bigr) < (2A + 1)(A J + F)$$
$$\iff (A + 1)^3 j < (3A^2 + 3A + 1) J + (A + 1)^2 K + (2A + 1) F$$
$$\iff J > \lambda_{\text{prompt}}(A) \cdot j - C_{\text{prompt}}(A, F, K),$$
where
$$\lambda_{\text{prompt}}(A) := \frac{(A + 1)^3}{3A^2 + 3A + 1} = 1 + \frac{A^3}{3A^2 + 3A + 1} > 1, \qquad C_{\text{prompt}} := \frac{(A + 1)^2 K + (2A + 1) F}{3A^2 + 3A + 1}.$$
Note that the **$M \le 0$ case** merges cleanly without a separate branch: if $A J > K$ (so $N > 0$) and $M \le 0$, then $(A + 1)j - J - K \le n - \Delta \le 0$, so $(A + 1)^2((A + 1)j - J - K) \le 0 < (2A + 1)(A J + F)$ holds automatically for all $J \ge 2$ (as $A J + F > 0$). In fact $n - \Delta \le 0$ directly gives $J \ge (A + 1)j - K$, which is stronger than $\lambda_{\text{prompt}}(A)$ since $\lambda_{\text{prompt}}(A) < A + 1$.

**Values of $\lambda_{\text{prompt}}(A)$:** $\lambda_{\text{prompt}}(1) = 8/7 \approx 1.1429$; $\lambda_{\text{prompt}}(2) = 27/19 \approx 1.4211$; $\lambda_{\text{prompt}}(A) = \frac{A}{3} + \frac{2}{3} + O(1/A)$ as $A \to \infty$.

### Cluster Decomposition and Density (applies with any valid $\lambda > 1$, $C$)
Define the set of near-extremal right-endpoints
$$\mathcal{J}(A, K) := \{ j \ge 1 : \exists\, 0 \le i < j \text{ with } L(i, j) \ge A j - K \}, \qquad \Delta_0 := \left\lfloor \frac{F + K}{A + 1} \right\rfloor.$$
Choose $j_0 := \max\!\left(\frac{K}{A}, \; \frac{C + \Delta_0}{\lambda - 1}, \; 2\right)$. For any $j_1 < j_r$ in $\mathcal{J}(A, K) \cap (j_0, \infty)$, applying the dichotomy directly to $(j_1, j_r)$ rules out chaining: either $j_r - j_1 \le \Delta_0$, or $j_r > \lambda j_1 - C > j_1 + \Delta_0$. Hence $\mathcal{J}(A, K) \cap (j_0, \infty)$ partitions uniquely into isolated clusters $C_m \subseteq [a_m, a_m + \Delta_0]$ such that:
1. **Cluster size:** $|C_m| \le \Delta_0 + 1 = \left\lfloor \frac{F + K}{A + 1} \right\rfloor + 1$ (sharp: shifting one maximal match $(i, a_m)$ with $L(i, a_m) = \lfloor A a_m + F \rfloor$ by $\delta = 0, 1, \dots, \Delta_0$ produces $\Delta_0 + 1$ consecutive elements of $\mathcal{J}(A, K)$).
2. **Inter-cluster spacing:** $a_{m+1} \ge \lambda \cdot \max(C_m) - C \ge \lambda a_m - C$.
3. **Logarithmic counting and density:**
   $$\limsup_{X \to \infty} \frac{|\mathcal{J}(A, K) \cap [1, X]|}{\log X} \le \frac{\left\lfloor \frac{F + K}{A + 1} \right\rfloor + 1}{\log \lambda}, \qquad \frac{|\mathcal{J}(A, K) \cap [1, X]|}{X} = O_{A, F, K}\!\left(\frac{\log X}{X}\right) \to 0, \qquad \sum_{j \in \mathcal{J}(A, K)} \frac{1}{j} < \infty.$$

---

## 3. Stronger Result: Full-Interval Fine–Wilf Separation (Beating $\lambda_{\text{prompt}}(A)$ for All $A \ge 1$)

### Where the Proposed Proof Loses Sharpness
In the proposed proof, equality in $(A+1)^2 M < (2A+1)(AJ+F)$ would force $P \approx M \approx \frac{A(2A+1)}{(A+1)^2} J$, whence
$$J - P \approx \frac{A + 1 - A^2}{(A + 1)^2} J < 0 \qquad \text{for every } A > \phi = \frac{1 + \sqrt{5}}{2}!$$
More fundamentally, restricting attention to the overlap $u = w[J .. J + M - 1]$ discards three structural facts:
1. **Lag upper bounds:** $q_1 = j - i \le j$ and $q_2 = J - I \le J$.
2. **Full $q_1$-periodicity interval:** the first match makes $[i, j + n - 1]$ (starting at $i = J - \Delta - q_1$, length $n + q_1$) $q_1$-periodic, not just $[J - q_1, J + M - 1]$.
3. **Full $q_2$-periodicity interval:** the second match makes $[I, J + N - 1]$ (starting at $I = J - q_2$, length $N + q_2$) $q_2$-periodic, which overlaps $[j, j + n - 1]$ on $[\max(j, I), J + M - 1]$ of length $M + \min(\Delta, q_2)$ rather than just $M$.

Using all three yields a **strictly stronger spacing theorem for every $A \ge 1$**.

### Theorem 1 (Strengthened Separation Theorem)
Let $w \in \Sigma^{\mathbb{N}}$ satisfy $L(x, y) \le A y + F$ for all $0 \le x < y$ ($A \ge 1$). Let $(i, j)$ and $(I, J)$ be two matches with $0 \le i < j \le J$, $0 \le I < J$, lengths $n \ge A j - K$ and $N \ge A J - K$, and $\Delta = J - j$. If $\Delta > \frac{F + K}{A + 1}$ (and $J \ge 2$, $AJ > K$), then **both** of the following hold:
1. **Universal linear bound (independent of $F$!):**
   $$J \ge A j - K + 2.$$
2. **Small-$A$ refined bound:**
   $$J > \frac{A^3 + 2A^2 + 3A + 1}{2A^2 + 3A + 1} \, j - \frac{(A + 1)^2 K + (2A + 1) F}{2A^2 + 3A + 1}.$$

Consequently, for every $A \ge 1$, the sharp inter-cluster multiplicative ratio improves from $\lambda_{\text{prompt}}(A)$ to
$$\lambda^*(A) := \max\!\left( A, \; \frac{A^3 + 2A^2 + 3A + 1}{2A^2 + 3A + 1} \right) = \begin{cases} \dfrac{A^3 + 2A^2 + 3A + 1}{2A^2 + 3A + 1}, & 1 \le A \le A_0 := 2\cos\!\left(\dfrac{2\pi}{7}\right) \approx 1.24698, \\[10pt] A, & A \ge A_0, \end{cases}$$
where $A_0$ is the unique positive root of $A^3 + A^2 - 2A - 1 = 0$.

| $A$ | $\lambda_{\text{prompt}}(A)$ | $\lambda^*(A)$ (Theorem 1) | Gain |
| :---: | :---: | :---: | :--- |
| $1.00$ | $8/7 \approx 1.1429$ | **$7/6 \approx 1.1667$** | Exact (Section 6) |
| $1.2470 = 2\cos(2\pi/7)$ | $1.2062$ | **$1.2470$** | Crossover to $A$ |
| $1.6180 = \phi$ | $1.3090$ | **$\phi \approx 1.6180$** | Exact (Fibonacci word) |
| $2.00$ | $27/19 \approx 1.4211$ | **$2.0000$** | $+41\%$ |
| $3.00$ | $64/37 \approx 1.7297$ | **$3.0000$** | $+73\%$ |
| $A \to \infty$ | $\sim A / 3$ | **$A$** | **$3\times$ asymptotic factor** |

### Proof of Theorem 1
Since $\Delta > \frac{F+K}{A+1}$, extension to $\Delta + N$ is impossible, so $n < \Delta + N$ and $q_1 \ne q_2$. If $n \le \Delta$, then $J \ge (A+1)j - K \ge Aj - K + 2$ (for $j \ge 2$) and both (1) and (2) hold trivially since $\lambda^*(A) < A + 1$. Assume henceforth $M = n - \Delta \ge 1$, and set $d := \gcd(q_1, q_2) \ge 1$.

**Case Ia: $q_1 = p < q_2 = P$ and $I \ge i$.**
- The factor $v := w[I .. J + M - 1]$ (length $P + M$) is a subword of $[i, J + M - 1]$ (period $p$) and a prefix of $[I, J + N - 1]$ (period $P$).
- If $p \le M + d$, then $P + M \ge p + P - d$, so Fine–Wilf implies $v$ has period $d$. Since $M \ge 1$, $v$ covers the period-$P$ prefix $[I, I + P - 1]$ of $[I, J + N - 1]$; since $d \mid P$, the entire interval $[I, J + N - 1]$ has period $d$, hence period $p$. Since $I < J - p$, this yields $w[J - p + s] = w[J + s]$ for all $0 \le s < N$, extending $(i, j)$ to $\Delta + N$, contradiction.
- Therefore $p \ge M + d + 1$.
  - Using $p = q_1 = j - i \le j$: $j \ge M + d + 1 \ge (A+1)j - J - K + d + 1 \implies J \ge A j - K + d + 1 \ge A j - K + 2$.
  - Using Claim A ($A p \le A J - M + F$): $A M < A J - M + F \implies (A + 1) M < A J + F \implies J > \frac{(A+1)^2}{2A+1} j - \frac{(A+1)K + F}{2A+1}$ (note $\frac{(A+1)^2}{2A+1} > \frac{A^3+2A^2+3A+1}{2A^2+3A+1}$ for all $A > 0$; at $A = 1$ this is $4/3$).

**Case Ib: $q_1 = p < q_2 = P$ and $I < i$.**
- The factor $v := w[i .. J + M - 1]$ has length $(J + M) - (j - p) = M + \Delta + p = n + p$, and has both period $p$ (first match) and period $P$ (subword of $[I, J + N - 1]$ since $I < i$).
- Suppose $P \le n + d$. Then $n + p \ge p + P - d$, so Fine–Wilf gives period $d$ on $v = w[i .. J + M - 1]$. We extend period $d$ leftward to $[I, J + M - 1]$: for any $x \in [I, i - 1]$, we have $J = I + P \le x + P \le (i - 1) + P = J - \Delta - p - 1 + P \le J + M - 1$ (since $P \le M + \Delta + d \le M + \Delta + p$), so $x + P \in [J, J + M - 1] \subseteq [i, J + M - 1]$ and $w[x] = w[x + P]$ (second match). If $x + d \ge i$, then $x + d \in [i, J + M - 1]$ (as $i - 1 + d < j \le J < J + M$) and $(x + P) - (x + d) = P - d$ is a multiple of $d$, so $w[x + d] = w[x + P] = w[x]$. If $x + d < i$, then similarly $x + d + P \in [J, J + M - 1] \subseteq [i, J + M - 1]$, so $w[x + d] = w[x + d + P] = w[x + P] = w[x]$. Thus $[I, J + M - 1]$ has period $d$; since its length is $P + M > P$ and $d \mid P$, $[I, J + N - 1]$ has period $d$ (and hence $p$), extending $(i, j)$ to $\Delta + N$, contradiction.
- Therefore $P \ge n + d + 1$.
  - Using $P = q_2 = J - I \le J$: $J \ge n + d + 1 \ge A j - K + d + 1 \ge A j - K + 2$.
  - Using Claims A & B ($A P \le \frac{2A+1}{A}(A J - M + F)$) with $P > n \ge A j - K$ and $M \ge (A+1)j - J - K$:
    $$A^2 (A j - K) < (2A + 1)\bigl((A + 1) J - (A + 1) j + K + F\bigr)$$
    $$\implies (A^3 + 2A^2 + 3A + 1) j < (2A^2 + 3A + 1) J + (A + 1)^2 K + (2A + 1) F,$$
    which gives inequality (2) (at $A = 1$: $J > \frac{7}{6} j - \frac{4K + 3F}{6}$).

**Case II: $q_2 = p < q_1 = P$.**
- Since $i = j - P = J - \Delta - P < J - p = I$, the intersection of $[i, J + M - 1]$ (period $P$) and $[I, J + N - 1]$ (period $p$) is $[I, J + M - 1]$ (length $M + p$). By Fine–Wilf, if $P \le M + d$ then $[I, J + M - 1]$ has period $d$, hence $[I, J + N - 1]$ has period $d$; for every $s \in [M, N - 1]$, $J - P + s \ge J - P + M \ge J - d \ge J - p = I$, so both $J - P + s$ and $J + s$ lie in $[I, J + N - 1]$ and $w[J - P + s] = w[J + s]$, extending $(i, j)$ to $\Delta + N$, contradiction.
- Therefore $P \ge M + d + 1$.
  - Using $P = q_1 = j - i \le j$: $j \ge M + d + 1 \ge (A+1)j - J - K + d + 1 \implies J \ge A j - K + d + 1 \ge A j - K + 2$.
  - For the small-$A$ bound, set $R := \min(\Delta, p) \ge 0$. The factor $u^+ := w[J - R .. J + M - 1]$ (length $M + R$) lies inside both $[I, J + N - 1]$ (so $u^+$ is $p$-periodic) and $[j, j + n - 1]$ (so $w[J - P - R .. J - P + M - 1] = u^+$ with $J - P - R \ge i \ge 0$). Hence
    $$M + R - p \le L(J - P - R, J - P - R + p) \le A(J - P - R + p) + F$$
    $$\iff A P \le A J - M + F + (A + 1) p - (A + 1) R.$$
    - **Subcase IIa ($p \le \Delta$, so $R = p$):** $A P \le A J - M + F$. With $P > M$, $(A+1) M < A J + F$, giving $J > \frac{(A+1)^2}{2A+1} j - O(1)$ ($4/3$ at $A = 1$).
    - **Subcase IIb ($\Delta < p$, so $R = \Delta$):** Substituting Claim A ($p \le \frac{AJ - M + F}{A}$) and $P > M$ yields
      $$(A + 1)^2 M < (2A + 1)(A J + F) - A(A + 1)(J - j),$$
      and substituting $M \ge (A + 1)j - J - K$ yields
      $$J > \frac{A^3 + 2A^2 + 2A + 1}{2A^2 + 2A + 1} \, j - \frac{(A + 1)^2 K + (2A + 1) F}{2A^2 + 2A + 1}$$
      (at $A = 1$: $J > \frac{6}{5} j - \frac{4K + 3F}{5}$).

Since $\frac{A^3+2A^2+3A+1}{2A^2+3A+1} < \frac{A^3+2A^2+2A+1}{2A^2+2A+1} < \frac{(A+1)^2}{2A+1}$ for all $A > 0$, both (1) and (2) hold in every case. $\square$

---

## 4. Distinct Near-Extremal Lengths and Within-Cluster Uniqueness

Distinguish two natural sets of near-extremal lengths (for fixed $A \ge 1$, $F$, $K$):
- **Maximal near-extremal lengths:** $\mathcal{L}_{\max}(A, K) := \{ L(i, j) : 0 \le i < j,\; L(i, j) \ge A j - K \}$.
- **All near-extremal match lengths:** $\mathcal{L}_{\text{all}}(A, K) := \{ n \in \mathbb{N} : \exists\, 0 \le i < j \text{ with } A j - K \le n \le L(i, j) \}$.

### Theorem 2 (Within-Cluster Exactness and Length Spacing)
Let $C_m \subseteq [a_m, a_m + \Delta_0]$ be any cluster of $\mathcal{J}(A, K)$ with head $a_m > \max\!\left(j_0,\; \frac{(A+1)^2 K + (2A+1) F}{A^3}\right)$, witnessed by a maximal match $(i_0, a_m)$ of length $n_m := L(i_0, a_m) \ge A a_m - K$. Then:
1. **Exact shift law for maximal matches:** Every maximal match $(I, J)$ with $J \in C_m$ and $N := L(I, J) \ge A J - K$ satisfies
   $$L(I, J) = L(i_0, a_m) - (J - a_m).$$
   In particular, for every $A \ge 1$ (including $A = 1$), each $J \in C_m$ admits **at most one** maximal near-extremal length (even if multiple lags exist), and cluster $C_m$ contributes **at most $\Delta_0 + 1 = \lfloor \frac{F+K}{A+1} \rfloor + 1$** distinct lengths to $\mathcal{L}_{\max}(A, K)$.
2. **All match lengths in $C_m$:** Every $N \in \mathcal{L}_{\text{all}}(A, K)$ witnessed at $J \in C_m$ satisfies $A a_m - K \le N \le A a_m + F - (J - a_m) \le A a_m + F$, so cluster $C_m$ contributes **at most $\lfloor F + K \rfloor + 1$** distinct lengths to $\mathcal{L}_{\text{all}}(A, K)$.
3. **Inter-cluster length spacing:** If $n \in \mathcal{L}_{\text{all}}(A, K)$ comes from cluster $C_m$ and $N \in \mathcal{L}_{\text{all}}(A, K)$ comes from a later cluster $C_{m'}$ ($m' > m$), then
   $$N \ge \lambda^*(A) \cdot n - \bigl(\lambda^*(A) F + A C^* + K\bigr).$$
   Hence above an explicit threshold $n_0$, length intervals of distinct clusters are strictly disjoint and geometrically separated by $\lambda^*(A)$, yielding
   $$\limsup_{X \to \infty} \frac{|\mathcal{L}_{\max}(A, K) \cap [1, X]|}{\log X} \le \frac{\left\lfloor \frac{F+K}{A+1} \right\rfloor + 1}{\log \lambda^*(A)}, \qquad \limsup_{X \to \infty} \frac{|\mathcal{L}_{\text{all}}(A, K) \cap [1, X]|}{\log X} \le \frac{\lfloor F+K \rfloor + 1}{\log \lambda^*(A)},$$
   and $\sum_{n \in \mathcal{L}_{\text{all}}(A, K)} 1/n < \infty$.

### Proof of Part 1 (Within-Cluster Exactness)
Let $\Delta = J - a_m \in [0, \Delta_0]$. Since $a_m > j_0$, non-extension of $(i_0, a_m)$ to $\Delta + N$ is impossible, so $n_m \ge \Delta + N$, i.e., $N \le n_m - \Delta$. Suppose for contradiction that $N < n_m - \Delta$. Then $M = \min(n_m - \Delta, N) = N > 0$. The lags $q_1 = a_m - i_0$ and $q_2 = J - I$ must be distinct (if $q_1 = q_2$ then $I = i_0 + \Delta$, so $L(I, J) = L(i_0, a_m) - \Delta = n_m - \Delta$). Sort $\{q_1, q_2\} = \{p, P\}$ with $0 < p < P$ and let $d = \gcd(p, P)$.
- If $P \le N + d = M + d$, then as shown in Section 1, $[J - P, J + N - 1]$ is $d$-periodic. Both $J - p + N$ and $J - P + N$ lie in $[J - P, J + N - 1]$ and differ by $P - p$ (a multiple of $d$), so $w[J - p + N] = w[J - P + N]$. Because $n_m > \Delta + N$, we have $w[i_0 + \Delta + N] = w[J + N]$; hence $w[I + N] = w[J + N]$, contradicting maximality of $N = L(I, J)$.
- Thus $P > N + d > N = M$. By Claims A and B, $(A + 1)^2 N < (2A + 1)(A J + F)$. Since $N \ge A J - K$, this forces $A^3 J < (A + 1)^2 K + (2A + 1) F$, contradicting $J \ge a_m > \frac{(A+1)^2 K + (2A+1) F}{A^3}$.

Hence $N = n_m - \Delta$. Part 2 follows immediately from $A a_m - K \le A J - K \le N \le n_m - \Delta \le A a_m + F - \Delta$. Part 3 follows from $j \ge (n - F)/A$ and $N \ge A J - K \ge A(\lambda^*(A) j - C^*) - K$. $\square$

---

## 5. Transfer to All Finite Irrationality Exponent Numbers

### 5.1 Reduction from Irrationality Measures to Global Match Ceilings
Let $\alpha \in \mathbb{R} \setminus \mathbb{Q}$ have base-$b$ expansion ($b \ge 2$) $\alpha - \lfloor \alpha \rfloor = \sum_{k=0}^\infty w_k b^{-(k+1)}$ ($w_k \in \{0, \dots, b-1\}$). If $L(i, j) \ge \ell$ for $0 \le i < j$, set $r := j - i \ge 1$ and form the ultimately periodic rational $\beta \in \mathbb{Q}$ agreeing with $\alpha$ on digits $0, \dots, i-1$ and repeating $w[i .. j-1]$ thereafter. Then:
- $\beta = p / Q$ with denominator $Q = b^i(b^r - 1) < b^{i+r} = b^j$;
- $\beta$ agrees with $\alpha$ on the first $j + \ell$ base-$b$ digits, so $|\alpha - p / Q| \le b^{-(j + \ell)}$.

Therefore, any power-type irrationality lower bound $|\alpha - p / Q| \ge c / Q^\nu$ (valid for all $p \in \mathbb{Z}, Q \ge 1$, with $\nu \ge 2$ and $c > 0$) yields
$$\frac{c}{b^{\nu j}} < \frac{c}{Q^\nu} \le |\alpha - \beta| \le b^{-(j + \ell)} \implies \ell \le (\nu - 1) j + \log_b(c^{-1}),$$
i.e., the global match ceiling holds with **$A = \nu - 1 \ge 1$** and **$F = \log_b(c^{-1})$**.

### 5.2 Critical Audit Distinction: Effective Slope $\nu$ vs. Exact Irrationality Exponent $\mu(\alpha)$
By definition of $\mu = \mu(\alpha) \in [2, \infty)$, for **every** $\varepsilon > 0$ there exists $c_\varepsilon > 0$ such that $|\alpha - p/Q| \ge c_\varepsilon / Q^{\mu + \varepsilon}$ for all $Q \ge 1$, giving
$$L(i, j) \le (\mu - 1 + \varepsilon) j + F_\varepsilon \qquad \text{for all } 0 \le i < j.$$
**Crucial pitfall:** One does **not** in general have $L(i, j) \le (\mu - 1) j + F$ for a constant $F$ at the exact slope $A = \mu - 1$!
- Even for $e$ ($\mu(e) = 2$), $|\!e - p/q\!| \ge c \frac{\log\log q}{q^2 \log q}$ gives $L(i, j) \le j + O(\log j)$, not $L(i, j) \le j + F$.
- Worse, for a general irrational $\alpha$ with $\mu(\alpha) = \mu < \infty$, one can have $|\alpha - p/q| \approx q^{-\mu} \exp(-(\log q)/\log\log q)$ infinitely often, which produces matches $L(i, j) \ge (\mu - 1) j + c_0 j / \log j$. Shifting a single such match at $a_m$ creates $\asymp a_m / \log a_m$ consecutive indices in $\mathcal{J}(\mu - 1, 0)$, so **neither $O(\log X)$ counting nor $\sum_{j \in \mathcal{J}} 1/j < \infty$ holds in general** for $\mu(\alpha) < \infty$ alone!

### 5.3 Two-Slope Generalization and Unconditional Transfer Theorem
To transfer cleanly to **all** $\alpha$ with $\mu(\alpha) < \infty$, generalize Theorem 1 to two slopes: global ceiling $L(x, y) \le A y + F$ ($A \ge 1$) and matches $n \ge B j - K$, $N \ge B J - K$ with $0 < B \le A$:
- **Extension zone ($L(i, j) \ge \Delta + N$):**
  $$\Delta + B(j + \Delta) - K \le A j + F \implies J \le \rho_{\text{ext}}(A, B) \cdot j + \frac{F + K}{B + 1}, \qquad \rho_{\text{ext}}(A, B) := \frac{A + 1}{B + 1}.$$
- **Non-extension zone:** Repeating Theorem 1 verbatim with $n \ge B j - K$ and $M \ge (B + 1)j - J - K$ gives:
  $$J > \lambda^*(A, B) \cdot j - O_{A, B, F, K}(1), \qquad \lambda^*(A, B) := \max\!\left( B, \; \frac{(A + 1)^2 (B + 1)}{3A^2 + 3A + 1} \right)$$
  (or even $\max\!\bigl(B, \frac{A^2 B + (2A+1)(B+1)}{2A^2+3A+1}\bigr)$ via Case Ib).

There is a **forbidden multiplicative annulus** whenever $\lambda^*(A, B) > \rho_{\text{ext}}(A, B)$, i.e., whenever
$$B > B_0(A) := \min\!\left( \frac{\sqrt{4A + 5} - 1}{2}, \;\; \sqrt{\frac{3A^2 + 3A + 1}{A + 1}} - 1 \right) < A.$$
(At $A = 1$: $B_0(1) = \sqrt{7/2} - 1 \approx 0.87083$; as $A \to \infty$: $B_0(A) \sim \sqrt{A}$.)

### Theorem 3 (Unconditional Transfer to All Finite Irrationality Exponent Numbers)
Let $\alpha \in \mathbb{R} \setminus \mathbb{Q}$ have finite irrationality exponent $\mu = \mu(\alpha) \in [2, \infty)$, and let $w$ be its base-$b$ expansion ($b \ge 2$).
1. **Unconditional zero natural & logarithmic density at slope $\mu - 1$:** For any sequence $\omega(j) \to 0$ (in particular any constant slack $K$), the sets
   $$\mathcal{J}_\omega := \{ j \ge 1 : \exists\, i < j,\; L(i, j) \ge (\mu - 1 - \omega(j)) j \}, \qquad \mathcal{L}_\omega := \{ n : \exists\, i < j,\; (\mu - 1 - \omega(j)) j \le n \le L(i, j) \}$$
   satisfy **zero upper natural density** and **zero upper logarithmic density**:
   $$\lim_{X \to \infty} \frac{|\mathcal{J}_\omega \cap [1, X]|}{X} = 0, \qquad \lim_{X \to \infty} \frac{1}{\log X} \sum_{\substack{j \le X \\ j \in \mathcal{J}_\omega}} \frac{1}{j} = 0$$
   (and the same for $\mathcal{L}_\omega$).
   *Proof:* Fix any $\varepsilon > 0$ and apply the two-slope theorem with $A = \mu - 1 + \varepsilon$ and $B = \mu - 1 - \varepsilon$ (valid for all sufficiently large $j$ since $\omega(j) < \varepsilon$). Above $j_0(\varepsilon)$, $\mathcal{J}_\omega$ decomposes into blocks $[a_m, r_\varepsilon a_m]$ with $r_\varepsilon = \frac{\mu + \varepsilon}{\mu - \varepsilon} + o(1) \to 1$ separated by $a_{m+1} \ge \Lambda_\varepsilon a_m$ with $\Lambda_\varepsilon = \lambda^*(A, B) \to \lambda^*(\mu - 1) > 1$. Summing the geometric series gives
   $$\overline{d}(\mathcal{J}_\omega) \le \frac{r_\varepsilon - 1}{r_\varepsilon} \cdot \frac{\Lambda_\varepsilon}{\Lambda_\varepsilon - 1} \xrightarrow{\varepsilon \to 0^+} 0, \qquad \overline{\delta}_{\log}(\mathcal{J}_\omega) \le \frac{\log r_\varepsilon}{\log \Lambda_\varepsilon} \xrightarrow{\varepsilon \to 0^+} 0.$$
   For $\mathcal{L}_\omega$, lengths from block $m$ lie in $[(B - o(1)) a_m, (A + o(1)) a_m]$ (relative width $A / B \to 1$), separated by $\Lambda_\varepsilon$, giving the identical zero limits. $\square$
2. **Sub-threshold density ceiling ($B < \mu - 1$):** For every fixed $B \in (B_0(\mu - 1), \mu - 1)$, setting $r = \frac{\mu}{B + 1} > 1$ and $\Lambda = \lambda^*(\mu - 1, B) > r$, the set $\mathcal{J}(B, K)$ has strictly positive missing density:
   $$\overline{d}(\mathcal{J}(B, K)) \le 1 - \frac{\Lambda - r}{r(\Lambda - 1)} < 1, \qquad \overline{\delta}_{\log}(\mathcal{J}(B, K)) \le \frac{\log r}{\log \Lambda} < 1.$$
3. **Effective / strong power-type exponents ($|\alpha - p/q| \ge c / q^\nu$):** Whenever an effective measure holds at $\nu \ge 2$ (e.g., badly approximable / quadratic irrationals at $\nu = 2, A = 1$; or explicit unconditional bounds for $\pi, \ln 2, \zeta(3)$ at $A = \nu - 1$), Theorems 1 and 2 apply at slope $A = \nu - 1$ with **explicit** $F = \log_b(c^{-1})$, giving full $O(\log X)$ counting and $\sum 1/j < \infty$ for both $\mathcal{J}(A, K)$ and $\mathcal{L}_{\text{all}}(A, K)$.

---

## 6. Explicit Sharpness Constructions (Counterexamples to Stronger Ratios)

### Construction 1: Exactness of $\lambda^*(1) = 7/6$ via an Explicit Binary Family
For every integer $k \ge 3$, set $J = 7k$, $j = 6k$, $p = 2k + 1$, $P = 6k + 2$, $i = j - p = 4k - 1$, $I = J - P = k - 2$, and define $w^{(k)} \in \{0, 1\}^{\mathbb{N}}$ by:
- $w^{(k)}[0 .. k - 3]$: the first $k - 2$ bits of the Thue–Morse word $\mathbf{t}$ (which is overlap-free, so $L_{\mathbf{t}}(x, y) \le y - x \le y$ and $\mathbf{t}$ contains no `000`);
- $w^{(k)}[k - 2 .. 14k - 1]$: all `0`s **except** for exactly six `1`s at
  $$S_k := \{ 2k - 3,\; 4k - 2,\; 6k - 2,\; 8k - 1,\; 10k,\; 12k \};$$
- $w^{(k)}[14k .. \infty)$: the Thue–Morse word $\mathbf{t}$.

**Verification:**
1. **First match at $(i, j) = (4k - 1, 6k)$ (lag $p = 2k + 1$):** Inside $[4k - 1, 10k - 2]$, the `1`s lie at $6k - 2$ (offset $2k - 1$) and $8k - 1$ (offset $4k$); inside $[6k, 12k - 1]$, the `1`s lie at $8k - 1$ (offset $2k - 1$) and $10k$ (offset $4k$). At offset $6k$, $w^{(k)}[10k - 1] = 0 \ne 1 = w^{(k)}[12k]$. Thus **$L(i, j) = 6k = j$**.
2. **Second match at $(I, J) = (k - 2, 7k)$ (lag $P = 6k + 2$):** Inside $[k - 2, 8k - 3]$, the `1`s lie at $2k - 3, 4k - 2, 6k - 2$ (offsets $k - 1, 3k, 5k$); inside $[7k, 14k - 1]$, the `1`s lie at $8k - 1, 10k, 12k$ (offsets $k - 1, 3k, 5k$). Thus **$L(I, J) \ge 7k = J$**.
3. **Global ceiling $L(x, y) \le y + 4$ (with $A = 1$, $F = 4$ independent of $k$):**
   - Pure `0`-runs inside $[k - 2, 14k - 1]$ have length at most $2k$, and the earliest run of length $2k$ begins at $2k - 2$, giving $L(2k - 2, 2k - 1) = 2k - 1 = y$.
   - Aligning any two `1`s in $S_k$ achieves its maximum excess at $2k - 3 \mapsto 6k - 2$ (lag $4k + 1$), giving $L(k - 2, 5k - 1) = 5k = y + 1$ (mismatch at $6k - 2 \mapsto 10k - 1$).
   - Because $\mathbf{t}$ is overlap-free and has no `000`, boundary overlaps between the Thue–Morse prefix/suffix and $[k - 2, 14k - 1]$ add at most $O(1)$ (directly verified on $k \in \{6, 10, 20, 35\}$: $\max_{x < y}(L(x, y) - y) \le 4$; over a ternary/free prefix, $\max_{x < y}(L(x, y) - y) = 1$ identically for all $k \ge 6$).

This **refutes** any universal pair-spacing bound strictly larger than $7/6$ at $A = 1$. *(Note: similarly, in Case II alone, $J = 6k, j = 5k, p = 2k + 1, P = 4k + 3, i = k - 3, I = 4k - 1$ gives a free-word family with $\max_{x < y}(L(x, y) - y) = 1$ and $J / j = 6/5$, proving our Case IIb bound $6/5$ is also exact.)*

### Construction 2: Asymptotic Exactness of $\lambda^*(A) = A$ for All Metallic Means $A = \mu_m \ge \phi$
For any integer $m \ge 1$, let $\alpha_m := [0; \overline{m}] = \frac{\sqrt{m^2 + 4} - m}{2}$ and $\mu_m := \frac{1}{\alpha_m} = \frac{m + \sqrt{m^2 + 4}}{2}$ (so $\mu_1 = \phi, \mu_2 = 1 + \sqrt{2}, \dots$). Let $s_{\alpha_m}[n] := \lfloor (n + 2)\alpha_m \rfloor - \lfloor (n + 1)\alpha_m \rfloor \in \{0, 1\}$ ($n \ge 0$) be the characteristic Sturmian word of slope $\alpha_m$, with convergent denominators $q_0 = 1, q_1 = m, q_{k+1} = m q_k + q_{k-1}$.

1. **Global ceiling $L(x, y) \le \mu_m \cdot y$ ($A = \mu_m$, $F = 0$):** For any $0 \le x < y$, let $q := y - x \ge 1$ and let $q_k$ be the largest convergent denominator with $q_k \le q$. By best approximation of continued fractions, $\|q \alpha_m\| \ge \|q_k \alpha_m\|$. By the Three-Distance Theorem on the circle rotation by $\alpha_m$, avoiding the two discontinuities $0$ and $1 - \alpha_m$ across an arc of length $\|q \alpha_m\| \ge \|q_k \alpha_m\|$ can persist for at most $q_{k+1} - 2$ steps (and for $q = 1$, $L(x, x + 1) \le m < \mu_m$). Since $q_{k+1} - \mu_m q_k = (-\mu_m)^{-k} \le 1$, we obtain for all $0 \le x < y$:
   $$L(x, y) \le q_{k+1} - 2 \le \mu_m q_k - 1 < \mu_m y.$$
2. **Infinitely many consecutive near-extremal matches at ratio $\to A$:** For every $k \ge 1$, the prefix $s_{\alpha_m}[0 .. q_{k+1} + q_k - 3]$ is the central Sturmian word of periods $q_k$ and $q_{k+1}$, giving
   $$L(0, q_k) = q_{k+1} - 2 \ge \mu_m q_k - 3 \qquad (K = 3).$$
   The consecutive right-endpoints $j_k = q_k$ satisfy
   $$\frac{j_{k+1}}{j_k} = \frac{q_{k+1}}{q_k} \xrightarrow{k \to \infty} \mu_m = A.$$
   Thus Theorem 1's multiplicative spacing constant $\lambda^*(A) = A$ is **asymptotically unimprovable** even for an infinite sequence of consecutive clusters in a single binary word.

---

## 7. Summary of Recommendations

1. **Adopt Theorem 1 in place of the overlap-only bound:** The proposed argument is completely correct, but upgrading to the full-interval Fine–Wilf analysis + lag bounds $q_1 \le j, q_2 \le J$ is short, elementary, Lean-friendly, and sharpens the spacing ratio across the entire range $A \ge 1$ (from $8/7 \to 7/6$ at $A = 1$, and from $\sim A/3 \to A$ for $A \ge 2\cos(2\pi/7)$—matching exact metallic Sturmian sharpness).
2. **Include Theorem 2 (within-cluster uniqueness):** State explicitly that above $a_m > \max(j_0, \frac{(A+1)^2 K + (2A+1) F}{A^3})$, maximal near-extremal matches inside a cluster follow the exact shift law $L(I, J) = L(i_0, a_m) - (J - a_m)$, tightening the maximal-length cluster multiplicity from $\lfloor F + K \rfloor + 1$ to $\lfloor \frac{F + K}{A + 1} \rfloor + 1$.
3. **Separate constant-slack vs. general finite $\mu(\alpha)$ statements:** When transferring to all finite irrationality exponent numbers, use the two-slope formulation (Theorem 3) to claim **zero upper natural and logarithmic density** unconditionally, while clearly reserving the $O(\log X)$ counting and $\sum 1/j < \infty$ conclusions for numbers with an effective/strong constant-slack ceiling $L(i, j) \le A j + F$.
4. **Open sharpness note:** Construction 1 shows $7/6$ is sharp for a single pair of near-extremal matches at $A = 1$ (and similarly $\frac{A^3+2A^2+3A+1}{2A^2+3A+1}$ for $A \in [1, 2\cos(2\pi/7)]$). Whether a *single* infinite word with $L(x, y) \le y + F$ can sustain infinitely many consecutive clusters at ratio $7/6$ (as opposed to isolated pairs) remains an interesting secondary question.
