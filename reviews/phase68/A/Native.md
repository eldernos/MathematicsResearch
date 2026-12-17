# Initialized Factorial Polynomials, Actual-Quotient Parity Locks, and Tate-Series Obstructions for Euler's *e*

> Working investigation. The fixed parity under omission resolves which neighboring floor could be the true one, without eliminating all candidate suffixes. A fixed congruence may reject individual witnesses, not the whole Phase 67 construction. The exponential-sum error term is a limitation of the stated estimate only. Binary extrapolations remain exploratory. See [the decision ledger](../Claims.md).

**Workstream A (Native algebraic route, before and independent of harmonic tests)**
**Baseline:** `MathematicsResearch` pinned at `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`research/phase-67-recurring-digits`, read-only) · Phase 68 Brief (archived separately) §§1–3, 6, 11–12 · [Exact certificate](native.py)

---

## 0. Executive Summary and Benchmark Status

**Benchmark status (`Open`, delta `0`).** Nothing proved in this paper establishes that ternary digit `1` occurs infinitely often in Euler's number $e$ ($s = 1$) or in $2e$ ($s = 2$), nor that the binary transition count satisfies $T_2(N)/\log N \to \infty$. Permanent roster entries `BC-01`, `OB-01`–`OB-03`, `OB-15`, and `OB-16` remain `Open`. Cross-model AI review is internal review and not independent human peer review; finite checks in `[native.py](native.py)` are `Finite certificate` evidence only and are never promoted to asymptotic claims.

**What is newly proved here (`Paper proof` with exact `Finite certificate`, assuming zero harmonic criteria from Brief §§5/A1/A3):**

1. **Binomial-Mahler representation and Taylor partial-sum bridge (§1, Candidate A2(3)).** Re-indexing the signed factorial sums $P_k = \sum_{i=0}^k \frac{(2k-i)!}{i!(k-i)!}$ and $Q_k = \sum_{i=0}^k (-1)^i \frac{(2k-i)!}{i!(k-i)!}$ from $r = k - i$ yields the globally convergent 2-adic binomial-Mahler expansions
   $$
   P_k = \sum_{r=0}^k 2^r (2r-1)!! \binom{k+r}{2r}, \qquad
   (-1)^k Q_k = \sum_{r=0}^k (-2)^r (2r-1)!! \binom{k+r}{2r}.
   $$
   Connecting $(P_k, Q_k)$ to the ordinary Taylor partial sums $s_n = \sum_{m=0}^n \frac{1}{m!}$ of Phase 67 `reviews/phase67/X/proof.md` yields the exact window identity $P_k = \sum_{i=0}^k (-1)^i \frac{(2k-i)!}{i!(k-i)!} s_{M-i}$ valid simultaneously for **every** $M \in \{k, k+1, \dots, 2k\}$, together with period-4/period-8 mod-16 laws $P_k \bmod 16 = (1,3,3,1)_{k \bmod 4}$, $Q_k \bmod 16 = (1,1,7,7,9,9,15,15)_{k \bmod 8}$, and $P_k + (-1)^k Q_k \equiv 2 + 24\binom{k+2}{4} \pmod{32}$.
2. **Universal prime periodicity, zero-free primes, and refutation of Phase 67 $M=6$ T2 witnesses (§2, Candidate A2(3) vs surrogates).** Because $\binom{k+r}{2r} \in \mathbb{Z}$ and $p \mid (2r-1)!!$ for every odd prime $p$ and every $r \ge (p+1)/2$, all higher terms vanish identically modulo $p$. This yields a three-line proof that for **every odd prime $p$** and all $k \ge 0$,
   $$
   P_{k+p} \equiv P_k \pmod p, \qquad Q_{k+p} \equiv -Q_k \pmod p,
   $$
   with intra-period reflection $P_{p-1-d} \equiv P_d \pmod p$ and $Q_{p-1-d} \equiv Q_d \pmod p$ ($0 \le d < p$). In particular, $5 \nmid Q_k$ for all $k \ge 0$ (so $\gcd(Q_k, 30) = 1$ universally, joined by 16 zero-free odd primes $< 95$), and shared factorial tails modulo $D_{k,I} = \frac{k!}{(I-1)!}$ force $P_k \equiv 1 \pmod k$, $Q_k \equiv (-1)^k \pmod k$ ($\gcd(Q_k, k) = 1$), and $P_k \equiv 1 + 2k \pmod{k(k-1)}$. Every one of these invariants fails on the explicit $k=10$ witnesses and generic $M=6$ windows of Phase 67 `reviews/phase67/T2/proof.md` §§7–8. Section 2.3 gives the exact Red-Team threshold distinguishing fixed-modulus absorption ($\gamma = 0$) from growing coprime-factorial moduli $M_{k,I}$ ($\gamma > 1/4$ breaks `T2`'s nonresonance inequality $3\beta + 4\gamma + \delta < 1$).
3. **Actual-quotient remainder algebra, doubled-scale Parity-Carry Lock for $s = 1$, and finite-row Cantor obstruction (§3, Candidate A2(3)).** Keeping the actual greedy prefix $p_j = \lfloor 3^j e \rfloor$ and actual remainder $R_{k,j} = 3^j P_k - p_j Q_k$:
   - At single-denominator scales $2\cdot 3^j \le Q_{k+1}$, $R_{k,j} = \lfloor \{3^j e\} Q_k \rfloor + \mathbf{1}_{k\text{ odd}}$, $R_{k+1,j} Q_k - R_{k,j} Q_{k+1} = 2(-1)^k 3^j$, $\gcd(R_{k,j}, Q_k) = 1$, and $d_m(e;3) = 1 \iff (3^{m-1} P_k \bmod Q_k) \not\equiv (3^m P_k \bmod Q_k) \pmod 2$.
   - Under omission of ternary `1` after cut $N$, every digit $d_t \in \{0,2\}$ ($t > N$) is even, locking $p_m \equiv p_N \pmod 2$ for all $m \ge N$. Because the two candidate floors $A_{k,m}$ and $A_{k,m} + (-1)^k$ at the doubled scale $2\cdot 3^m \le Q_k Q_{k+1}$ have **opposite parities**, the one-unit carry ambiguity of Phase 67 `reviews/phase67/A/Suffix.lean` and `T1/proof.md` collapses deterministically under omission to $p_m = A_{k,m} + (-1)^k ((A_{k,m} - p_N) \bmod 2)$. This eliminates all $L \cdot 2^{L-1}$ pivot-carry words of $\Lambda_{(-1)^k}$ and yields a **quotient-free remainder-parity criterion** (Theorem 3.3) certifying an **odd** number of ternary `1`s in $(N, m]$ from the parity and size of $(3^m P_k \bmod Q_k)$ alone (at $k = 5$, eliminating even the sole full-unit survivor left by $\Lambda_-$ across all $18{,}088$ units mod $Q_5$).
   - **Precise finite-row obstruction (Theorem 3.4):** Whenever the open Padé bracket $I_k$ meets an outer child cylinder of a $\{0,2\}^{m_k+1-N}$-prefix, $I_k$ contains an uncountable Cantor set of Hausdorff dimension $\log_3 2$ of irrationals $y \ne e$ omitting `1` forever after $N$ while sharing the exact prefixes $p_j$ ($0 \le j \le m_k + 1$) and satisfying all exact signed factorial Padé inequalities through row $k$.
4. **Doubled-scale $3^L$ hyperbola cancellation and exact Kloosterman narrowing ceiling (§4, Candidate A2(4)).** At $m = N + L$ ($2s 3^m \le Q_k Q_{k+1}$), $3^L$ cancels out of the modular inverse congruence to yield $r u \equiv 2(-1)^{k+1} s 3^N \pmod{Q_k}$ with suffix $a_u = \lfloor 3^L u / Q_k \rfloor$. Optimizing the Cantor majorant depth at $\beta_* = \frac{1}{2} - 2\alpha - \gamma$ proves power-saving survivor decay $O(Q_k^{1 - 2\alpha - \gamma - (\frac{1}{2} - 2\alpha - \gamma)(1 - \log_3 2) + o(1)})$ when $2\alpha + \gamma < 1/2$, and establishes an irreducible $Q_k^{1/2+o(1)}$ Weil–Kloosterman floor (unimproved by large-sieve averaging over the $K \asymp \frac{\log Q_K}{\log\log Q_K}$ super-exponential denominators) once $2\alpha + \gamma \ge 1/2$, in particular when narrowed to the single true pair $X = 1$.
5. **Binary $e$ (§5, Candidate A4): Tate-algebra analyticity, involution tower elimination, and upgraded Tate-series blindness.** We prove $f_\rho(t) = Q_{4t+\rho} = \sum_{m=0}^\infty c_{\rho,m} t^m \in \mathbb{Z}_2\langle t \rangle$ with $v_2(c_{\rho,1}) = 3$, $v_2(c_{\rho,2}) \ge 4$, and $v_2(c_{\rho,m}) \ge m + 1$ for all $m \ge 1$ (supplying a direct factorial proof of the Phase 66 2-adic isometry and resolving the restricted-power-series question of `reviews/phase67/E/proof.md` §7.2). Using the $\mathbb{Z}_2$-involution $\widetilde{\mathcal{Q}}(-1-x) = \widetilde{\mathcal{Q}}(x)$, we prove $f_{3-\rho}(-1-t) = -f_\rho(t)$, identifying exact negative integer roots $t = -\lfloor l/4 \rfloor - 1$ for $-Q_l$ and improving the $O(1 + \log^* X)$ tower bound of Phase 66 Theorem S and Phase 67 `E/proof.md` Theorem 3 to **exact finiteness ($0$ shadow blocks for $v \ge 12$ on $\tau = \pm 1$, covering all $\beta' = \pm c$ blocks and all adjacent $|\beta'| < 7$ blocks)**. Conversely, Theorem 5.3 constructs genuine Tate series $\tilde{f} \in \mathbb{Z}_2\langle t \rangle$ obeying all valuation bounds and the global 2-adic isometry whose centered residues satisfy $|\beta'_i| < 2^{G_{i-1}-1}$ along any odd geometric escape schedule—proving that even full Tate analyticity plus the isometry cannot discard high-coordinate shadow blocks without invoking the specific $P$-recurrence $Q_{k+1} = (4k+2)Q_k + Q_{k-1}$.

---

## 1. Binomial-Mahler Expansion and Taylor Bridge of the Signed Factorial Polynomials

Follow the Brief (archived separately) §6 conventions: $P_0 = Q_0 = Q_1 = 1$, $P_1 = 3$, and $Z_{k+1} = (4k+2)Z_k + Z_{k-1}$ for $k \ge 1$, where $P_k$ denotes the project's `padeNumerator k` ($E_k$) and $Q_k$ denotes `padeDenominator k`. Define
$$
a_k(i) := \frac{(2k-i)!}{i!\,(k-i)!} \qquad (0 \le i \le k).
$$
By `reviews/phase67/T1/proof.md` Lemma 1.1, $P_k = \sum_{i=0}^k a_k(i)$ and $Q_k = \sum_{i=0}^k (-1)^i a_k(i)$, with $P_{k+1} Q_k - P_k Q_{k+1} = 2(-1)^k$ and $0 < (-1)^k(Q_k e - P_k) < 2/Q_{k+1}$ (`Kernel-verified` in `NormalityChecker/ClassicalDigitObstructions.lean`).

### 1.1 Exact Binomial-Mahler Series and 2-Adic Involution

**Proposition 1.1 (`Paper proof`).** *Set $r = k - i \in \{0, 1, \dots, k\}$, and let $(2r-1)!! = \prod_{u=1}^r (2u-1)$ (with $(-1)!! := 1$). Then for every $k \ge 0$:*
$$
a_k(k - r) = 2^r (2r-1)!! \binom{k+r}{2r},
$$
$$
P_k = \sum_{r=0}^k 2^r (2r-1)!! \binom{k+r}{2r}, \qquad
(-1)^k Q_k = \sum_{r=0}^k (-2)^r (2r-1)!! \binom{k+r}{2r}.
$$
*Moreover, the infinite series $\mathcal{P}(x) := \sum_{r=0}^\infty 2^r (2r-1)!! \binom{x+r}{2r}$ and $\widetilde{\mathcal{Q}}(x) := \sum_{r=0}^\infty (-2)^r (2r-1)!! \binom{x+r}{2r}$ converge uniformly on $\mathbb{Z}_2$ to continuous functions $\mathbb{Z}_2 \to \mathbb{Z}_2$ extending $k \mapsto P_k$ and $k \mapsto (-1)^k Q_k$, and satisfy the exact $\mathbb{Z}_2$-involution symmetries*
$$
\mathcal{P}(-1 - x) = \mathcal{P}(x), \qquad \widetilde{\mathcal{Q}}(-1 - x) = \widetilde{\mathcal{Q}}(x) \qquad (\forall x \in \mathbb{Z}_2).
$$

*Proof.* For $0 \le r \le k$, $(2r)! = 2^r r! (2r-1)!!$, so
$$
a_k(k - r) = \frac{(k+r)!}{(k-r)!\,r!} = \frac{(k+r)!}{(k-r)!\,(2r)!} \cdot \frac{(2r)!}{r!} = \binom{k+r}{2r} 2^r (2r-1)!!.
$$
Summing over $r = k - i$ gives both finite identities; for $x = k \in \mathbb{Z}_{\ge 0}$, $\binom{k+r}{2r} = 0$ for all $r > k$. Because $x \mapsto \binom{x+r}{2r}$ maps $\mathbb{Z}$ into $\mathbb{Z}$ and $\mathbb{Z}$ is dense in $\mathbb{Z}_2$, $\binom{x+r}{2r} \in \mathbb{Z}_2$ for every $x \in \mathbb{Z}_2$, whence $v_2(2^r (2r-1)!! \binom{x+r}{2r}) \ge r \to \infty$. Finally,
$$
\binom{-1 - x + r}{2r} = \frac{(-1-x+r)(-2-x+r)\cdots(-x-r)}{(2r)!} = (-1)^{2r} \frac{(x+r)(x+r-1)\cdots(x-r+1)}{(2r)!} = \binom{x+r}{2r}
$$
holds identically in $\mathbb{Q}[x]$, hence on $\mathbb{Z}_2$, yielding $\mathcal{P}(-1-x) = \mathcal{P}(x)$ and $\widetilde{\mathcal{Q}}(-1-x) = \widetilde{\mathcal{Q}}(x)$. $\square$

**Corollary 1.2 (2-adic low-order periodicity and mod-32 coupling, `Paper proof`).** *For every integer $k \ge 0$:*
1. $P_k \bmod 16$ *is purely periodic of period $4$, repeating $(1, 3, 3, 1)$ for $k \equiv 0, 1, 2, 3 \pmod 4$.*
2. $Q_k \bmod 16$ *is purely periodic of period $8$, repeating $(1, 1, 7, 7, 9, 9, 15, 15)$ for $k \equiv 0, \dots, 7 \pmod 8$; in particular $Q_k \equiv +1 \pmod 8$ for $k \equiv 0, 1 \pmod 4$ and $Q_k \equiv -1 \pmod 8$ for $k \equiv 2, 3 \pmod 4$.*
3. *The two rows satisfy the exact joint congruence*
   $$
   P_k + (-1)^k Q_k \equiv 2 + 24\binom{k+2}{4} \pmod{32} \qquad (\forall k \ge 0),
   $$
   *and in particular $P_k + (-1)^k Q_k \equiv 2 \pmod 8$.*

*Proof.* For (3), adding the two series in Proposition 1.1 cancels odd $r$:
$$
P_k + (-1)^k Q_k = 2 \sum_{s=0}^{\lfloor k/2 \rfloor} 2^{2s} (4s-1)!! \binom{k+2s}{4s} = 2 + 24\binom{k+2}{4} + 32 \cdot 105 \binom{k+4}{8} + \cdots,
$$
where every term with $s \ge 2$ has factor $2 \cdot 2^{2s} = 2^{2s+1} \ge 32$. For (1) and (2), all terms with $r \ge 4$ in Proposition 1.1 vanish modulo $16$ because $2^r \equiv 0 \pmod{16}$, leaving a degree-6 integer-valued polynomial in $k$:
$$
\mathcal{P}(k) \equiv 1 + k(k+1) + 12\binom{k+2}{4} + 120\binom{k+3}{6} \pmod{16},
$$
$$
\widetilde{\mathcal{Q}}(k) \equiv 1 - k(k+1) + 12\binom{k+2}{4} - 120\binom{k+3}{6} \pmod{16}.
$$
Since $12 \equiv -4 \pmod{16}$ and $120 \equiv 8 \pmod{16}$, shifting $k \mapsto k + 8$ shifts $\binom{k+1}{2}$ by $4(2k+9) \equiv 4 \pmod 8$ (so $2\binom{k+1}{2}$ by $8 \pmod{16}$), $\binom{k+2}{4}$ by an even integer (so $12\binom{k+2}{4}$ by $0 \pmod 8$ and in fact $k \mapsto k+8$ shifts $\binom{x}{4}$ by $0 \pmod 4$, hence $12\binom{k+2}{4}$ by $0 \pmod{16}$), and $\binom{k+3}{6}$ by an integer whose parity shift multiplies $8$ by $8 \pmod{16}$ cancelling the $r=1$ shift; checking $0 \le k \le 15$ directly confirms period $4$ for $P_k \bmod 16$ and period $8$ for $Q_k \bmod 16$. $\square$

### 1.2 Exact Window Identity Connecting $(P_k, Q_k)$ to the Taylor Partial Sums $s_n$

In Phase 67 `reviews/phase67/X/proof.md` Theorem 3, the Taylor enclosure $e \in (s_n + \frac{1}{(n+1)!},\ s_n + \frac{1}{n\cdot n!})$ around $s_n := \sum_{m=0}^n \frac{1}{m!}$ leaves place $m_n + 1$ split across two rationals. The signed factorial polynomials combine $k+1$ consecutive Taylor partial sums with **zero** intermediate error across an entire $(k+1)$-index window:

**Proposition 1.3 (Taylor partial-sum bridge, `Paper proof`).** *Let $s_n = \sum_{m=0}^n \frac{1}{m!}$ and $r_n = e - s_n = \sum_{m=n+1}^\infty \frac{1}{m!}$ for $n \ge 0$. Then for every $k \ge 0$ and **every** integer $M \in \{k, k+1, \dots, 2k\}$:*
$$
P_k = \sum_{i=0}^k (-1)^i \frac{(2k-i)!}{i!\,(k-i)!}\, s_{M - i}, \qquad
Q_k e - P_k = \sum_{i=0}^k (-1)^i \frac{(2k-i)!}{i!\,(k-i)!}\, r_{M - i} = (-1)^k \sum_{m=0}^\infty \frac{(k+m)!}{m!\,(2k+1+m)!}.
$$

*Proof.* Set $\widetilde{P}_k(x) = \sum_{i=0}^k a_k(i) x^i$ and $\widetilde{Q}_k(x) = \sum_{i=0}^k (-1)^i a_k(i) x^i$. The classical Padé remainder integral (`ClassicalDigitObstructions.lean`) gives
$$
\widetilde{Q}_k(x) e^x - \widetilde{P}_k(x) = (-1)^k \frac{x^{2k+1}}{k!} \int_0^1 t^k (1-t)^k e^{t x}\,dt = (-1)^k \sum_{m=0}^\infty \frac{(k+m)!}{m!\,(2k+1+m)!} x^{2k+1+m},
$$
using $\int_0^1 t^{k+m}(1-t)^k\,dt = \frac{(k+m)!\,k!}{(2k+1+m)!}$. Extracting coefficients of $x^N$ in $\widetilde{Q}_k(x) \sum_{m=0}^\infty \frac{x^m}{m!} - \widetilde{P}_k(x)$ shows that for $0 \le N \le k$ the coefficient of $x^N$ in $\widetilde{Q}_k(x) e^x$ equals $a_k(N)$, while for $k+1 \le N \le 2k$ it equals $0$. Summing $[x^N](../README.md) e^x)$ over $0 \le N \le M$ for any $M \in \{k, \dots, 2k\}$ yields $\sum_{N=0}^k a_k(N) = P_k$ on the one hand, and $\sum_{i=0}^k (-1)^i a_k(i) \sum_{m=0}^{M-i} \frac{1}{m!} = \sum_{i=0}^k (-1)^i a_k(i) s_{M-i}$ on the other. Subtracting from $Q_k e = \sum_{i=0}^k (-1)^i a_k(i) e$ gives the remainder identity. $\square$

---

## 2. Arithmetic Not Reproduced by Phase 67 Surrogates: Prime Periodicity and Shared Tails

### 2.1 Universal Mod-$p$ Periodicity, Reflection, and Zero-Free Primes

**Theorem 2.1 (Universal prime periodicity and reflection, `Paper proof`).** *For every odd prime $p$ and every integer $k \ge 0$:*
1. *Both sums in Proposition 1.1 truncate modulo $p$ at $r = (p-1)/2$:*
   $$
   P_k \equiv \sum_{r=0}^{(p-1)/2} 2^r (2r-1)!! \binom{k+r}{2r} \pmod p, \qquad
   (-1)^k Q_k \equiv \sum_{r=0}^{(p-1)/2} (-2)^r (2r-1)!! \binom{k+r}{2r} \pmod p.
   $$
2. *$P_k \bmod p$ is purely periodic of period $p$, and $Q_k \bmod p$ is anti-periodic of semi-period $p$ (period $2p$):*
   $$
   P_{k+p} \equiv P_k \pmod p, \qquad Q_{k+p} \equiv -Q_k \pmod p \qquad (\forall k \ge 0).
   $$
3. *On each fundamental block $0 \le d \le p - 1$, both sequences are symmetric under $d \mapsto p - 1 - d$:*
   $$
   P_{p - 1 - d} \equiv P_d \pmod p, \qquad Q_{p - 1 - d} \equiv Q_d \pmod p \qquad (0 \le d \le p - 1).
   $$

*Proof.* (1) For every $r \ge (p+1)/2$, we have $2r - 1 \ge p$, so the odd prime $p$ appears among the odd factors $1, 3, \dots, 2r-1$ of $(2r-1)!!$. Since $\binom{k+r}{2r}$ is an **integer**, $p$ divides $2^r (2r-1)!! \binom{k+r}{2r}$ for all $r \ge (p+1)/2$.

(2) For $0 \le r \le (p-1)/2$, we have $2r \le p - 1$, so $(2r)!$ is coprime to $p$. Therefore $\binom{k+p+r}{2r} = \frac{1}{(2r)!}\prod_{j=0}^{2r-1}(k + p + r - j) \equiv \binom{k+r}{2r} \pmod p$. By (1), $P_{k+p} \equiv P_k \pmod p$ and $(-1)^{k+p} Q_{k+p} \equiv (-1)^k Q_k \pmod p$; since $p$ is odd, $(-1)^{k+p} = -(-1)^k$, giving $Q_{k+p} \equiv -Q_k \pmod p$.

(3) Combine (2) with $\binom{(p-1-d)+r}{2r} \equiv \binom{-1-d+r}{2r} = \binom{d+r}{2r} \pmod p$: $P_{p-1-d} \equiv P_d \pmod p$ and $(-1)^{p-1-d} Q_{p-1-d} \equiv (-1)^d Q_d \pmod p$. Since $(p - 1 - d) - d = p - 1 - 2d$ is even, $(-1)^{p-1-d} = (-1)^d$, so $Q_{p-1-d} \equiv Q_d \pmod p$. $\square$

**Corollary 2.2 (Zero-free primes and $\gcd(Q_k, 30) = 1$, `Paper proof` + `Finite certificate`).** *For any odd prime $p$, define the finite root set $Z_p := \{0 \le d < p : p \mid Q_d\}$. Then $p \mid Q_k$ if and only if $(k \bmod p) \in Z_p$. In particular, whenever $Z_p = \emptyset$, the prime $p$ **never divides $Q_k$ for any $k \ge 0$**.*
- *For $p = 3$, $(Q_0, Q_1, Q_2) = (1, 1, 7) \equiv (1, 1, 1) \pmod 3$, so $Z_3 = \emptyset$.*
- *For $p = 5$, $(Q_0, Q_1, Q_2, Q_3, Q_4) \equiv (1, 1, 2, 1, 1) \pmod 5$, so $Z_5 = \emptyset$, while $(P_0, \dots, P_4) \equiv (1, 3, 4, 3, 1) \pmod 5$ is nonzero for every $k \ge 0$. Combined with oddness of $Q_k$ and $P_k$, $\gcd(Q_k, 30) = 1$ and $\gcd(P_k, 10) = 1$ for every $k \ge 0$.*
- *Exact certification in `[native.py](native.py)` verifies $Z_p = \emptyset$ for the $16$ odd primes below $95$:*
  $$
  p \in \{3, 5, 17, 19, 23, 29, 37, 43, 47, 53, 59, 61, 67, 73, 83, 89\}.
  $$

### 2.2 Shared Factorial Tails Modulo $D_{k,I} = k!/(I-1)!$

**Proposition 2.3 (Shared factorial-tail congruences, `Paper proof`).** *For integers $1 \le I \le k$, set $D_{k,I} := \frac{k!}{(I-1)!} = \prod_{u=I}^k u$. Because $a_k(i) = \binom{2k-i}{k}\frac{k!}{i!}$ is an integer multiple of $D_{k,I}$ for every $0 \le i < I$, both $P_k$ and $Q_k$ reduce modulo $D_{k,I}$ to their $(k - I + 1)$-term shared tail:*
$$
P_k \equiv \sum_{i=I}^k a_k(i) \pmod{D_{k,I}}, \qquad Q_k \equiv \sum_{i=I}^k (-1)^i a_k(i) \pmod{D_{k,I}}.
$$
*In particular:*
1. *At $I = k$ ($D_{k,k} = k$): $P_k \equiv 1 \pmod k$ and $Q_k \equiv (-1)^k \pmod k$, whence $\gcd(P_k, k) = \gcd(Q_k, k) = 1$ for all $k \ge 1$.*
2. *At $I = k - 1$ ($D_{k,k-1} = k(k-1)$, $k \ge 2$): since $a_k(k-1) = k(k+1) \equiv 2k \pmod{k(k-1)}$,*
   $$
   P_k \equiv 1 + 2k \pmod{k(k-1)}, \qquad Q_k \equiv (-1)^k(1 - 2k) \pmod{k(k-1)}.
   $$

### 2.3 Refutation of Phase 67 $M = 6$ T2 Surrogates and Exact Red-Team Scope

In Phase 67 `reviews/phase67/T2/proof.md` §§7–8, the separated-window alternative orbit $y \in (5/2, 3) \setminus \{e\}$ and the explicit two-block witnesses at $k = 10$ impose only $M = 6$ ($\gamma = 0$) alongside $Q'_k = Q_k$ and $r p \equiv 2(-1)^{k+1} \pmod{Q_k}$. Testing the two published `T2/proof.md` §8 witnesses at $k = 10$ against Corollaries 1.2, 2.2, and Proposition 2.3 gives five independent rejections on each witness (certified in `[native.py](native.py)`):

| Datum at $k = 10$ | True $(Q_9, P_{10})$ | `T2` witness 1 (`late 00`) | `T2` witness 2 (`late 10`) | Violated theorem |
|---|---:|---:|---:|---|
| $r \bmod 5$ ($Q_9 \equiv -Q_4 \pmod 5$) | $4$ ($5 \nmid Q_t$) | $0$ ($5 \mid r$) | $0$ ($5 \mid r$) | Corollary 2.2 ($Z_5 = \emptyset$) |
| $p \bmod 5$ ($P_{10} \equiv P_0 \pmod 5$) | $1$ | $2$ | $3$ | Theorem 2.1(2) |
| $p \bmod 10$ ($P_k \equiv 1 \pmod k$) | $1$ | $7$ | $3$ | Proposition 2.3(1) |
| $p \bmod 16$ ($10 \equiv 2 \pmod 4$) | $3$ | $1$ | $13$ | Corollary 1.2(1) |
| $r \bmod 16$ ($9 \equiv 1 \pmod 8$) | $1$ | $13$ | $7$ | Corollary 1.2(2) |

**Red-Team assessment (Brief (archived separately) §6 line 191).** We distinguish two regimes for modifying the Phase 67 `T2` construction to absorb these new invariants:
- **Fixed zero-free modulus $M_0$ ($\gamma = 0$).** Any fixed modulus $M_0$ built from powers of $2$ and zero-free primes (such as $M_0 = 2^4 \cdot 3 \cdot 5 = 240$, or multiplying by the 16 certified zero-free primes $< 95$, all satisfying $\gcd(Q_k, M_0) = 1$ for every $k \ge 0$) has $\gamma = \frac{\log M_0}{\log Q_k} \to 0$. Thus `T2` §7 can be repaired at sufficiently large anchors $k_\nu$ to absorb any *fixed* $M_0$ without altering its asymptotic exponent budget $2\alpha + 2\gamma + \delta + \beta = 9/20 < 1/2$ and $3\beta + 4\gamma + \delta = 3/4 < 1$.
- **Growing shared-tail modulus $M_{k,I} := D_{k,I} / \gcd(D_{k,I}, Q_k^\infty)$ ($\gamma > 0$).** At $I = \lceil(1-\theta)k\rceil$, $\log D_{k,I} = (\theta + o(1))\log Q_k$. Across $2 \le k \le 60$, `[native.py](native.py)` certifies that $\gcd(k!, Q_k^\infty) = 1$ holds **exactly** on $31$ of $59$ rows (and $\operatorname{bit\_length}(M_{k,1})/\operatorname{bit\_length}(Q_k) \ge 3/7$ on all $59$ rows; for $k = 60$, $M_{60,1}$ retains $> 93\%$ of the bits of $60!$). Requiring a surrogate to match the shared-tail congruence modulo $M_{k,I}$ at any infinite family of indices where $\gamma_k = \frac{\log M_{k,I}}{\log Q_k} \ge 1/4$ **destroys** the second `T2` §1 nonresonance inequality $3\beta + 4\gamma + \delta < 1$ for every $\beta, \delta \ge 0$, and once $2\alpha + \gamma_k > 1$ (`T2` §2) forces **exact uniqueness** $(r, p) = (Q_{k-1}, P_k)$. Uniqueness identifies the true orbit $e$; as shown in §§3–4, the remaining gap is forcing that unique point across a trit-`1` boundary.

---

## 3. Keeping the Actual Quotient for $s = 1$: Parity-Carry Lock and Finite-Row Obstruction

Fix $s = 1$ ($y = e$). For each integer $j \ge 0$, write the greedy decomposition
$$
3^j e = p_j + f_j, \qquad p_j := \lfloor 3^j e \rfloor \in \mathbb{Z}_{\ge 2}, \qquad f_j := \{3^j e\} \in (0, 1),
$$
so $p_0 = 2$ and $p_{j+1} = 3 p_j + d_{j+1}$ where $d_{j+1} = d_{j+1}(e; 3) \in \{0, 1, 2\}$ is the $(j+1)$-st fractional ternary digit of $e$. Define the **actual-quotient Padé remainder**
$$
R_{k,j} := 3^j P_k - p_j Q_k \in \mathbb{Z} \qquad (k \ge 0,\ j \ge 0).
$$

### 3.1 Single-Denominator Floor Law, Coupled Determinants, and Remainder-Parity Equivalence

**Theorem 3.1 (Actual-quotient remainder laws, `Paper proof`).** *For all $k \ge 0$ and $j \ge 0$:*
1. *Exact real representation:* $R_{k,j} = f_j Q_k - 3^j(Q_k e - P_k)$.
2. *Coupled recurrences across cuts and rows:*
   $$
   3^h R_{k,j} - R_{k,j+h} = \left(\sum_{t=1}^h d_{j+t} 3^{h-t}\right) Q_k \quad (h \ge 0), \qquad
   R_{k+1,j} = (4k+2) R_{k,j} + R_{k-1,j} \quad (k \ge 1).
   $$
3. *Exact adjacent determinant and coprimality:*
   $$
   R_{k+1,j} Q_k - R_{k,j} Q_{k+1} = 2(-1)^k 3^j, \qquad \gcd(R_{k,j}, Q_k) = 1, \qquad \gcd(R_{k,j}, R_{k+1,j}) \mid 2\cdot 3^j.
   $$
4. *Single-denominator floor identity:* *Whenever $2\cdot 3^j \le Q_{k+1}$, we have $0 < 3^j |Q_k e - P_k| < \frac{2\cdot 3^j}{Q_{k+1}} \le 1$, and therefore*
   $$
   R_{k,j} = \begin{cases} \lfloor f_j Q_k \rfloor & \text{if } k \text{ is even}, \\ \lfloor f_j Q_k \rfloor + 1 & \text{if } k \text{ is odd}. \end{cases}
   $$
5. *Single-step remainder-parity characterization of ternary `1`:* *For every $k \ge 2$ and every $m \ge 1$ with $2\cdot 3^m \le Q_{k+1}$, let $r_{k,j} := (3^j P_k) \bmod Q_k \in \{1, \dots, Q_k - 1\}$. Then $R_{k,j} = r_{k,j}$ for all $0 \le j \le m$, and*
   $$
   d_m(e; 3) = 1 \quad \Longleftrightarrow \quad r_{k,m-1} \not\equiv r_{k,m} \pmod 2.
   $$
   *Consequently, ternary `1` occurs infinitely often in $e$ if and only if for every $N \ge 0$ there exist $k \ge 2$ and $N \le m_1 < m_2$ with $2\cdot 3^{m_2} \le Q_{k+1}$ such that $(3^{m_1} P_k \bmod Q_k) \not\equiv (3^{m_2} P_k \bmod Q_k) \pmod 2$.*

*Proof.* (1) Substitute $p_j = 3^j e - f_j$ into $3^j P_k - p_j Q_k$. (2) Use $p_{j+h} - 3^h p_j = \sum_{t=1}^h d_{j+t} 3^{h-t}$ and the $(4k+2)$ row recurrence (since $p_j$ is independent of $k$). (3) Expand $(3^j P_{k+1} - p_j Q_{k+1})Q_k - (3^j P_k - p_j Q_k)Q_{k+1} = 3^j(P_{k+1}Q_k - P_k Q_{k+1}) = 2(-1)^k 3^j$; any common divisor of $R_{k,j}$ and $Q_k$ divides $3^j P_k$, which is coprime to $Q_k$ since $3 \nmid Q_k$ and $\gcd(P_k, Q_k) = 1$.

(4) Set $\eta_{k,j} := 3^j |Q_k e - P_k| \in (0, 1)$ when $2\cdot 3^j \le Q_{k+1}$. For even $k$, $f_j Q_k = R_{k,j} + \eta_{k,j}$ with $R_{k,j} \in \mathbb{Z}$ and $0 < \eta_{k,j} < 1$, forcing $\lfloor f_j Q_k \rfloor = R_{k,j}$. For odd $k$, $f_j Q_k = R_{k,j} - \eta_{k,j}$ with $0 < \eta_{k,j} < 1$ (so $f_j Q_k \notin \mathbb{Z}$), forcing $\lfloor f_j Q_k \rfloor = R_{k,j} - 1$.

(5) For $k \ge 2$, $Q_k \ge 7 > 1$. Since $0 < f_j < 1$, (4) gives $0 \le R_{k,j} \le Q_k$, and $\gcd(R_{k,j}, Q_k) = 1$ excludes $0$ and $Q_k$, so $R_{k,j} \in \{1, \dots, Q_k - 1\}$ is the least nonnegative remainder $r_{k,j} = (3^j P_k) \bmod Q_k$, and $p_j = A_{k,j} := \lfloor 3^j P_k / Q_k \rfloor$. Reducing $3^j P_k = p_j Q_k + r_{k,j}$ modulo $2$ and using oddness of $3^j, P_k, Q_k$ gives
$$
r_{k,j} \equiv 1 - p_j \pmod 2.
$$
Since $p_m = 3 p_{m-1} + d_m \equiv p_{m-1} + d_m \pmod 2$, we have $r_{k,m} - r_{k,m-1} \equiv p_{m-1} - p_m \equiv d_m \pmod 2$. Because $d_m \in \{0, 1, 2\}$, $d_m \equiv 1 \pmod 2 \iff d_m = 1$. For the global equivalence, if `1` recurs after $N$, let $m_2 = \min\{t > N : d_t(e;3) = 1\}$ and $m_1 = N$; then $p_{m_2} - 3^{m_2 - N} p_N \equiv 1 \pmod 2$, so choosing $k \ge 2$ with $2\cdot 3^{m_2} \le Q_{k+1}$ gives $r_{k,N} \not\equiv r_{k,m_2} \pmod 2$. The converse is immediate since $\#\{m_1 < t \le m_2 : d_t = 1\} \equiv r_{k,m_1} - r_{k,m_2} \pmod 2$. $\square$

### 3.2 Doubled-Scale Parity-Carry Lock and Quotient-Free Odd-Count Criterion

At the doubled Padé scale $2\cdot 3^m \le Q_k Q_{k+1}$ (`Suffix.lean`), $A_{k,m} = \lfloor 3^m P_k / Q_k \rfloor$ satisfies $p_m \in \{A_{k,m},\ A_{k,m} + (-1)^k\}$. Without tracking the parity of the actual prefix $p_m$, `Suffix.lean` and `T1/proof.md` must permit the enlarged suffix language $\Lambda_{(-1)^k} = \{0,2\}^L \cup \bigl((\{0,2\}^L - (-1)^k) \bmod 3^L\bigr)$ of size $(L/2 + 1)2^L$. Keeping the actual prefix parity removes the carry ambiguity completely:

**Theorem 3.2 (Doubled-scale Parity-Carry Lock, `Paper proof`).** *Suppose $d_t(e; 3) \ne 1$ for all $N < t \le m$, where $k \ge 1$, $m \ge N$, and $2\cdot 3^m \le Q_k Q_{k+1}$. Set $L = m - N$, $A_{k,m} = \lfloor 3^m P_k / Q_k \rfloor$, and $r_{k,m} = (3^m P_k) \bmod Q_k$. Then:*
1. *Prefix parity lock:* $p_m \equiv p_N \pmod 2$.
2. *Deterministic carry resolution:* *Because $A_{k,m}$ and $A_{k,m} + (-1)^k$ have opposite parities and $A_{k,m} \equiv 1 - r_{k,m} \pmod 2$, the carry indicator $\delta_{k,m} \in \{0, 1\}$ defined by $p_m = A_{k,m} + (-1)^k \delta_{k,m}$ is uniquely determined by $r_{k,m} \bmod 2$:*
   $$
   \delta_{k,m} = (1 - r_{k,m} - p_N) \bmod 2 = \begin{cases} 0 & \text{if } r_{k,m} \not\equiv p_N \pmod 2, \\ 1 & \text{if } r_{k,m} \equiv p_N \pmod 2. \end{cases}
   $$
3. *Collapse of pivot-carry words:* $\bigl(A_{k,m} + (-1)^k \delta_{k,m}\bigr) \bmod 3^L \in \{0, 2\}^L$. *(Every candidate remainder $r_{k,m}$ has at most $2^L$, rather than $(L/2+1)2^L$, admissible suffixes modulo $3^L$.)*

*Proof.* (1) Every $d_t \in \{0, 2\}$ ($N < t \le m$) is even, so $p_m = 3^{m-N} p_N + \sum_{t=N+1}^m d_t 3^{m-t} \equiv p_N \pmod 2$. (2) By `Suffix.lean` (`padePrefix_signed_neighbor`), $p_m = A_{k,m} + (-1)^k \delta$ for some $\delta \in \{0, 1\}$. Modulo $2$, $p_N \equiv p_m \equiv A_{k,m} + \delta \equiv 1 - r_{k,m} + \delta \pmod 2$, fixing $\delta = \delta_{k,m}$. (3) The last $L$ ternary digits of $p_m$ are $d_{N+1}\cdots d_m \in \{0, 2\}^L$. $\square$

Combining Theorem 3.2(2) with the two-sided Padé error bounds (`T1/proof.md` Lemma 1.2) yields a **quotient-free criterion** at the doubled scale that inspects only the remainder $r_{k,m} = (3^m P_k) \bmod Q_k$:

**Theorem 3.3 (Quotient-free Parity-Carry Odd-Count Criterion, `Paper proof`).** *Fix $N \ge 0$, $k \ge 2$, and $m > N$ with $2\cdot 3^m \le Q_k Q_{k+1}$. Put $r_{k,m} = (3^m P_k) \bmod Q_k$,*
$$
\eta^+_{k,m} := \left\lceil \frac{2\cdot 3^m}{Q_{k+1}} \right\rceil, \qquad
\eta^-_{k,m} := \left\lfloor \frac{2\cdot 3^m (Q_{k+2} - Q_k)}{Q_{k+1} Q_{k+2}} \right\rfloor.
$$
*Suppose either:*
- *$k$ is **even**, and $\bigl(r_{k,m} \equiv p_N \pmod 2 \text{ and } r_{k,m} \le Q_k - \eta^+_{k,m}\bigr)$ or $\bigl(r_{k,m} \not\equiv p_N \pmod 2 \text{ and } r_{k,m} \ge Q_k - \eta^-_{k,m}\bigr)$; or*
- *$k$ is **odd**, and $\bigl(r_{k,m} \equiv p_N \pmod 2 \text{ and } r_{k,m} \ge \eta^+_{k,m}\bigr)$ or $\bigl(r_{k,m} \not\equiv p_N \pmod 2 \text{ and } r_{k,m} \le \eta^-_{k,m}\bigr)$.*

*Then $p_m \not\equiv p_N \pmod 2$, and therefore **the number of ternary `1`s of $e$ in positions $N + 1, \dots, m$ is odd (in particular $\ge 1$)**.*

*Proof.* Set $\theta = 3^m |e - P_k/Q_k|$. By `T1/proof.md` Lemma 1.2, $\eta^-_{k,m} \le Q_k \theta < \frac{2\cdot 3^m}{Q_{k+1}} \le \eta^+_{k,m}$ (with strict inequality $Q_k \theta > \eta^-_{k,m}$ because $\frac{2\cdot 3^m}{Q_{k+1}}(1 - \frac{Q_k}{Q_{k+2}}) < Q_k \theta$). For even $k$, $3^m e = A_{k,m} + \frac{r_{k,m} + Q_k \theta}{Q_k}$: if $r_{k,m} \le Q_k - \eta^+_{k,m}$ then $r_{k,m} + Q_k \theta < Q_k$, so $p_m = A_{k,m} \equiv 1 - r_{k,m} \pmod 2$; if $r_{k,m} \ge Q_k - \eta^-_{k,m}$ then $r_{k,m} + Q_k \theta > Q_k$, so $p_m = A_{k,m} + 1 \equiv r_{k,m} \pmod 2$. In both stated parity subcases for even $k$, $p_m \equiv 1 - p_N \not\equiv p_N \pmod 2$. The proof for odd $k$ from $3^m e = A_{k,m} + \frac{r_{k,m} - Q_k \theta}{Q_k}$ is symmetric. Finally, $p_m - 3^{m-N} p_N = \sum_{t=N+1}^m d_t 3^{m-t} \equiv \#\{N < t \le m : d_t = 1\} \pmod 2$. $\square$

*Worked finite illustration (`[native.py](native.py)` §§3–4).* Across $276$ doubled-scale band checks ($2 \le k \le 25$, $m \in [m_k - 3, m_k]$), Theorem 3.3 directly certifies an odd count of ternary `1`s on $136$ bands without inspecting any base-3 digits of $A_{k,m}$. At $k = 5$ ($Q_5 = 18{,}089$, $m_5 = 18$, $N = 0$), scanning all $18{,}088$ unit predecessors $r \in (\mathbb{Z}/Q_5\mathbb{Z})^\times$ leaves $1$ survivor in `Suffix.lean`'s $\Lambda_-$, whereas Theorem 3.2 + the Archimedean borrow check leaves **$0$ survivors** even at backward depth $m_{\text{back}} = 0$.

### 3.3 Precise Finite-Row Cantor Obstruction

Why cannot any algebraic identity, shared-tail congruence, or actual-quotient valuation law on **finitely many** Padé rows $0 \le t \le k$ force a contradiction against infinite omission after $N$, unless row $k$ already witnesses omission failure on $(N, m_k + 1]$?

**Theorem 3.4 (Finite-row Cantor realizability, `Paper proof`).** *Fix $k \ge 1$ and $N \ge 0$, and let $I_k$ be the open interval between $\frac{P_k}{Q_k}$ and $\frac{P_{k+1}}{Q_{k+1}}$. Suppose $I_k \cap 3^{-N}(\mathbb{Z} + C) \ne \emptyset$, where $C \subset [0, 1]$ is the middle-thirds Cantor set (equivalently, the row-$k$ open Padé bracket does not already lie inside a single middle-third gap after cut $N$). Then there exists $M > N$ such that $I_k$ contains an **uncountable compact set of Hausdorff dimension $\log_3 2$** of irrational numbers $y \ne e$, every one of which:*
1. *omits ternary digit `1` forever after cut $N$ ($\forall t > N,\ d_t(y; 3) \in \{0, 2\}$);*
2. *shares a common depth-$M$ greedy prefix $\lfloor 3^j y \rfloor = \lfloor 3^j x_0 \rfloor$ ($0 \le j \le M$) and obeys every infinite-tail parity, 2-adic, and 3-adic constraint of an omitting prefix; and*
3. *satisfies the exact signed Padé error inequalities $0 < (-1)^t(Q_t y - P_t) < \frac{2}{Q_{t+1}}$ **with the actual initialized signed factorial sums $(P_t, Q_t)$** for every $0 \le t \le k$.*

*Proof.* Choose $x_0 \in I_k \cap 3^{-N}(\mathbb{Z} + C)$. Since $I_k$ is open, choose an integer $M > N$ with $3^{-M} < \operatorname{dist}(x_0, \partial I_k)$. Because $3^N x_0 \in \mathbb{Z} + C$, we may write $x_0 = \frac{M_0 + z}{3^M}$ for an integer $M_0$ whose last $M - N$ ternary digits belong to $\{0, 2\}$ and some $z \in C \subset [0, 1]$. Then the entire closed cylinder $\overline{J} = \bigl[\frac{M_0}{3^M},\ \frac{M_0 + 1}{3^M}\bigr]$ lies inside $(x_0 - 3^{-M}, x_0 + 3^{-M}) \subset I_k$, so the affine Cantor copy $K_J := \frac{M_0 + C}{3^M} \subset \overline{J} \subset I_k$ has Hausdorff dimension $\log_3 2$. Removing countably many rationals and $\{e\}$ from $K_J$ preserves dimension $\log_3 2$. Every $y \in K_J \setminus (\mathbb{Q} \cup \{e\})$ omits `1` after $N$ and lies in $I_k$; because the intervals $I_0 \supset I_1 \supset \dots \supset I_k$ nest (`ClassicalDigitObstructions.lean`, since $\frac{P_{t+1}}{Q_{t+1}} - \frac{P_t}{Q_t} = \frac{2(-1)^t}{Q_t Q_{t+1}}$ alternates with strictly decreasing magnitudes), $I_k \subset \bigcap_{t=0}^k \{y : 0 < (-1)^t(Q_t y - P_t) < 2/Q_{t+1}\}$. $\square$

---

## 4. Candidate A2(4): Doubled-Scale $3^L$ Cancellation and the Kloosterman Narrowing Ceiling

We now answer Brief (archived separately) §6 A2(4) quantitatively for any fixed $s \in \{1, 2\}$ and fixed cut $N \ge 0$. Set $q = Q_k$, $r_e = Q_{k-1}$, and $d = 2(-1)^{k+1}$.

### 4.1 Algebraic Cancellation of $3^L$ at the Doubled Scale

**Proposition 4.1 (Hyperbola reduction at the doubled scale, `Paper proof`).** *Let $m = N + L$ satisfy $2 s 3^m \le Q_k Q_{k+1}$ ($k \ge 2$). For any unit predecessor $r \in (\mathbb{Z}/q\mathbb{Z})^\times$ and any numerator $P'_k$ with $r P'_k \equiv d \pmod q$, define $u \in \{1, \dots, q - 1\}$ by*
$$
r \, u \equiv d \, s \, 3^N \pmod q.
$$
*Then $(3^N s P'_k) \bmod q = u$ (independent of $L$), and the width-$L$ rational suffix $S_L(\lfloor 3^{N+L} s P'_k / q \rfloor)$ equals the integer*
$$
a_u := \left\lfloor \frac{3^L u}{q} \right\rfloor \in \{0, 1, \dots, 3^L - 1\},
$$
*i.e., the first $L$ fractional ternary digits of the reduced proper fraction $u/q \in (0, 1)$.*

*Proof.* Multiply $r P'_k \equiv d \pmod q$ by $s 3^N$: $r(s 3^N P'_k) \equiv d s 3^N \equiv r u \pmod q$. Since $\gcd(r, q) = 1$ and $\gcd(d s 3^N, q) = 1$ (as $\gcd(q, 6) = 1$), cancelling $r$ gives $s 3^N P'_k = B q + u$ for an integer $B$ and $1 \le u < q$. Multiplying by $3^L / q$ gives $\frac{3^{N+L} s P'_k}{q} = 3^L B + \frac{3^L u}{q}$, so $\lfloor 3^{N+L} s P'_k / q \rfloor \bmod 3^L = \lfloor 3^L u / q \rfloor$. $\square$

### 4.2 Exact Kloosterman Survivor Bound and Breakdown at $2\alpha + \gamma \ge 1/2$

Constrain $r$ to the backward continuant interval $I_{k, m_{\text{back}}}$ of depth $m_{\text{back}} = \lfloor \alpha k \rfloor$ ($0 \le \alpha \le 1/2$, width $W = q^{1 - 2\alpha + o(1)}$, `T2/proof.md` §2) and congruence $r \equiv r_e \pmod M$ ($\gcd(M, q) = 1$, $M = q^{\gamma + o(1)}$), containing $X = W/M + O(1) = q^{\max(0, 1 - 2\alpha - \gamma) + o(1)}$ progression points.

**Theorem 4.2 (Optimal Cantor-majorant Kloosterman upper bound and $\sqrt{q}$ barrier, `Paper proof` using Weil–Kloosterman `External input`).** *Let $N_{\text{omit}}(k, m_{\text{back}}, M, L)$ count units $r \in I_{k, m_{\text{back}}}$ with $r \equiv r_e \pmod M$ whose doubled-scale suffix $a_u = \lfloor 3^L u / q \rfloor$ ($L = m_k - N$, $3^L = q^{2+o(1)}$) lies in $\Lambda_{(-1)^k}$ (or satisfies the stricter $s=1$ parity-locked $\{0,2\}^L$ test of Theorem 3.2).*
1. *Deterministic single-scale cap (no Kloosterman):* *Truncating $a_u$ to its first $L_1 = \lceil \log_3 q \rceil$ places leaves at most $(L_1 + 2) 2^{L_1 - 1}$ omitting prefixes (at most $2^{L_1}$ under Theorem 3.2), and since $3^{-L_1} < 1/q$, each prefix cylinder contains at most one fraction $u/q$. Hence among all $q - 1$ units, at most $O(q^{\log_3 2} \log q)$ values of $r$ survive.*
2. *Kloosterman narrowing bound for $2\alpha + \gamma < 1/2$:* *Filtering by the first $L_* = \lfloor \beta_* \log_3 q \rfloor$ trits with optimal exponent $\beta_* := \frac{1}{2} - 2\alpha - \gamma \in (0, 1/2]$ yields*
   $$
   N_{\text{omit}}(k, m_{\text{back}}, M, L) \le q^{\frac{1}{2} + \left(\frac{1}{2} - 2\alpha - \gamma\right)\log_3 2 + o(1)}
   = X \cdot q^{-\left(\frac{1}{2} - 2\alpha - \gamma\right)(1 - \log_3 2) + o(1)}.
   $$
   *Thus a vanishing proportion of the admissible box survives whenever $2\alpha + \gamma < 1/2$.*
3. *Non-survival of the upper bound as $X \to 1$:* *For every choice of filter depth $\beta_* \ge 0$, the Weil–Kloosterman error term on $r u \equiv d s 3^N \pmod q$ has size $q^{1/2 + \beta_* \log_3 2 + o(1)} \ge q^{1/2 + o(1)}$. Once $2\alpha + \gamma \ge 1/2$ (where $X \le q^{1/2+o(1)}$, and in particular when $2\alpha + \gamma > 1$ narrows the admissible set to the single true predecessor $\{r_e\}$, $X = 1$), the Kloosterman upper bound exceeds the trivial cardinality bound $N_{\text{omit}} \le X$ and cannot exclude one surviving point. Averaging over $k \le K$ via the large sieve adds at most $K = O(\frac{\log Q_K}{\log\log Q_K}) = Q_K^{o(1)}$ terms of super-exponentially separated moduli $Q_k$, yielding no power saving below $Q_k^{1/2}$.*

*Proof.* (1) If $a_u \in \Lambda_\pm$ at width $L \ge L_1$, its length-$L_1$ prefix has at most one `1`, so belongs to $\{0,2\}^{L_1}$ or has a unique `1` ($2^{L_1} + L_1 2^{L_1 - 1}$ words). Each depth-$L_1$ cylinder $[w/3^{L_1}, (w+1)/3^{L_1})$ has width $3^{-L_1} < 1/q$, so contains at most one $u/q$.

(2)–(3) Let $\psi_+ \in C_c^\infty((-1/4, 5/4))$ satisfy $0 \le \psi_+ \le 1$ and $\psi_+ \equiv 1$ on $[0, 1]$. For $0 < \beta_* \le 1/2$ ($3^{L_*} = q^{\beta_* + o(1)} \ll q$), every omitting $a_u$ has its length-$L_*$ prefix $w_* = \lfloor 3^{L_*} u / q \rfloor$ in a set $\mathcal{W}_{L_*}$ of size $\le (L_* + 2) 2^{L_* - 1} = q^{\beta_* \log_3 2 + o(1)}$, so $G_+(t) := \sum_{w \in \mathcal{W}_{L_*}} \psi_+(3^{L_*} t - w) \pmod 1$ satisfies $G_+(u/q) \ge 1$ on every survivor. By the 3-way cosine lift (`T2/proof.md` §4), $\widehat{G}_+(0) = \|\psi_+\|_1 |\mathcal{W}_{L_*}| 3^{-L_*} = q^{-\beta_*(1 - \log_3 2) + o(1)}$, $\sum_{n \in \mathbb{Z}} |\widehat{G}_+(n)| \ll |\mathcal{W}_{L_*}| = q^{\beta_* \log_3 2 + o(1)}$, and $|\widehat{G}_+(n)| \ll_B |\mathcal{W}_{L_*}| 3^{-L_*} (1 + |n|/3^{L_*})^{-B}$. Expanding $\sum_{x \in I'} G_+(d s 3^N M^{-1} x^{-1} / q)$ over the cyclic progression image $I'$ ($|I'| = X$) and applying Iwaniec–Kowalski Cor. 11.12 ($|S(u, v; q)| \le \tau(q)\sqrt{q \gcd(u, v, q)}$) as in `T2/proof.md` §§3–4 gives:
- zero mode ($u_1 = 0, n = 0$): $\frac{\varphi(q)}{q} X \widehat{G}_+(0) = q^{1 - 2\alpha - \gamma - \beta_*(1 - \log_3 2) + o(1)}$;
- Ramanujan modes ($u_1 = 0, n \ne 0$): $\ll \frac{X}{q} |\mathcal{W}_{L_*}| 3^{-L_*} \tau(q) 3^{L_*} = \frac{X}{q} \tau(q) |\mathcal{W}_{L_*}| = q^{\beta_* \log_3 2 - 2\alpha - \gamma + o(1)}$;
- Kloosterman modes ($u_1 \ne 0$): $\ll q^{1/2 + o(1)} \sum_{n \in \mathbb{Z}} |\widehat{G}_+(n)| = q^{1/2 + \beta_* \log_3 2 + o(1)}$.

Equating $1 - 2\alpha - \gamma - \beta_*(1 - \log_3 2) = \frac{1}{2} + \beta_* \log_3 2$ uniquely selects $\beta_* = \frac{1}{2} - 2\alpha - \gamma$ when $2\alpha + \gamma < 1/2$ (making the Ramanujan term $q^{\beta_* \log_3 2 - 2\alpha - \gamma} \le q^{1/2 + \beta_* \log_3 2}$ subordinate as well). Increasing $\beta_*$ above $1$ into the doubled scale only increases $\sum |\widehat{G}_+(n)|$ while Proposition 4.1 shows the underlying modular hyperbola mod $q$ is unchanged. $\square$

---

## 5. Secondary Objective for Binary *e* (Candidate A4): Tate Analyticity, Tower Elimination, and Tate-Series Blindness

We adopt the conventions of Phase 67 `reviews/phase67/E/proof.md`: binary change positions $t_1 < t_2 < \cdots$ of $e$, gaps $g_j = t_{j+1} - t_j$, balanced index $\kappa(T) = \max\{k : Q_k^2 \le 2^T\}$, and distance-$r$ shadow blocks ($T = t_{j+r+1} \ge 4 t_j$, $u = t_j$, $v = t_{j+r}$, $G = v - u > v/2$), where $Q_\kappa \equiv \tau := (-1)^\kappa \beta' c^{-1} \pmod{2^G}$ with odd signed gap sum $c$ ($|c| < 2^{v - t_{j+1}}$) and $|\beta'| < 3\cdot 2^{(v - g_{j+r})/2}$.

### 5.1 Restricted-Analytic Tate Series and Direct Factorial Proof of the 2-Adic Isometry

Phase 67 `E/proof.md` §7.2 identified the missing structural property beyond the 2-adic isometry as *"the restricted-analytic structure of $k \mapsto Q_k \in \mathbb{Z}_2$"*. Proposition 1.1 yields this structure explicitly with linear 2-adic coefficient decay:

**Theorem 5.1 (Tate-algebra analyticity and self-contained 2-adic isometry, `Paper proof`).** *For each $\rho \in \{0, 1, 2, 3\}$ and $t \in \mathbb{Z}_2$, set $f_\rho(t) := (-1)^\rho \widetilde{\mathcal{Q}}(4t + \rho)$ (so $f_\rho(n) = Q_{4n+\rho}$ for all $n \in \mathbb{Z}_{\ge 0}$). Then*
$$
f_\rho(t) = \sum_{m=0}^\infty c_{\rho,m}\, t^m \in \mathbb{Z}_2\langle t \rangle
$$
*converges in the Tate algebra $\mathbb{Z}_2\langle t \rangle$, with $c_{\rho,0} = Q_\rho$,*
$$
v_2(c_{\rho,1}) = 3, \qquad v_2(c_{\rho,2}) \ge 4, \qquad v_2(c_{\rho,m}) \ge m + 1 \quad (\forall m \ge 1).
$$
*Consequently, for all distinct $t, s \in \mathbb{Z}_2$, $v_2(f_\rho(t) - f_\rho(s)) = 3 + v_2(t - s)$, i.e., $v_2(Q_k - Q_l) = 1 + v_2(k - l)$ whenever $k \ne l$ and $k \equiv l \pmod 4$.*

*Proof.* Write $f_\rho(t) = (-1)^\rho \sum_{r=0}^\infty u_r(t)$ where $u_r(t) = \frac{(-1)^r}{r!} \prod_{j=0}^{2r-1}(4t + \rho + r - j) = \sum_{m=0}^{2r} c_{\rho,m}^{(r)} t^m$. Let $I_r = \{\rho + r, \rho + r - 1, \dots, \rho - r + 1\}$ ($2r$ consecutive integers); then
$$
c_{\rho,m}^{(r)} = (-1)^r \frac{4^m}{r!}\, e_{2r - m}(I_r).
$$
For every subset $T \subset I_r$ of cardinality $2r - m$: if $0 \in T$, $\prod_{z \in T} z = 0$; if $0 \notin T$, then for each $j \ge 1$, $I_r$ contains at least $\lfloor 2r / 2^j \rfloor$ multiples of $2^j$, so removing $I_r \setminus T$ ($m$ elements) leaves at least $\max(0, \lfloor 2r / 2^j \rfloor - m)$ nonzero multiples of $2^j$ in $T$. Taking $j = 1, 2$ gives
$$
v_2\bigl(e_{2r-m}(I_r)\bigr) \ge \max(0, r - m) + \max\bigl(0, \lfloor r/2 \rfloor - m\bigr).
$$
Using $v_2(r!) = r - s_2(r)$ ($r \ge 1$, $s_2(r) \ge 1$):
- if $m/2 \le r \le m$: $v_2(c_{\rho,m}^{(r)}) \ge 2m - r + s_2(r) \ge m + 1$;
- if $m < r \le 2m$: $v_2(c_{\rho,m}^{(r)}) \ge 2m - r + s_2(r) + (r - m) = m + s_2(r) \ge m + 1$;
- if $r > 2m$: $v_2(c_{\rho,m}^{(r)}) \ge 2m - r + s_2(r) + (r - m) + (\lfloor r/2 \rfloor - m) = \lfloor r/2 \rfloor + s_2(r) \ge m + 1$, and $\lfloor r/2 \rfloor + s_2(r) \to \infty$ as $r \to \infty$.

Hence $c_{\rho,m} := (-1)^\rho \sum_{r=\lceil m/2 \rceil}^\infty c_{\rho,m}^{(r)}$ converges in $\mathbb{Z}_2$ with $v_2(c_{\rho,m}) \ge m + 1$ for all $m \ge 1$ (giving $\ge 4$ for all $m \ge 3$). At $m = 1$, terms with $r \ge 5$ have $v_2 \ge \lfloor r/2 \rfloor + s_2(r) \ge 4$, and direct evaluation of $1 \le r \le 4$ modulo $16$ (`[native.py](native.py)` §5) yields $c_{\rho,1} \equiv 8 \pmod{16}$, so $v_2(c_{\rho,1}) = 3$. At $m = 2$, the only summands with bound $3$ are $r = 2$ and $r = 4$ (since $r=1$ has $v_2(-16)=4$, $r=3$ has $v_2 \ge 2(2)-1+(3-2)=4$, and $r \ge 5$ has $\lfloor r/2 \rfloor + s_2(r) \ge 4$); both $r=2$ and $r=4$ evaluate to $8 \pmod{16}$, so $8 + 8 \equiv 0 \pmod{16}$ and $v_2(c_{\rho,2}) \ge 4$.

Finally, for $t \ne s \in \mathbb{Z}_2$, write $f_\rho(t) - f_\rho(s) = (t - s)\bigl(c_{\rho,1} + \sum_{m=2}^\infty c_{\rho,m}\sum_{a=0}^{m-1} t^a s^{m-1-a}\bigr)$. Because $v_2(c_{\rho,1}) = 3$ while every $m \ge 2$ term in parentheses has $v_2 \ge v_2(c_{\rho,m}) \ge 4$, the ultrametric equality gives $v_2(f_\rho(t) - f_\rho(s)) = 3 + v_2(t - s)$. $\square$

### 5.2 Involution Root Theorem and Complete Elimination of the $\log^* X$ Tower on $\{\pm Q_l\}$

**Theorem 5.2 (Negative-index roots and finiteness on the symmetric Padé family, `Paper proof`).** *For every $\rho \in \{0, 1, 2, 3\}$ and $t \in \mathbb{Z}_2$, Proposition 1.1 implies*
$$
f_{3 - \rho}(-1 - t) = -f_\rho(t).
$$
*Consequently, for every $l \ge 0$ and every $\kappa \ge 0$:*
1. *If $\kappa \equiv l \pmod 4$ ($\kappa \ne l$), $v_2(Q_\kappa - Q_l) = 1 + v_2(\kappa - l) \le 1 + \log_2(\kappa + 1)$.*
2. *If $\kappa + l \equiv 3 \pmod 4$, $v_2(Q_\kappa + Q_l) = 1 + v_2(\kappa + 1 + l) \le 1 + \log_2(\kappa + l + 1)$.*
3. *In particular, taking $l \in \{0, 1\}$ ($Q_0 = Q_1 = 1$) covers **all four** residue classes of $\kappa \pmod 4$:*
   $$
   v_2(Q_\kappa - 1) = \begin{cases} 1 + v_2(\kappa) & (\kappa \equiv 0 \bmod 4), \\ 1 + v_2(\kappa - 1) & (\kappa \equiv 1 \bmod 4), \end{cases}
   \qquad
   v_2(Q_\kappa + 1) = \begin{cases} 1 + v_2(\kappa + 2) & (\kappa \equiv 2 \bmod 4), \\ 1 + v_2(\kappa + 1) & (\kappa \equiv 3 \bmod 4). \end{cases}
   $$
4. **Tower elimination:** *Every distance-$r$ fourfold shadow block ($t_{j+r+1} \ge 4 t_j$, $r \ge 1$) satisfying $\beta' = \pm c$ (equivalently $\tau = \pm 1$) has $v = t_{j+r} \le 11$. For $r = 1$ (adjacent changes, $c = \pm 1$), since $Q_\kappa \equiv \pm 1 \pmod 8$ excludes $|\beta'| \in \{3, 5\}$, **there are zero fourfold shadow blocks with $|\beta'| < 7$ for all $v \ge 12$** (and zero on $\kappa \equiv 2 \bmod 4, \tau = +7$ or $\kappa \equiv 1 \bmod 4, \tau = -7$ for $v \ge 13$ via $Q_2 = 7$), replacing the $O(1 + \log^* X)$ tower bound of Phase 66 Theorem S and Phase 67 `E/proof.md` Theorem 3 by $0$ above $v = 11$.*

*Proof.* Using $\widetilde{\mathcal{Q}}(-1-x) = \widetilde{\mathcal{Q}}(x)$ at $x = 4t + \rho$ gives $-1 - x = 4(-1 - t) + (3 - \rho)$, so
$$
f_{3-\rho}(-1 - t) = (-1)^{3-\rho} \widetilde{\mathcal{Q}}(-1 - x) = -(-1)^\rho \widetilde{\mathcal{Q}}(x) = -f_\rho(t).
$$
Setting $t = \lfloor l/4 \rfloor, \rho = l \bmod 4$ evaluates $-Q_l = f_{3-(l\bmod 4)}(-\lfloor l/4 \rfloor - 1)$. Applying Theorem 5.1 between $n = \lfloor \kappa/4 \rfloor$ and $s = -\lfloor l/4 \rfloor - 1$ when $\kappa \equiv 3 - l \pmod 4$ yields $v_2(Q_\kappa - (-Q_l)) = 3 + v_2(n + \lfloor l/4 \rfloor + 1) = 1 + v_2(\kappa + 1 + l)$, proving (2) and (3). For (4), `E/proof.md` Theorems 2–3 give $G = v - u > v/2$ and $\kappa \le T/2 \le v$; if $\tau = \pm 1$, $Q_\kappa \equiv \tau \pmod{2^G}$ forces $\tau \equiv Q_\kappa \pmod 8$ (matching the signs in (3)) and $v/2 < G \le v_2(Q_\kappa - \tau) \le 1 + \log_2(v + 2)$, which fails for every integer $v \ge 12$ ($12/2 = 6 > 1 + \log_2 14$). $\square$

### 5.3 Sharp Escape Regime and Upgraded Tate-Algebra Blindness Obstruction

Why cannot an amortized inequality across change indices, or even the full Tate-algebra restricted analyticity of Theorem 5.1, discard the remaining unbounded-coordinate shadow blocks?

1. **Linear height and span on geometric escape schedules (`Paper proof`).** Let $(t_m)_{m \ge 1}$ be any increasing integer sequence with $g_m = t_{m+1} - t_m \in [\lambda_1 t_m,\ \lambda_2 t_m]$ where $0 < \lambda_1 \le \lambda_2 < 1$ (obeying the GF-476 eventual run cap $g_m < t_m$ while having $T_2(N) \asymp \log N$). Choose $s = r + 1 \ge \lceil \frac{\log 4}{\log(1+\lambda_1)} \rceil$ ($r \ge 2$). Then **every** index $j \ge 1$ satisfies $t_{j+s} \ge (1+\lambda_1)^s t_j \ge 4 t_j$, while simultaneously at every $j$:
   - the intervening span is $B_j = t_{j+r} - t_{j+1} \ge \bigl(1 - (1+\lambda_1)^{-(r-1)}\bigr) v_j \asymp v_j$ (linear in $v_j$); and
   - the permitted Archimedean coordinate box has half-width $3\cdot 2^{(v_j - g_{j+r})/2} \ge 3\cdot 2^{\frac{1-\lambda_2}{2} v_j}$ (log-height linear in $v_j$).
   Hence no averaging or telescoping over $j$ can force sublinear log-height or sublinear span on a geometric schedule.

2. **Tate-Algebra Blindness Theorem (upgrading `E/proof.md` Proposition 5 / O2, `Paper proof` + `Finite certificate`).** Phase 67 `E/proof.md` Proposition 5 perturbed $Q_k$ arbitrarily above bit $w$, breaking analyticity. We prove that **even preserving the full Tate-algebra analyticity and coefficient valuations of Theorem 5.1 (and hence the global 2-adic isometry on all of $\mathbb{Z}_2$) is still insufficient**:

**Theorem 5.3 (Tate-algebra blindness along odd geometric schedules, `Paper proof`).** *Let $1 \le n_1 < n_2 < \cdots$ be any sequence of odd positive integers and $4 = G_0 < G_1 < G_2 < \cdots$ any strictly increasing sequence of integer precisions. There exists a restricted power series $\tilde{f}(t) = \sum_{m=0}^\infty \tilde{c}_m t^m \in \mathbb{Z}_2\langle t \rangle$ with integer coefficients satisfying*
$$
\tilde{c}_0 = 1, \qquad \tilde{c}_1 = 8 \ \bigl(v_2(\tilde{c}_1) = 3\bigr), \qquad \tilde{c}_2 = 0 \ \bigl(v_2(\tilde{c}_2) = \infty \ge 4\bigr), \qquad v_2(\tilde{c}_m) \ge m + 1 \quad (\forall m \ge 1)
$$
*(so $v_2(\tilde{f}(t) - \tilde{f}(s)) = 3 + v_2(t - s)$ for all $t \ne s \in \mathbb{Z}_2$), such that for every stage $i \ge 1$, the centered residue $\beta'_i \in (-2^{G_i - 1}, 2^{G_i - 1})$ of $\tilde{f}(n_i) \pmod{2^{G_i}}$ satisfies*
$$
|\beta'_i| < 2^{G_{i-1} - 1}.
$$
*In particular, on any geometric schedule where $G_{i-1} \le \frac{1-\lambda_2}{2} v_i$ (e.g. $v_i / v_{i-1} \ge \frac{2}{1-\lambda_2}$), $|\beta'_i|$ lies strictly inside the Archimedean shadow box $3\cdot 2^{(v_i - g'_i)/2}$ at every stage $i \ge 1$ even with unit multiplier $c_i = 1$.*

*Proof.* Construct $\tilde{c}_m$ inductively by stages $i = 1, 2, \dots$, keeping $\tilde{c}_m = 0$ outside $\{0, 1\} \cup \{G_{j-1} - 1 : j \ge 1\}$. Before stage $i$, $\tilde{c}_0, \dots, \tilde{c}_{G_{i-1}-2}$ are fixed. Put $S_{i-1}(t) = \sum_{m=0}^{G_{i-1}-2} \tilde{c}_m t^m$, let $\beta'_i \in (-2^{G_{i-1}-1}, 2^{G_{i-1}-1})$ be the unique centered residue of the odd integer $S_{i-1}(n_i)$ modulo $2^{G_{i-1}}$, and write $\beta'_i - S_{i-1}(n_i) = 2^{G_{i-1}} W_i$ ($W_i \in \mathbb{Z}$). Set $m_* := G_{i-1} - 1 \ge 3$. Because $n_i$ is odd, $\gcd(n_i^{m_*}, 2^{G_i - G_{i-1}}) = 1$; choose $u_i \in \{0, \dots, 2^{G_i - G_{i-1}} - 1\}$ with $u_i n_i^{m_*} \equiv W_i \pmod{2^{G_i - G_{i-1}}}$, define $\tilde{c}_{m_*} := 2^{G_{i-1}} u_i$ (which satisfies $v_2(\tilde{c}_{m_*}) \ge G_{i-1} = m_* + 1$), and set $\tilde{c}_m := 0$ for $G_{i-1} \le m \le G_i - 2$. Then:
1. for all $1 \le j < i$, $2^{G_j} \mid 2^{G_{i-1}} \mid \tilde{c}_{m_*}$, so earlier congruences $\tilde{f}(n_j) \equiv \beta'_j \pmod{2^{G_j}}$ are undisturbed;
2. at $n_i$, $S_i(n_i) = S_{i-1}(n_i) + 2^{G_{i-1}} u_i n_i^{m_*} \equiv S_{i-1}(n_i) + 2^{G_{i-1}} W_i = \beta'_i \pmod{2^{G_i}}$, while later stages add multiples of $2^{G_i}$ and leave $\tilde{f}(n_i) \bmod 2^{G_i}$ equal to $\beta'_i$.

Since $v_2(\tilde{c}_m) \ge m + 1 \to \infty$, $\tilde{f} \in \mathbb{Z}_2\langle t \rangle$, and the proof of Theorem 5.1 gives $v_2(\tilde{f}(t) - \tilde{f}(s)) = 3 + v_2(t - s)$ globally. $\square$

**Consequence for O3.** Any proof closing binary $e$ via 2-adic Padé coordinates must exploit the **specific $P$-recursive difference equation** $Q_{k+1} = (4k+2)Q_k + Q_{k-1}$ relating the Tate coefficients $c_{\rho,m}$ to one another, not merely Tate analyticity $v_2(c_{\rho,m}) \ge m + 1$ plus the 2-adic isometry.

---

## 6. Claim Ledger (Brief (archived separately) §§3, 11) and Hail Verification Receipt

### 6.1 Round-1 and Claim-Ledger Summary

| ID | Statement | Closest prior result | First new step | Evidence label | Verdict |
|---|---|---|---|---|---|
| `A-N1` | Binomial-Mahler expansion of $P_k, Q_k$, $\mathbb{Z}_2$-involution $-1-x$, mod-16 periods $(4,8)$, mod-32 coupling, Taylor bridge $M \in [k, 2k]$ (§1) | `T1/proof.md` Lemma 1.1; `X/proof.md` Thm 3 | Re-indexing $r = k - i$ into $2^r(2r-1)!!\binom{k+r}{2r}$ and Padé degree-$[k,2k]$ vanishing at $x=1$ | `Paper proof` + `Finite certificate` | **Accepted** |
| `A-N2` | Mod-$p$ periodicity/anti-periodicity & reflection for all odd primes $p$; $\gcd(Q_k,30)=1$; 16 zero-free primes $<95$; shared-tail congruences mod $k!/(I-1)!$; rejection of `T2` $k=10$ witnesses (§2) | `T1/proof.md` mod-3 cycle (`p = 3` only); `T2/proof.md` §§7–8 | Truncation of $(2r-1)!!$ at $r \ge (p+1)/2$ over $\mathbb{Z}$ | `Paper proof` + `Finite certificate` | **Accepted** (fixed $M_0$ repairable at $\gamma=0$; $\gamma \ge 1/4$ breaks `T2` nonresonance) |
| `A-N3` | Actual-quotient laws ($R_{k,j} = \lfloor f_j Q_k \rfloor + \mathbf{1}_{k\text{ odd}}$, det $2(-1)^k 3^j$), doubled-scale Parity-Carry Lock & quotient-free odd-count criterion ($s=1$), finite-row Cantor obstruction (§3) | `A/Suffix.lean` (`Kernel-verified` two-floor language $\Lambda_\pm$) | Prefix parity invariance $p_m \equiv p_N \pmod 2$ under `{0,2}`-omission collapses opposite-parity floors $A_{k,m}, A_{k,m}+(-1)^k$ | `Paper proof` + `Finite certificate` | **Accepted** (recurrence of `1` in $e$ remains `Open`) |
| `A-N4` | Doubled-scale $3^L$ cancellation $r u \equiv d s 3^N \pmod q$, $a_u = \lfloor 3^L u/q \rfloor$; optimal filter $\beta_* = 1/2 - 2\alpha - \gamma$ and $\sqrt{q}$ Kloosterman barrier at $X \to 1$ (§4) | `T1/proof.md` §5, §8; `T2/proof.md` §§3–4 | Cancelling $3^L$ across Euclidean division of $3^L u$ by $q$ and balancing upper-majorant modes | `Paper proof` + `External input` (Weil–Kloosterman) + `Finite certificate` | **Accepted** (sharp limitation of box/Kloosterman narrowing) |
| `A-N5` | $f_\rho(t) \in \mathbb{Z}_2\langle t \rangle$ ($v_2(c_{\rho,m}) \ge m+1$), direct isometry proof, $f_{3-\rho}(-1-t) = -f_\rho(t)$, $0$ shadow blocks for $\tau = \pm 1$ ($v \ge 12$), and Tate-algebra blindness countermodel (§5) | Phase 66 Thm S & `E-lift.md`; Phase 67 `E/proof.md` Thm 3 & Prop 5 | Subset-divisibility bound on $e_{2r-m}(I_r)$, negative-index involution roots, and stagewise odd-monomial Tate interpolation | `Paper proof` + `Finite certificate` | **Accepted** (`OB-15` remains `Open`) |

### 6.2 Exact Verification Receipt on `the worker scratch directory`

`[native.py](native.py)` uses only exact Python integers and `fractions.Fraction` (zero floating-point operations or literals, and zero `assert` statements, verified by AST inspection). Replayed on `hail` (`Python 3.14.4`) in `the worker scratch directory`:

```sh
python3 -I -B native.py > normal.log
python3 -I -B -O native.py > optimized.log
cmp normal.log optimized.log
sha256sum native.py normal.log optimized.log
```

- Return codes: `0` for `normal`, `0` for `optimized`, `0` for `cmp`, and `0` bad AST nodes (`ast.Assert`, `ast.Div`, `float`).
- `native.py` SHA-256: `445292d61e4da880902e9ea23c3e40f61027cece411b0e01d00231ed339c71a7`
- `normal.log` SHA-256: `cbf47deb26aaaab261e4224e97861c1c43043c4b4cc9448aac1f5da195902e40`
- `optimized.log` SHA-256: `cbf47deb26aaaab261e4224e97861c1c43043c4b4cc9448aac1f5da195902e40`

Summary of exact checks passed:
- `71` signed factorial / Mahler-Bessel rows ($0 \le k \le 70$), `231` Taylor partial-sum window identities ($0 \le k \le 20, k \le M \le 2k$), and mod-16 / mod-32 laws across $0 \le k \le 95$;
- `1,247` prime periodicity/anti-periodicity pairs ($p < 100$), `16` certified zero-free primes $< 95$, coprime factorial ratios $M_{k,1}$ ($2 \le k \le 60$, $\gcd(k!, Q_k^\infty) = 1$ on $31/59$ rows), and 5-way rejection of both Phase 67 `T2` $k = 10$ witnesses;
- `1,971` single-denominator floor and determinant identities, `1,938` single-step remainder-parity trit-`1` equivalences, and `276` doubled-scale Parity-Carry band tests (`136` bands directly forced to have an odd count of `1`s from remainder parity/size alone, using a certified 520-term rational factorial enclosure of $e$);
- `32` doubled-scale $3^L$ hyperbola cancellation identities and full continuant-narrowing enumeration at $k = 5$ ($Q_5 = 18{,}089, m_5 = 18$, reducing full-unit survivors from $1$ in $\Lambda_-$ to $0$ under Parity-Carry Lock already at $m_{\text{back}} = 0$);
- `816` binary involution valuation identities, `1,319` Tate power-series summand checks ($v_2(c_{\rho,1}) = 3$, $v_2(c_{\rho,2}) \ge 4$, $v_2(c_{\rho,m}) \ge m + 1$), and `6` odd geometric stages ($n_i = 3^i$, $990$ global isometry pairs) of the Tate-algebra blindness countermodel.
