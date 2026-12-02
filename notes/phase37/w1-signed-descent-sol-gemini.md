# Signed Lambert threshold descent, stick-breaking displacement, and canonical-NAF radix floors

Phase 37 Wave I, Track A (A1, A3, A5). Baseline `2a17ac2`.
Synthesizes Sol's signed-floor carry conservation, one-source stick-breaking omitted-prime law, and continuous tie-priority integration with coordinator audit fixes (exact integer-column window accounting, explicit $(1+\varepsilon)$ Selberg finite-$P$ slack, and $(H+a+1)$ bad-atom window), zero-independence deterministic $W(m) \ge 1$ anchor floor, adaptive per-horizon buffer $\Delta_h$, submultiplicative binary-popcount Euler product $C_{s_2,\mathrm{odd}}$, higher-order even Bonferroni opponent occupancy, degree-13 adjusted nonpositivity polynomial on $[0, 6]$ at $1/\beta = 200$, and exact canonical-NAF block floors.

**Evidence labels:** Theorem 1 (signed-floor carry conservation and canonical-NAF block floor) is an unconditional **Paper proof** with exact finite algebraic verification (`[exact]`). Theorems 2–4 (binary simple nonnormality for $E_+(2^k)$ at every $k \ge 20$ and $E_+^*(2^k)$ at every $k \ge 19$, narrowed fixed-$k$ two-sided $f_1$ enclosures, and explicit base-$2^\ell$ simple nonnormality for $k \ge 3$) are unconditional **Paper proof + Finite certificate** (`[exact]` + `[encl]`, zero-float AST-audited outward-rounded `Fraction` arithmetic in [phase37_signed_descent_sol.py](../../scripts/phase37_signed_descent_sol.py); no orbit prefix measurements enter any certificate). Binary simple nonnormality of $E_+(2^k)$ for $1 \le k \le 19$ and $E_+^*(2^k)$ for $1 \le k \le 18$, and base-4/base-8 simple nonnormality of $E_+^*(8)$ and $E_+(8)$, remain **Open**. Cross-provider AI review is not independent human peer review.

---

## Main theorems

For integer $k \ge 1$, write
```math
E_+(2^k) := \sum_{n \ge 1} \frac{1}{2^{kn} + 1} = \sum_{m \ge 1} c_+(m) 2^{-km},
\qquad
E_+^*(2^k) := \sum_{n \ge 1} \frac{\mu(n)^2}{2^{kn} + 1} = \sum_{m \ge 1} c_+^*(m) 2^{-km},
```
where $c_+(m) = (1 - v_2(m))\tau(\mathrm{odd}(m))$ and $c_+^*(m) = 2^{\omega(\mathrm{odd}(m))}$ for odd $m$, $0$ for $m \equiv 2 \pmod 4$, and $-2^{\omega(\mathrm{odd}(m)) + 1}$ for $4 \mid m$. Write $d_j(Z) \in \{0, 1\}$ for the $j$-th binary digit of $Z \in (0, 1)$, and set
```math
f_1^-(Z) := \liminf_{N \to \infty} \frac{1}{N} \sum_{j=1}^N d_j(Z),
\qquad
f_1^+(Z) := \limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^N d_j(Z),
\qquad
f_0^-(Z) := 1 - f_1^+(Z).
```

**Theorem 1 (Exact signed-floor carry conservation; Paper proof + `[exact]`).**
Let $Z = P - M \in (0, 1)$ where $P = \sum_{j \ge 1} \tilde{p}_j 2^{-j}$ and $M = \sum_{j \ge 1} \tilde{m}_j 2^{-j}$ with $\tilde{p}_j, \tilde{m}_j \in \mathbb{Z}_{\ge 0}$. Define the unwrapped tails
```math
\tilde{T}_j(P) := \sum_{n > j} \tilde{p}_n 2^{j-n} \ge 0,
\qquad
\tilde{T}_j(M) := \sum_{n > j} \tilde{m}_n 2^{j-n} \ge 0,
```
and the signed carry $C_j := \lfloor \tilde{T}_j(P) - \tilde{T}_j(M) \rfloor \in \mathbb{Z}$. Then for every $j \ge 1$:
1. $d_j(Z) = \tilde{p}_j - \tilde{m}_j + C_j - 2 C_{j-1}$;
2. $-\lfloor \tilde{T}_j(M) \rfloor - \mathbf{1}_{\tilde{T}_j(P) < \tilde{T}_j(M)} \le C_j \le \lfloor \tilde{T}_j(P) \rfloor - \mathbf{1}_{\tilde{T}_j(P) < \tilde{T}_j(M)}$.

Consequently, whenever $(|C_N| + \lfloor \tilde{T}_N(P) \rfloor + \lfloor \tilde{T}_N(M) \rfloor)/N \to 0$ as $N \to \infty$,
```math
f_0^-(Z) \ge \liminf_{N \to \infty} \frac{1}{N} \sum_{j=1}^N \mathbf{1}_{\tilde{T}_j(P) \ge \tilde{T}_j(M)}
+ f_1^-(M) - \limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^N \tilde{p}_j,
```
```math
f_1^-(Z) \ge \liminf_{N \to \infty} \frac{1}{N} \sum_{j=1}^N \mathbf{1}_{\tilde{T}_j(M) > \tilde{T}_j(P)}
+ f_1^-(P) - \limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^N \tilde{m}_j.
```

**Theorem 2 (Unconditional threshold descent for signed Lambert series; Paper proof + Finite certificate `[exact]` + `[encl]`).**
1. For **every** integer $k \ge 20$, $E_+(2^k)$ is unconditionally simply nonnormal in base $2$:
   ```math
   f_0^-\bigl(E_+(2^k)\bigr) \ge 0.500740 \quad (20 \le k \le 29),
   \qquad
   f_0^-\bigl(E_+(2^k)\bigr) \ge 0.525609 \quad (\forall k \ge 30).
   ```
   This lowers the Phase 36 (`GF-176`) unconditional binary simple nonnormality threshold from $k \ge 78$ to $k \ge 20$.
2. For **every** integer $k \ge 19$, $E_+^*(2^k)$ is unconditionally simply nonnormal in base $2$:
   ```math
   f_0^-\bigl(E_+^*(2^k)\bigr) \ge 0.506081 \quad (19 \le k \le 29),
   \qquad
   f_0^-\bigl(E_+^*(2^k)\bigr) \ge 0.533806 \quad (\forall k \ge 30).
   ```
   This lowers the Phase 36 (`GF-176`) threshold from $k \ge 76$ to $k \ge 19$.

**Theorem 3 (Narrowed fixed-$k$ digit-1 enclosures; Paper proof + Finite certificate `[encl]`).**
At every integer $k$ listed below, all cluster points of $\frac{1}{N}\sum_{j=1}^N d_j(Z)$ lie in the certified interval $[f_1^-, f_1^+]$:

| Series | $k$ | Certified $[f_1^-, f_1^+]$ | Max width | Phase 36 comparison |
|---|---:|---|---:|---|
| $E_+(2^k)$ | $20$ | $[0.198262,\; 0.499260]$ | $0.300998$ | previously open |
| $E_+(2^k)$ | $30$ | $[0.236461,\; 0.450056]$ | $0.213594$ | previously open |
| $E_+(2^k)$ | $50$ | $[0.270391,\; 0.408161]$ | $0.137769$ | previously open |
| $E_+(2^k)$ | $78$ | $[0.290232,\; 0.384298]$ | $0.094066$ | $[0.243, 0.499]$ (width $0.256$) |
| $E_+(2^k)$ | $100$ | $[0.298462,\; 0.374611]$ | $0.076148$ | narrower by $>2.4\times$ |
| $E_+(2^k)$ | $200$ | $[0.313842,\; 0.356761]$ | $0.042919$ | — |
| $E_+(2^k)$ | $500$ | $[0.323830,\; 0.345402]$ | $0.021571$ | — |
| $E_+^*(2^k)$ | $19$ | $[0.201296,\; 0.493919]$ | $0.292623$ | previously open |
| $E_+^*(2^k)$ | $78$ | $[0.292700,\; 0.380788]$ | $0.088088$ | — |
| $E_+^*(2^k)$ | $100$ | $[0.300426,\; 0.371816]$ | $0.071389$ | — |

**Theorem 4 (Canonical-NAF block floors and unconditional small-radix simple nonnormality; Paper proof + `[exact]` + `[encl]`).**
Let $Z = \sum_{j \ge 1} s_j 2^{-j} \in (0, 1)$ ($s_j \in \mathbb{Z}$) have signed-bit $\ell^1$ density $\rho := \limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^N |s_j|$ and sublinear boundary carry $C_N = o(N)$. For every integer $\ell \ge 2$, define the canonical-NAF $\ell$-bit block floor
```math
\kappa(\ell) := \frac{1}{\ell \cdot 2^\ell} \sum_{B \in \{0, 1\}^\ell} w_{\min}(B),
\qquad
w_{\min}(B) := \min_{\substack{s_0, \dots, s_\ell \in \{0, 1\} \\ |d_i + s_i - 2 s_{i-1}| \le 1}} \sum_{i=1}^\ell |d_i + s_i - 2 s_{i-1}|.
```
If $Z$ is simply normal in base $2^\ell$, then $\rho \ge \kappa(\ell)$. Exact exhaustive computation certifies:
```math
\kappa(2) = \frac{1}{4},
\qquad
\kappa(3) = \frac{1}{4},
\qquad
\kappa(4) = \frac{9}{32} = 0.28125,
\qquad
\kappa(12) = \frac{2579}{8192} = 0.314819\ldots
```
Consequently (with zero sieve input):
1. For every $k \ge 4$, both $E_+(2^k)$ (signed-bit density $\le 0.939632/k \le 0.234908 < 1/4$) and $E_+^*(2^k)$ (signed-bit density $3/(4k) \le 3/16 < 1/4$) are unconditionally simply nonnormal in **base $4$, base $8$, base $16$, and every base $2^\ell$ ($\ell \ge 2$)**.
2. At $k = 3$, $E_+^*(8)$ has signed-bit density $1/4 < 9/32$ and is unconditionally simply nonnormal in **base $16$ and every base $2^\ell$ ($\ell \ge 4$)**; its base-$4$ and base-$8$ simple nonnormality sits on the exact boundary $1/4 = \kappa(2) = \kappa(3)$ and reduces to any positive-density NAF cancellation saving.
3. At $k = 3$, $E_+(8)$ has signed-bit density $\le 0.939632/3 = 0.313211 < 2579/8192$ and is unconditionally simply nonnormal in **base $2^{12} = 4096$** (and every base $2^\ell$ with $\ell \ge 12$, sharpening `GF-167`'s asymptotic $1/3$ nonnormality to explicit word length $12$).

---

## 1. Proof of Theorem 1 and the bit-expanded popcount majorant

### 1.1 Exact signed-floor carry conservation

Let $T_j(Z) := \tilde{T}_j(P) - \tilde{T}_j(M) = \sum_{n > j} (\tilde{p}_n - \tilde{m}_n) 2^{j-n}$, so $2 T_{j-1}(Z) = (\tilde{p}_j - \tilde{m}_j) + T_j(Z)$ and $C_j = \lfloor T_j(Z) \rfloor$. Since $2^j Z$ differs from $T_j(Z)$ by the integer $\sum_{n=1}^j (\tilde{p}_n - \tilde{m}_n) 2^{j-n}$, the binary digit $d_j(Z) = \lfloor 2\{T_{j-1}(Z)\} \rfloor$ equals
```math
d_j(Z) = \lfloor 2 T_{j-1}(Z) \rfloor - 2 \lfloor T_{j-1}(Z) \rfloor
= (\tilde{p}_j - \tilde{m}_j) + \lfloor T_j(Z) \rfloor - 2 C_{j-1}
= \tilde{p}_j - \tilde{m}_j + C_j - 2 C_{j-1}.
```
Summing over $j = 1, \dots, N$ telescopes $\sum_{j=1}^N (C_j - 2 C_{j-1}) = -\sum_{j=1}^N C_j + 2 C_N - 2 C_0$, giving
```math
\sum_{j=1}^N d_j(Z) = \sum_{j=1}^N (\tilde{p}_j - \tilde{m}_j) - \sum_{j=1}^N C_j + 2 C_N - 2 C_0.
```

For any real $p, m \ge 0$:
- If $p \ge m$, then $0 \le p - m \le p$, so $-\lfloor m \rfloor \le 0 \le \lfloor p - m \rfloor \le \lfloor p \rfloor$.
- If $p < m$, then $-\lfloor m \rfloor - 1 < -m \le p - m < 0$, so $-\lfloor m \rfloor - 1 \le \lfloor p - m \rfloor \le -1 \le \lfloor p \rfloor - 1$.

Combining both cases gives $-\lfloor m \rfloor - \mathbf{1}_{p < m} \le \lfloor p - m \rfloor \le \lfloor p \rfloor - \mathbf{1}_{p < m}$.

For the nonnegative stream $M$, applying the same identity with $P = 0$ gives $d_j(M) = \tilde{m}_j + \lfloor \tilde{T}_j(M) \rfloor - 2\lfloor \tilde{T}_{j-1}(M) \rfloor$, hence $\sum_{j=1}^N (\tilde{m}_j - \lfloor \tilde{T}_j(M) \rfloor) = \sum_{j=1}^N d_j(M) + 2\lfloor \tilde{T}_0(M) \rfloor - 2\lfloor \tilde{T}_N(M) \rfloor$. Substituting the lower bound on $C_j$ into $\sum_{j=1}^N (1 - d_j(Z))$ yields
```math
\sum_{j=1}^N (1 - d_j(Z))
\ge \sum_{j=1}^N \mathbf{1}_{\tilde{T}_j(P) \ge \tilde{T}_j(M)}
+ \sum_{j=1}^N d_j(M) - \sum_{j=1}^N \tilde{p}_j
+ O\bigl(|C_N| + |C_0| + \lfloor \tilde{T}_N(M) \rfloor + \lfloor \tilde{T}_0(M) \rfloor\bigr).
```
Substituting the upper bound on $C_j$ into $\sum_{j=1}^N d_j(Z)$ gives the symmetric inequality for $f_1^-(Z)$. Exhaustive verification over all $3^8 \times 4 = 26{,}244$ finite-prefix test cases in `check_signed_floor_carries()` confirms both identities directly. $\square$

### 1.2 Why Theorem 1 eliminates the Phase 36 bottlenecks

In Phase 36 (`GF-176`), proving $d_j(Z) = 0$ directly required the fractional-part digit-forcing lemma, which forced (a) excluding same-sign atoms to the right of the anchor to prevent modular wraparound, (b) requiring the opponent tail to be $< \frac{1}{2}$ of the anchor, and (c) losing $\lfloor \log_2 U(m) \rfloor$ short-gap columns per anchor. Theorem 1 bypasses all three:

1. $\tilde{T}_j(P)$ and $\tilde{T}_j(M)$ are **unwrapped** nonnegative tails, so additional same-sign atoms to the right of the anchor can only increase $\tilde{T}_j(P)$ and never need to be excluded on the right.
2. The condition $\tilde{T}_j(P) \ge \tilde{T}_j(M)$ uses the full threshold $1$ rather than $1/2$, doubling the far-tail budget.
3. Expanding each atom $U(m) 2^{-q_{\mathrm{actual}}(m)}$ into its $s_2(U(m))$ binary $1$-bits places its least significant bit $1$ at $q_{\mathrm{actual}}(m)$ and moves all higher bits left. This keeps $\tilde{T}_j(P) \ge 2^{j - q_{\mathrm{actual}}(m)}$ whenever $q_{\mathrm{actual}}(m) > j$, can only decrease $\tilde{T}_j(M)$ (moving opponent bits past $j$ removes them from the tail), pays the odd-part bit cost only once through $\frac{1}{N}\sum \tilde{p}_j$, and adds the positive companion term $+f_1^-(M)$.

### 1.3 Submultiplicative binary-popcount Euler product

For any positive integers $a, b$, writing $a = \sum_{u=1}^{s_2(a)} 2^{i_u}$ and $b = \sum_{v=1}^{s_2(b)} 2^{j_v}$ expresses $ab$ as a sum of $s_2(a) s_2(b)$ powers of $2$; binary carries strictly decrease popcount, so $s_2(ab) \le s_2(a) s_2(b)$.

For $E_+^*(2^k)$, every nonzero atom has $U(m) = 1$, so $\limsup \frac{1}{N}\sum \tilde{p}_j = \frac{1}{2k}$ and $\limsup \frac{1}{N}\sum \tilde{m}_j = \frac{1}{4k}$ exactly.

For $E_+(2^k)$, write $m = 2^a r$ ($r$ odd). Then $U(m) = \mathrm{odd}(|1 - a|) \cdot \mathrm{odd}(\tau(r))$, so
```math
s_2(U(m)) \le s_2(\mathrm{odd}(|1 - a|)) \cdot g(r),
\qquad
g(r) := \prod_{p^e \parallel r} s_2(\mathrm{odd}(e + 1)).
```
Since $g$ is multiplicative with $g(p) = 1$, $g(p^2) = 2$, $g(p^3) = 1$, and $g(p^e) \le e + 1$, its Dirichlet convolution $h = \mu * g$ satisfies $|h(p)| = 0$, $|h(p^2)| = 1$, $|h(p^e)| \le e + 1$, so $\sum_{d \text{ odd}} |h(d)|/d < \infty$. Thus $g(r)$ has an exact limiting mean over odd integers equal to its convergent Euler product:
```math
C_{s_2,\mathrm{odd}} := \prod_{p > 2} \left(1 - \frac{1}{p}\right) \sum_{e \ge 0} \frac{s_2(\mathrm{odd}(e + 1))}{p^e}.
```
For every odd prime $p > P_c = 10{,}000$, the Euler factor is $1 + p^{-2} - p^{-3} + (1 - p^{-1})\sum_{e \ge 4}(s_2(\mathrm{odd}(e+1)) - 1) p^{-e} < 1 + p^{-2}$, and $\sum_{p > P_c} p^{-2} < (2(P_c - 1))^{-1}$. Outward-rounded `Fraction` evaluation in `certify_s2_constants()` certifies:
```math
C_{s_2,\mathrm{odd}} \le 1.177436,
\qquad
\mathrm{raw}_+ := \frac{1}{2} C_{s_2,\mathrm{odd}} \le 0.588718,
\qquad
\mathrm{raw}_- := C_{s_2,\mathrm{odd}} \sum_{a \ge 2} \frac{s_2(\mathrm{odd}(a - 1))}{2^{a+1}} \le 0.350914.
```
Since $q_{\mathrm{actual}}(m) - \lfloor \log_2 U(m) \rfloor = km - O(\log m)$, at most $O_k(\log N)$ atoms with $m > N/k$ contribute bits to $[1, N]$ and at most $O_k(1)$ spill left of column $1$, so $|C_N| + \lfloor \tilde{T}_N(P) \rfloor + \lfloor \tilde{T}_N(M) \rfloor = O(N^{1/2}) = o(N)$, and the average of $\tilde{p}_j$ (resp. $\tilde{m}_j$) on $[1, N]$ has limsup at most $\mathrm{raw}_+/k$ (resp. $\mathrm{raw}_-/k$).

---

## 2. One-source stick-breaking omitted-prime law

Fix $u := 1/\beta > 1$ (in our certificate $u = 200$) and $z = M^\beta = M^{1/u}$. For a good integer $m \le M$ (squarefree at all primes $> P$), write $W(m) := \omega_{>z}(m) \in \mathbb{Z}_{\ge 0}$ for the number of prime factors of $m$ exceeding $z$. Because every prime $p > z$ dividing a good $m$ divides $m$ to power $1$, it multiplies $|c(m)|$ by $2$ without changing the odd part $U(m)$, shifting the actual least-significant-bit column left by exactly $W(m)$:
```math
q_{\mathrm{actual}}(m) = q_0(m) - W(m),
\qquad
q_0(m) := km - v_2(|c_{\le z}(m)|).
```

**Proposition 2.1 (Stick-breaking integral equations and outward-rounded enclosures; Paper proof + `[encl]`).**
For $u > 0$ and $r \ge 0$, define
```math
F_r(u) := \lim_{M \to \infty} \frac{1}{M} \#\bigl\{m \le M : \omega_{> M^{1/u}}(m) \le r\bigr\},
\qquad
E(u) := \lim_{M \to \infty} \frac{1}{M} \sum_{m \le M} 2^{\omega_{> M^{1/u}}(m)}.
```
Then $F_r(u) = E(u) = 1$ for $0 < u \le 1$, and for every $u > 1$:
```math
u F_r(u) = \int_{u-1}^u F_r(t)\, dt + \int_0^{u-1} F_{r-1}(t)\, dt \quad (F_{-1} \equiv 0),
\qquad
u E(u) = \int_0^u E(t)\, dt + \int_0^{u-1} E(t)\, dt.
```
Moreover:
1. $F_r$ is non-increasing and $E$ is non-decreasing on $(0, \infty)$, with $0 \le F_0(u) \le F_1(u) \le \cdots \le 1$ and $1 \le E(u) \le u$.
2. For every fixed $P$ and fixed $P$-smooth part $d$, the limiting law of $\omega_{> M^{1/u}}(m)$ conditioned on $m_{\le P} = d$ (and on the dyadic block $m \in (M/2, M]$) coincides with $(F_r(u), E(u))$. Consequently, for good atoms, $\lim_{M \to \infty} \frac{1}{M}\sum_{m \in \mathcal{G}_{\mathrm{opp}}} U(m) 2^{W(m)} \le \text{opponent\_magnitude} \cdot E(u)$.
3. For every integer $a \ge 0$ and $b \ge 0$:
   ```math
   \mathbb{E}[(W - a - 1)_+] = \log u - a - 1 + \sum_{r=0}^a F_r(u),
   \qquad
   \mathbb{E}[(b + 1 - W)_+] = \sum_{r=0}^b F_r(u),
   ```
   ```math
   \mathbb{E}[|W - (b + 1)|] = \log u - (b + 1) + 2 \sum_{r=0}^b F_r(u).
   ```

*Proof.* Existence and continuity of $F_r(u)$ and $E(u)$ on $(0, \infty)$ follow from the Poisson–Dirichlet(1) limit law of prime factorizations (Billingsley 1972; equivalently by strong induction on $\lceil u \rceil$ using Mertens' first theorem and Buchstab's identity, since $F_r(u) = E(u) = 1$ on $(0, 1]$ and the induction step expresses the $u$-interval $(m, m+1]$ continuously in terms of $[0, m]$ and Dickman-type convolution). Summing $\log m = \sum_{p^e \parallel m} e \log p$ over $\{m \le M : \omega_{>z}(m) \le r\}$ (resp. weighted by $2^{\omega_{>z}(m)}$) and dividing by $M \log M$: since $\omega_{>z}(m) \le \lfloor u \rfloor$ uniformly for all $m \le M$, prime powers $p^e$ ($e \ge 2$) contribute $O_u(1/\log M) \to 0$. Writing $m = p n$ ($n \le M/p$), primes $p \le z$ preserve $\omega_{>z}$ at effective ratio $t = \log(M/p)/\log z \in [u-1, u]$, while primes $z < p \le M$ increment $\omega_{>z}$ by $1$ (multiplying $2^W$ by $2$) at $t \in [0, u-1]$. By Mertens' first theorem $\sum_{p \le x} (\log p)/p = \log x + O(1)$ and partial summation, this yields both integral equations. Differentiating gives $u F_r'(u) = F_{r-1}(u - 1) - F_r(u - 1) \le 0$ and $u E'(u) = E(u - 1) > 0$. Conditioning on fixed $m_{\le P} = d$ replaces $M$ by $M/d$, shifting $u$ by $O_P(1/\log M) \to 0$; the dyadic block $(M/2, M]$ shifts $u$ by $(\log 2)/\log z \to 0$. Finally, $\mathbb{E}[W] = \sum_{z < p \le M} 1/p + o(1) = \log u$, $\mathbb{E}[(W - s)_+] = \mathbb{E}[W] - \sum_{r=0}^{s-1}(1 - F_r(u)) = \log u - s + \sum_{r=0}^{s-1} F_r(u)$, $\mathbb{E}[(s - W)_+] = \sum_{r=0}^{s-1} F_r(u)$, and $|W - s| = (W - s)_+ + (s - W)_+$. $\square$

### Discretization and rounding verification (`mark_enclosures`)

On a uniform grid $t_n = n h$ ($h = 1/G$, $G = 128$, $0 \le n \le u G$):
- Because $F_r$ is **non-increasing**, left-endpoint Riemann sums upper-bound both integrals:
  ```math
  F_r(t_n) \le \frac{1}{n} \left( \sum_{i = n - G}^{n - 1} U_r(t_i) + \sum_{i = 0}^{n - G - 1} U_{r-1}(t_i) \right) \qquad (n > G),
  ```
  with upward integer division at scale $10^{18}$.
- Because $E$ is **non-decreasing**, right-endpoint Riemann sums upper-bound both integrals:
  ```math
  n E(t_n) \le \sum_{i = 1}^{n - 1} U_E(t_i) + E(t_n) + \sum_{i = 1}^{n - G} U_E(t_i) \qquad (n > G).
  ```
  Moving $E(t_n)$ to the left side gives $(n - 1) E(t_n) \le \sum_{i=1}^{n-1} U_E(t_i) + \sum_{i=1}^{n-G} U_E(t_i)$, rounded upward by `ceil_div(..., n - 1)`.

At $u = 200$, $G = 128$, scale $10^{18}$ (`230,409` grid entries), `mark_enclosures` certifies:
```math
F_0(200) \le 10^{-18},
\qquad
F_1(200) \le 0.008986,
\qquad
F_2(200) \le 0.056467,
\qquad
F_3(200) \le 0.174574,
```
```math
F_4(200) \le 0.360341,
\qquad
F_5(200) \le 0.569321,
\qquad
F_6(200) \le 0.749426,
\qquad
E(200) \le 113.291225.
```

---

## 3. Exact window geometry, continuous tie priority, adaptive buffer $\Delta_h$, and $W(m) \ge 1$ anchor floor

We state the argument symmetrically for a target **anchor** sign of density $s \in \{\frac{1}{2}, \frac{1}{4}\}$ and an **opponent** sign of density $o = \frac{3}{4} - s \in \{\frac{1}{4}, \frac{1}{2}\}$ (positive case: $s = \frac{1}{2}, o = \frac{1}{4}$ bounds $f_0^-(Z)$; negative case: $s = \frac{1}{4}, o = \frac{1}{2}$ bounds $f_1^-(Z)$).

### 3.1 Exact integer-column coordinates and injectivity

Fix integers $a \ge 0$, $b \ge 0$, a horizon $H \ge 1$, and for each $h \in \{1, \dots, H\}$ an integer buffer $\Delta_h \ge 0$ satisfying $a + \Delta_h + 1 \ge b$. Assign independent uniform priorities $V_m \sim \mathrm{Unif}[0, 1]$ to all good atoms $m$. For each good anchor $m$ and each $h \in \{1, \dots, H\}$, define the target column
```math
j(m, h) := q_0(m) - a - 1 - h.
```
Define the sieve-isolated event $I(m, h)$ by the two conditions:
1. No other good anchor $m_2 \ne m$ has $q_0(m_2) \in [q_0(m) - h + 1, q_0(m))$, nor ($q_0(m_2) = q_0(m)$ and $V_{m_2} < V_m$);
2. No good opponent $m'$ has $q_0(m') \in [j(m, h) + b + 2,\; q_0(m) + \Delta_h + 1]$.

**Lemma 3.1 (Injectivity under adaptive $\Delta_h$).**
The map $(m, h) \mapsto j(m, h)$ is injective on $\{(m, h) : I(m, h) \text{ holds}\}$, regardless of how $\Delta_h$ depends on $h$.

*Proof.* Given $j = j(m, h)$, we have $q_0(m) = j + a + 1 + h > j + a + 1$. Condition (1) says no good anchor has $q_0(m_2) \in (j + a + 1, q_0(m))$, and among good anchors at $q_0(m)$, $m$ has the unique smallest priority $V_m$. Hence $q_0(m)$, $m$, and $h = q_0(m) - j - a - 1$ are uniquely determined by $j$ alone. $\square$

### 3.2 Exact sieve-exclusion rate and continuous tie integration

For fixed $h$ and anchor priority $V_m = v \in [0, 1]$:
- Condition (1) excludes other good anchors on $h - 1$ integer columns $[q_0(m) - h + 1, q_0(m))$ plus fraction $v$ of good anchors at $q_0(m)$: rate $\frac{s(h - 1) + s v}{k}$.
- Condition (2) excludes good opponents on $[q_0(m) - a - 1 - h + b + 2,\; q_0(m) + \Delta_h + 1]$, whose exact integer cardinality is
  ```math
  (q_0(m) + \Delta_h + 1) - (q_0(m) - a - h + b + 1) + 1 = h + a + \Delta_h - b + 1 \ge 1.
  ```
  Its rate is $\frac{o(h + a + \Delta_h - b + 1)}{k}$.
- Summing both rates and using $s + o = \frac{3}{4}$ yields
  ```math
  t_h(\Delta_h) - \frac{s}{k} + v \frac{s}{k},
  \qquad
  t_h(\Delta_h) := \frac{\frac{3}{4} h + o(a + \Delta_h - b + 1)}{k}.
  ```

**Finite-class union lemma for `GF-176` (`S0-Audit-Sonnet` M1).** For fixed $k$, $u = 1/\beta = 200$, $T_{\max} = 6$, and any finite class-label set $\mathcal{L}$ of cardinality $K = |\mathcal{L}| < \infty$ (specifically, each fixed horizon step $h \in \{1, \dots, H\}$ and fixed opponent buffer $\Delta_h \in [6, 21]$ determines a single deterministic window of bounded integer length $\le \lfloor T_{\max} k / (3/4) \rfloor + 30$, and the companion-floor check ranges over finitely many fixed widths $L$ and orders $2r \le 8$), applying the Phase 36 (`GF-176`) local Gaussian factorial-moment theorem separately to each fixed window indexed by $\lambda \in \mathcal{L}$ produces an asymptotic error $o_\lambda(1)$ as $N \to \infty$ (with $k, u, \mathcal{L}$ held fixed before $N \to \infty$). Summing over the finite index set $\mathcal{L}$ gives total error $\sum_{\lambda \in \mathcal{L}} o_\lambda(1) = o(1)$ as $N \to \infty$ with zero change to any certified limiting lower or upper bound.

Let $p(x) = (1 - x)\prod_{r \in \mathcal{R}}(1 - x/r) = \sum_{j=0}^{13} f_j x^{\underline{j}}$ be the degree-13 nonpositivity polynomial with consecutive root pairs $\mathcal{R} = \{2,3,5,6,8,9,11,12,14,15,17,18\}$, satisfying $p(0) = 1$, $p(n) \le 0$ for all integers $n \ge 1$, and $(-1)^j f_j \ge 0$. Applying the Phase 36 (`GF-176`) multivariate local Gaussian factorial-moment theorem (together with the finite-class union lemma above) at $u = 1/\beta = 200$, $\gamma = 1/26$, with Selberg upper sieve factors $(1 + \varepsilon)/(1 - t_J)$ at even orders $J = 2, 4, 6, 8, 10, 12, 14$ and band-Bonferroni lower sieve factors $1 - \mathrm{err}_J - J \cdot t_{\mathrm{single}} - (J + 2)\varepsilon$ at odd orders $J = 3, 5, 7, 9, 11, 13$ (every odd order satisfies $J \gamma + (E_{\mathrm{band}}(J) + 1)/200 < 1$, with maximum $0.993 < 1$ at $J = 13$), yields the adjusted polynomial $p_{\mathrm{adj}}(t) = \sum_{j=0}^{13} c_j t^j$ with $c_j \le f_j \cdot \mathrm{factor}_{j+1}$ (downward-rounded at scale $10^{18}$).

Averaging $\mathbf{1}_{X_{m,h} = 0} \ge p(X_{m,h})$ over $V_m \sim \mathrm{Unif}[0, 1]$ and summing over good anchors $m$ gives, for every $h$ with $t_h(\Delta_h) \le T_{\max} = 6$,
```math
\liminf_{N \to \infty} \frac{1}{N} \sum_{m \in \mathcal{G}_{\mathrm{anchor}}} \mathbb{E}_V[\mathbf{1}_{I(m, h)}]
\ge \int_0^1 p_{\mathrm{adj}}\!\left(t_h(\Delta_h) - \frac{s}{k} + v \frac{s}{k}\right) \frac{s}{k}\, dv
= P_{\mathrm{adj}}\bigl(t_h(\Delta_h)\bigr) - P_{\mathrm{adj}}\!\left(t_h(\Delta_h) - \frac{s}{k}\right),
```
where $P_{\mathrm{adj}}(t) = \int_0^t p_{\mathrm{adj}}(x)\, dx$ is the exact rational primitive. Bernstein polynomial certification on $48$ subintervals of $[0, 6]$ (`prove_monotone`) verifies $-p_{\mathrm{adj}}'(t) \ge 0$ on $[0, 6]$ and $p_{\mathrm{adj}}(6) > 0$.

### 3.3 Exact five-mode failure accounting (with zero-independence $W(m) \ge 1$ floor)

Suppose $I(m, h)$ holds at $j = q_0(m) - a - 1 - h$. We certify that $\tilde{T}_j^{\mathrm{anchor}} > \tilde{T}_j^{\mathrm{opp}}$ unless one of the following five explicit failure modes occurs:

1. **Zero omitted primes ($W(m) = 0$):** By Proposition 2.1, the density of anchors with $W(m) = 0$ is at most $\frac{s}{k} F_0(200)$. Without assuming any independence between $W(m)$ and $I(m, h)$, each such anchor can participate in at most one pair at each $h \in \{1, \dots, H\}$, costing at most $\frac{s}{k} F_0(200)$ per horizon step $h$ (total $\le 10^{-16}$). Every surviving anchor has $W(m) \ge 1$.
2. **Anchor overshoots $j$ ($q_{\mathrm{actual}}(m) \le j$):** Since $q_{\mathrm{actual}}(m) = q_0(m) - W(m)$, we have $q_{\mathrm{actual}}(m) \le q_0(m) - a - 1 - h \iff h \le W(m) - a - 1$. Each anchor loses at most $(W(m) - a - 1)_+$ values of $h \ge 1$, costing in total at most $\frac{s}{k}(\log u - a - 1 + \sum_{r=0}^a F_r(u))$. Every surviving anchor has $q_{\mathrm{actual}}(m) > j$ and $W(m) \ge 1$, so its least significant bit contributes
   ```math
   \tilde{T}_j^{\mathrm{anchor}} \ge 2^{j - q_{\mathrm{actual}}(m)} = 2^{W(m)} \cdot 2^{j - q_0(m)} \ge 2 \cdot 2^{j - q_0(m)}.
   ```
3. **Left good opponent spills past $j$:** Every good opponent $m'$ outside the sieve exclusion window $[j + b + 2, q_0(m) + \Delta_h + 1]$ has either $q_0(m') \le j + b + 1$ (left) or $q_0(m') \ge q_0(m) + \Delta_h + 2$ (far right). A left good opponent spills strictly right of $j$ iff $q_0(m') - W(m') > j$, i.e., $j \in [q_0(m') - b - 1, q_0(m') - W(m') - 1]$, which contains at most $(b + 1 - W(m'))_+$ columns $j$ regardless of $\Delta_h$. Total loss across all $h$: at most $\frac{o}{k} \sum_{r=0}^b F_r(u)$.
4. **Bad opponent inside $[j + 1, q_0(m)]$:** Index every bad opponent $m'$ by its actual column $q_{\mathrm{actual}}(m') = km' - v_2(|c(m')|)$, and set $\eta_{\mathrm{bad}} := 10^{-10}$ (`BAD_SLACK` in `phase37_signed_descent_sol.py`, the finite-$P$ slack absorbing the bad-atom density error). Bad opponents with $q_{\mathrm{actual}}(m') \le j$ contribute $0$ to $\tilde{T}_j^{\mathrm{opp}}$. Each bad opponent $m'$ with $q_{\mathrm{actual}}(m') \in [j + 1, q_0(m)]$ satisfies $0 < q_{\mathrm{actual}}(m') - j \le h + a + 1 \le H + a + 1$, ruining at most $H + a + 1$ columns $j$. Total loss: at most $\frac{H + a + 1}{k}(t_{\mathrm{single}} + \eta_{\mathrm{bad}})$.
5. **Far good or right bad opponent tail exceeds $2 \cdot 2^{j - q_0(m)}$:** For each fixed $h \in \{1, \dots, H\}$, condition (1) of $I(m, h)$ ensures that at most **one** surviving isolated anchor $m$ satisfies $q_0(m) = q$ at each column $q \in \{1, \dots, N\}$ (the unique minimum-priority anchor at $q$), so the map $m \mapsto q = q_0(m)$ injects the surviving anchors at step $h$ into $\{1, \dots, N\}$ and Markov's inequality over $q \in \{1, \dots, N\}$ bounds the number of step-$h$ failures directly. Split the threshold $2 = 2(1 - \tau_{\mathrm{bad}}) + 2\tau_{\mathrm{bad}}$ ($\tau_{\mathrm{bad}} = 1/64$).
   - Far good opponents have $q_0(m') \ge q_0(m) + \Delta_h + 2$; summing $\sum_{d \ge \Delta_h + 2} 2^{-d} = 2^{-(\Delta_h + 1)}$ and dividing by $2(1 - \tau_{\mathrm{bad}})$ gives Markov failure rate at step $h$ at most
     ```math
     \frac{\text{opponent\_magnitude} \cdot E(u)}{k \cdot 2^{\Delta_h + 2} (1 - \tau_{\mathrm{bad}})}.
     ```
   - Right bad opponents have $q_{\mathrm{actual}}(m') \ge q_0(m) + 1$; summing $\sum_{q < q_{\mathrm{actual}}(m')} 2^{q - q_{\mathrm{actual}}(m')} < 1$, using the Phase 36 linear odd-part majorant $H_0 < 7/2$ (and $H_0 = 1$ for squarefree), and dividing by $2\tau_{\mathrm{bad}}$ gives Markov failure rate at step $h$ at most
     ```math
     \frac{H_0 \cdot t_{\mathrm{single}} + \eta_{\mathrm{bad}}}{2 k \tau_{\mathrm{bad}}}.
     ```
   Using strict Markov ($\Pr(X \ge c) \le \mathbb{E}[X]/c$) on at least one of the two parts gives strict inequality $\tilde{T}_j^{\mathrm{opp}} < 2 \cdot 2^{j - q_0(m)} \le \tilde{T}_j^{\mathrm{anchor}}$, valid in both the positive and negative cases.

*Script bookkeeping mapping (`S0-Audit-Sonnet` m2):* In `fixed_budgets` of `phase37_signed_descent_sol.py`, mode (1) is tracked as `w0_drop`, modes (2) and (3) are summed together as `short_raw`, mode (4) and the right-bad half of mode (5) are tracked in `bad`, and the far-good half of mode (5) is tracked in `far`.

Because modes (1) and (5) and the $h$-increment of mode (4) separate completely across $h = 1, 2, \dots$, for each $h$ we independently maximize over $\Delta_h \in [6, 21]$ (stopping when the best net gain is $\le 0$).

### 3.4 Companion lower bound (`companion_floor`) via even Bonferroni

For the nonnegative opponent stream $M = \sum_{j \ge 1} \tilde{m}_j 2^{-j}$ and any integer block width $L \ge 2$, if a block $B_u = [u, u + L - 1]$ contains an actual bit of $M$ ($\sum_{j \in B_u} \tilde{m}_j \ge 1$) and yet $d_j(M) = 0$ for all $j \in B_u$, then the carry recurrence forces $c_{u-1}(M) \ge 1$. Hence for every $u \in \{1, \dots, N\}$,
```math
\mathbf{1}_{\sum_{j \in B_u} \tilde{m}_j \ge 1} \le \sum_{j = u}^{u + L - 1} d_j(M) + c_{u-1}(M).
```
Averaging over $u = 1, \dots, N$ and substituting carry conservation $\frac{1}{N}\sum_{u=1}^N c_{u-1}(M) = \frac{1}{N}\sum_{j=1}^N \tilde{m}_j - \frac{1}{N}\sum_{j=1}^N d_j(M) + o(1)$ gives
```math
(L - 1) f_1^-(M) \ge \liminf_{N \to \infty} \frac{1}{N} \sum_{u=1}^N \mathbf{1}_{\sum_{j \in B_u} \tilde{m}_j \ge 1} - \frac{\mathrm{raw}_{\mathrm{opp}}}{k}.
```
To lower-bound occupancy of $B_u$, count blocks containing at least one shifted good opponent $q_0(m') - (b + 1) \in B_u$. For any even Bonferroni order $2r \in \{2, 4, 6, 8\}$, $\mathbf{1}_{N_u \ge 1} \ge 1 - \sum_{j=0}^{2r} (-1)^j \binom{N_u}{j} = \sum_{j=1}^{2r} (-1)^{j-1} \binom{N_u}{j}$. The odd-$j$ terms use our certified lower sieve factors `factors[j-1]` and the even-$j$ terms use our certified upper sieve factors `factors[j-1]` at rate $x = L o / k$. Finally, shifting $q_0(m') - (b + 1)$ to $q_{\mathrm{actual}}(m') = q_0(m') - W(m')$ can empty at most $|W(m') - (b + 1)|$ starting blocks $u$ per opponent $m'$, costing at most $\frac{o}{k} \mathbb{E}[|W - (b + 1)|]$ by Proposition 2.1(3). Taking the maximum over $L$ and $r \in \{1, 2, 3, 4\}$ yields `companion_floor`.

### 3.5 Uniform closed-form bound for all $k \ge 30$ (`all_larger_bound`)

For every integer $k' \ge K_0 = 30$, fix a single buffer $\Delta$ ($14$ for $E_+$, $13$ for $E_+^*$) and put $H(k') = \lfloor (T_{\max} k' - \mathrm{offset}) / \frac{3}{4} \rfloor$ with $\mathrm{offset} = o(a + \Delta - b + 1)$ and $t_h = (\frac{3}{4} h + \mathrm{offset})/k'$. Since $p_{\mathrm{adj}}$ is positive and non-increasing on $[0, T_{\max}]$:
- For every $1 \le h \le H(k')$, $P_{\mathrm{adj}}(t_h) - P_{\mathrm{adj}}(t_h - s/k') \ge \frac{s}{k'} p_{\mathrm{adj}}(t_h)$;
- For $1 \le h < H(k')$, $\frac{3}{4 k'} p_{\mathrm{adj}}(t_h) \ge \int_{t_h}^{t_{h+1}} p_{\mathrm{adj}}(u)\, du$, and at $h = H(k')$, since $t_{H(k')} \le T_{\max} < t_{H(k')} + \frac{3}{4 k'}$ and $p_{\mathrm{adj}}(t_{H(k')}) > 0$, we also have $\frac{3}{4 k'} p_{\mathrm{adj}}(t_{H(k')}) \ge \int_{t_{H(k')}}^{T_{\max}} p_{\mathrm{adj}}(u)\, du$.

Summing over $h = 1, \dots, H(k')$ and using $t_1 \le (\frac{3}{4} + \mathrm{offset})/K_0 =: \mathrm{first}$ and $H(k')/k' \le T_{\max}/\frac{3}{4}$ proves
```math
f_0^-(Z) \ge \frac{s}{3/4}\bigl(P_{\mathrm{adj}}(T_{\max}) - P_{\mathrm{adj}}(\mathrm{first})\bigr)
- \frac{\text{short\_raw} + (a + 1)\,\mathrm{bad}}{K_0}
- \frac{T_{\max}}{3/4}(\mathrm{far} + \mathrm{w0\_drop} + \mathrm{bad})
```
simultaneously for every integer $k' \ge K_0$. Evaluating this closed form at $K_0 = 30$ gives $\ge 0.525609$ for $E_+(2^k)$ and $\ge 0.533806$ for $E_+^*(2^k)$, completing Theorem 2 and Theorem 3. $\square$

---

## 4. Proof of Theorem 4 (Canonical-NAF block floors)

Let $N = M \ell$. Truncating $Z = \sum_{j \ge 1} s_j 2^{-j} \in (0, 1)$ at bit $N$ gives the exact integer identity
```math
\lfloor 2^N Z \rfloor = \sum_{j=1}^N d_j(Z) 2^{N - j} = \sum_{j=1}^N s_j 2^{N - j} + C_N.
```
Write $\lfloor 2^N Z \rfloor = \sum_{j=0}^N e_j 2^{N - j}$ in **canonical Non-Adjacent Form** ($e_j \in \{-1, 0, +1\}$, $e_j e_{j+1} = 0$, $e_0 \in \{0, 1\}$). By minimality of canonical NAF $\ell^1$ weight among all signed-digit representations of an integer,
```math
\sum_{j=1}^N |s_j| + |C_N| \ge \sum_{j=0}^N |e_j|.
```
At every position $i \in \{0, 1, \dots, N\}$, the canonical NAF tail satisfies $\bigl|\sum_{r > i} e_r 2^{i - r}\bigr| \le \sum_{m \ge 0} 2^{-(2m + 1)} = \frac{2}{3} < 1$, so its floor carry $c_i := \lfloor \sum_{r > i} e_r 2^{i - r} \rfloor$ lies strictly in $\{0, -1\}$. Putting $s_i := -c_i \in \{0, 1\}$, the exact binary digit equation $d_i + 2 c_{i-1} = e_i + c_i$ reads $e_i = d_i + s_i - 2 s_{i-1} \in \{-1, 0, +1\}$.

Partitioning $\{1, \dots, M\ell\}$ into $M$ aligned $\ell$-bit blocks $B_m = (d_{(m-1)\ell + 1}, \dots, d_{m\ell})$ gives, on every block $B_m$,
```math
\sum_{i = (m-1)\ell + 1}^{m\ell} |e_i| \ge w_{\min}(B_m).
```
Summing over $m = 1, \dots, M$, dividing by $N = M \ell$, and letting $M \to \infty$ (using $C_N = o(N)$): if $Z$ is simply normal in base $2^\ell$, each block $B \in \{0, 1\}^\ell$ occurs with asymptotic frequency $2^{-\ell}$, forcing $\rho \ge \kappa(\ell)$. Moreover, the total minimum block weight $W(\ell) := \ell \kappa(\ell)$ is **superadditive** ($W(\ell_1 + \ell_2) \ge W(\ell_1) + W(\ell_2)$): splitting an $(\ell_1 + \ell_2)$-bit block $B = B_1 B_2$ into two sub-blocks relaxes the shared carry state $s_{\ell_1} \in \{0, 1\}$ to two independent boundary states, so $w_{\min}(B_1 B_2) \ge w_{\min}(B_1) + w_{\min}(B_2)$ for every $B_1, B_2$, and averaging over all $2^{\ell_1 + \ell_2}$ blocks yields $W(\ell_1 + \ell_2) \ge W(\ell_1) + W(\ell_2)$. Consequently, if $\kappa(\ell) > c$ for all $\ell \in \{m, m+1, \dots, 2m-1\}$, then writing any $\ell \ge m$ as a positive integer sum of elements from $\{m, \dots, 2m-1\}$ forces $\kappa(\ell) > c$ for **every** $\ell \ge m$. Exhaustive enumeration in `check_radix_floors()` certifies $\kappa(2) = \kappa(3) = 1/4$, $\kappa(4) = 9/32$, $\kappa(5) = 23/80$, and $\kappa(12) = 2579/8192$ (matching `naf_floor_dp`), and `naf_floor_dp` certifies $\kappa(\ell) > 1/4$ for all $\ell \in \{4, 5, 6, 7\}$ and $\kappa(\ell) > 0.939632/3$ for all $\ell \in \{12, \dots, 23\}$, establishing every "every base $2^\ell$" assertion in Theorem 4. $\square$

---

## 5. Verification summary

`python3 -B scripts/phase37_signed_descent_sol.py` runs an AST audit prohibiting floats and `math` functions outside `comb` on both itself and `scripts/phase36_eplus_asymmetry.py`, verifies `30,405` exact signed-floor carry and radix-floor block cases, `658` Bernstein monotonicity, threshold descent, and two-sided bracket checks, and `230,409` outward-rounded stick-breaking grid entries. All checks exit `0`.
