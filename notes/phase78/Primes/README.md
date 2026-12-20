# Phase 78 · Package D: Fixed reciprocal-prime blocks under two placements

*Research and proof note for Phase 78, Package D ([dispatch](../../../docs/phase78-dispatch.md#d--hold-the-reciprocal-blocks-fixed-and-move-them), [design](../../../docs/prime-representations.md#one-block-two-placements)). Cross-model review is internal and is not independent human peer review. Finite digit computations below are strictly finite certificates or diagnostic measurements and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)).*

**Companion verification files in this folder:**
- [`check_prime_blocks.py`](check_prime_blocks.py) — pure integer and `fractions.Fraction` checker (zero floating-point trust; executes identically under `python3 -I -B -S` and `python3 -I -B -S -O`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output for [`check_prime_blocks.py`](check_prime_blocks.py).

---

## Summary of claims, evidence labels, and scope

Throughout, $b \ge 2$ is an integer radix, $p$ runs over rational primes $2, 3, 5, \dots$ (with $p_1 < p_2 < \cdots$ their increasing enumeration), $\log$ denotes the natural logarithm, and for $n \in \mathbb{N}_{\ge 1}$,
$$
k_b(n) := 1 + \lfloor \log_b n \rfloor \quad \bigl(b^{k_b(n)-1} \le n < b^{k_b(n)}\bigr), \qquad
B_b(n) := \left\lfloor \frac{b^{2 k_b(n) - 1}}{n} \right\rfloor \bmod b^{k_b(n)} \in \bigl\{0, 1, \dots, b^{k_b(n)} - 1\bigr\},
$$
padded on the left with leading zeros to a $k_b(n)$-digit base-$b$ word $\overline{B}_b(n) \in \Sigma_b^{k_b(n)} := \{0, 1, \dots, b-1\}^{k_b(n)}$. With $k_j := k_b(p_j)$ and $S_j := \sum_{m=1}^j k_m$ ($S_0 := 0$), the two placements of the **same** sequence of blocks $(\overline{B}_b(p_j))_{j \ge 1}$ are:
$$
C_b^{\mathrm{rec}} := \sum_{j \ge 1} B_b(p_j) \, b^{-S_j}, \qquad
T_b := \sum_{p} B_b(p) \, b^{-(p + 2 k_b(p) - 1)}.
$$

| ID | Claim | Evidence label | Domain & quantifier order | External inputs |
| --- | --- | --- | --- | --- |
| **D-1** | Exact block characterization (Lemma 1.1): 3-way equivalence with $\lfloor b^k \{b^{k-1}/n\}\rfloor$, leading-zero dichotomy ($B_b(n) < b^{k-1} \iff n = b^{k-1} \iff B_b(n) = 0$), upper margin $B_b(n) \le b^k - 2$ for $k \ge 2$, and terminating-reciprocal classification ($p = b$ vs. $p \mid b$, $p < b$). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall k \in \mathbb{Z}_{\ge 1},\ \forall n \in [b^{k-1}, b^k) \cap \mathbb{Z}$ | None |
| **D-2** | First placement law (Theorem 2.4): $C_b^{\mathrm{rec}}$ is normal in base $b$ ($D_N(C_b^{\mathrm{rec}}; b) \to 0$ as $N \to \infty$), deduced via preimage bound $\le b$ (Lemma 2.1), explicit overlapping atypical-word bound (Lemma 2.2), and arbitrary-prefix decomposition (Lemma 2.3) under uniform multiplicity $M(k) = \exp(o(k))$. | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall L \in \mathbb{Z}_{\ge 1},\ \forall w \in \Sigma_b^L,\ \forall \varepsilon > 0,\ \exists N_0,\ \forall N \ge N_0$ | Prime Number Theorem ($\pi(x) \sim x/\log x$; Chebyshev's 1852 bounds already suffice for $b \ge 2$) |
| **D-3** | Sharpness of the $\exp(o(k))$ multiplicity hypothesis (Theorem 2.5): for every $b \ge 2$ and every $c > 0$, there exist length-preserving nonincreasing maps $\Phi_k : \mathcal{P}_k \to \Sigma_b^k$ with $\mathrm{val}_b(\Phi_k(p)) \in [b^{k-1}, b^k - 2]$ ($k \ge 2$) and $\max_u \#\Phi_k^{-1}(\{u\}) \le \lceil e^{c k} \rceil$ ($\forall k \ge 1$) such that $C_b^{\Phi}$ is not simply normal in base $b$. | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall c \in \mathbb{R}_{>0},\ \exists (\Phi_k)_{k \ge 1},\ \exists \eta > 0,\ \liminf_{N \to \infty} Z_N(C_b^\Phi)/N \ge 1/b + \eta$ | None |
| **D-4** | Carry isolation outside left-extended blocks (Lemma 3.1): for any blocks $0 \le B_j \le b^{k_j} - 1$ ($k_j \ge 1$) at strictly increasing starts $a_j \ge 2$, every site $i \notin \bigcup_j [a_j - 1, a_j + k_j - 1]$ has $\{b^{i-1} x\} < \frac{1}{b(b-1)} \le \frac{1}{b}$ (strict at $b = 2$), forcing canonical base-$b$ digit $d_i(x) = 0$; the $1$-place left buffer $a_j - 1$ is sharp. | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall (a_j, k_j, B_j),\ \forall i \in \mathbb{Z}_{\ge 1} \setminus \bigcup_j [a_j - 1, a_j + k_j - 1]$ | None |
| **D-5** | Second placement law (Theorem 3.3 & Corollary 3.4): $\liminf_{N \to \infty} Z_N(T_b)/N \ge \max(0, 1 - 1/\log b)$ for every $b \ge 2$. This settles simple nonnormality of $T_b$ (and $D^-(T_b; b) \ge 1 - 1/\log b - 1/b > 0$) for **all $b \ge 4$**, guarantees positive lower zero-density $> 0.08976$ without settling simple normality at **$b = 3$**, and is vacuous ($0 \ge 0$) at **$b = 2$**. | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall \varepsilon > 0,\ \exists N_0,\ \forall N \ge N_0,\ Z_N(T_b)/N \ge \max(0, 1 - 1/\log b) - \varepsilon$ | Prime Number Theorem ($\vartheta(N) \sim N$, $\pi(N) = o(N)$) |
| **D-6** | Exact discarded-tail decomposition for Phase 79 (Proposition 5.1): $R_b := P_b - T_b = \mathbf{1}_{b\text{ prime}} \cdot b^{-(b+1)} + \sum_{p \nmid b} \frac{b^{2 k_b(p) - 1} \bmod p}{p \, b^{p + 2 k_b(p) - 1}}$, isolating the prime-base exceptional carry term $b^{-(b+1)}$ from the strictly sub-block tails. | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2}$, absolute convergence in $\mathbb{R}$ | None |
| **D-7** | Exact finite verification suite ([`check_prime_blocks.py`](check_prime_blocks.py)): 3-way block identity ($n \le 500$), sharp integer/prime preimage witnesses, carry-into-unplaced-site witnesses ($d_{21}(T_2) = 1$, $d_{32}(T_3) = 1$, $d_{10011}(T_{10}) = 1$), partial-sum tail identities ($p \le 80$), and nine-digit exact rational brackets for $\log 2$, $1 - 1/\log 3$, $1 - 1/\log 4$, and $1 - 1/\log 10$. | `Finite certificate` | Finite integer and exact `Fraction` ranges checked in Checks 1–5 | None |

**What this note does NOT claim (explicit non-implications):**
1. **Complete prime subseries and full logarithm remain `Open`:** Neither normality of $C_b^{\mathrm{rec}}$ nor simple nonnormality of $T_b$ ($b \ge 4$) implies normality or nonnormality of the unrestored prime subseries $P_b = \sum_p \frac{1}{p b^p}$ or of the full logarithm $\log\!\bigl(\frac{b}{b-1}\bigr) = \sum_{n \ge 1} \frac{1}{n b^n}$ (in particular $\log 2 = \sum_{n \ge 1} \frac{1}{n 2^n}$ at $b = 2$). In $P_b$, each uncovered gap of $T_b$ receives the infinite sum of discarded reciprocal tails $R_b$ from all earlier primes $p \nmid b$.
2. **Ternary and binary shifted sums remain `Open`:** Whether $T_3$ is simply normal or normal in base $3$, and whether $T_2$ is simply normal, normal, or even has infinitely many zeros in base $2$, are `Open`.
3. **Transcendence of the Copeland–Erdős decimal ([BC-48](../../../docs/constants/bc-48.md)) remains `Open`:** Moving or inverting digit blocks of primes yields no Diophantine approximation bound on $0.235711131719\ldots_{10}$.

---

## 1. Conventions, base powers, padding, and terminating reciprocals

Fix an integer base $b \ge 2$. Every real $x \in \mathbb{R}$ has a unique canonical base-$b$ expansion
$$
x = \lfloor x \rfloor + \sum_{n \ge 1} d_n(x) \, b^{-n}, \qquad d_n(x) \in \Sigma_b := \{0, 1, \dots, b - 1\},
$$
not ending in an infinite run of the digit $b - 1$ ([research objectives](../../../docs/research-objectives.md#definitions)). In this canonical expansion, $d_i(x) = \lfloor b \{b^{i-1} x\} \rfloor$ for every $i \ge 1$, where $\{t\} := t - \lfloor t \rfloor \in [0, 1)$.

For each integer $n \ge 1$, put $k = k_b(n) := 1 + \lfloor \log_b n \rfloor$, so $b^{k-1} \le n < b^k$. Write $\mathrm{val}_b(u_1 \cdots u_k) := \sum_{r=1}^k u_r b^{k-r}$ for $u \in \Sigma_b^k$, and let $\overline{B}_b(n) = (d_1(n; b), \dots, d_k(n; b)) \in \Sigma_b^k$ be the unique length-$k$ word with $\mathrm{val}_b(\overline{B}_b(n)) = B_b(n)$.

### Lemma 1.1 (Exact characterization of $B_b(n)$, base powers, padding, and terminating reciprocals)
*Evidence label: `Paper proof` (companion finite checks in Check 1 of [`check_prime_blocks.py`](check_prime_blocks.py), Claim D-7).*

Fix $b \in \mathbb{Z}_{\ge 2}$, $k \in \mathbb{Z}_{\ge 1}$, and $n \in [b^{k-1}, b^k) \cap \mathbb{Z}$.

1. **Three equivalent descriptions.** The integer $B_b(n) := \lfloor b^{2k-1}/n \rfloor \bmod b^k$ equals $\bigl\lfloor b^k \{b^{k-1}/n\} \bigr\rfloor$, and $\overline{B}_b(n)$ consists of the $k$-th through $(2k-1)$-st base-$b$ fractional digits of $\{1/n\}$.
2. **Base-power dichotomy and leading-zero padding.**
   - **Boundary case $n = b^{k-1}$ (base power):** $\frac{b^{k-1}}{n} = 1$, $\{b^{k-1}/n\} = 0$, $\lfloor b^{2k-1}/n \rfloor = b^k$, $B_b(b^{k-1}) = 0$, and $\overline{B}_b(b^{k-1}) = 0^k$. Here modulo-$b^k$ reduction and left-padding to $k$ digits are both active (for $k \ge 2$, unpadded `0` would lose $k - 1$ places).
   - **Interior case $b^{k-1} < n < b^k$:** $b^{k-1} < \frac{b^{2k-1}}{n} < b^k$, so
     $$
     b^{k-1} \le \left\lfloor \frac{b^{2k-1}}{n} \right\rfloor \le b^k - 1.
     $$
     Hence modulo-$b^k$ reduction is the identity ($B_b(n) = \lfloor b^{2k-1}/n \rfloor$), the first digit $d_1(n; b) = \lfloor B_b(n)/b^{k-1} \rfloor$ lies in $\{1, \dots, b - 1\}$, and $\overline{B}_b(n)$ requires **no leading-zero padding** (it coincides with the canonical unpadded base-$b$ expansion of the positive integer $B_b(n)$).
3. **Exclusion of $(b - 1)^k$ for $k \ge 2$.** Whenever $b \ge 2$ and $k \ge 2$, every $n \in [b^{k-1}, b^k) \cap \mathbb{Z}$ satisfies
   $$
   B_b(n) \le b^k - 2.
   $$
   Consequently, no block $\overline{B}_b(p_j)$ with $k_j \ge 2$ equals $(b - 1)^{k_j}$, so the concatenated digit stream $\overline{B}_b(p_1)\overline{B}_b(p_2)\cdots$ never terminates in $(b - 1)^\infty$ and is literally the canonical base-$b$ fractional expansion of $C_b^{\mathrm{rec}} = \sum_{j \ge 1} B_b(p_j) b^{-S_j} \in (0, 1)$.
4. **Terminating reciprocals among primes.** For a prime $p$, $1/p$ has a terminating base-$b$ expansion if and only if $p \mid b$:
   - **Prime bases ($b$ prime, $p = b$):** $p = b = b^{2-1}$ is the **unique** prime in any base that is a base power $b^{k-1}$ (since $b^0 = 1$ is not prime and $b^{k-1}$ is composite for $k \ge 3$). Thus $p = b$ is the unique prime for which $B_b(p) < b^{k-1}$: it has $k = 2$, $B_b(b) = 0$, and padded block $\overline{B}_b(b) = 00$, while in $P_b = \sum_q \frac{1}{q b^q}$ its term $\frac{1}{b \cdot b^b} = b^{-(b+1)}$ sits at fractional place $b + 1 = p + k - 1$, one place to the left of $a(b) = b + 2$.
   - **Composite bases ($b$ composite, prime $p \mid b$):** $2 \le p \le b/2 < b$, so $k = 1$, $B_b(p) = b/p \in \{2, \dots, \lfloor b/2 \rfloor\} \subset \{1, \dots, b - 1\}$, and $\frac{1}{p b^p} = B_b(p) b^{-(p + 1)}$ with **zero discarded tail** ($\{b/p\} = 0$).
   - **Non-dividing primes ($p \nmid b$):** $1/p$ is non-terminating, $b^{k-1} < p < b^k$, $B_b(p) = \lfloor b^{2k-1}/p \rfloor \in [b^{k-1}, b^k - 1]$ has no leading zero, and $\{b^{2k-1}/p\} = (b^{2k-1} \bmod p)/p \in [1/p, 1 - 1/p]$ is strictly positive. *(For composite integers $n \in (b^{k-1}, b^k)$ whose prime factors divide $b$, termination may occur either inside the $k$-digit window with trailing zeros, as for $n = 20 \mapsto 50$ and $n = 25 \mapsto 40$ in base $10$ with tail $0$, or after place $2k - 1$, as for $n = 16 \mapsto 62$ in base $10$ with nonzero remainder $1/2$.)*

*Proof.*
(1) Write $\frac{b^{k-1}}{n} = q + \theta$ with $q = \lfloor b^{k-1}/n \rfloor \in \mathbb{Z}$ and $\theta = \{b^{k-1}/n\} \in [0, 1)$. Multiplying by $b^k$ gives $\frac{b^{2k-1}}{n} = q b^k + b^k \theta$ with $0 \le b^k \theta < b^k$, so $\lfloor b^{2k-1}/n \rfloor = q b^k + \lfloor b^k \theta \rfloor$. Reducing modulo $b^k$ leaves $\lfloor b^k \theta \rfloor$. If $n = 1$ ($k = 1$), $\{1/1\} = 0$ and $B_b(1) = 0$; if $n \ge 2$, $\{1/n\} = 1/n = \sum_{m \ge 1} c_m b^{-m}$ (terminating or periodic, never ending in $(b-1)^\infty$), so $\{b^{k-1}/n\} = \sum_{r \ge 1} c_{k-1+r} b^{-r}$ and $\lfloor b^k \{b^{k-1}/n\} \rfloor = \sum_{r=1}^k c_{k-1+r} b^{k-r}$.

(2) At $n = b^{k-1}$, $\frac{b^{k-1}}{n} = 1$ gives $B_b(b^{k-1}) = 0$. For $b^{k-1} < n < b^k$, dividing $b^{2k-1}$ by $n$ reverses the strict inequalities to $b^{k-1} < \frac{b^{2k-1}}{n} < b^k$; since $b^{k-1} \in \mathbb{Z}$, flooring gives $b^{k-1} \le \lfloor b^{2k-1}/n \rfloor \le b^k - 1$.

(3) Fix $b \ge 2$ and $k \ge 2$. At $n = b^{k-1}$, $B_b(n) = 0 \le b^k - 2$ since $b^k \ge 4$. For $n \ge b^{k-1} + 1$, observe that $(b^k - 1) - b^{k-1} = b^{k-1}(b - 1) - 1 \ge 2 \cdot 1 - 1 = 1 > 0$, whence $\frac{b^{k-1}}{b^k - 1} < 1$ and
$$
n \ge b^{k-1} + 1 > b^{k-1} + \frac{b^{k-1}}{b^k - 1} = \frac{b^{2k-1}}{b^k - 1}.
$$
Thus $\frac{b^{2k-1}}{n} < b^k - 1$, and because $b^k - 1 \in \mathbb{Z}$, $\lfloor b^{2k-1}/n \rfloor \le b^k - 2$. Because $k_j \ge 2$ for all $p_j \ge b$, infinitely many blocks in $\overline{B}_b(p_1)\overline{B}_b(p_2)\cdots$ contain a digit $\le b - 2$.

(4) A prime $p$ divides $b^m$ for some $m \ge 1$ if and only if $p \mid b$. The remaining assertions follow directly from (1) and (2). $\square$

### Worked decimal comparison ($b = 10$, first seven primes)

In $C_{10}^{\mathrm{rec}}$, the $j$-th prime block $\overline{B}_{10}(p_j)$ occupies fractional places $S_{j-1} + 1$ through $S_j$. In $T_{10}$, before carries, $B_{10}(p) \cdot 10^{-(p + 2k - 1)} = \sum_{r=1}^k d_r(p; 10) \cdot 10^{-(p + k - 1 + r)}$ places the exact same digits at fractional places $a(p) := p + k$ through $e(p) := p + 2k - 1$:

| $j$ | Prime $p_j$ | Length $k_j$ | $\lfloor 10^{2k_j-1}/p_j \rfloor$ | Block $\overline{B}_{10}(p_j)$ | Places in $C_{10}^{\mathrm{rec}}$ | Places in $T_{10}$ ($p_j + k_j$ to $p_j + 2k_j - 1$) |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | $2$ | $1$ | $5$ | `5` | $1$ | $3$ |
| $2$ | $3$ | $1$ | $3$ | `3` | $2$ | $4$ |
| $3$ | $5$ | $1$ | $2$ | `2` | $3$ | $6$ |
| $4$ | $7$ | $1$ | $1$ | `1` | $4$ | $8$ |
| $5$ | $11$ | $2$ | $90$ | `90` | $5$–$6$ | $13$–$14$ |
| $6$ | $13$ | $2$ | $76$ | `76` | **$7$–$8$** | **$15$–$16$** |
| $7$ | $17$ | $2$ | $58$ | `58` | $9$–$10$ | $19$–$20$ |

Because the intervals $[a(p), e(p)]$ for $p \le 17$ are pairwise disjoint and $a(19) = 19 + 2 = 21$ has tail $< 10^{-20}/9$ with digit $20$ equal to `8` $< 9$, no carry reaches places $1$–$20$ of $T_{10}$ (certified in Check 1 of [`check_prime_blocks.py`](check_prime_blocks.py)):
$$
C_{10}^{\mathrm{rec}} = 0.532190\mathbf{76}58\ldots, \qquad
T_{10} = 0.00530201000090\mathbf{76}0058\ldots
$$
In $C_{10}^{\mathrm{rec}}$, `76` from $p = 13$ sits at places $7$–$8$; in $T_{10}$, the identical block `76` sits at places $15$–$16$.

---

## 2. First placement law: consecutive concatenation $C_b^{\mathrm{rec}}$

### 2.1 Preimage multiplicity within each length class

Let $\mathcal{I}_k := [b^{k-1}, b^k) \cap \mathbb{Z}$ and $\mathcal{P}_k := \{p \text{ prime} : b^{k-1} \le p < b^k\}$ be the integer and prime length-$k$ classes.

#### Lemma 2.1 (Preimage bound via derivative before flooring and exact integer arithmetic)
*Evidence label: `Paper proof` (sharpness witnesses in Check 2 of [`check_prime_blocks.py`](check_prime_blocks.py), Claim D-7).*

For every integer base $b \ge 2$, every length $k \ge 1$, and every block $u \in \Sigma_b^k$,
$$
\#\bigl\{n \in \mathcal{I}_k : \overline{B}_b(n) = u\bigr\} \le b, \qquad\text{and hence}\qquad
\#\bigl\{p \in \mathcal{P}_k : \overline{B}_b(p) = u\bigr\} \le b.
$$
Moreover:
1. For $b = 2$, $p \mapsto \overline{B}_2(p)$ is **globally injective on all primes** ($\#\{p \in \mathcal{P}_k : \overline{B}_2(p) = u\} \le 1$ for every $k \ge 1$ and $u \in \Sigma_2^k$).
2. For $b \ge 3$, $\#\{p \in \mathcal{P}_k : \overline{B}_b(p) = u\} \le \lceil b/2 \rceil$ for all $k \ge 2$.
3. The integer preimage bound $b$ is sharp (attained at $k = 4$ for $b = 2$, e.g. $n \in \{13, 14\} \mapsto 1001_2$, and at $k = 3$ for $b \ge 3$, e.g. $n \in \{971, \dots, 980\} \mapsto 102_{10}$ for $b = 10$).

*Proof.* Put $y = \mathrm{val}_b(u) \in \{0, \dots, b^k - 1\}$. If $y = 0$, Lemma 1.1(2) shows that $n = b^{k-1}$ is the unique solution in $\mathcal{I}_k$, giving $1 \le b$ preimage. Suppose $y \ge 1$. Any $n \in \mathcal{I}_k$ with $B_b(n) = y$ satisfies $n > b^{k-1}$ and $y \le g_k(n) < y + 1$, where $g_k(t) := b^{2k-1}/t$ on $[b^{k-1}, b^k]$.

- *Derivative proof before flooring:* On $(b^{k-1}, b^k)$, $g_k$ is differentiable and strictly decreasing with
  $$
  |g_k'(t)| = \frac{b^{2k-1}}{t^2} > \frac{b^{2k-1}}{(b^k)^2} = \frac{1}{b}.
  $$
  If $b^{k-1} < n_1 < n_2 < b^k$ satisfy $B_b(n_1) = B_b(n_2) = y$, then $g_k(n_1) - g_k(n_2) < (y + 1) - y = 1$, while by the Mean Value Theorem there exists $\xi \in (n_1, n_2) \subset (b^{k-1}, b^k)$ with $g_k(n_1) - g_k(n_2) = |g_k'(\xi)|(n_2 - n_1) > \frac{1}{b}(n_2 - n_1)$. Hence $n_2 - n_1 < b$. Since $n_1, n_2 \in \mathbb{Z}$, $n_2 - n_1 \le b - 1$, so all solutions lie in an interval of at most $(n_2 - n_1) + 1 \le b$ consecutive integers.
- *Direct integer-arithmetic proof (for Lean 4):* From $y \le \frac{b^{2k-1}}{n_2}$ and $\frac{b^{2k-1}}{n_1} < y + 1$ we have $\frac{b^{2k-1}}{n_1} - \frac{b^{2k-1}}{n_2} < 1$, so
  $$
  b^{2k-1}(n_2 - n_1) < n_1 n_2 < b^k \cdot b^k = b \cdot b^{2k-1},
  $$
  giving $n_2 - n_1 < b$, hence $n_2 - n_1 \le b - 1$.

For (1), when $b = 2$: $\mathcal{P}_1 = \emptyset$; $\mathcal{P}_2 = \{2, 3\}$ maps to $\{00_2, 10_2\}$; and for $k \ge 3$, $n_2 - n_1 \le 2 - 1 = 1$ means two colliding integers in $\mathcal{I}_k$ are consecutive integers $> 4$, so one is even and composite. Similarly, for $b \ge 3$ and $k \ge 2$: if $u = 0^k$ there is at most $1 \le \lceil b/2 \rceil$ preimage ($n = b^{k-1}$), while if $u \ne 0^k$ all preimages satisfy $n > b^{k-1} \ge 3$ and lie in an interval of $\le b$ consecutive integers, which contains at most $\lceil b/2 \rceil$ odd integers and hence at most $\lceil b/2 \rceil$ primes. $\square$

---

### 2.2 Rebuilt overlapping atypical-word bound and arbitrary-prefix accounting

For $u = u_1 \cdots u_k \in \Sigma_b^k$ and $w \in \Sigma_b^L$ ($L \ge 1$), let
$$
\nu(u; w) := \#\bigl\{1 \le i \le k - L + 1 : u_i u_{i+1} \cdots u_{i+L-1} = w\bigr\}
$$
count **overlapping** occurrences of $w$ in $u$ (with $\nu(u; w) := 0$ when $k < L$). Given $\varepsilon > 0$ and $L \ge 1$, define the set of $(\varepsilon, L)$-atypical length-$k$ strings (including leading-zero strings) by
$$
\mathcal{A}_b(k; \varepsilon, L) := \bigl\{u \in \Sigma_b^k : \exists w \in \Sigma_b^L,\ |\nu(u; w) - k b^{-L}| > \varepsilon k\bigr\}.
$$

#### Lemma 2.2 (Explicit overlapping atypical-string count on $\Sigma_b^k$)
*Evidence label: `Paper proof`.*

For every integer $b \ge 2$, word length $L \ge 1$, tolerance $\varepsilon > 0$, and block length $k \ge \max\!\bigl(2L - 1,\, \frac{2(L - 1)}{\varepsilon b^L}\bigr)$,
$$
\#\mathcal{A}_b(k; \varepsilon, L) \le 2 L b^L \exp\!\left(-\frac{\varepsilon^2}{2 L} k\right) b^k.
$$

*Proof.* Partition the $k - L + 1$ overlapping start indices $i \in \{1, \dots, k - L + 1\}$ into $L$ arithmetic progressions $I_r := \{i \in \{1, \dots, k - L + 1\} : i - 1 \equiv r \pmod L\} = \{r + 1 + jL : 0 \le j < m_r\}$ for $r \in \{0, \dots, L - 1\}$, where $m_r = \#I_r = \lfloor (k - r)/L \rfloor$. Because $k \ge 2L - 1$, $k - r \ge L$ for every $r \le L - 1$, so $1 \le m_r \le k/L$; moreover $\sum_{r=0}^{L-1} m_r = k - L + 1$.

Fix $w \in \Sigma_b^L$ and write $\nu_r(u; w) := \sum_{j=0}^{m_r - 1} \mathbf{1}_{u_{r+1+jL}\cdots u_{r+L+jL} = w}$. Then $\nu(u; w) = \sum_{r=0}^{L-1} \nu_r(u; w)$ and
$$
|\nu(u; w) - k b^{-L}| \le \sum_{r=0}^{L-1} |\nu_r(u; w) - m_r b^{-L}| + (L - 1) b^{-L}.
$$
Since $k \ge \frac{2(L-1)}{\varepsilon b^L}$, $(L - 1) b^{-L} \le \frac{\varepsilon k}{2}$. Hence $|\nu(u; w) - k b^{-L}| > \varepsilon k$ implies the existence of some $r \in \{0, \dots, L - 1\}$ such that $|\nu_r(u; w) - m_r b^{-L}| > \Delta := \frac{\varepsilon k}{2 L}$.

Under the uniform measure $\mathbb{P}$ on $\Sigma_b^k$ ($|\Sigma_b^k| = b^k$), for fixed $r$ the $m_r$ length-$L$ blocks $\{r + 1 + jL, \dots, r + L + jL\}$ ($0 \le j < m_r$) are pairwise disjoint, so $\nu_r(u; w)$ is a sum of $m_r$ independent $\mathrm{Bernoulli}(p)$ variables with $p = b^{-L}$. For a single $X \sim \mathrm{Bernoulli}(p)$ and any $\lambda \in \mathbb{R}$, $\phi(\lambda) := \log \mathbb{E}[e^{\lambda(X - p)}] = \log(1 - p + p e^\lambda) - \lambda p$ satisfies $\phi(0) = \phi'(0) = 0$ and $\phi''(\lambda) = \theta(1 - \theta) \le 1/4$ where $\theta = \frac{p e^\lambda}{1 - p + p e^\lambda} \in (0, 1)$, so $\mathbb{E}[e^{\lambda(X - p)}] \le e^{\lambda^2 / 8}$ (Hoeffding 1963, Lemma 1). Optimizing $\lambda = \pm 4\Delta / m_r$ in Markov's inequality gives
$$
\mathbb{P}\bigl(|\nu_r(u; w) - m_r b^{-L}| > \Delta\bigr) \le 2 \exp\!\left(-\frac{2 \Delta^2}{m_r}\right) \le 2 \exp\!\left(-\frac{\varepsilon^2}{2 L} k\right),
$$
using $m_r \le k/L$. Multiplying by $b^k$ and taking a union bound over the $b^L$ choices of $w$ and $L$ choices of $r$ yields the stated bound. $\square$

Next we relate arbitrary prefix counts of an infinite block concatenation $\mathbf{U} = u^{(1)} u^{(2)} \cdots \in \Sigma_b^{\mathbb{N}}$ ($u^{(j)} \in \Sigma_b^{k_j}$, $k_j \ge 1$, $S_j = \sum_{m=1}^j k_m$) to the internal counts $\nu(u^{(j)}; w)$. Following [research objectives](../../../docs/research-objectives.md#definitions), write
$$
N f_N(\mathbf{U}; w) := \#\bigl\{0 \le n < N : \mathbf{U}_{n+1}\cdots \mathbf{U}_{n+L} = w\bigr\}, \qquad
V_N(\mathbf{U}; w) := \#\bigl\{0 \le n \le N - L : \mathbf{U}_{n+1}\cdots \mathbf{U}_{n+L} = w\bigr\}
$$
(with $V_N := 0$ for $N < L$). Note that if $x = \sum_{j \ge 1} \mathrm{val}_b(u^{(j)}) b^{-S_j}$ has $\mathbf{U}$ as its canonical base-$b$ digit sequence (not ending in $(b-1)^\infty$), then $f_N(\mathbf{U}; w) = f_N(w)$ is literally the orbit frequency of $x$ in the cylinder $I_w$.

#### Lemma 2.3 (Arbitrary-prefix decomposition: partial length classes, incomplete final blocks, and crossing starts)
*Evidence label: `Paper proof` (finite range $1 \le N \le 180$ checked in Check 2b of [`check_prime_blocks.py`](check_prime_blocks.py), Claim D-7).*

Let $\mathbf{U} = u^{(1)} u^{(2)} \cdots$ be a concatenation of blocks $u^{(j)} \in \Sigma_b^{k_j}$ ($k_j \ge 1$), let $w \in \Sigma_b^L$ ($L \ge 1$), and let $N \ge 1$. Let $J \ge 1$ be the unique index with $S_{J-1} < N \le S_J$. Then:
$$
0 \le N f_N(\mathbf{U}; w) - \sum_{j=1}^{J-1} \nu(u^{(j)}; w) \le \sum_{j=1}^{J-1} \min(k_j, L - 1) + (N - S_{J-1}) \le (J - 1)(L - 1) + k_J,
$$
and $0 \le N f_N(\mathbf{U}; w) - V_N(\mathbf{U}; w) \le L - 1$.

*Proof.* Partition the $1$-based starting indices $s = n + 1 \in \{1, \dots, N\}$ into $\{1, \dots, N\} = \bigsqcup_{j=1}^{J-1} \{S_{j-1} + 1, \dots, S_j\} \sqcup \{S_{J-1} + 1, \dots, N\}$.
- For each completed block $1 \le j \le J - 1$: if $k_j \ge L$, starting positions $S_{j-1} + 1 \le s \le S_j - L + 1$ place $s + L - 1 \le S_j$, so $\mathbf{U}_s \cdots \mathbf{U}_{s+L-1}$ lies wholly inside $u^{(j)}$ and is counted **exactly** by $\nu(u^{(j)}; w)$ (and all such $s$ satisfy $s \le S_{J-1} < N$); the remaining $L - 1$ starts $S_j - L + 2 \le s \le S_j$ cross out of block $j$. If $k_j < L$, then $\nu(u^{(j)}; w) = 0$ and block $j$ contains only $k_j = \min(k_j, L - 1)$ starts in total.
- The incomplete final block $J$ contributes $N - S_{J-1} \le k_J$ starting positions $S_{J-1} + 1 \le s \le N$.

Summing over $j = 1, \dots, J - 1$ and the final slice gives both inequalities for $N f_N(\mathbf{U}; w)$. Finally, $\{0 \le n < N\} \setminus \{0 \le n \le N - L\}$ has at most $L - 1$ elements, giving $0 \le N f_N(\mathbf{U}; w) - V_N(\mathbf{U}; w) \le L - 1$. $\square$

---

### 2.3 General padded-block normality theorem, weakest multiplicity assumption, and first placement law

#### Theorem 2.4 (Subexponential-multiplicity concatenation theorem and normality of $C_b^{\mathrm{rec}}$)
*Evidence label: `Paper proof` (resting on the Prime Number Theorem as classical `External input`; Chebyshev's 1852 prime bounds also suffice).*

Fix an integer base $b \ge 2$. For each $k \ge 1$, let $(p_{k,1}, \dots, p_{k, |\mathcal{P}_k|})$ be **any** ordering of the prime length-$k$ class $\mathcal{P}_k$, concatenate these lists in increasing order of $k = 1, 2, \dots$ to form $(q_j)_{j \ge 1}$ with $k_j = k_b(q_j)$ and $S_j = \sum_{m=1}^j k_m$, and let $\Phi_k : \mathcal{P}_k \to \Sigma_b^k$ be any sequence of length-preserving block maps.

1. **General criterion and weakest multiplicity assumption.** If the maximum preimage multiplicity per block satisfies
   $$
   M(k) := \max_{u \in \Sigma_b^k} \#\Phi_k^{-1}(\{u\}) = \exp\bigl(o(k)\bigr) \qquad (k \to \infty)
   $$
   — or, more weakly still, if for every fixed $\varepsilon > 0$ and $L \ge 1$ the aggregate atypical preimage count satisfies
   $$
   \#\Phi_k^{-1}\bigl(\mathcal{A}_b(k; \varepsilon, L)\bigr) = o\!\left(\frac{b^k}{k}\right) \qquad (k \to \infty) \tag{$\star$}
   $$
   (which holds uniformly across arbitrary intra-class orderings; for a fixed intra-class ordering, the exact weakest assumption used by the counting decomposition is $\sum_{j=1}^{J-1} k_j \mathbf{1}_{\Phi_{k_j}(q_j) \in \mathcal{A}_b(k_j; \varepsilon, L)} = o(S_J)$ as $J \to \infty$) — then the real number
   $$
   C_b^{\Phi} := \sum_{j \ge 1} \mathrm{val}_b\bigl(\Phi_{k_j}(q_j)\bigr) \, b^{-S_j}
   $$
   is **normal in base $b$** ($D_N(C_b^{\Phi}; b) \to 0$ as $N \to \infty$).
2. **First placement law.** Taking increasing prime order $q_j = p_j$ and $\Phi_k(p) = \overline{B}_b(p)$, Lemma 2.1 gives $M(k) \le b = O_b(1) = \exp(o(k))$. Hence **$C_b^{\mathrm{rec}}$ is normal in base $b$ for every integer base $b \ge 2$**.

*Proof.* First observe that $M(k) = \exp(o(k))$ implies ($\star$): given $\varepsilon > 0$ and $L \ge 1$, Lemma 2.2 gives $\#\mathcal{A}_b(k; \varepsilon, L) \le 2 L b^L b^{(1 - c) k}$ for large $k$, where $c := \frac{\varepsilon^2}{2 L \log b} > 0$. Since $\frac{\log M(k)}{k} \to 0$, $M(k) \le b^{c k / 2}$ for all large $k$, whence
$$
\#\Phi_k^{-1}\bigl(\mathcal{A}_b(k; \varepsilon, L)\bigr) \le M(k) \, \#\mathcal{A}_b(k; \varepsilon, L) \le 2 L b^L \, b^{(1 - c/2) k} = o\!\left(\frac{b^k}{k}\right).
$$

Now assume ($\star$) and put $\mathbf{U} = \Phi_{k_1}(q_1)\Phi_{k_2}(q_2)\cdots \in \Sigma_b^{\mathbb{N}}$. Fix $L \ge 1$, $w \in \Sigma_b^L$, and $\varepsilon > 0$. For any cutoff $N \ge 1$, locate $J \ge 1$ with $S_{J-1} < N \le S_J$ and set $K := k_J$. As $N \to \infty$, $K \to \infty$. Split the completed blocks $1 \le j \le J - 1$ into $(\varepsilon, L)$-typical blocks ($|\nu(u^{(j)}; w) - k_j b^{-L}| \le \varepsilon k_j$) and $(\varepsilon, L)$-atypical blocks ($|\nu(u^{(j)}; w) - k_j b^{-L}| \le k_j$). Using $|N b^{-L} - S_{J-1} b^{-L}| = (N - S_{J-1}) b^{-L} \le K$ and Lemma 2.3, we obtain
$$
\bigl|N f_N(\mathbf{U}; w) - N b^{-L}\bigr|
\le \varepsilon S_{J-1} + \sum_{k=1}^{K} k \, \#\Phi_k^{-1}\bigl(\mathcal{A}_b(k; \varepsilon, L)\bigr) + (J - 1)(L - 1) + 2 K,
$$
where the atypical sum has been extended over **all** of $\mathcal{P}_K$, bounding every partial prefix of class $K$ uniformly regardless of how $\mathcal{P}_K$ is ordered.

To bound the denominator $N$ uniformly across arbitrary partial length classes (even when $N = S_{\mathrm{prev}}(K) + 1$ has just entered class $K$ by a single digit), let $S_{\mathrm{prev}}(K) := \sum_{k=1}^{K-1} k \, |\mathcal{P}_k| \le S_{J-1} < N$ be the total digit length of earlier complete classes. By the Prime Number Theorem ($\pi(x) \sim \frac{x}{\log x}$ as $x \to \infty$; Montgomery & Vaughan 2007, Theorem 6.9, p. 179),
$$
|\mathcal{P}_k| = \pi(b^k - 1) - \pi(b^{k-1} - 1) \sim \frac{b - 1}{b \log b} \cdot \frac{b^k}{k} \qquad (k \to \infty),
$$
so $k \, |\mathcal{P}_k| \sim \frac{b - 1}{b \log b} b^k$ and therefore
$$
N > S_{\mathrm{prev}}(K) \ge (K - 1) |\mathcal{P}_{K-1}| \sim \frac{b - 1}{b^2 \log b} \, b^K \gg_b b^K.
$$
*(Remark on minimal arithmetic input: even Chebyshev's elementary 1852 inequalities $0.92129 \frac{x}{\log x} \le \pi(x)(1 + o(1)) \le 1.10555 \frac{x}{\log x}$ give $k |\mathcal{P}_k| \ge (0.92129 - 1.10555/b - o(1)) \frac{b^k}{\log b} \gg_b b^k$ for every $b \ge 2$, since $1.10555 / 2 = 0.552775 < 0.92129$.)*

Using $N \gg_b b^K$:
1. **Atypical blocks:** By ($\star$), $k \, \#\Phi_k^{-1}(\mathcal{A}_b(k; \varepsilon, L)) = o(b^k)$, so summing the geometric majorant over $1 \le k \le K$ yields $\sum_{k=1}^K k \, \#\Phi_k^{-1}(\mathcal{A}_b(k; \varepsilon, L)) = o(b^K) = o(N)$.
2. **Crossing starts and incomplete final block:** Split $1 \le j \le J - 1$ at length $\lfloor K/2 \rfloor$: blocks with $k_j \le K/2$ number at most $b^{\lfloor K/2 \rfloor + 1}$, while blocks with $k_j > K/2$ each have length $\ge K/2$ and total length $\le S_{J-1} < N$, so there are at most $2N / K$ of them. Hence
   $$
   \frac{(J - 1)(L - 1) + 2K}{N} \le \frac{(L - 1) b^{K/2 + 1} + 2K}{S_{\mathrm{prev}}(K)} + \frac{2(L - 1)}{K} = O_{b, L}\!\left(\frac{1}{K}\right) \to 0.
   $$

Combining these estimates gives $\limsup_{N \to \infty} |f_N(\mathbf{U}; w) - b^{-L}| \le \varepsilon$ for every $\varepsilon > 0$, so $f_N(\mathbf{U}; w) \to b^{-L}$ for every word $w \in \Sigma_b^L$. In particular, for $L = 1$ and $w = 0$, the digit $0 \ne b - 1$ occurs infinitely often in $\mathbf{U}$, so $\mathbf{U}$ does not end in $(b - 1)^\infty$ (which for $C_b^{\mathrm{rec}}$ was already established unconditionally in Lemma 1.1(3)). Thus $\mathbf{U}$ is the canonical base-$b$ expansion of $C_b^\Phi$, $f_N(w) = f_N(\mathbf{U}; w) \to b^{-L}$ for all $L \ge 1$ and $w \in \Sigma_b^L$, and $C_b^\Phi$ is normal in base $b$ (equivalently $D_N(C_b^\Phi; b) \to 0$). $\square$

---

### 2.4 Exact comparison with Copeland–Erdős (1946) and Pollack–Vandehey (2013/2015)

| Outside source (exact citation & URL) | Exact hypothesis & conclusion in source | Applicability check for $C_b^{\mathrm{rec}}$ & comparison with Theorem 2.4 |
| --- | --- | --- |
| **A. H. Copeland & P. Erdős**, *Note on normal numbers*, Bull. Amer. Math. Soc. **52** (1946), 857–860 ([PDF](https://users.renyi.hu/~p_erdos/1946-01.pdf)): **Lemma** (p. 858) and **Theorem** (p. 857). | *Lemma (p. 858):* Number of integers $\le N$ not $(\varepsilon, L)$-normal in base $b$ is $< N^{\delta(\varepsilon, L, b)}$ with $\delta < 1$ (proved for $L = 1$ on pp. 858–859; $L \ge 2$ sketched in 10 lines on p. 859). *Theorem (p. 857):* If $a_1 < a_2 < \cdots$ is a **strictly increasing** integer sequence with $\#\{j : a_j \le X\} > X^\theta$ ($\forall \theta < 1$, $X \gg_\theta 1$), then $0.a_1 a_2 \cdots_b$ is $b$-normal. | **Theorem p. 857 does not apply directly:** $j \mapsto B_b(p_j)$ is decreasing within each length class, has collisions (e.g. $p = 8231, 8233, 8237 \mapsto 1214$ in base $10$), and at $p = b$ in prime bases outputs $0$ padded to `00`. |
| **P. Pollack & J. Vandehey**, *Some normal numbers generated by arithmetic functions*, `arXiv:1309.7386v1` (27 Sep 2013), published in Canad. Math. Bull. **58** (2015), 160–173 ([arXiv](https://arxiv.org/abs/1309.7386), [DOI](https://doi.org/10.4153/CMB-2014-047-2)): **Theorem 1** (§1, proved in §2) and **Proposition 3** (§2). | *Theorem 1:* If $f : \mathbb{N} \to \mathbb{N}$ is **positive-integer-valued** (concatenated **without leading-zero padding**), has weakly polynomial growth ($\sum_{m \le x} \log f(m) \gg_f x \log x$ and $\log f(m) \ll_f \log m$), and $f^{-1}(\mathcal{E})$ has asymptotic density $0$ in $\mathbb{N}$ for every meager set $\mathcal{E}$ ($\#(\mathcal{E} \cap [1, x]) < x^\delta$, $\delta < 1$), then $0.\overline{f(1)}\,\overline{f(2)}\cdots_g$ is $g$-normal. | **Applies to $C_b^{\mathrm{rec}}$ after one finite-prefix patch + Lemma 1.1 & Lemma 2.1:** Define $\tilde{f}(j) := B_b(p_j)$ for $p_j \ne b$ and $\tilde{f}(\pi(b)) := b$ when $b$ is prime. By Lemma 1.1(2), $\tilde{f}(j) \in [b^{k_j-1}, b^{k_j})$ has canonical unpadded length $k_j$, $\tilde{f}(j) \asymp_b p_j \sim j \log j$ gives weakly polynomial growth, and by Lemma 2.1 each $y \in \mathbb{N}$ has $\le b + 1$ global preimages, so $\#\{j \le m : \tilde{f}(j) \in \mathcal{E}\} \le (b+1)(b p_m)^\delta = o(m)$. Replacing `10` by `00` at $j = \pi(b)$ changes $2$ digits and preserves $b$-normality. **Accordingly, no claim of novelty is made for the bounded-multiplicity concatenation step.** |
| **C. Anderson** (2026) / repository [`CC-70`](../../phase76/Results.md#5-the-prime-decimal-first-order-profile), Theorems 4–5 of Phase 76. | Establishes the exact $1/\log N$ first-order discrepancy profile of the ordinary prime decimal $0.2357111317\ldots_{10}$ ([BC-48](../../../docs/constants/bc-48.md)), showing $(\log_{10} N)(1/10 - Z_N/N)$ has limit set $[137174211/1234567900, 1/5]$. | Serves as the first-order control on consecutive prime concatenation: in both `BC-48` and $C_{10}^{\mathrm{rec}}$, $Z_N/N \to 1/10$, whereas moving the blocks of $C_{10}^{\mathrm{rec}}$ to their logarithm positions in $T_{10}$ jumps $\liminf Z_N/N$ above $0.5657$ (Theorem 3.3). |

**What Theorem 2.4 adds beyond Pollack–Vandehey Theorem 1:** (i) native support for fixed-length **leading-zero padded** blocks in $\Sigma_b^k$ (including $0^k$ and general truncated fractional expansions where leading zeros occur infinitely often); (ii) a complete, explicit Hoeffding proof of the overlapping atypical-string bound (Lemma 2.2) avoiding the unproved $L \ge 2$ sketch in Copeland–Erdős (p. 859); (iii) invariance under arbitrary intra-class permutations; and (iv) identification of the sharp uniform multiplicity threshold $M(k) = \exp(o(k))$, whose optimality is proved next.

---

### 2.5 Adversarial stress test: sharpness of $\exp(o(k))$ via exponential collisions

#### Theorem 2.5 (Hostile exponential-collision counterexample)
*Evidence label: `Paper proof` (finite instances checked in Check 4e of [`check_prime_blocks.py`](check_prime_blocks.py), Claim D-7).*

For **every** integer base $b \ge 2$ and **every** constant $c > 0$, there exist an explicit bias $\eta = \eta(b, c) > 0$ and a computable family of length-preserving maps $\Phi_k : \mathcal{P}_k \to \Sigma_b^k$ ($k \ge 1$) such that:
1. For every $k \ge 2$ and $p \in \mathcal{P}_k$, $\mathrm{val}_b(\Phi_k(p)) \in [b^{k-1}, b^k - 2]$ (no leading zero and no $(b-1)^k$ block, matching Lemma 1.1(2)–(3) and preventing any $(b-1)^\infty$ tail in $C_b^\Phi$); for all sufficiently large $k \ge k_0(b, c)$, $\Phi_k(p) \in \{1\} \times \Sigma_b^{k-2} \times \{0\}$.
2. Within every length class $k \ge 1$, $\Phi_k$ is nonincreasing on $\mathcal{P}_k$ and satisfies the exponential collision bound
   $$
   \max_{u \in \Sigma_b^k} \#\Phi_k^{-1}(\{u\}) \le \lceil e^{c k} \rceil \qquad \text{for all } k \ge 1.
   $$
3. Yet the concatenated real number $C_b^\Phi := \sum_{j \ge 1} \mathrm{val}_b(\Phi_{k_j}(p_j)) b^{-S_j}$ satisfies
   $$
   \liminf_{N \to \infty} \frac{Z_N(C_b^\Phi)}{N} \ge \frac{1}{b} + \eta > \frac{1}{b},
   $$
   and is therefore **not even simply normal** (hence not normal) in base $b$.

*Proof.* First establish an exact, non-asymptotic finite lower bound on biased binomial counts: for every integer $m \ge 1$ and $1 \le r \le m - 1$, put $p := 1/b$ and $q := r/m \in (0, 1)$. In $1 = (q + (1 - q))^m = \sum_{s=0}^m \binom{m}{s} q^s (1 - q)^{m - s}$, consecutive terms have ratio $\frac{m - s}{s + 1}\frac{r}{m - r}$, which exceeds $1$ for $s < r$ and is $< 1$ for $s \ge r$. Hence $s = r$ is the unique maximum among the $m + 1$ summands, so $\binom{m}{r} q^r (1 - q)^{m - r} \ge \frac{1}{m + 1}$. Rewriting $(1/b)^r (1 - 1/b)^{m - r}$ via $D_{\mathrm{KL}}(q \,\|\, p) := q \log(q/p) + (1 - q)\log((1 - q)/(1 - p))$ and applying $\log(1 + t) \le t$ ($t > -1$) gives
$$
D_{\mathrm{KL}}(q \,\|\, p) = q \log\!\left(1 + \frac{q - p}{p}\right) + (1 - q)\log\!\left(1 - \frac{q - p}{1 - p}\right)
\le \frac{(q - p)^2}{p(1 - p)} = \frac{b^2}{b - 1}\left(q - \frac{1}{b}\right)^2,
$$
and therefore, for all $1 \le r \le m - 1$,
$$
\binom{m}{r}(b - 1)^{m - r}
= b^m \left[\binom{m}{r} q^r (1 - q)^{m - r}\right] e^{-m D_{\mathrm{KL}}(q \,\|\, p)}
\ge \frac{b^m}{m + 1} \exp\!\left(-m \frac{b^2}{b - 1}\left(\frac{r}{m} - \frac{1}{b}\right)^2\right). \tag{2.1}
$$

Now fix $b \ge 2$ and $c > 0$, and put
$$
\eta := \min\!\left(\frac{b - 1}{6 b},\, \frac{\sqrt{c(b - 1)}}{4 b}\right) > 0.
$$
For $k \ge 3$, put $m := k - 2$ and $r := \lceil (1/b + 2\eta) m \rceil$. Whenever $m \ge \lceil 1/\eta \rceil$, we have $\frac{1}{b} + 2\eta \le q := \frac{r}{m} \le \frac{1}{b} + 3\eta \le \frac{1}{b} + \frac{b - 1}{2 b} < 1$, so $1 \le r \le m - 1$ and $\frac{b^2}{b - 1}(q - 1/b)^2 \le \frac{9 b^2}{b - 1} \eta^2 \le \frac{9}{16} c$. Define $\mathcal{B}_k \subset \{1\} \times \Sigma_b^{k-2} \times \{0\}$ as the set of words $1 v_1 \cdots v_m 0$ such that $v$ contains exactly $r$ zeros. By (2.1),
$$
|\mathcal{B}_k| = \binom{m}{r}(b - 1)^{m - r} \ge \frac{b^{k - 2}}{k - 1} e^{-\frac{9}{16} c (k - 2)}.
$$
Since $|\mathcal{P}_k| < b^k$, the ratio $|\mathcal{P}_k| / |\mathcal{B}_k|$ is at most $b^2 (k - 1) e^{\frac{9}{16} c (k - 2)}$. Choose $k_0 = k_0(b, c) \ge \max(3, \lceil 2/\eta \rceil + 2)$ large enough that $b^2(k - 1) e^{\frac{9}{16} c (k - 2)} \le e^{c k}$ for all $k \ge k_0$, and define $\Phi_k$ on each class $k \ge 1$ as follows:
- For $k = 1$, map the primes of $\mathcal{P}_1 \subseteq \{2, \dots, b - 1\}$ injectively in decreasing order into $\{2, \dots, b - 1\}$ (multiplicity $1 \le \lceil e^c \rceil$).
- For $2 \le k < k_0$: if $(b, k) = (2, 2)$, map $\mathcal{P}_2 = \{2, 3\}$ to $10_2$ (value $2 \in [2, 2^2 - 2]$, multiplicity $2 \le \lceil e^{2c} \rceil$ since $c > 0 \implies e^{2c} > 1$). Otherwise $(b, k) \ne (2, 2)$ with $k \ge 2$: when $b \ge 3$, $b^k - 1 = (b - 1)(b^{k-1} + \cdots + 1) \ge 8$ is composite, so $|\mathcal{P}_k| \le (b - 1)b^{k-1} - 1 = |[b^{k-1}, b^k - 2]|$; when $b = 2$ and $k \ge 3$, $[2^{k-1}, 2^k - 1]$ contains $2^{k-2} \ge 2$ even composites, so $|\mathcal{P}_k| \le 2^{k-2} \le 2^{k-1} - 1 = |[2^{k-1}, 2^k - 2]|$. Thus we may map $\mathcal{P}_k$ injectively and in strictly decreasing order into $[b^{k-1}, b^k - 2]$ (multiplicity $1 \le \lceil e^{c k} \rceil$).
- For $k \ge k_0$, list $\mathcal{B}_k \subset [b^{k-1}, b^k - 2]$ in decreasing lexicographic order $w^{(1)} > w^{(2)} > \cdots > w^{(|\mathcal{B}_k|)}$ and map the $i$-th prime of $\mathcal{P}_k$ ($0 \le i < |\mathcal{P}_k|$) to $w^{(1 + \lfloor i / M_k \rfloor)}$ with $M_k := \lceil e^{c k} \rceil$. Because $|\mathcal{P}_k| \le M_k |\mathcal{B}_k|$, this map is well-defined, nonincreasing on $\mathcal{P}_k$, and has preimage multiplicity $\le M_k = \lceil e^{c k} \rceil$.

Every block $u \in \mathcal{B}_k$ ($k \ge k_0$) ends in $0 \ne b - 1$ and contains $r + 1 \ge (1/b + 2\eta)(k - 2) + 1 \ge (1/b + \eta) k$ zeros, because $k - 2 \ge 2/\eta$, $b \ge 2$, and $\eta \le \frac{b - 1}{6 b} < \frac{1}{6}$ give
$$
\left(\frac{1}{b} + 2\eta\right)(k - 2) + 1 - \left(\frac{1}{b} + \eta\right) k
= \eta(k - 2) - 2\eta + \left(1 - \frac{2}{b}\right)
\ge 2 - 2\eta > 0.
$$
At any cutoff $N$ with $S_{J-1} < N \le S_J$ and $K = k_J \ge k_0$, the finitely many blocks with $k < k_0$ contribute $O_{b,c}(1)$ digits, the incomplete final block $J$ drops at most $K = o(N)$ digits (as $N > S_{\mathrm{prev}}(K) \gg_b b^K$), and all other blocks have zero-density $\ge 1/b + \eta$. Hence $\liminf_{N \to \infty} Z_N(C_b^\Phi)/N \ge 1/b + \eta > 1/b$. $\square$

*(Notice how Theorem 2.4 and Theorem 2.5 together establish a sharp dichotomy for uniform max-multiplicity criteria on $\mathcal{P}_k \to \Sigma_b^k$: $M(k) = e^{o(k)}$ always preserves base-$b$ normality when combined with typical-pool coverage, whereas $M(k) = \lceil e^{c k} \rceil$ fails for every $c > 0$ because atypical strings of constant bias $\eta \asymp \sqrt{c}$ occupy a subset of size $b^k e^{-\Theta(c) k}$.)*

---

## 3. Second placement law: logarithm positions and zero-density lower bound for $T_b$

### 3.1 Carry isolation outside left-extended blocks and strictness at $b = 2$

In $T_b = \sum_p B_b(p) b^{-(p + 2 k_b(p) - 1)}$, each prime $p$ places its raw $k_b(p)$-digit block on the fractional-place interval
$$
I(p) := [a(p),\, e(p)] \cap \mathbb{Z}, \qquad a(p) := p + k_b(p), \quad e(p) := p + 2 k_b(p) - 1, \quad |I(p)| = k_b(p).
$$
Define its **left-extended block** (adding one carry-guard site on the left) by
$$
\widetilde{I}(p) := [a(p) - 1,\, e(p)] \cap \mathbb{Z} = \{p + k_b(p) - 1,\, \dots,\, p + 2 k_b(p) - 1\}, \qquad |\widetilde{I}(p)| = k_b(p) + 1.
$$
Because $p_1 < p_2 \implies p_1 + 1 \le p_2$ and $k_b(p_1) \le k_b(p_2)$, the start positions $a(p_1) < a(p_2)$ are **strictly increasing** across all primes.

#### Lemma 3.1 (Carry bound outside left-extended blocks, with strictness at $b = 2$)
*Evidence label: `Paper proof` (carry witnesses and controls checked in Check 4 of [`check_prime_blocks.py`](check_prime_blocks.py), Claim D-7).*

Let $b \ge 2$ be an integer, let $\mathcal{J}$ be a finite or countably infinite index set, and for each $j \in \mathcal{J}$ let $a_j \ge 2$, $k_j \ge 1$, and $0 \le B_j \le b^{k_j} - 1$ be integers such that the start positions $(a_j)_{j \in \mathcal{J}}$ are **pairwise distinct**. Put $e_j := a_j + k_j - 1$ and
$$
x := \sum_{j \in \mathcal{J}} B_j \, b^{-e_j}.
$$
1. The series converges to a real $x \in [0, 1)$, and for every fractional position $i \ge 1$ satisfying
   $$
   i \notin \bigcup_{j \in \mathcal{J}} [a_j - 1,\, e_j],
   $$
   we have
   $$
   0 \le \{b^{i-1} x\} < \frac{1}{b(b - 1)} \le \frac{1}{b} \qquad (\text{with strict inequality } \{b^{i-1} x\} < \tfrac{1}{2} \text{ even at } b = 2),
   $$
   and consequently the $i$-th canonical base-$b$ fractional digit of $x$ is **$d_i(x) = 0$**.
2. **Sharpness in $T_b$:**
   - For $T_2$ ($b = 2$), since $B_2(2) = 0$ and odd primes satisfy $a(p_{m+1}) - a(p_m) \ge 2$, every site $i \notin \bigcup_{p \ge 3} \widetilde{I}(p)$ enjoys the uniform margin $\{2^{i-1} T_2\} < \frac{1}{3} < \frac{1}{2}$.
   - The $1$-place left extension $a(p) - 1$ cannot be omitted in general: in $T_2$, site $i = 21 = a(17) - 1$ lies outside $\bigcup_p I(p)$ ($e(13) = 20 < 21 < 22 = a(17)$) yet $d_{21}(T_2) = 1$; in $T_3$, site $i = 32 = a(29) - 1$ lies outside $\bigcup_p I(p)$ ($e(23) = 28 < 32 < 33 = a(29)$) yet $d_{32}(T_3) = 1$; and in $T_{10}$, site $i = 10011 = a(10007) - 1$ lies outside $\bigcup_p I(p)$ ($e(9973) = 9980 < 10011 < 10012 = a(10007)$) yet $d_{10011}(T_{10}) = 1$.
   - At $b = 2$, the strict block hypothesis $B_j \le 2^{k_j} - 1$ is essential: if unclipped values $B_j = 2^{k_j}$ were allowed at all distinct starts $a \ge i + 2$, their sum $\sum_{a \ge i + 2} 2^{i - a} = 1/2 = 1/b$ would carry into site $i$ and set $d_i = 1$.

*Proof.* For each $j \in \mathcal{J}$, $\frac{B_j}{b^{e_j}} = \frac{B_j}{b^{k_j}} b^{-(a_j - 1)} \le (1 - b^{-k_j}) b^{-(a_j - 1)} < b^{-(a_j - 1)}$. If $\mathcal{J} = \emptyset$, $x = 0$ and all claims are trivial. Otherwise let $a_* := \min_{j \in \mathcal{J}} a_j \ge 2$ and let $j_*$ be the unique index with $a_{j_*} = a_*$. Splitting off $j_*$ and bounding the remaining distinct starts $a_j \ge a_* + 1$ gives
$$
0 \le x \le (1 - b^{-k_{j_*}}) b^{-(a_* - 1)} + \sum_{a = a_* + 1}^{\infty} b^{-(a - 1)}
= b^{-(a_* - 1)}\!\left(\frac{b}{b - 1} - b^{-k_{j_*}}\right)
\le \frac{1}{b - 1} - b^{-(1 + k_{j_*})} < 1
$$
(using $a_* \ge 2$, which at $b = 2$ gives $\frac{1}{2 - 1} - 2^{-(1 + k_{j_*})} = 1 - 2^{-(1 + k_{j_*})} < 1$).

Now fix $i \ge 1$ outside $\bigcup_{j \in \mathcal{J}} [a_j - 1, e_j]$. Every $j \in \mathcal{J}$ satisfies either $e_j \le i - 1$ or $a_j - 1 \ge i + 1$ (that is, $a_j \ge i + 2$). Only finitely many $j$ can satisfy $e_j \le i - 1$ (since $a_j \le e_j \le i - 1$ and the $a_j$ are distinct integers $\ge 2$). Multiply $x$ by $b^{i-1}$:
$$
b^{i-1} x = M_i + \eta_i, \qquad
M_i := \sum_{j \,:\, e_j \le i - 1} B_j \, b^{(i - 1) - e_j} \in \mathbb{Z}, \qquad
\eta_i := \sum_{j \,:\, a_j \ge i + 2} \frac{B_j}{b^{k_j}} \, b^{i - a_j} \ge 0.
$$
If $\{j \in \mathcal{J} : a_j \ge i + 2\}$ is empty, then $\eta_i = 0 < \frac{1}{b(b - 1)} \le \frac{1}{b}$. Otherwise let $a_1 := \min\{a_j : a_j \ge i + 2\} \ge i + 2$ with corresponding index $j_1$. Retaining $B_{j_1}/b^{k_{j_1}} \le 1 - b^{-k_{j_1}}$ on $j_1$ and bounding all remaining distinct starts $a_j \ge a_1 + 1$ by $b^{i - a}$ gives
$$
0 \le \eta_i \le (1 - b^{-k_{j_1}}) b^{i - a_1} + \sum_{a = a_1 + 1}^{\infty} b^{i - a}
= b^{i - a_1}\!\left(\frac{b}{b - 1} - b^{-k_{j_1}}\right)
\le \frac{1}{b(b - 1)} - b^{-(a_1 - i + k_{j_1})}
< \frac{1}{b(b - 1)} \le \frac{1}{b},
$$
where the final inequality $\frac{1}{b(b - 1)} \le \frac{1}{b}$ is strict for $b \ge 3$ and an equality $\frac{1}{2 \cdot 1} = \frac{1}{2}$ at $b = 2$, so subtracting $b^{-(a_1 - i + k_{j_1})} > 0$ preserves **strict inequality $\eta_i < 1/b$ for every $b \ge 2$**. Since $0 \le \eta_i < 1/b < 1$ and $M_i \in \mathbb{Z}$, we have $\{b^{i-1} x\} = \eta_i \in [0, 1/b)$, whence $d_i(x) = \lfloor b \{b^{i-1} x\} \rfloor = 0$.

For $T_2$, the $p = 2$ term has $B_2(2) = 0$ and may be omitted from $\mathcal{J}$, while consecutive odd primes $3 \le p < p'$ satisfy $a(p') - a(p) = (p' - p) + (k_2(p') - k_2(p)) \ge 2$, so for $i \notin \bigcup_{p \ge 3} \widetilde{I}(p)$ we have $\eta_i < \sum_{m \ge 0} 2^{-(2 + 2m)} = 1/3 < 1/2$. The three explicit carry witnesses in $T_2, T_3, T_{10}$ and the $b = 2$ negative control are verified by exact rational arithmetic in Check 4 of [`check_prime_blocks.py`](check_prime_blocks.py). $\square$

---

### 3.2 Occupied union versus multiplicity length, arbitrary-prefix end effects, and PNT asymptotic

For each prefix $N \ge 1$, distinguish the **occupied site sets** inside $\{1, \dots, N\}$ from the **lengths counted with multiplicity**:
$$
\begin{aligned}
U_N(b) &:= \bigcup_{p} \bigl(I(p) \cap \{1, \dots, N\}\bigr), &
\widetilde{U}_N(b) &:= \bigcup_{p} \bigl(\widetilde{I}(p) \cap \{1, \dots, N\}\bigr), \\
M_N^{\mathrm{clip}}(b) &:= \sum_{p} \#\bigl(I(p) \cap \{1, \dots, N\}\bigr), &
\widetilde{M}_N^{\mathrm{clip}}(b) &:= \sum_{p} \#\bigl(\widetilde{I}(p) \cap \{1, \dots, N\}\bigr), \qquad
M_N(b) := \sum_{p \le N} k_b(p).
\end{aligned}
$$
Whenever blocks overlap (for instance at twin primes $p, p+2$ once $k_b(p) \ge 3$, such as $p = 101, 103$ sharing place $106$ in base $10$, or in base $2$ where $M_{1000}(2) = 1457 > 1000$ forces heavy overlap and $|U_{1000}(2)| = 906$), $|U_N(b)| < M_N^{\mathrm{clip}}(b)$ strictly.

#### Lemma 3.2 (Exact finite union-versus-multiplicity and end-effect inequalities)
*Evidence label: `Paper proof` (verified at $N = 1000$ across $b \in \{2,3,4,10\}$ in Check 5 of [`check_prime_blocks.py`](check_prime_blocks.py)).*

For every integer base $b \ge 2$ and every integer prefix $N \ge 1$:
1. **Zero count from extended union:** $Z_N(T_b) \ge N - |\widetilde{U}_N(b)|$, and
   $$
   |U_N(b)| \le M_N^{\mathrm{clip}}(b) \le M_N(b), \qquad
   |\widetilde{U}_N(b)| \le \widetilde{M}_N^{\mathrm{clip}}(b) \le M_N(b) + \pi(N).
   $$
2. **Boundary / end-effect bounds at arbitrary prefixes:** No prime $p > N$ intersects $\{1, \dots, N\}$ even after left-extension, and the right-boundary clipping shortfall satisfies
   $$
   0 \le M_N(b) - M_N^{\mathrm{clip}}(b) \le \bigl(2 k_b(N) - 1\bigr) k_b(N), \qquad
   0 \le \bigl(M_N(b) + \pi(N)\bigr) - \widetilde{M}_N^{\mathrm{clip}}(b) \le \bigl(2 k_b(N) - 1\bigr)\bigl(k_b(N) + 1\bigr).
   $$
3. **Comparison with Chebyshev's $\vartheta(N) := \sum_{p \le N} \log p$:**
   $$
   \frac{\vartheta(N)}{\log b} < M_N(b) \le \frac{\vartheta(N)}{\log b} + \pi(N), \qquad\text{whence}\qquad
   |\widetilde{U}_N(b)| \le \frac{\vartheta(N)}{\log b} + 2 \pi(N).
   $$

*Proof.*
(1) Every $i \in \{1, \dots, N\} \setminus \widetilde{U}_N(b)$ satisfies $i \notin \bigcup_p \widetilde{I}(p)$, so $d_i(T_b) = 0$ by Lemma 3.1(1), proving $Z_N(T_b) \ge N - |\widetilde{U}_N(b)|$. Union subadditivity gives $|U_N(b)| \le M_N^{\mathrm{clip}}(b)$ and $|\widetilde{U}_N(b)| \le \widetilde{M}_N^{\mathrm{clip}}(b)$.

(2) If $\widetilde{I}(p) \cap \{1, \dots, N\} \ne \emptyset$, then $p + k_b(p) - 1 = a(p) - 1 \le N$; since $k_b(p) \ge 1$, this forces $p \le N$. Thus only primes $p \le N$ contribute to $M_N^{\mathrm{clip}}(b)$ and $\widetilde{M}_N^{\mathrm{clip}}(b)$, and for each $p \le N$, $|I(p) \cap \{1, \dots, N\}| \le k_b(p)$ and $|\widetilde{I}(p) \cap \{1, \dots, N\}| \le k_b(p) + 1$, giving $M_N^{\mathrm{clip}}(b) \le M_N(b)$ and $\widetilde{M}_N^{\mathrm{clip}}(b) \le M_N(b) + \pi(N)$. Conversely, a prime $p \le N$ fails to have $\widetilde{I}(p) \subseteq \{1, \dots, N\}$ only if $e(p) = p + 2 k_b(p) - 1 > N$; since $k_b(p) \le k_b(N)$ for $p \le N$, this requires $N - 2 k_b(N) + 2 \le p \le N$. There are at most $2 k_b(N) - 1$ integers (hence at most $2 k_b(N) - 1$ primes) in that window, each of length $\le k_b(N)$ (extended length $\le k_b(N) + 1$), giving both clipping bounds.

(3) For every prime $p$, $b^{k_b(p) - 1} \le p < b^{k_b(p)}$ takes natural logarithms to $\frac{\log p}{\log b} < k_b(p) \le \frac{\log p}{\log b} + 1$. Summing over $p \le N$ gives $\frac{\vartheta(N)}{\log b} < M_N(b) \le \frac{\vartheta(N)}{\log b} + \pi(N)$, and adding $\pi(N)$ gives $|\widetilde{U}_N(b)| \le \frac{\vartheta(N)}{\log b} + 2\pi(N)$. $\square$

#### Theorem 3.3 (Second placement law: asymptotic lower limit of the zero frequency of $T_b$)
*Evidence label: `Paper proof` (resting on the Prime Number Theorem as classical `External input`).*

For every integer base $b \ge 2$, let $Z_N(T_b) := \#\{1 \le i \le N : d_i(T_b) = 0\}$ count zeros among the first $N$ canonical base-$b$ fractional digits of $T_b$. Then, with natural logarithm $\log$,
$$
\liminf_{N \to \infty} \frac{Z_N(T_b)}{N} \ge \max\!\left(0,\, 1 - \frac{1}{\log b}\right).
$$

*Proof.* By Lemma 3.2(1) and (3), for every $N \ge 1$,
$$
\frac{Z_N(T_b)}{N} \ge \max\!\left(0,\, 1 - \frac{\vartheta(N)}{N \log b} - \frac{2 \pi(N)}{N}\right).
$$
By the Prime Number Theorem (Hadamard 1896; de la Vallée Poussin 1896; Montgomery & Vaughan 2007, Theorem 6.9, p. 179), $\vartheta(N)/N \to 1$ and $\pi(N)/N \to 0$ as $N \to \infty$. Taking $\liminf_{N \to \infty}$ yields the theorem. *(With the unconditional error term $\vartheta(N) = N + O(N e^{-c\sqrt{\log N}})$ and $\pi(N) = O(N/\log N)$, the finite-prefix rate is $Z_N(T_b)/N \ge 1 - \frac{1}{\log b} - O_b(1/\log N)$.)* $\square$

---

## 4. Base-by-base threshold analysis and secondary varying-length family

### 4.1 Exact classification of integer bases settled by Theorem 3.3 alone

Simple normality of $T_b$ in base $b$ requires $\lim_{N \to \infty} Z_N(T_b)/N = 1/b$. Testing the $b$-adic digit-$0$ interval $[0, 1/b)$ in the definition of extreme interval discrepancy $D_N(T_b; b) = \sup_{0 \le u < v \le 1} \bigl|\frac{1}{N}\#\{0 \le n < N : \{b^n T_b\} \in [u, v)\} - (v - u)\bigr|$ gives $D_N(T_b; b) \ge Z_N(T_b)/N - 1/b$. Thus Theorem 3.3 **alone** settles simple nonnormality (and $D^-(T_b; b) > 0$) if and only if $1 - \frac{1}{\log b} > \frac{1}{b}$.

#### Corollary 3.4 (Exact base threshold: $b \ge 4$ settled, $b = 3$ partially constrained, $b = 2$ vacuous)
*Evidence label: `Paper proof` (rational enclosures of $\log 2, \log 3, \log 4, \log 10$ certified by exact `Fraction` series in Check 5 of [`check_prime_blocks.py`](check_prime_blocks.py)).*

1. **All integer bases $b \ge 4$ (settled simply nonnormal, including decimal $b = 10$):** For every integer $b \ge 4$,
   $$
   \liminf_{N \to \infty} \frac{Z_N(T_b)}{N} \ge 1 - \frac{1}{\log b} > \frac{1}{b}, \qquad
   D^-(T_b; b) := \liminf_{N \to \infty} D_N(T_b; b) \ge 1 - \frac{1}{\log b} - \frac{1}{b} > 0.
   $$
   In particular, $T_b$ is **simply nonnormal** (and hence **not normal**) in base $b$ for every $b \ge 4$:
   - *Quaternary ($b = 4$, minimal settled base):* $\frac{278652479}{10^9} < 1 - \frac{1}{\log 4} < \frac{278652480}{10^9}$, strictly exceeding $\frac{1}{4} = 0.25$ with $D^-(T_4; 4) > \frac{28652479}{10^9}$. *(Elementary proof without series truncation: $e = \sum_{m \ge 0} \frac{1}{m!} < 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120}\cdot\frac{6}{5} = \frac{2719}{1000} < \frac{11}{4}$, so $e^4 < (11/4)^4 = \frac{14641}{256} < 64 = 4^3$, whence $\log 4 > \frac{4}{3}$ and $1 - \frac{1}{\log 4} > \frac{1}{4}$.)*
   - *Decimal ($b = 10$):*
     $$
     \frac{565705518}{10^9} < 1 - \frac{1}{\log 10} < \frac{565705519}{10^9} \qquad (\approx 56.5705518\% > 10\% = \tfrac{1}{10}),
     $$
     so $T_{10}$ is simply nonnormal in base $10$ with $D^-(T_{10}; 10) \ge \frac{9}{10} - \frac{1}{\log 10} > \frac{465705518}{10^9}$. *(Note that membership $T_b \in K_b$, which requires $D_N \to 1$, and disjunctivity of $T_b$ are **not** settled by Theorem 3.3 alone.)*
2. **Ternary ($b = 3$, positive zero density proved, simple normality `Open`):** Since $e < \frac{11}{4} < 3$ while $e^3 > (27/10)^3 = \frac{19683}{1000} > 9 = 3^2$, we have $1 < \log 3 < \frac{3}{2}$, and more precisely
   $$
   0 < \frac{89760773}{10^9} < 1 - \frac{1}{\log 3} < \frac{89760774}{10^9} < \frac{1}{3}.
   $$
   Theorem 3.3 proves unconditionally that digit $0$ has **strictly positive lower density $\ge 1 - 1/\log 3 > 0.08976$** in $T_3$ (in particular, digit $0$ recurs infinitely often in $T_3$), but because $1 - 1/\log 3 < 1/3$, the bound alone **cannot distinguish** whether $T_3$ is simply normal, normal, or nonnormal in base $3$.
3. **Binary ($b = 2$, bound vacuous, `Open`):** Since $\frac{693147180}{10^9} < \log 2 < \frac{693147181}{10^9} < 1$, we have $1 - \frac{1}{\log 2} < 0$ and $\max(0, 1 - 1/\log 2) = 0 < 1/2$. Theorem 3.3 settles **no** distributional property of $T_2$.

*Proof of (1) for all $b \ge 4$.* On $[4, \infty)$, $b \mapsto 1 - \frac{1}{\log b}$ is strictly increasing while $b \mapsto \frac{1}{b}$ is strictly decreasing, so $1 - \frac{1}{\log b} - \frac{1}{b} \ge 1 - \frac{1}{\log 4} - \frac{1}{4} > 0$ for all $b \ge 4$. $\square$

**Diagnostic finite-prefix measurements ($N = 1000$, Check 5 of [`check_prime_blocks.py`](check_prime_blocks.py)):**

| Base $b$ | $M_{1000}(b)$ | $M_{1000}^{\mathrm{clip}}(b)$ | $|U_{1000}(b)|$ | $|\widetilde{U}_{1000}(b)|$ | Guaranteed zeros $1000 - |\widetilde{U}_{1000}(b)|$ | Actual $Z_{1000}(T_b)$ | $Z_{1000}(T_b)/1000$ vs. $1/b$ | Asymptotic status from Theorem 3.3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2$ | $1457$ | $1435$ | $906$ | $937$ | $63$ | $534$ | $534/1000$ vs. $1/2$ | **Inconclusive (`Open`)** |
| $3$ | $958$ | $947$ | $758$ | $825$ | $175$ | $473$ | $473/1000$ vs. $1/3$ | $\liminf Z_N/N > 0.08976$; simple normality **Inconclusive (`Open`)** |
| $4$ | $760$ | $755$ | $652$ | $749$ | $251$ | $498$ | $498/1000$ vs. $1/4$ | **Proved simply nonnormal** |
| $10$ | $475$ | $473$ | $446$ | $580$ | $420$ | $585$ | $585/1000$ vs. $1/10$ | **Proved simply nonnormal** |

*(Warning on finite prefixes: At $N = 1000$ in binary and ternary, overlaps leave $63$ and $175$ uncovered sites and $Z_{1000}/1000$ happens to sit above $1/b$ because both uncovered gaps and internal block zeros contribute. Per [Rule 1](../../../docs/research-objectives.md#evidence-labels), these finite prefix figures are recorded strictly as finite measurements and provide **no** evidence for or against asymptotic normality of $T_2$ or $T_3$.)*

---

### 4.2 Secondary analysis: varying retained length $\ell_\alpha(p) = \lfloor \alpha \log_b p \rfloor$ and why nominal coverage $1$ is not a normality transition

For fixed $\alpha > 0$, retain $\ell_\alpha(p) := \lfloor \alpha \log_b p \rfloor$ fractional places of $\{b^{k_b(p) - 1}/p\}$, setting $B_{b,\alpha}(p) := \bigl\lfloor b^{\ell_\alpha(p)} \{b^{k_b(p)-1}/p\} \bigr\rfloor \in \{0, \dots, b^{\ell_\alpha(p)} - 1\}$ on $I_\alpha(p) := [a(p),\, a(p) + \ell_\alpha(p) - 1]$ whenever $\ell_\alpha(p) \ge 1$, and put
$$
T_{b, \alpha} := \sum_{p \,:\, \ell_\alpha(p) \ge 1} B_{b, \alpha}(p) \, b^{-(p + k_b(p) + \ell_\alpha(p) - 1)}.
$$

#### Proposition 4.1 (Nominal mass $\alpha / \log b$ and shortened-block nonnormality in binary and ternary)
*Evidence label: `Paper proof` (resting on the Prime Number Theorem).*

For every integer base $b \ge 2$ and real $\alpha > 0$:
1. The multiplicity sum $M_N(b, \alpha) := \sum_{p \le N} \ell_\alpha(p)$ satisfies $M_N(b, \alpha)/N \to \frac{\alpha}{\log b}$ as $N \to \infty$, and Lemma 3.1 applies unchanged to $\widetilde{I}_\alpha(p) := [a(p) - 1,\, a(p) + \ell_\alpha(p) - 1]$, yielding
   $$
   \liminf_{N \to \infty} \frac{Z_N(T_{b, \alpha})}{N} \ge \max\!\left(0,\, 1 - \frac{\alpha}{\log b}\right).
   $$
2. Consequently, $T_{b, \alpha}$ is **simply nonnormal in base $b$** whenever $0 < \alpha < \frac{b - 1}{b} \log b$ (in particular, in **binary $b = 2$** for all $0 < \alpha < \frac{1}{2} \log 2 \approx 0.34657$, and in **ternary $b = 3$** for all $0 < \alpha < \frac{2}{3} \log 3 \approx 0.73241$), and retains a strictly positive lower density of uncovered zeros for all $0 < \alpha < \log b$ (needed for the binary Phase 79 tail-restoration regime).

*Proof.* Summing $\frac{\alpha \log p}{\log b} - 1 < \ell_\alpha(p) \le \frac{\alpha \log p}{\log b}$ over $p \le N$ gives $\frac{\alpha}{\log b} \vartheta(N) - \pi(N) < M_N(b, \alpha) \le \frac{\alpha}{\log b} \vartheta(N)$. Since $a(p) = p + k_b(p)$ remains strictly increasing and $0 \le B_{b,\alpha}(p) \le b^{\ell_\alpha(p)} - 1$, Lemma 3.1(1) and the clipping bound of Lemma 3.2(2) (with window width $k_b(N) + \ell_\alpha(N) = O_\alpha(\log_b N)$) give $Z_N(T_{b,\alpha}) \ge N - M_N(b, \alpha) - \pi(N)$, and PNT gives (1) and (2). $\square$

**Why nominal coverage $\frac{\alpha}{\log b} = 1$ ($\alpha = \log b$, equivalently $b = e^\alpha$) is NOT a normality transition:**

1. **Simple nonnormality ends strictly earlier than nominal mass $1$ in the multiplicity bound:** Even ignoring overlaps, $1 - \frac{\alpha}{\log b} = \frac{1}{b}$ occurs at $\alpha = \frac{b - 1}{b} \log b < \log b$, not at $\alpha = \log b$.
2. **True union coverage stays strictly below $1$ at and slightly past $\alpha = \log b$ because of short prime gaps (Proposition 4.2 below):**

#### Proposition 4.2 (Overlap deflation at nominal coverage $1$)
*Evidence label: `Paper proof` (resting on PNT and Goldston–Pintz–Yıldırım 2011 as separate `External input`).*

Fix any integer base $b \ge 2$ and set $\alpha = \log b$ (so nominal multiplicity coverage is $\lim_{N \to \infty} M_N(b, \log b)/N = 1$). There exists an absolute constant $c_* > 0$ such that the extended occupied union $\widetilde{U}_N(b, \log b)$ satisfies
$$
\limsup_{N \to \infty} \frac{|\widetilde{U}_N(b, \log b)|}{N} \le 1 - c_* < 1, \qquad\text{and hence}\qquad
\liminf_{N \to \infty} \frac{Z_N(T_{b, \log b})}{N} \ge c_* > 0
$$
(and likewise $\liminf_{N \to \infty} Z_N(T_{b, \alpha})/N > 0$ for every $\alpha \in (\log b,\, (1 + c_*/2)\log b)$).

*Proof.* By induction on $m$, any finite family of sets $J_1, \dots, J_m$ satisfies $|\bigcup_{r=1}^m J_r| \le \sum_{r=1}^m |J_r| - \sum_{r=1}^{m-1} |J_r \cap J_{r+1}|$. Apply this to $J_r = \widetilde{I}_{\log b}(p_r) \cap \{1, \dots, N\}$ for $p_r \le N$ with $\ell_{\log b}(p_r) = \lfloor \log p_r \rfloor \ge 1$. By Theorem 1 of D. A. Goldston, J. Pintz, and C. Y. Yıldırım, *Positive proportion of small gaps between consecutive primes*, `arXiv:1103.3986v1` (2011), Publ. Math. Debrecen **79** (2011), 433–444 ([arXiv](https://arxiv.org/abs/1103.3986)) applied at $\eta = 1/2$, there exist $c_1 \in (0, 1)$ and $X_0 > 0$ such that $\#\{p_r \le N : p_{r+1} - p_r \le \frac{1}{2} \log p_r\} \ge c_1 \pi(N)$ for all $N \ge X_0$. By PNT, at most $\pi(\frac{c_1}{4} N) + 3 \log N < \frac{c_1}{2} \pi(N)$ of these primes satisfy $p_r \le \frac{c_1}{4} N$ or $p_r > N - 3 \log N$ or $k_b(p_{r+1}) > k_b(p_r)$ (there are at most $\log_b N + 1$ length-class transitions $\le N$). Every remaining selected prime $p_r \in (\frac{c_1}{4} N,\, N - 3 \log N]$ has $\widetilde{I}_{\log b}(p_r), \widetilde{I}_{\log b}(p_{r+1}) \subseteq \{1, \dots, N\}$, $a(p_{r+1}) - a(p_r) = p_{r+1} - p_r \le \frac{1}{2} \log N$, and $\ell_{\log b}(p_r) \ge \log(c_1 N / 4) - 1 = \log N - O_{c_1}(1)$, so $|\widetilde{I}_{\log b}(p_r) \cap \widetilde{I}_{\log b}(p_{r+1})| \ge \frac{1}{2} \log N - O_{c_1}(1) \ge \frac{1}{3} \log N$ for large $N$. Subtracting these $\ge \frac{c_1}{2} \pi(N) \sim \frac{c_1}{2} \frac{N}{\log N}$ overlaps from $M_N(b, \log b) + \pi(N) = N + o(N)$ yields $|\widetilde{U}_N(b, \log b)| \le (1 - c_1/6 + o(1)) N$, so $c_* := c_1 / 7 > 0$ works. $\square$

3. **Breakdown of the bounded-multiplicity concatenation bound for longer blocks ($\alpha > 1$):** Even for consecutive concatenation $C_{b, \alpha}^{\mathrm{rec}}$ of $\ell_\alpha(p)$-digit blocks, on $t \in (b^{k-1}, b^k)$ the map $t \mapsto \lfloor b^{k - 1 + \ell}/t \rfloor$ ($\ell = \lfloor \alpha k \rfloor$) has derivative magnitude $> b^{\ell - k - 1}$.
   - When $0 < \alpha \le 1$, each block has at most $b^{k - \ell + 1}$ preimages, and multiplying by Lemma 2.2 gives $\le 2 L b^{L+1} b^{k - c \ell} = o(|\mathcal{P}_k|)$, so consecutive concatenation remains $b$-normal for every $0 < \alpha \le 1$.
   - When $\alpha > 1$, although the map becomes injective for $\ell \ge k + 1$, the atypical set $\mathcal{A}_b(\ell; \varepsilon, L)$ has size $\ge b^{(1 - O(\varepsilon^2))\ell} \approx b^{\alpha(1 - O(\varepsilon^2)) k}$, which **exceeds $|\mathcal{P}_k| < b^k$** once $\varepsilon$ is small enough that $\alpha(1 - O(\varepsilon^2)) > 1$. Thus for $\alpha > 1$ the pure pigeonhole / multiplicity counting method no longer suffices even before moving the blocks.

---

## 5. Isolation of the discarded-tail remainder $R_b = P_b - T_b$ for Phase 79

Define the prime subseries of $\log\!\bigl(\frac{b}{b - 1}\bigr) = \sum_{n \ge 1} \frac{1}{n b^n}$ and its discarded-tail remainder by
$$
P_b := \sum_{p} \frac{1}{p b^p}, \qquad R_b := P_b - T_b.
$$

### Proposition 5.1 (Exact decomposition of $R_b$ and prime-base exceptional term)
*Evidence label: `Paper proof` (partial sums and prime-base control checked in Check 3 of [`check_prime_blocks.py`](check_prime_blocks.py), Claim D-7).*

For every integer base $b \ge 2$, both $P_b$ and $T_b$ converge absolutely, and
$$
R_b = P_b - T_b
= \mathbf{1}_{b\text{ prime}} \cdot b^{-(b + 1)} + \sum_{p \nmid b} \frac{b^{2 k_b(p) - 1} \bmod p}{p \, b^{p + 2 k_b(p) - 1}}.
$$
Specifically:
1. **Composite bases ($b$ composite, e.g. $b = 10$):** $\mathbf{1}_{b\text{ prime}} = 0$, every prime $p \mid b$ (such as $p = 2, 5$ in base $10$) contributes identically $0$ to $R_b$, and every prime $p \nmid b$ contributes a strictly positive tail
   $$
   r_b(p) := \frac{b^{2 k_b(p) - 1} \bmod p}{p \, b^{e(p)}} \in \left[\frac{1}{p} b^{-e(p)},\, \left(1 - \frac{1}{p}\right) b^{-e(p)}\right] \subset \bigl(0,\, b^{-e(p)}\bigr)
   $$
   starting strictly to the right of block $I(p) = [a(p), e(p)]$ (at fractional place $e(p) + 1 = p + 2 k_b(p)$).
2. **Prime bases ($b$ prime, e.g. $b = 2, 3$):** In addition to the sub-block tails $\sum_{p \ne b} r_b(p)$, $R_b$ carries the **exact rational exceptional term $b^{-(b + 1)}$** ($1/8$ at binary place $3$ when $b = 2$; $1/81$ at ternary place $4$ when $b = 3$) arising because $p = b$ ($k = 2$) has $\frac{1}{b \cdot b^b} = b^{-(b + 1)}$ whereas $B_b(b) = b^2 \bmod b^2 = 0$.
3. **Phase 79 orbit-coupling bound on uncovered interiors:** At any position $i \ge b + 2$ lying inside an uncovered gap of $\bigcup_p \widetilde{I}(p)$ at distance $m \ge 1$ to the left of the next extended block start (so every prime with $a(p) \ge i + 2$ satisfies $a(p) \ge i + m + 1$), scaling $P_b = T_b + R_b$ by $b^{i - 1}$ removes **all** earlier finite blocks $e(p) \le i - 1$ of $T_b$ (and the prime-base exceptional term $b^{-(b+1)}$ once $i \ge b + 2$) modulo $1$, giving the exact circular/torus proximity
   $$
   0 \le b^{i-1} P_b - b^{i-1} R_b - M_i' = \sum_{p \,:\, a(p) \ge i + m + 1} \frac{B_b(p)}{b^{k_b(p)}} \, b^{i - a(p)} < \frac{b^{-m}}{b - 1}
   $$
   for an exact integer $M_i' \in \mathbb{Z}$. Thus on uncovered gap interiors with margin $m \to \infty$, the orbits $\{b^{i-1} P_b\}$ and $\{b^{i-1} R_b\}$ approach one another exponentially fast in $m$, which is the exact algebraic handoff required by [Phase 79 (`Restore the tails`)](../../../docs/prime-representations.md#restore-the-tails).

*Proof.* For each prime $p$ with $k = k_b(p)$, $\frac{1}{p b^p} = b^{-e(p)} \frac{b^{2k - 1}}{p}$. If $p \ne b$, Lemma 1.1(2) gives $B_b(p) = \lfloor b^{2k-1}/p \rfloor$, so $\frac{1}{p b^p} - B_b(p) b^{-e(p)} = b^{-e(p)} \{b^{2k-1}/p\}$, which vanishes when $p \mid b$ and equals $r_b(p)$ when $p \nmid b$. If $b$ is prime and $p = b$ ($k = 2$, $e(b) = b + 3$), $B_b(b) = 0$ while $\frac{1}{b \cdot b^b} = b^{-(b+1)}$. Summing over all $p$ gives the decomposition of $R_b$. For (3), at $i \ge b + 2$ outside $\bigcup_p \widetilde{I}(p)$ with next start $\ge i + m + 1$, $b^{i-1} b^{-(b+1)} = b^{i - b - 2} \in \mathbb{Z}$ when $b$ is prime, all $e(p) \le i - 1$ terms of $b^{i-1} T_b$ are integers, and the remaining distinct starts $a(p) \ge i + m + 1$ sum to $< \sum_{a \ge i + m + 1} b^{i - a} = \frac{b^{-m}}{b - 1}$. $\square$

---

## 6. Lean-ready finite lemma signatures for Wave 3 and replay record

### 6.1 Lean 4 target declarations (`NormalityChecker/Phase78PrimeBlocks.lean`)

All six finite lemmas below are self-contained over `ℕ` and `ℚ` (zero analytic axioms or external premises) and isolate the combinatorial and arithmetic cores of Claims D-1, D-2, D-4, D-5, and D-6 for Wave 3 formalization:

```lean
import Mathlib

namespace NormalityChecker.Phase78PrimeBlocks

/-- Base-`b` digit length `k_b(n) = 1 + Nat.log b n` for `n ≥ 1`, `b ≥ 2`. -/
def baseLen (b n : ℕ) : ℕ := Nat.log b n + 1

/-- Raw reciprocal block `B_b(n) = ⌊b^(2k-1) / n⌋ mod b^k` with `k = baseLen b n`. -/
def blockVal (b n : ℕ) : ℕ :=
  let k := baseLen b n
  (b ^ (2 * k - 1) / n) % (b ^ k)

/-- 1. Base-power dichotomy (Lemma 1.1(2)): on `[b^(k-1), b^k)`, `blockVal b n = 0` iff `n = b^(k-1)`,
    and for `b^(k-1) < n < b^k` we have `b^(k-1) ≤ blockVal b n`. -/
theorem blockVal_dichotomy {b k n : ℕ} (hb : 2 ≤ b) (hk : 1 ≤ k)
    (hlo : b ^ (k - 1) ≤ n) (hhi : n < b ^ k) :
    (n = b ^ (k - 1) ∧ blockVal b n = 0) ∨
    (b ^ (k - 1) < n ∧ b ^ (k - 1) ≤ blockVal b n ∧ blockVal b n < b ^ k) := by
  sorry

/-- 2. Exclusion of `(b - 1)^k` for `k ≥ 2` (Lemma 1.1(3)). -/
theorem blockVal_le_pow_sub_two {b k n : ℕ} (hb : 2 ≤ b) (hk : 2 ≤ k)
    (hlo : b ^ (k - 1) ≤ n) (hhi : n < b ^ k) :
    blockVal b n ≤ b ^ k - 2 := by
  sorry

/-- 3. Sharp finite preimage multiplicity bound `≤ b` within each length class (Lemma 2.1). -/
theorem card_blockVal_preimage_le_base (b k y : ℕ) (hb : 2 ≤ b) (hk : 1 ≤ k) :
    ((Finset.Ico (b ^ (k - 1)) (b ^ k)).filter (fun n => blockVal b n = y)).card ≤ b := by
  sorry

/-- 4. Arbitrary-prefix word-count error bound with crossing starts and partial final block (Lemma 2.3). -/
theorem prefix_word_count_sub_internal_le {α : Type*} [DecidableEq α]
    (blocks : List (List α)) (hne : ∀ u ∈ blocks, u ≠ [])
    (w : List α) (hw : w ≠ []) (N J : ℕ)
    (hJ : J < blocks.length)
    (hS_lo : ((blocks.take J).map List.length).sum < N)
    (hS_hi : N ≤ ((blocks.take (J + 1)).map List.length).sum) :
    let stream := blocks.flatten
    let orbitHits := ((Finset.range N).filter (fun s => (stream.drop s).take w.length = w)).card
    let internalHits := ((blocks.take J).map (fun u =>
      ((Finset.range (u.length + 1 - w.length)).filter
        (fun s => (u.drop s).take w.length = w)).card)).sum
    internalHits ≤ orbitHits ∧
      orbitHits - internalHits ≤ J * (w.length - 1) + (blocks.get ⟨J, hJ⟩).length := by
  sorry

/-- 5. Finite shifted-sum carry isolation outside left-extended blocks, strict at `b = 2` (Lemma 3.1). -/
theorem finite_shifted_carry_lt_inv_base {b i : ℕ} (hb : 2 ≤ b) (hi : 1 ≤ i)
    (S : Finset ℕ) (a k B : ℕ → ℕ)
    (ha_pos : ∀ j ∈ S, 2 ≤ a j)
    (ha_inj : Set.InjOn a S)
    (hk : ∀ j ∈ S, 1 ≤ k j)
    (hB : ∀ j ∈ S, B j ≤ b ^ (k j) - 1)
    (hgap : ∀ j ∈ S, a j + k j - 1 ≤ i - 1 ∨ i + 2 ≤ a j) :
    ∃ M : ℕ, ∃ η : ℚ,
      (b : ℚ) ^ (i - 1) * (∑ j ∈ S, (B j : ℚ) / (b : ℚ) ^ (a j + k j - 1)) = (M : ℚ) + η ∧
      0 ≤ η ∧ η < 1 / (b : ℚ) := by
  sorry

/-- 6. Finite partial-sum discarded-tail identity with prime-base exceptional term (Proposition 5.1). -/
theorem discarded_tail_partial_sum_eq (b : ℕ) (hb : 2 ≤ b) (P : Finset ℕ)
    (hP : ∀ p ∈ P, Nat.Prime p) :
    (∑ p ∈ P, (1 : ℚ) / ((p : ℚ) * (b : ℚ) ^ p)) -
      (∑ p ∈ P, (blockVal b p : ℚ) / (b : ℚ) ^ (p + 2 * baseLen b p - 1)) =
    (if Nat.Prime b ∧ b ∈ P then (1 : ℚ) / (b : ℚ) ^ (b + 1) else 0) +
      ∑ p ∈ P.filter (fun p => ¬ (p ∣ b)),
        (((b ^ (2 * baseLen b p - 1)) % p : ℕ) : ℚ) /
          ((p : ℚ) * (b : ℚ) ^ (p + 2 * baseLen b p - 1)) := by
  sorry

end NormalityChecker.Phase78PrimeBlocks
```

---

### 6.2 Replay commands and exact outcomes

From the repository root:

```sh
python3 -I -B -S notes/phase78/Primes/check_prime_blocks.py
python3 -I -B -S -O notes/phase78/Primes/check_prime_blocks.py
```

Both commands exit with status `0` and produce output matching [`expected_output.txt`](expected_output.txt) byte for byte (`4699` bytes, LF line endings):

- **Check 1:** Verifies 3-way equivalence of $B_b(n)$, the base-power leading-zero dichotomy, and $B_b(n) \le b^k - 2$ ($k \ge 2$) across $b \in \{2,3,4,5,6,10,12\}$ and $1 \le n \le 500$; verifies $p = b \mapsto \text{``00''}$ for $b \in \{2,3,5,7,11,13\}$; verifies composite-base terminating primes ($b = 10$: $2 \mapsto \text{``5''}, 5 \mapsto \text{``2''}$) and decimal placements $11 \mapsto \text{``90''}$ ($5$–$6$ vs. $13$–$14$), $13 \mapsto \text{``76''}$ ($7$–$8$ vs. $15$–$16$), $17 \mapsto \text{``58''}$ ($9$–$10$ vs. $19$–$20$).
- **Check 2:** Verifies $\max_y \#B_b^{-1}(y) \le b$ and binary prime injectivity ($b = 2$, $k \le 14$), exhibits sharp integer preimage witnesses ($b = 2, k = 4$: $\{13, 14\} \mapsto \text{``1001''}$; $b = 3, k = 4$: $\{73, 74, 75\} \mapsto \text{``1002''}$; $b = 10, k = 3$: $\{971, \dots, 980\} \mapsto \text{``102''}$) and decimal prime-triplet collision $\{8231, 8233, 8237\} \mapsto \text{``1214''}$, and exhaustively checks Lemma 2.3 for $1 \le N \le 180$.
- **Check 3:** Verifies Proposition 5.1 in exact `Fraction` arithmetic for $p \le 80$, $b \in \{2,3,4,5,6,10\}$, together with the negative control omitting $\mathbf{1}_{b\text{ prime}} b^{-(b+1)}$.
- **Check 4:** Certifies exact carry-into-unplaced-site witnesses $d_{21}(T_2) = 1$, $d_{32}(T_3) = 1$, and $d_{10011}(T_{10}) = 1$, the deliberate-collision toy pairs (`3x'90'`, `3x'95'`), the $b = 2$ unclipped-block negative control, and the exact finite binomial–KL inequality (2.1) behind Theorem 2.5.
- **Check 5:** Certifies nine-digit exact rational brackets for $\log 2$, $1 - 1/\log 3$, $1 - 1/\log 4$, and $1 - 1/\log 10$ without floating-point arithmetic, and records the $N = 1000$ union-versus-multiplicity finite measurements.

---

## References

- A. S. Besicovitch, *The asymptotic distribution of the numerals in the decimal representation of the squares of the natural numbers*, Math. Z. **39** (1935), 146–156.
- A. H. Copeland and P. Erdős, *Note on normal numbers*, Bull. Amer. Math. Soc. **52** (1946), 857–860, <https://users.renyi.hu/~p_erdos/1946-01.pdf>.
- D. A. Goldston, J. Pintz, and C. Y. Yıldırım, *Positive proportion of small gaps between consecutive primes*, Publ. Math. Debrecen **79** (2011), 433–444, `arXiv:1103.3986v1`, <https://arxiv.org/abs/1103.3986>.
- W. Hoeffding, *Probability inequalities for sums of bounded random variables*, J. Amer. Statist. Assoc. **58** (1963), 13–30.
- H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge Studies in Advanced Mathematics **97**, Cambridge University Press, 2007 (Theorem 6.9, p. 179).
- P. Pollack and J. Vandehey, *Some normal numbers generated by arithmetic functions*, Canad. Math. Bull. **58** (2015), 160–173, `arXiv:1309.7386v1`, <https://arxiv.org/abs/1309.7386>, <https://doi.org/10.4153/CMB-2014-047-2>.
