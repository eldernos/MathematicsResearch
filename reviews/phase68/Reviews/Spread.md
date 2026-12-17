# Review · Orbit Spread (`D/Orbits.md`) and Proposed Extensions (1)–(2)

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

Independent review sub-agent, 2026-12-13.
Read-only baseline pin: `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`research/phase-67-recurring-digits`).
Reviewed inputs: [D/Orbits.md](../D/Orbits.md), [D/orbits.py](../D/orbits.py), and baseline files `NormalityChecker/Phase60AllRadixDiscrepancy.lean` and `reviews/phase67/LP/proof.md` via `git show 2637db3b:...`. No repository edits, no git writes, no delegates.

---

## Executive Verdict

| Item | Verdict | Evidence / Scope | Key finding |
|---|---|---|---|
| **D-1** & transfer (`Orbits.md` §1) | **Accepted** | Paper proof (corollary of Phase 60/61 bridge; Krisman/Yu *External input*) | Valid as stated; `D/orbits.py` replayed byte-identically (`24f23a5e…`, body `241e2496…`). |
| **D-2** (`Orbits.md` §2) | **Accepted (with 2 minor hygiene fixes; superseded by Ext-1)** | Paper proof (elementary Borel–Cantelli) | Mass bound needs atomlessness for closed endpoints and $|I| \le 1$; one-denominator step needs $q > \max(1/|u|, 2^{1/\varepsilon})$. |
| **D-3** (`Orbits.md` §3) | **Accepted (factor-of-4 sharper bound available)** | Paper proof (exact identity) | Transport-flow pairing of positive/negative weights forces separation $\ge 2\delta/\|c\|_1$ instead of $\delta/(2\|c\|_1)$. |
| **D-4** (`Orbits.md` §3) | **Needs revision (missing $K \ne 0$ hypothesis; suboptimal BBP window)** | Paper proof + Finite certificate | Summary/Size statements omit $K \ne 0$; counterexample $(n,n+1,n+2), c=(16,-17,1)$ has $\sum c_i=0$ and polynomial denominator $O(n^8)$. BBP prime threshold improves from $(8n_{\max}+6)/3$ to $2n_{\max}+1$ ($p\equiv 1\bmod 4$) plus $p\equiv 3\bmod 4$ in $((8n_{\max}+5)/3, 4n_{\max}+3]$. |
| **Extension (1a)** (Two-sided Ridout on Ahlfors-$\delta$ measures) | **Accepted (watertight after 4 explicit technical checks)** | Paper proof (dyadic Farey spacing + Ahlfors regularity + Borel–Cantelli) | Strictly upgrades D-2 to optimal irrationality exponent $2$ AND full two-sided Ridout ($s_P(p)s_D(q)/q^{2+\varepsilon}$) on all rational-affine images. Requires $p \ne 0$, reduced fractions, a priori $|p| < 2Mq$, and lower-regularity cap $\sigma'=\min(\sigma/4, r_0')$. |
| **Extension (1b)** (Badly approximable Cantor subtrees) | **Accepted (explicit block-tree proof + exact check)** | Paper proof + Finite check | Grouping digits into blocks with $m^L \ge 4$ ($B=b^L$), scale $Q_n = B^{n/2}/\sqrt{2}$, $c = 1/(5B^2)$ discards $\le 2$ children per node (2 is actually needed when allowed digits can be adjacent), yielding uniform branching $M'=m^L-2 \ge 2$ and Ahlfors $\delta'$-regular $\mu_{\mathrm{BA}}$ with $\delta' = \frac{\log(m^L-2)}{L\log b} \to \delta$. |
| **Extension (2a)** (Unrestricted multi-cut wall, all suffix sums $K_k \ne 0$) | **Accepted and sharpened** | Paper proof (PNT in APs) + Exact `Fraction` tests | Completely removes D-4's gap qualifier when all suffix sums $K_k \ne 0$. Summing over the **pairwise-disjoint** windows improves the single-window backwards-recurrence constant $A\frac{\lambda(1-\gamma)}{(1+\lambda)^r-1}$ to $A\frac{1-\gamma}{(1+\lambda)^{r-1}}$ ($1.59\times$ to $2.44\times$ larger; recovers Phase 67 LP at $r=2$). Combining $p\equiv 1,3\pmod 4$ boosts BBP to $\frac{2/3 + 3/(1+\ln 2)}{(1+\frac{2}{3}\ln 2)^{r-2}}$ ($r \ge 2$). |
| **Extension (2b)** (Zero suffix-sum $K_k = 0$ drop) | **Accepted conditionally — requires high-block size control** | Paper proof + Exact counterexamples | If $K_1 = 0$, the exponential wall fails completely ($Q = O(n^8)$). If $K_1 \ne 0$ and $K_{k_1}=0$, the effective largest cut drops to $n_{\mathrm{eff}} = n_{k_1-1}$ and the zero-sum suffix decomposes into $O_{r,C}(1)$-span blocks $B_j$, **but** without $\sum_j \log\operatorname{den}(B_j) \le (c(r_0)-\delta)n_{\mathrm{eff}}$ (e.g. $\log n_r = o(n_{\mathrm{eff}})$), the prime-window bound fails: exact counterexamples with **$Q = 1$** are $H_{\ln 2}(5)+2H_{\ln 2}(29)-H_{\ln 2}(30)=22$ and ($\sum c_i = 0$) $H_{\ln 2}(7)-2H_{\ln 2}(9)+2H_{\ln 2}(89)-H_{\ln 2}(90)=-621$. |

**Benchmark status delta:** **Zero.** No BC, OB, BF, or EOP row changes. Ternary $1$ in $\ln 2, \pi, 2\ln 2, 2\pi$ remains **Open**.

---

## Part I · Independent Reconstruction and Critique of `D/Orbits.md`

### 1. Intake, Formal Bridge, and `orbits.py` Replay

Inspection of `NormalityChecker/Phase60AllRadixDiscrepancy.lean` at `2637db3b` confirms that `D/Orbits.md` §0 accurately quotes `SmoothBound`, `RadixApprox`, `radixHitWait_of_radixApprox`, `tendsto_radix_gap_of_smoothBound`, `tendsto_hitCount_div_log`, and `tendsto_proportional_window_hits`. The separation between the kernel-verified Lean bridge/Phase 61 compositions and the *External input* leaves (Krisman 2612.00426 v1, Yu 2612.00356 v3) is stated honestly and accurately.

Independent local replay of `python -I -B ../D\orbits.py` exited 0 and matched both reported digests identically:
- `orbits.py` SHA-256: `24f23a5e77483e0f5f410b0ecf60d850808685128e804745e59d90589414a7ae`
- stdout body SHA-256: `241e2496f68686990779e4352ed53a461ab1fda8cb7c65da333dc91651b7a085`

### 2. Audit of D-1 and the Brief's Discrepancy Transfer

- **D-1(1)–(3) are valid.** Applying the Phase 60 bridge with $b=3$ to $x' = y/2$ gives $(b-1)x' = y$ and hit threshold $1/(b+1) = 1/4$. Note that `hitCount A N` in `Phase60AllRadixDiscrepancy.lean` counts $[0, N]$ whereas D-1(2) writes $[0, N)$; the difference is $\le 1$, immaterial after dividing by $\log N$. For (3), $R_j = \lfloor 3^j y + 1/2\rfloor$ gives $e_j = 3^j y - R_j \in [-1/2, 1/2)$ and $w_{j+1} = 3e_j - e_{j+1} \in (-2, 2) \cap \mathbb{Z} = \{-1, 0, 1\}$, and $|e_j| = \|3^j y\| \ge 1/4$ implies $|w_{j+1}| \ge 3/4 - 1/2 = 1/4 > 0$ (in fact even at ties $e_j = -1/2$, since $|e_j| = 1/2 = \|3^j y\|$).
- **Discrepancy transfer (`D1-transfer`) is valid.** If $w_{j+1} = \dots = w_{j+h} = 0$, induction gives $e_{j+h} = 3^h e_j$, so $\|3^j y\| \le 3^{-h}/2$. Bad starts $j < N$ with a nonzero $w_i$ ($j < i \le j+h$) split into $i \le N$ (at most $h W(N)$ starts) and $N < i < N+h$ (all such starts lie in $[N+1-h, N-1]$, at most $h-1$ in union). Approximating the open arc $(3^{-h}/2, 1-3^{-h}/2)$ from inside by half-open intervals $[\alpha, \beta)$ avoiding the finitely many orbit points yields $N(1-D_N) \le N 3^{-h} + h W(N) + h - 1$. `Orbits.md` rightly flags that overflow starts must be counted in union, not summed per $i > N$.
- **`S(y)` vs `S(2y)` coding is exact.** For irrational $y$, $\lfloor 3^{j+1} y\rfloor \equiv \lfloor 3^j y\rfloor + d_{j+1}(y) \pmod 2$, so $\operatorname{sign}(\sin(\pi 3^j y))$ flips iff $d_{j+1}(y) = 1$. For $2y$: if $3^A(2y)$ has fractional tail $z$ using only $\{0, 2\}$, then $z/2$ uses only $\{0, 1\}$, and $(1+z)/2 = \frac{1}{2} + \frac{z}{2}$ uses only $\{1, 2\}$ (since $1/2 = \sum_{k\ge 1} 3^{-k}$, no carries); hence eventual omission of trit $1$ in $2y$ is equivalent to the tail of $y$ lying in $\{0, 1\}^\mathbb{N}$ or $\{1, 2\}^\mathbb{N}$.

### 3. Audit of D-2 (Cantor-Measure Barrier)

The proof in `D/Orbits.md` §2 is **sound**, with two minor technical omissions to repair before publication:
1. **Mass bound endpoints and scale:** A *closed* interval of length exactly $b^{-k}$ can intersect 3 closed level-$k$ $b$-adic intervals at its endpoints. The bound $\mu(I) \le 2(b|I|)^\delta$ still holds for every interval $I$ because $\mu$ is atomless (the interior $I^\circ$ meets at most 2 half-open level-$k$ intervals), and for $|I| > 1$ (where $k < 0$) it holds trivially since $\mu(I) \le 1 < 2(b|I|)^\delta$.
2. **Threshold on $q$ in "One denominator":** The choice $b^{-k} \le \sigma < b^{-k+1}$ requires $\sigma = 1/(|u|q) \le 1$ (i.e., $q \ge 1/|u|$) for $k \ge 0$, and the claim that a basic interval of length $\le \sigma$ meets at most two balls of radius $\rho$ relies on $2\rho < \sigma$ (i.e., $q > 2^{1/\varepsilon}$): then consecutive non-adjacent balls are separated by $2\sigma - 2\rho > \sigma \ge b^{-k}$, so no level-$k$ interval can touch three balls. Restricting to $q > \max(1/|u|, 2^{1/\varepsilon})$ makes the bound $\mu(\text{bad}_q) \le 4(2b^2 q^{-\varepsilon})^\delta$ completely rigorous.

As shown in Part II, Extension (1) strictly supersedes D-2 in every quantitative respect.

### 4. Audit of D-3 and D-4 (Multi-Cut Relations and Denominator Wall)

- **D-3 (sharper constant):** `D/Orbits.md` line 95 claims $\|Kx\| \ge \delta$ forces some pair with separation $\ge \delta/(2\|c\|_1)$. In fact, because $\sum c_i = 0$, the positive and negative weights each sum to $M = \|c\|_1/2$. Decomposing $\sum c_i y_i = \sum_e w_e (y_{a_e} - y_{b_e})$ via a positive transport coupling ($\sum w_e = M$) and lifting each difference to $t_e \in (-1/2, 1/2]$ with $|t_e| = \|y_{a_e} - y_{b_e}\|$ gives $\|Kx\| \le M \max_{i,j} \|y_i - y_j\|$. Hence $\|Kx\| \ge \delta$ forces a pair with
  $$\|y_i - y_j\| \ge \frac{2\delta}{\|c\|_1},$$
  a factor of $4$ sharper than `D/Orbits.md` (and exact for $r=2, c=(1,-1)$, where $\|y_1-y_2\| = \|Kx\| \ge \delta$).
- **D-4 missing hypothesis ($K \ne 0$):** The prime-divisibility Claim (line 101) holds vacuously when $K' = 0$, because $p \mid 0$ for every $p$. However, the Size estimate (line 110), the Summary table (line 12), and the $\ln 2$ analogue (line 114) all bound the killed prime product by $|K'| \le r \max|c_i| b^g$, which **requires $K \ne 0$** (never stated in D-4!). Without $K \ne 0$, the exponential bound is **false** even for $\sum c_i = 0$ and tiny gap $g = 2$:
  - **BBP counterexample:** $r = 3$, cuts $(n, n+1, n+2)$, $c = (16, -17, 1)$. Then $\sum c_i = 0$, $K = 16^n(16 - 272 + 256) = 0$, and $16 H(n) - 17 H(n+1) + H(n+2) = -c_{n+1} + c_{n+2}$, whose reduced denominator is $O(n^8)$ (exact check at $(20, 21, 22)$: $\log Q = 32.44$, vs exponential $\approx 53$).
  - **Taylor $\ln 2$ counterexample:** $r = 3$, cuts $(n, n+1, n+2)$, $c = (2, -3, 1)$. Then $\sum c_i = 0$, $K = 0$, and $2 H(n) - 3 H(n+1) + H(n+2) = -\frac{1}{n+1} + \frac{1}{n+2} = -\frac{1}{(n+1)(n+2)}$, denominator $(n+1)(n+2)$ (at $(30, 31, 32)$: $Q = 992$).
- **D-4 suboptimal BBP prime window:** `D/Orbits.md` imposes $3p > 8n_{\max}+6$ for $p \equiv 1 \pmod 4$. Reducing the BBP fractions gives odd denominator parts $8k+1, 2k+1, 8k+5, 4k+3$ ($0 \le k \le n_{\max}$). For any prime $p \equiv 1 \pmod 4$:
  - $p \mid 8k+1$ or $8k+5$ forces odd quotient $m \equiv 1 \pmod 4$, so $m = 1$ or $m \ge 5$ ($3p \equiv 3 \pmod 4$ is impossible!);
  - $p \mid 4k+3$ forces $m \equiv 3 \pmod 4$, so $m \ge 3$ and $3p \le 4n_{\max}+3$;
  - $p \mid 2k+1$ forces $p \le 2n_{\max}+1$.
  Since $\max\bigl(\frac{8n_{\max}+5}{5}, \frac{4n_{\max}+3}{3}, 2n_{\max}+1\bigr) = 2n_{\max}+1$, **every** prime $p \equiv 1 \pmod 4$ with **$2n_{\max}+1 < p \le 8n_{\max}+5$** divides a unique odd BBP denominator for $k \le n_{\max}$ (namely $8k+1$ or $8k+5$ at $k = \lfloor p/8\rfloor$). On the single common window $(2n_{\max}+1, 8n_{\min}+5]$ this already improves D-4's bound from $\exp((\frac{8}{3}-o(1))n_{\min} - (\frac{4}{3}+\ln 16)g)$ (valid for $g < 0.649 n_{\min}$) to $\exp((3-o(1))n_{\min} - (1+\ln 16)g)$ (valid for $g < \frac{3}{1+\ln 16} n_{\min} \approx 0.795 n_{\min}$). Moreover, primes **$p \equiv 3 \pmod 4$** in $((8n_{\max}+5)/3, 4n_{\max}+3]$ ALSO divide a unique odd BBP denominator (namely $4k+3$ at $k = (p-3)/4$, since $p > 2n_{\max}+1$, $3p > 8n_{\max}+5$, and $5p > 4n_{\max}+3$), with $p$-adic unit coefficient $-16^{n_i-k}/2$.

---

## Part II · Extension (1): Two-Sided Ridout on Ahlfors-$\delta$ Measures and Badly Approximable Cantor Subtrees

### 1. Exact Statement and Complete Proof of Theorem 1A

For a finite set of primes $S$ and $n \in \mathbb{Z}\setminus\{0\}$, write $s_S(n) = \prod_{r \in S} r^{v_r(n)}$ for the $S$-smooth part of $|n|$.

**Theorem 1A (Full two-sided Ridout on Ahlfors-$\delta$ measures).**
Let $\mu$ be a Borel probability measure supported on a compact set $K \subset \mathbb{R}$ that is Ahlfors $\delta$-regular for some $\delta > 0$: there exist constants $0 < c_1 \le c_2 < \infty$ and $r_0 > 0$ such that
$$c_1 r^\delta \le \mu(B(y, r)) \le c_2 r^\delta \qquad \text{for all } y \in K \text{ and } 0 < r \le r_0.$$
Then for $\mu$-almost every $y \in K$, every $u \in \mathbb{Q}\setminus\{0\}$, $v \in \mathbb{Q}$, every pair of finite prime sets $P, D$, and every $\varepsilon > 0$, there are only finitely many integer pairs $(p, q)$ with $q \ge 1$ and $p \ne 0$ such that
$$\left|(uy + v) - \frac{p}{q}\right| < \frac{s_P(p)\, s_D(q)}{q^{2+\varepsilon}}. \tag{1}$$

*Proof.* By countable intersection over $u \in \mathbb{Q}\setminus\{0\}$, $v \in \mathbb{Q}$, finite $P, D$, and $\varepsilon = 1/n$ ($n \ge 1$), it suffices to prove the statement for fixed $u, v, P, D, \varepsilon$. Let $\nu = (u\cdot + v)_* \mu$ be the pushforward probability measure supported on $K' = uK + v \subset [-M, M]$ (choosing $M \ge 1$). Then $\nu$ is Ahlfors $\delta$-regular with constants $C_1 = c_1 |u|^{-\delta}$, $C_2 = c_2 |u|^{-\delta}$, and $r_0' = |u| r_0$. Since $\delta > 0$, $\nu$ has no atoms, so $\nu(\mathbb{Q}) = 0$.

1. **Reduction to reduced fractions.** Suppose $z \in K' \setminus \mathbb{Q}$ and $(p, q)$ satisfies (1) with $g = \gcd(|p|, q) \ge 1$; write $p = g p_0, q = g q_0$ with $\gcd(|p_0|, q_0) = 1$, $p_0 \ne 0$. Because $s_P(g p_0) \le g s_P(p_0)$ and $s_D(g q_0) \le g s_D(q_0)$,
   $$\left|z - \frac{p_0}{q_0}\right| < g^{-\varepsilon} \frac{s_P(p_0)\, s_D(q_0)}{q_0^{2+\varepsilon}} \le \frac{s_P(p_0)\, s_D(q_0)}{q_0^{2+\varepsilon}}.$$
   Thus any unreduced solution gives a reduced solution $(p_0, q_0)$, and for each fixed reduced solution $(p_0, q_0)$ with $z \ne p_0/q_0$ only finitely many $g \ge 1$ can satisfy the first inequality (as $g^{-\varepsilon} \to 0$). It therefore suffices to bound reduced solutions $\gcd(p, q) = 1$, $p \ne 0$.

2. **A priori numerator bound.** Let $q \ge 2^{1/\varepsilon}$ and $z \in [-M, M]$ satisfy (1). Since $s_P(p) \le |p|$ and $s_D(q) \le q$,
   $$\frac{s_P(p)\, s_D(q)}{q^{2+\varepsilon}} \le \frac{|p|}{q^{1+\varepsilon}} = q^{-\varepsilon}\left|\frac{p}{q}\right| \le \frac{1}{2}\left|\frac{p}{q}\right|.$$
   By the triangle inequality, $|p/q| \le |z| + |z - p/q| < M + \frac{1}{2}|p/q|$, whence $|p/q| < 2M$, i.e., $|p| < 2Mq$, and the approximation radius satisfies $s_P(p)s_D(q)/q^{2+\varepsilon} < 2M q^{-\varepsilon}$.

3. **Dyadic grouping by exact smooth parts.** Fix $j \ge j_0$, where $j_0$ is chosen large enough that $2^{\varepsilon j_0} \ge \max(16, 16M/r_0')$. For a $P$-smooth positive integer $a < 2M \cdot 2^{j+1}$ and a $D$-smooth positive integer $d < 2^{j+1}$, define the group
   $$G(j; a, d) := \left\{ \frac{p}{q} \in \mathbb{Q} : \gcd(p, q) = 1,\; 2^j \le q < 2^{j+1},\; 0 < |p| < 2M\cdot 2^{j+1},\; s_P(p) = a,\; s_D(q) = d \right\}.$$
   Every $r \in P$ has $2^{v_r(a)} \le a < 2M \cdot 2^{j+1}$, so $v_r(a) \le j + 1 + \lceil \log_2(2M)\rceil$; likewise $v_r(d) \le j + 1$ for $r \in D$. Hence the number of nonempty groups $(a, d)$ at scale $j$ is at most $(j + C_M)^{|P|}(j + 2)^{|D|}$ where $C_M = 2 + \lceil \log_2(2M)\rceil$.

4. **Farey-type spacing inside a group.** Take two distinct rationals $p_1/q_1 \ne p_2/q_2$ in $G(j; a, d)$. Write $p_i = a p_i^*$ and $q_i = d q_i^*$ with $p_i^*, q_i^* \in \mathbb{Z}$. Then $p_1 q_2 - p_2 q_1 = a d (p_1^* q_2^* - p_2^* q_1^*)$ is a nonzero integer multiple of $ad$, so $|p_1 q_2 - p_2 q_1| \ge ad$. Since $q_1, q_2 < 2^{j+1}$,
   $$\left|\frac{p_1}{q_1} - \frac{p_2}{q_2}\right| \ge \frac{a d}{q_1 q_2} > \frac{a d}{2^{2j+2}} =: \sigma.$$

5. **Regularity packing bound.** Set $\rho := \frac{a d}{2^{(2+\varepsilon)j}}$; for $q \ge 2^j$ we have $\frac{ad}{q^{2+\varepsilon}} \le \rho$. Since $a \le |p| < 2M \cdot 2^{j+1}$ and $d \le q < 2^{j+1}$, we have $ad < 8M \cdot 2^{2j}$, hence $\sigma = \frac{ad}{2^{2j+2}} < 2M$ and $\rho < 8M \cdot 2^{-\varepsilon j}$. Choosing $j_0$ so that $2^{\varepsilon j_0} \ge \max(16, 16M/r_0')$ ensures both
   $$\frac{\rho}{\sigma} = 4 \cdot 2^{-\varepsilon j} \le \frac{1}{4} \qquad \text{and} \qquad 2\rho < 16M \cdot 2^{-\varepsilon j} \le r_0' \qquad (j \ge j_0).$$

   Let $X = \{x \in G(j; a, d) : B(x, \rho) \cap K' \ne \emptyset\}$, and for each $x \in X$ pick a witness $y_x \in K' \cap B(x, \rho)$. For distinct $x_1, x_2 \in X$,
   $$|y_{x_1} - y_{x_2}| \ge |x_1 - x_2| - 2\rho > \sigma - \frac{\sigma}{2} = \frac{\sigma}{2}.$$
   Let $\sigma' := \min(\sigma/4, r_0')$. Then the balls $B(y_x, \sigma')$ ($x \in X$) are pairwise disjoint, centered in $K'$, and have radius $\le r_0'$. By lower Ahlfors regularity,
   $$1 = \nu(K') \ge \sum_{x \in X} \nu(B(y_x, \sigma')) \ge |X|\, C_1 (\sigma')^\delta \implies |X| \le C_1^{-1} (\sigma')^{-\delta}.$$
   Because $\sigma < 2M$, we have $\sigma / \sigma' = \max(4, \sigma/r_0') \le \max(4, 2M/r_0') =: \Lambda$, so $|X| \le C_1^{-1} \Lambda^\delta \sigma^{-\delta}$. Meanwhile, $B(x, \rho) \subset B(y_x, 2\rho)$ with $2\rho \le r_0'$, so upper Ahlfors regularity gives $\nu(B(x, \rho)) \le C_2 (2\rho)^\delta$. Summing over $x \in X$:
   $$\nu\!\left(\bigcup_{x \in G(j; a, d)} B(x, \rho)\right) \le |X| \cdot C_2 (2\rho)^\delta \le \frac{C_2}{C_1} (2\Lambda)^\delta \left(\frac{\rho}{\sigma}\right)^\delta = \frac{C_2}{C_1} (8\Lambda)^\delta \cdot 2^{-\varepsilon \delta j}.$$

6. **Borel–Cantelli.** Summing over all $j \ge j_0$ and all $(a, d)$ gives
   $$\sum_{j \ge j_0} (j + C_M)^{|P|}(j + 2)^{|D|} \cdot \frac{C_2}{C_1}(8\Lambda)^\delta 2^{-\varepsilon \delta j} < \infty$$
   since $\varepsilon \delta > 0$. By the first Borel–Cantelli lemma, $\nu$-a.e. $z \in K'$ belongs to only finitely many bad balls. $\square$

### 2. Critique of Extension (1a): Subtle Points Required for Rigor

The proof outline in the prompt is **mathematically sound and genuinely strong**, but four load-bearing steps must be stated explicitly to avoid gaps:
1. **$p \ne 0$ and reduced fractions** are both essential: $s_P(0)$ is undefined, and distinct unreduced pairs with the same value $p/q$ would make $p_1^* q_2^* - p_2^* q_1^* = 0$.
2. **A priori bound $|p| < 2Mq$** must precede counting smooth numerators $a = s_P(p)$, otherwise $a$ is not bounded in terms of $j$.
3. **Large-$\sigma$ cap ($\sigma/4 > r_0'$):** When both $p$ and $q$ are nearly smooth ($ad \asymp 2^{2j}$), $\sigma/4$ can exceed $r_0'$ (or $\operatorname{diam}(K')$). Capping the packing radius at $\sigma' = \min(\sigma/4, r_0')$ and using $\sigma < 2M$ keeps the constant $\Lambda = \max(4, 2M/r_0')$ uniform in $(a, d)$.
4. **Lower Ahlfors regularity** is used directly (unlike D-2, which used only upper mass + cylinder counts). For any uniform Cantor digit measure with $m \ge 2$ allowed digits in base $b \ge 3$ ($\delta = \log m / \log b$), both bounds hold on $r \in (0, 1]$: for $b^{-k-1} < r \le b^{-k}$, $B(y, r)$ meets $\le 3$ level-$k$ cylinders ($\mu \le 3 b^\delta r^\delta$) and contains the level-$(k+1)$ cylinder of $y$ ($\mu \ge m^{-1} r^\delta$). Notice that *non-uniform* Bernoulli digit measures are not Ahlfors regular and are not covered by this proof.

### 3. Reconstruction & Verification of Extension (1b): Badly Approximable Cantor Subtrees

**Theorem 1B (Badly approximable subtrees with uniform branching and two-sided Ridout).**
Fix $b \ge 3$ and a nonempty allowed digit set $\mathcal{D} \subset \{0, \dots, b-1\}$ of size $m = |\mathcal{D}| \ge 2$. Choose any integer block length $L \ge 1$ such that $M := m^L \ge 4$, and put $B := b^L$, $M' := M - 2 \ge 2$, and $c := \frac{1}{5 B^2}$. Then there exists a compact Cantor subtree $K_{\mathrm{BA}} \subset K(\mathcal{D}, b)$ with uniform $B$-adic branching factor $M'$ at every level $n \ge 1$ such that:
1. Every $y \in K_{\mathrm{BA}}$ is badly approximable with $|y - p/q| \ge c/q^2$ for all $p \in \mathbb{Z}, q \ge 1$ (hence every $y \in K_{\mathrm{BA}}$ is irrational, has unique base-$b$ expansion using only digits in $\mathcal{D}$, and every rational-affine image $uy + v$ with $u = A/D \ne 0$ is badly approximable with constant $\ge c/(|A|D)$).
2. The uniform branching measure $\mu_{\mathrm{BA}}$ on $K_{\mathrm{BA}}$ is Ahlfors $\delta'$-regular with $\delta' = \frac{\log(m^L - 2)}{L \log b} \to \frac{\log m}{\log b}$ as $L \to \infty$.
3. Consequently, by Theorem 1A, $\mu_{\mathrm{BA}}$-almost every $y \in K_{\mathrm{BA}}$ avoids every digit outside $\mathcal{D}$, is badly approximable on all rational-affine images, and satisfies full two-sided Ridout (1) on all rational-affine images.

*Proof.* Let $\mathcal{A} \subset \{0, \dots, B-1\}$ be the $M$ allowed $L$-digit blocks in base $B = b^L$. Define denominator thresholds $Q_n := B^{n/2}/\sqrt{2}$ for $n \ge 0$; note $Q_0 = 1/\sqrt{2} < 1$, so $\bigcup_{n \ge 1} [Q_{n-1}, Q_n)$ covers every integer $q \ge 1$.
Start at level $1$ with any $M'$ of the $M$ allowed closed $B$-adic intervals $[a/B, (a+1)/B]$ ($a \in \mathcal{A}$). Inductively, let $I$ be any surviving closed level-$n$ interval ($n \ge 1$), of length $|I| = B^{-n}$. For any reduced rational $p/q$ with $Q_{n-1} \le q < Q_n$, the bad open ball $U(p/q) = (p/q - c/q^2, p/q + c/q^2)$ has radius
$$\rho = \frac{c}{q^2} \le \frac{c}{Q_{n-1}^2} = \frac{2c}{B^{n-1}} = \frac{2}{5 B} B^{-n} = \frac{2}{5} B^{-(n+1)}.$$
- **At most one rational hits $I$:** If two distinct rationals $x_1 = p_1/q_1, x_2 = p_2/q_2$ with $q_1, q_2 \in [Q_{n-1}, Q_n)$ both have $U(x_i) \cap I \ne \emptyset$, then
  $$|x_1 - x_2| \le |I| + 2\rho \le \left(1 + \frac{4}{5B}\right) B^{-n} < 2 B^{-n} = Q_n^{-2} < \frac{1}{q_1 q_2} \le |x_1 - x_2|$$
  (since $B \ge 5$ whenever $m^L \ge 4$), a contradiction.
- **At most two children are hit:** The diameter of that at most one bad open ball $U(x)$ is $2\rho \le \frac{4}{5} B^{-(n+1)} < B^{-(n+1)}$. An open interval of length $< B^{-(n+1)}$ can intersect at most **two** closed level-$(n+1)$ $B$-adic subintervals of length $B^{-(n+1)}$ (two non-adjacent ones are separated by at least $B^{-(n+1)}$).

Thus at least $M - 2 = M'$ of the $M$ allowed level-$(n+1)$ children of $I$ are completely disjoint from $U(p/q)$ for all $q \in [Q_{n-1}, Q_n)$; retain exactly $M'$ of them (discarding extra ones arbitrarily if fewer than 2 were hit). Every $y \in K_{\mathrm{BA}} = \bigcap_{n\ge 1} \bigcup_{I \in \mathcal{T}_n} I$ avoids all $U(p/q)$ for $q \ge 1$. Since each surviving level-$n$ interval has length $B^{-n}$ and $\mu_{\mathrm{BA}}$-mass $(M')^{-n} = (B^{-n})^{\delta'}$, the identical cylinder argument gives $(M')^{-1} r^{\delta'} \le \mu_{\mathrm{BA}}(B(y, r)) \le 3 B^{\delta'} r^{\delta'}$ for all $y \in K_{\mathrm{BA}}$ and $0 < r \le 1$. $\square$

**Critique & exact finite check:** Notice that discarding **2** children (and therefore requiring $m^L \ge 4$, i.e., $L \ge 2$ for $b = 3, 4$) is **genuinely necessary** when allowed digits can be adjacent (e.g., $b = 3, d = 2$, allowed $\{0, 1\}$). An exact rational test in Python for $b = 3, L = 2, B = 9, c = 1/405$ across levels $n = 1, \dots, 5$ ($q \in [1, 171]$) confirmed:
- $d = 1$ (allowed blocks $\{0, 2, 6, 8\}$, non-adjacent): `max_hit_rats = 1`, `max_hit_children = 1` at all 5 levels;
- $d = 2$ (allowed blocks $\{0, 1, 3, 4\}$, adjacent): `max_hit_rats = 1` at all 5 levels, and `max_hit_children = 2` at levels 3, 4, and 5.

**Barrier implication:** Extension (1) substantially deepens D-2: **neither** Roth's theorem ($\mu(y) = 2$), **nor** bad approximability (bounded partial quotients, matching $\sqrt{2}$ and $\varphi$), **nor** full two-sided Ridout on the entire rational-affine class can force a single named digit in any base $b \ge 3$.

---

## Part III · Extension (2): Removing the D-4 Cut-Span Qualifier, Exact Constants, and the Zero-Suffix-Sum Boundary

### 1. Unified Window Setup and Exact Backwards-Recurrence / Disjoint-Window Theorem

Let $0 \le n_1 < n_2 < \dots < n_r$ be $r \ge 1$ distinct ordered cuts, with nonzero integer coefficients $c_1, \dots, c_r \in \mathbb{Z}\setminus\{0\}$ bounded by $|c_i| \le C$. Set $n_0 := 0$ (or $-1$ for BBP indexing $k=0$). For each $k \in \{1, \dots, r\}$, define the $k$-th **suffix integer sum**
$$K_k := \sum_{i=k}^r c_i b^{n_i}, \qquad K'_k := \frac{K_k}{b^{n_k}} = \sum_{i=k}^r c_i b^{n_i - n_k} \in \mathbb{Z}.$$
Whenever $K'_k \ne 0$, we have the uniform loss bound
$$\log |K'_k| \le (n_r - n_k)\log b + \log(r C). \tag{2}$$
Let $Q^{\mathrm{odd}}$ denote the odd part of the reduced denominator of $L := \sum_{i=1}^r c_i H(n_i) \pmod 1$.

Consider a prime family indexed by $k = 1, \dots, r$ whose **pairwise-disjoint** fresh windows $W_k$ satisfy:
- every $p \in W_k$ divides a unique denominator in $H(n_i)$ for $i \ge k$ (with a $p$-adic unit coefficient times $b^{n_i - m}$) and divides no denominator in $H(n_i)$ for $i < k$, so **$p \mid Q^{\mathrm{odd}} \iff p \nmid K'_k$**;
- by the prime number theorem (in arithmetic progressions, with error uniform over $t \le 8n_r + 5$ for fixed $r$), the log-mass of $W_k$ is $A\bigl(x_k - \max(\gamma, x_{k-1})\bigr)_+ n_r - o_r(n_r)$, where $x_k := n_k / n_r \in [0, 1]$ ($x_0 = 0, x_r = 1$).

The three constant-slope models (plus the piecewise-linear combined BBP model below) are:
1. **Taylor $\ln 2$ ($b = 2$, cut index $n_i$, $H(n) = \sum_{m=1}^n 2^{n-m}/m$):** odd primes $p \in (\max(n_r/2, n_{k-1}), n_k]$. Here $A = 1$, $\gamma = 1/2$, $L_{\mathrm{loss}} = \ln 2$, so **$\lambda := L_{\mathrm{loss}}/A = \ln 2$**.
   *(In base $b = 4$ with $j_i = n_i/2$: $A = 2$, $\gamma = 1/2$, $L_{\mathrm{loss}} = \ln 4$, $\lambda = \ln 2$; all exponents per $j_r$ are exactly $2\times$ the base-2 exponents per $n_r$.)*
2. **BBP $\pi$ (`D/Orbits.md` conservative window, $b = 16$):** primes $p \equiv 1 \pmod 4$ in $(\max((8n_r+6)/3, 8n_{k-1}+5), 8n_k+5]$. Here $A = 4$, $\gamma = 1/3$, $L_{\mathrm{loss}} = \ln 16 = 4\ln 2$, so **$\lambda = \ln 2$**.
3. **BBP $\pi$ (sharp $p \equiv 1 \pmod 4$ window, $b = 16$):** primes $p \equiv 1 \pmod 4$ in $(\max(2n_r+1, 8n_{k-1}+5), 8n_k+5]$. Here $A = 4$, $\gamma = 1/4$, $L_{\mathrm{loss}} = \ln 16$, so **$\lambda = \ln 2$**.
4. **BBP $\pi$ (combined sharp $p \equiv 1, 3 \pmod 4$ windows, $b = 16$):** take the disjoint union of Model 3 and primes $p \equiv 3 \pmod 4$ in $(\max((8n_r+5)/3, 4n_{k-1}+3), 4n_k+3]$. The cumulative log-mass on $[0, x]$ is $G(x) = 4(x - 1/4)_+ + 2(x - 2/3)_+$ (slope $6$ on $[2/3, 1]$, slope $4$ on $[1/4, 2/3]$, total mass $G(1) = 11/3$).

**Theorem 2A (Unrestricted multi-cut wall when all suffix sums $K_k \ne 0$).**
Fix $r \ge 1$ and $C \ge 1$. For **any** ordered cuts $0 \le n_1 < \dots < n_r$ (no span restriction whatsoever) and nonzero $|c_i| \le C$ such that **$K_k \ne 0$ for every $k \in \{1, \dots, r\}$**:
- In any constant-slope model $(A, \gamma, \lambda)$,
  - the **single-window** (backwards-recurrence) bound guarantees at least one window $k$ retains log-mass
    $$\max_{1 \le k \le r} S_k \ge \bigl(c_{\max}(r) - o_{r,C}(1)\bigr)\, n_r, \qquad c_{\max}(r) = A \cdot \frac{\lambda(1-\gamma)}{(1+\lambda)^r - 1}; \tag{3}$$
  - summing over all **$r$ pairwise-disjoint windows** simultaneously yields the strictly stronger bound
    $$\log Q^{\mathrm{odd}} \ge \sum_{k=1}^r S_k \ge \bigl(c_{\mathrm{sum}}(r) - o_{r,C}(1)\bigr)\, n_r, \qquad c_{\mathrm{sum}}(r) = A \cdot \frac{1-\gamma}{(1+\lambda)^{r-1}}. \tag{4}$$
- In the **combined BBP model ($p \equiv 1, 3 \pmod 4$)**, the exact sharp disjoint-window constant is
  $$c_{\mathrm{BBP\text{-}both, sum}}(1) = \frac{11}{3}, \qquad c_{\mathrm{BBP\text{-}both, sum}}(r) = \frac{\frac{2}{3} + \frac{3}{1+\ln 2}}{\bigl(1 + \frac{2}{3}\ln 2\bigr)^{r-2}} \quad (r \ge 2). \tag{5}$$

*Proof (one-line telescoping identity).* Put $d_j := 1 - x_{r-j}$ for $j = 0, \dots, r$ (so $0 = d_0 \le d_1 \le \dots \le d_r = 1$), and let $s_j := \frac{1}{A}\bigl[A(x_{r-j+1} - \max(\gamma, x_{r-j}))_+ - L_{\mathrm{loss}}(1 - x_{r-j+1})\bigr]_+ \ge 0$ be the normalized net log-mass of window $k = r - j + 1$. Let $t \in \{1, \dots, r\}$ be the smallest index with $d_t \ge 1 - \gamma$ (exists since $d_r = 1$). Then:
- for $1 \le j < t$: $s_j \ge d_j - (1 + \lambda) d_{j-1}$;
- for $j = t$: $s_t \ge (1 - \gamma) - (1 + \lambda) d_{t-1}$.

Multiply the $j$-th inequality by $(1 + \lambda)^{t-j}$ and sum over $j = 1, \dots, t$; the $d_j$ terms telescope identically:
$$\sum_{j=1}^t (1 + \lambda)^{t-j} s_j \ge (1 - \gamma) - (1 + \lambda)^t d_0 = 1 - \gamma. \tag{6}$$
From (6):
- Upper-bounding every weight $(1+\lambda)^{t-j} \le (1+\lambda)^{t-1} \le (1+\lambda)^{r-1}$ gives $\sum_{j=1}^r s_j \ge \frac{1-\gamma}{(1+\lambda)^{r-1}}$, proving (4).
- Pulling out $\max_j s_j$ and summing the geometric series $\sum_{j=1}^t (1+\lambda)^{t-j} \le \frac{(1+\lambda)^r - 1}{\lambda}$ gives $\max_j s_j \ge \frac{\lambda(1-\gamma)}{(1+\lambda)^r - 1}$, proving (3).

Both (3) and (4) are **exact minimax optima** of the continuous relaxation:
- (3) is attained when all $r$ windows tie, at $d_j^* = (1-\gamma)\frac{(1+\lambda)^j - 1}{(1+\lambda)^r - 1}$;
- (4) is attained when $s_2 = \dots = s_r = 0$ and all surviving mass sits in the top window $W_r$, at $d_j^* = (1-\gamma)(1+\lambda)^{j-r}$ ($1 \le j \le r$).

For the combined BBP model (5), let $h(d) := G(1) - G(1-d) = 6d$ on $[0, 1/3]$ and $\frac{2}{3} + 4d$ on $[1/3, 3/4]$. Because $h$ is concave with $1 + L_{\mathrm{loss}}/h'(d) > 1$ everywhere, moving mass from $S_j$ to $S_{j-1}$ strictly increases the reach $d_r$, so the exact minimum of $\sum S_j$ still occurs at $S_2 = \dots = S_r = 0$ and $h(T^{(r-1)}(d_1)) = 11/3$ where $h(T(d)) = h(d) + (4\ln 2)d$. Solving backwards from $d_r = 3/4$: $d_{r-1} = \frac{3}{4(1+\ln 2)} \approx 0.4430 > 1/3$ gives $h(d_{r-1}) = \frac{2}{3} + \frac{3}{1+\ln 2} \approx 2.4385$, and $d_{r-2} = \frac{h(d_{r-1})}{6 + 4\ln 2} \approx 0.2780 < 1/3$. Every earlier step stays inside the slope-$6$ zone $[0, 1/3]$ where $T(d) = (1 + \frac{2}{3}\ln 2)d$, giving (5) in closed form for all $r \ge 2$. $\square$

**Important comparison with Phase 67 LP:** For $r = 2$, the disjoint-window formula (4) recovers the **exact** Phase 67 LP constants (`reviews/phase67/LP/proof.md` eq. (4)): $\frac{2}{2+\ln 4} \approx 0.590616$ for base-4 Taylor $\ln 2$ and $\frac{8}{4+\ln 16} \approx 1.181232$ for Phase 67's $(4n_2+3, 8n_2+5]$ BBP window. The single-window backwards recurrence (3) alone is weaker by a factor of $\frac{(1+\lambda)^r - 1}{\lambda(1+\lambda)^{r-1}}$, which grows from $1.5906\times$ at $r=2$ to $\frac{1+\ln 2}{\ln 2} \approx 2.4427\times$ as $r \to \infty$. Combining $p \equiv 1, 3 \pmod 4$ further lowers the exponential decay base per extra cut from $1 + \ln 2 \approx 1.6931$ to $1 + \frac{2}{3}\ln 2 \approx 1.4621$ and more than doubles Phase 67 LP at $r = 2$ ($2.4385$ vs $1.1812$).

### 2. Derived Constants Table ($r = 1, \dots, 6$)

| $r$ | $\ln 2$ ($b=2$) max / sum | $\ln 2$ ($b=4$) max / sum | BBP (D-4 win) max / sum | BBP ($1\bmod 4$ sharp) max / sum | BBP ($1,3\bmod 4$ combined) max / sum |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.500000 / 0.500000 | 1.000000 / 1.000000 | 2.666667 / 2.666667 | 3.000000 / 3.000000 | 3.666667 / 3.666667 |
| 2 | 0.185656 / 0.295308 | 0.371313 / 0.590616 | 0.990167 / 1.574976 | 1.113938 / 1.771848 | 1.489245 / 2.438515 |
| 3 | 0.089930 / 0.174414 | 0.179860 / 0.348827 | 0.479625 / 0.930206 | 0.539579 / 1.046482 | 0.797131 / 1.667819 |
| 4 | 0.048014 / 0.103012 | 0.096027 / 0.206023 | 0.256072 / 0.549395 | 0.288081 / 0.618069 | 0.469808 / 1.140702 |
| 5 | 0.026836 / 0.060840 | 0.053671 / 0.121681 | 0.143123 / 0.324481 | 0.161014 / 0.365042 | 0.293231 / 0.780182 |
| 6 | 0.015363 / 0.035933 | 0.030725 / 0.071866 | 0.081934 / 0.191644 | 0.092175 / 0.215599 | 0.189239 / 0.533604 |

*(Every entry is the coefficient of $n_r$ — or $j_r$ for $b=4$ — in the asymptotic lower bound for $\log Q^{\mathrm{odd}}$.)*

### 3. Zero Suffix Sums ($K_k = 0$): Exact Structural Decomposition and Critical Boundary

Suppose $K_k = 0$ for at least one $k \in \{1, \dots, r\}$.

1. **If $K_1 = 0$:** The exponential wall **fails completely** (counterexamples in Part I §4 give $Q = O(n^8)$ for BBP and $Q = (n+1)(n+2)$ for $\ln 2$, even with $\sum c_i = 0$ and bounded nonzero coefficients). Note $K_1 = 0$ is precisely the degenerate $Kx = 0$ relation carrying zero information in D-3.
2. **Zero-Sum Block Clustering Lemma (when $K_1 \ne 0$):** Let $1 < k_1 < \dots < k_m \le r-1$ be all indices $\ge 2$ where $K_{k_j} = 0$, and put $k_{m+1} := r + 1$. Decompose
   $$L = \underbrace{\sum_{i=1}^{k_1-1} c_i H(n_i)}_{L_0} + \sum_{j=1}^m \underbrace{\sum_{i=k_j}^{k_{j+1}-1} c_i H(n_i)}_{B_j}.$$
   - The prefix $L_0$ has $r_0 := k_1 - 1 < r$ cuts, **effective largest cut $n_{\mathrm{eff}} := n_{k_1 - 1}$**, and **no zero suffix sums** (since $\sum_{i=k}^{r_0} c_i b^{n_i} = K_k - K_{k_1} = K_k \ne 0$ for all $1 \le k \le r_0$). Hence Theorem 2A applies to $L_0$ and forces a prime product $P_0 \mid \operatorname{den}(L_0)$ with $\log P_0 \ge (c_{\mathrm{sum}}(r_0) - o(1)) n_{\mathrm{eff}}$.
   - Each zero-sum block $B_j$ satisfies $\sum_{i=k_j}^{k_{j+1}-1} c_i b^{n_i} = K_{k_j} - K_{k_{j+1}} = 0$, while for every $s \in (k_j, k_{j+1})$, the sub-suffix $S = \sum_{i=s}^{k_{j+1}-1} c_i b^{n_i} = K_s - K_{k_{j+1}} = K_s \ne 0$ is divisible by $b^{n_s}$ and equals $-\sum_{i=k_j}^{s-1} c_i b^{n_i}$. Hence $b^{n_s} \le |S| \le r C b^{n_{s-1}}$, forcing $n_s - n_{s-1} \le \lfloor \log_b(rC)\rfloor$. Therefore **every zero-sum block $B_j$ has bounded span**
     $$n_{k_{j+1}-1} - n_{k_j} \le (k_{j+1} - 1 - k_j)\log_b(rC) = O_{r, C}(1).$$
     Because $\sum_{i=k_j}^{k_{j+1}-1} c_i b^{n_i} = 0$, all series terms with $m \le n_{k_j}$ cancel identically in $B_j$, so $B_j$ is a bounded rational combination of at most $O_{r, C}(1)$ individual series terms with $m \in (n_{k_j}, n_{k_{j+1}-1}]$. Its reduced denominator therefore satisfies $\log \operatorname{den}(B_j) \le O_{r, C}(\log n_{k_j})$ (explicitly $\le \Delta_j \log n_{k_{j+1}-1}$ for Taylor and $\le 4\Delta_j \log(8 n_{k_{j+1}-1} + 6)$ for BBP, where $\Delta_j = n_{k_{j+1}-1} - n_{k_j}$).
3. **Exact Dichotomy and Counterexamples Without a High-Block Size Bound:**
   Adding $\sum_{j=1}^m B_j$ to $L_0$ can cancel at most the primes dividing $\prod_{j=1}^m \operatorname{den}(B_j)$, giving the unconditional inequality
   $$\log Q^{\mathrm{odd}} \ge \bigl(c_{\mathrm{sum}}(r_0) - o_{r,C}(1)\bigr)\, n_{\mathrm{eff}} - \sum_{j=1}^m \log \operatorname{den}(B_j) = \bigl(c_{\mathrm{sum}}(r_0) - o_{r,C}(1)\bigr)\, n_{\mathrm{eff}} - O_{r,C}\!\left(\sum_{j=1}^m \log n_{k_j}\right). \tag{7}$$
   - **Sub-exponential high blocks ($\log n_r = o(n_{\mathrm{eff}})$, e.g. $n_r$ polynomial in $n_{\mathrm{eff}}$):** The subtraction in (7) is $o(n_{\mathrm{eff}})$, so the wall survives unconditionally at the dropped scale $n_{\mathrm{eff}}$ with full constant $c_{\mathrm{sum}}(r_0)$.
   - **Exponentially separated high blocks ($n_{k_j} \asymp \exp(\Theta(n_{\mathrm{eff}}))$):** Without controlling $\log n_r$ against $n_{\mathrm{eff}}$, the zero-sum block $B_1$ can have denominator equal to $\operatorname{den}(L_0)$ and **cancel $L_0$ completely**! Exact rational counterexamples for $\ln 2$:
     - $r = 3$, cuts $(5, 29, 30)$, $c = (1, 2, -1)$: $K_1 = 32 \ne 0$, $K_2 = 0$, $L = H(5) - \frac{1}{30} = 22 \equiv 0 \pmod 1 \implies \mathbf{Q = 1}$.
     - $r = 4$ with **$\sum c_i = 0$**, cuts $(7, 9, 89, 90)$, $c = (1, -2, 2, -1)$: $K_1 = -896 \ne 0$, $K_3 = 0$, $L = H(7) - 2H(9) - \frac{1}{90} = -621 \equiv 0 \pmod 1 \implies \mathbf{Q = 1}$ (also exact $Q = 1$ at $(1,4,5,6)$, $(2,6,29,30)$, and $(6,7,69,70)$).
     *(Note: if $\operatorname{den}(B_1)$ overshoots $\operatorname{den}(L_0)^2$, then $Q \ge \operatorname{den}(B_1)/\operatorname{den}(L_0)$ rebounds; the prime-window blind spot sits specifically in the collision band $\operatorname{den}(L_0) \lesssim n_{k_1} \lesssim \operatorname{den}(L_0)^2$.)*

Thus the **exact, bug-free statement** of Extension (2) is:
- If **$K_k \ne 0$ for all $k = 1, \dots, r$**, then $\log Q^{\mathrm{odd}} \ge (c_{\mathrm{sum}}(r) - o_{r,C}(1))\, n_r$ with **no cut-span qualifier**.
- If **$K_1 \ne 0$** and some intermediate suffix sums vanish, let $n_{\mathrm{eff}} = n_{k_1 - 1}$ ($r_0 = k_1 - 1$); then (7) holds unconditionally, forcing an exponential denominator in $n_{\mathrm{eff}}$ whenever $\sum_{j=1}^m \log \operatorname{den}(B_j) \le (c_{\mathrm{sum}}(r_0) - \delta)\, n_{\mathrm{eff}}$ (in particular whenever $\log n_r = o(n_{\mathrm{eff}})$).

### 4. Exact Computational Verification (Exact `Fraction` Arithmetic)

All 15 test cases below were checked in exact Python `Fraction` arithmetic (no floats); **zero** predicted primes failed to divide $Q^{\mathrm{odd}}$ across all widened windows.

| Series | Cuts $(n_1, \dots, n_r)$ | Coeffs $c$ | Zero $K_k$ | $\log Q$ | $\log(\text{forced})$ | $\log(\text{forced})/n_r$ | Regime tested |
|---|---|---|---|---:|---:|---:|---|
| BBP ($\pi$) | $(5, 40)$ | $(1, -1)$ | none | 239.24 | 139.70 | 3.493 | Violates D-4 ($g = 7 n_1 \gg 0.649 n_1$) |
| BBP ($\pi$) | $(10, 25, 45)$ | $(1, -2, 1)$ | none | 263.13 | 163.06 | 3.624 | $r=3$, wide span ($g = 3.5 n_1$) |
| BBP ($\pi$) | $(18, 30, 48)$ | $(1, -3, 2)$ | none | 285.56 | 170.78 | 3.558 | $r=3$, near minimax ratio |
| BBP ($\pi$) | $(10, 20, 32, 46)$ | $(1, -1, 1, -1)$ | none | 271.11 | 164.14 | 3.568 | $r=4$, wide span |
| BBP ($\pi$) | $(15, 25, 40)$ | $(3, -5, 2)$ | none | 232.83 | 139.70 | 3.493 | $\sum c_i = 0$, wide span |
| BBP ($\pi$) | $(20, 21, 22)$ | $(16, -17, 1)$ | $k=1$ | 32.44 | 10.35 | 0.471 | **$K_1 = 0, \sum c_i=0$: D-4 counterexample** ($O(n^8)$) |
| BBP ($\pi$) | $(15, 30, 31)$ | $(1, 16, -1)$ | $k=2$ | 96.99 | 32.23 | 1.040 | Drop $n_{\mathrm{eff}} = 15$ |
| BBP ($\pi$) | $(10, 20, 35, 36)$ | $(1, -16, 16, -1)$ | $k=3$ | 130.32 | 43.76 | 1.215 | $\sum c_i = 0$, drop $n_{\mathrm{eff}} = 20$ |
| Taylor ($\ln 2$) | $(10, 60)$ | $(1, -1)$ | none | 53.84 | 26.42 | 0.440 | Violates D-4 ($g = 5 n_1 \gg 0.42 n_1$) |
| Taylor ($\ln 2$) | $(20, 45, 70)$ | $(1, -2, 1)$ | none | 63.77 | 31.30 | 0.447 | $r=3$, wide span |
| Taylor ($\ln 2$) | $(35, 50, 70)$ | $(1, -2, 1)$ | none | 63.77 | 31.30 | 0.447 | $r=3$, near minimax ratio |
| Taylor ($\ln 2$) | $(20, 35, 52, 75)$ | $(1, -1, 1, -1)$ | none | 68.47 | 32.39 | 0.432 | $r=4$, wide span |
| Taylor ($\ln 2$) | $(30, 31, 32)$ | $(2, -3, 1)$ | $k=1$ | $6.90$ ($Q=992$) | 3.43 | 0.107 | **$K_1 = 0, \sum c_i=0$: D-4 counterexample** |
| Taylor ($\ln 2$) | $(5, 29, 30)$ | $(1, 2, -1)$ | $k=2$ | $0.00$ (**$Q=1$**) | 0.00 | 0.000 | **Exact $Q=1$ collision** ($n_2 \sim Q_0$) |
| Taylor ($\ln 2$) | $(7, 9, 89, 90)$ | $(1, -2, 2, -1)$ | $k=3$ | $0.00$ (**$Q=1$**) | 0.00 | 0.000 | **Exact $Q=1$ collision with $\sum c_i = 0$** |

---

## Ledger Recommendations (for `Claims.md`)

| Row | Statement | Verdict | Required condition / fix |
|---|---|---|---|
| `D-1`, `D1-transfer` | Superlogarithmic window-local nonzero balanced trits; transfer bound | **Accepted** | None (corollary of Phase 60/61; External input leaves). |
| `D-2` | Cantor-measure `SmoothBound` + exponent $1 + 1/\delta$ barrier | **Accepted (superseded by `D-2+`)** | Add atomlessness/scale note and $q > \max(1/|u|, 2^{1/\varepsilon})$. |
| `D-2+` (Ext 1a+1b) | Full two-sided Ridout on all affine images for Ahlfors-$\delta$ measures and badly approximable uniform Cantor subtrees | **Accepted** | State $p \ne 0$, reduced fractions, $|p| < 2Mq$, cap $\sigma' = \min(\sigma/4, r_0')$, and $m^L \ge 4$ ($M' = m^L - 2$). |
| `D-3` | Multi-cut reduction to $\|Kx\|$ | **Accepted (sharpened)** | Separation is $\ge 2\delta/\|c\|_1$ (factor $4\times$ better than $\delta/(2\|c\|_1)$). |
| `D-4` | Fixed-span BBP/Taylor denominator wall | **Needs revision (superseded by `D-4+`)** | Must add $K \ne 0$; BBP threshold improves to $2n_{\max}+1$ ($1\bmod 4$) plus $3\bmod 4$. |
| `D-4+` (Ext 2) | Unrestricted $r$-cut denominator wall via disjoint prime windows | **Accepted (with suffix-sum & high-block condition)** | Unconditional with constants $c_{\mathrm{sum}}(r)$ when all $K_k \ne 0$; when $K_1 \ne 0$ and $K_{k_1} = 0$, drops to $n_{\mathrm{eff}} = n_{k_1-1}$ minus $O_{r,C}(\sum_j \log n_{k_j})$, requiring $\log n_r = o(n_{\mathrm{eff}})$ to prevent $Q=1$ collisions. |
