# Phase 43 Wave I · Cross-Provider Adversarial Review (`R2-Partitions-Lambert-Engine-Gemini`)

**Scope:** Line-by-line mathematical and code audit of three Phase 43 Wave I Sol deliverables on `eldernos/MathematicsResearch` (worktree branched from `research/phase-43-intrinsic-discovery-release` at `4ca96fe`):

1. **Track D — Positive Arithmetic Partitions** (`W1-D-Partitions-Sol`, `4ca96fe`): `notes/phase43/w1-partitions-sol.md`, `scripts/phase43_partitions_sol.py`.
2. **Tracks G, H & J — Lambert & Cap-M Frontiers** (`W1-GHJ-LambertFrontiers-Sol`, `214ebf4`): `notes/phase43/w1-lambert-frontiers-sol.md`, `scripts/phase43_lambert_frontiers_sol.py`.
3. **Track T — Arithmetic Research Engine** (`W1-T-Engine-Sol`, `6e73342`): `notes/phase43/w1-engine-integration-sol.md`, `scripts/arithmetic_engine/*`, `scripts/representation_synthesis.py` (Track T diff), `docs/engine/*`, `scripts/test_arithmetic_*.py`.

**Important notice:** Cross-provider AI review is not independent human peer review.

---

## Executive Verdicts

| Deliverable | Commit | Critical | Moderate | Minor | Verdict |
|---|---|---:|---:|---:|---|
| **Track D — Positive Arithmetic Partitions** (`W1-D-Partitions-Sol`) | `4ca96fe` | 0 | 0 | 2 | **Sound** |
| **Tracks G, H & J — Lambert & Cap-M Frontiers** (`W1-GHJ-LambertFrontiers-Sol`) | `214ebf4` | 0 | 0 | 2 | **Sound** |
| **Track T — Arithmetic Research Engine** (`W1-T-Engine-Sol`) | `6e73342` | 0 | 2 | 3 | **Sound with repairs** |

All four required verification commands passed cleanly out of the box (plus independent multi-worker benchmark and adversarial edge-case probes); details are recorded in §4.

---

## 1. Audit of Track D — Positive Arithmetic Partitions (`4ca96fe`)

**Files audited:** `notes/phase43/w1-partitions-sol.md` (181 lines), `scripts/phase43_partitions_sol.py` (410 lines).

### 1.1 Proof-by-Proof Verification Summary

- **D1 (`w1-partitions-sol.md:14–43`) — Sharpened scalar deadline and sub-fourth small-order width:**
  - *Fourier test (`:22`):* Verified. For any missing target in a finite abelian group of order $V$, Fourier inversion yields a nontrivial character with $\prod_m |\cos(\pi y_m/Q)| \ge 1/(V-1)$. Since $\log\cos(\pi x) \le -\frac{\pi^2}{2}x^2 < -2x^2$ on $[0,1/2]$, we get $E = \sum_m (y_m/Q)^2 \le \frac{1}{2}\log(V-1)$.
  - *Breuillard–Varjú Prop. 24 + Dobrowolski sharpening (`:24–26`):* Verified. Setting $n = \lceil c_0 L l^4 / w^3 \rceil$ (with $L = \log p$, $l = \log L$, $w = \log l$) gives $n \ge 200 L l$ eventually and $30 L l / n \le (30/c_0) w^3 / l^3$. For sufficiently large $c_0$, this lies strictly below $\log 2$ (eliminating non-primitive content and nonmonic primitive factors), below the bounded-degree Kronecker/Northcott gap, and below Dobrowolski's bound $c_{\mathrm{Dob}}(\log\log D / \log D)^3 \sim c_{\mathrm{Dob}} w^3 / l^3$ for $D \le 3L$. Thus every irreducible factor of $P$ is $X$ or cyclotomic $\Phi_h$ with $\varphi(h) \le 3L$, forcing $\operatorname{ord}_p(R) \mid h$. The elementary bound $h/\varphi(h) \le \prod_{i=1}^k \frac{i+1}{i} = k+1 \le 1 + \log_2 h$ gives $h = O(L^2)$, then $h = O(Ll)$, so low energy forces order $\le C_0 L l$.
  - *Large-order exponent tally (`:28–34`):* Verified. With $J = 4d(n+1) \asymp_d L l^4 / w^3$, primes $k \in [H/J, 5H/(4J)]$ with $k \nmid Dd$, and $j_i = j_0 + di < \frac{5}{4}J < 2J < k$, all products $k j_i \in [H, \frac{25}{16}H) \subset [H, 2H)$ are disjoint across $k$ and $i$. Multiplying $y_{k j_i}$ by $j_i < 2J$ produces a geometric progression of ratio $B^k$ (still order $D > C_0 L l$) and nonzero start. Summing over $\gg_d H/(J \log H)$ surviving primes (excluding $O_d(L)$ divisors of $Dd$) gives
    $$E \gg_d \frac{H}{J^3 \log H \log(4n)}.$$
    Since $J^3 \asymp_d L^3 l^{12} / w^9$ and both $\log H$ and $\log(4n)$ are $O(l)$, we have $J^3 \log H \log(4n) \asymp_d L^3 l^{14} / w^9$, so $E > L/2$ at $H = \lceil C L^4 l^{14} / w^9 \rceil$. Every exponent of $L$, $l$, and $w$ is exact.
  - *Small-order full interval and $3+\theta$ exponent (`:36–38`):* Verified. For $D \le C_0 L l$ and $T = H/D$, bad primes ($|y_{Dk}| > p\epsilon/L$) number at most $L^3/(2\epsilon^2)$. Good primes yield nonzero $v = k y_{Dk}$ in one residue class mod $p$ with $|v| < 2Tp\epsilon/L$, giving $\le 1 + 4T\epsilon/L$ integers $v$, each divisible by at most $1 + L/\log T \le 2L/\log T$ primes in $[T, 2T)$. Thus $(\#\text{good})/(T/\log T) \le 2L/T + 8\epsilon$ with an absolute constant $8$. Fixing $\epsilon = 1/32$ first and then taking $C_1$ sufficiently large so $T \ge C_1 L^3 l$ keeps $\#\text{bad} < \frac{1}{3}(T/\log T)$ (since $\log T \le (3+\theta+o(1))l \le 4l$ for $H = \lceil C_1 L^{3+\theta} l \rceil$ and $D \le L^\theta$, $0 \le \theta < 1$) gives the contradiction uniformly across all $D \le L^\theta$.
  - *Small-order reduced class (`:40`):* Verified. For fixed $d > 1$, $k \in [H/(4d), 5H/(16d)]$, $j \in [4d, 5d)$ with $kj \equiv a \bmod d$, we get $m = kj \in [H, \frac{25}{16}H)$ distinct, $v = m y_m$ in $\le D$ residue classes mod $p$, $\#\text{bad} = O_{\epsilon_d}(D^2 L^3) = O_{\epsilon_d}(L^5 l^2)$, and $(\#\text{good})/(H/\log H) \le O(DL/H + \epsilon_d)$ vs prime density $\sim 1/(16d)$. Choosing $\epsilon_d \ll 1/d$ and $C_d$ sufficiently large at $H = \lceil C_d L^5 l^3 \rceil$ (so $H/\log H \asymp C_d L^5 l^2$) yields the contradiction, sharpening the iterated-log exponent from $20$ to $3$.
  - *Actual lift bases (`:42`):* Verified ($p^e \equiv 1 \bmod (p-1)$ gives ratio $2^{-2^a} \bmod p$, and Fermat divisors $p \mid 2^{2^r}+1$ give $D_2 = 2^{r+1}$ and ratio $1$ for $a \ge r+1$).

- **D2 (`w1-partitions-sol.md:44–83`) — Mixed-precision and composite-moduli banks:**
  - *Composite coprimality condition (`:54–67`):* Verified. Lifting $B_i$ to units mod $Q = \operatorname{lcm}_i Q_i$ by CRT works because $t_i = t'_i (Q/Q_i)$ kills any dependence beyond $Q_i$. For an active coordinate $i^*$ of maximal active order $s$, choosing a prime power $p^e \| Q_{i^*}$ not dividing $t'_{i^*}$ gives $v_p(t_{i^*}) < v_p(Q) = E$, while pairwise coprimality within order $s$ implies $p \nmid Q_i$ and hence $p^E \mid t_i$ for all other order-$s$ coordinates $i \ne i^*$. Thus $F(0) \not\equiv 0 \pmod{p^E}$, hence $F(0) \not\equiv 0 \pmod Q$.
  - *Cauchy–Schwarz sharpening from $4S+5$ to $4S+4$ (`:69–77`):* Verified. With $r = \lceil 2r_0(d_0+1)\log_2 Q \rceil + 2 \asymp \log Q$ and $J = 10000 r^2 \asymp (\log Q)^2$, the minimum-energy prime array has $\sum_j (y_{kj}/Q)^2 \ll (\log Q) J \log H / H$. Cauchy–Schwarz gives
    $$|P_u^*(T^u) z_j| \le Q \sqrt{r+1} (2J)^s \left(\sum_j (y_{kj}/Q)^2\right)^{1/2},$$
    whose normalized square is $O((\log Q) r J^{2S+1} \log H / H) = O((\log Q)^{4S+4} \log\log Q / H) < 1$ for $H = \lceil C (\log Q)^{4S+4} \log\log Q \rceil$ with $C$ large enough.
  - *Backward recurrence and primorial contradiction (`:78–80`):* Verified. Since $J = 10000 r^2$, $u = \lfloor J/(8r) \rfloor = 1250 r$ and $i = \lceil J/u \rceil = 8r \le 10r$ exactly. From the Cauchy–Schwarz inequality on `:71–73`, every array entry satisfies $|z_j| < Q/\sqrt{r+1} < Q$, so backward recurrence doubles the running $\ell^1$ sum at most $10r$ times, giving $0 < |Z_0| \le 2^{10r} r Q$. For every prime $\lambda \le J/(4r) = 2500r$, the array contains $\ge 2r \ge r$ consecutive multiples $\lambda i$ with $\lambda \mid Z_{\lambda i}$; Cayley–Hamilton on the invertible companion matrix $C^\lambda \bmod \lambda$ forces $\lambda \mid Z_0$, giving $\vartheta(2500r) \le \log|Z_0| < 9r$, a contradiction.

- **D3 (`w1-partitions-sol.md:84–95`) — Global scheduling and fixed prime support:**
  - Verified. Expanding $P_i(n)/n^{s_i} = \sum_{j=1}^{s_i} c_{i,s_i-j}/n^j + Q_i(n)$ reduces all rows at unprotected $p \nmid bu$ to the $S$ basic coordinates $\rho^n/n^j$ ($S=1$ uses the single scalar bank of §1). Necessity and sufficiency of $p$-integrality of the finite negative-valuation set at each unprotected $p \mid u$ is exact, and every $\mathcal{S}$-smooth index has positive valuation at $p \mid u$ ($p \notin \mathcal{S}$). In the exceptional-prime Vandermonde descent (`:92`), multiplying $\text{seed}_j + \text{helpers}_j$ by $p^{(e+K_0)j}$ makes the scaled target divisible by $p^{K_0}$ (since $j \ge 1$) and yields unit multiples of $v_i \bmod P$ ($P = p^{S(K_0+1)}$); canceling mod $P$ gives $p$-adic valuation $\ge j(K_0+1) - (e+K_0)j = -(e-1)j$ for every $1 \le j \le S$. In ordinary steps (`:90`), $q h(p) \le X U(X) = T$, so $a \ge 1$ and $F h(p) \le \ell T$, giving disjoint windows $(T_i, C T_i]$ for geometric cutoffs $X_i = X_0 R^i$ ($R > C$).

- **D4 (`w1-partitions-sol.md:96–117`) — Cap-$K$ lower bound and attainment construction:**
  - *Necessary deadline for all $K \ge 2$ (`:100–106`):* Verified step by step. Let $(u_i, m_i)$ be the successive record minima and maxima of $M_N$; then $m_i = M_{u_i} = M_{u_{i+1}-1}$. If $u_{i+K} < m_i$, then all $K+1$ record groups $G_i, \dots, G_{i+K}$ satisfy $u_{G_{i+j}} \le u_{i+K} < m_i \le m_{i+j}$, forcing $\Omega(u_{i+K}) \ge K+1$. Hence $u_{i+K} \ge m_i$ eventually. Assuming $m_i \le c u_i (\log_2 u_i)^a$ with $c < 1$ and $a = K/(K-1)$, comparing against $m_i = M_{u_{i+1}-1} \ge f(u_{i+1}-1) = (1-o(1)) u_{i+1}\log_2 u_{i+1}$ (Theorem 3.1(d) of `notes/phase42/w1-partitions-gemini.md`) yields $u_{i+1} \le (c + o(1)) u_i (\log_2 u_i)^{a-1}$ and $\log_2 u_{i+1} \sim \log_2 u_i$. Iterating $K-1$ times from $i+1$ to $i+K$ uses $(K-1)(a-1) = (K-1)/(K-1) = 1$ to produce $u_{i+K} \le (c^{K-1} + o(1)) u_{i+1} \log_2 u_{i+1}$, contradicting $u_{i+K} \ge m_i \ge (1-o(1)) u_{i+1} \log_2 u_{i+1}$. The constant $1$ and exponent $K/(K-1)$ are exact for every $K \ge 2$.
  - *Cap-$K$ attainment construction (`:108–116`):* Verified. For $X_{i+1} = \lceil A X_i U(X_i)^{1/(K-1)} \rceil$ with $A^{K-1} > 4C$, helper windows and power-of-two markers $m_i \in (C X_i U(X_i), 2 C X_i U(X_i)]$ are pairwise disjoint, $R_i = m_i + \log_2 m_i < X_{i+K-1}$, and for large $X_0$ neither stages $s \le i-K$ (ending below $X_{i-1}$) nor stages $s \ge i-K+1$ (first helper $> T_{i-K+1} \gg X_{i-1}$) touch $X_{i-1}+1$. Hence $u_i = X_{i-1}+1$, stage $i+K$ starts strictly past $R_i$ (and past $R_i+1$, since $u_{i+K} \ge R_i+2$), giving $\Omega(N) \le K$, $\mu(t) \le K$, both limsups equal to $K$, $C_t \le K-1$ (as $B_{R_i+1} \le K-1$ infinitely often), and $M_N = O(N U(N)^{K/(K-1)})$.

- **D5 (`w1-partitions-sol.md:118–147`) — CRT depth-drop family and 29-atom witness:**
  - Verified. The CRT congruences force $E \equiv 3 \bmod 4$, $f(E-1) = f(E) = E$, $v_2(3E-1) = L$, pair binary depth $E - L + 1$, odd denominator divisible by $E > 1$, and all odd primary factors of $E, E-1$ bounded by $\lceil E / A_L \rceil$ (since $E \ge 2^{L+1} 5^{r+1} 7^{s+1} > 7 A_L^2$). Arbitrary-seed §3 completes the pair with helper indices $O(E / (\log\log L)^9) = o(E)$, preserving $R_G = E - L + 1$ and yielding $M_G - R_G = L - 1 = \log_2 M_G - 8\log_2\log_2 M_G - 28\log_2\log_2\log_2 M_G + O(1)$. The 29-atom witness $(699051, 699031)$ (where $3\cdot 699051 - 1 = 2^{21}$, drop $20$) and 7 CRT seeds are exactly verified in `phase43_partitions_sol.py:154–187`.

- **D6 (`w1-partitions-sol.md:148–170`) — Series localization transfers:**
  - Verified. All algebraic identities (BC-10/25/26 odd Taylor rows, BC-24 positive pairs, Dirichlet character blocks for BC-24/25/26), positivity inequalities ($b^n \ge n+1$, BBP bracket $> 12/((8k+1)(8k+4))$, BC-24 pair $> 9^{-n}/n$, BC-25 $> 2^{-(n+1)}/n$, synchronized $(144b)^{-n}/n^j$, character blocks $> (12n)^{-4} > 2^{-20n}/n$), and pole-cap arguments hold as stated. For unsplit BC-26 in radix 3, $2 \nmid n$ for odd $n$ ensures $p=2$ never occurs as a pole while $\ell = 3 \in \mathcal{S}$ provides the odd lift.

### 1.2 Track D Findings

- **Minor D-m1 (`notes/phase43/w1-partitions-sol.md:78`) — Unstated link for $|Z_{ui}| \le Q$ in §2 backward recurrence:**
  - *Issue:* Line 78 states that the first array run of $\deg P_u^*$ entries on the grid $ui$ "has entries bounded by $Q$." Because $z_j = j^s y_{kj}$ (line 61), a reader might momentarily wonder why $j^s$ does not inflate the bound to $(2J)^s Q$. In fact the bound $|z_j| < Q/\sqrt{r+1} < Q$ follows immediately from the Cauchy–Schwarz array-energy inequality already established on lines 71–73.
  - *Drop-in repair:* Change `"and has entries bounded by \(Q\)"` on line 78 to `"and has entries bounded by \(Q\) (since the energy bound above already gives \(|z_j|\le(2J)^s Q(\sum_{j'}(y_{kj'}/Q)^2)^{1/2}<Q\))"`.

- **Minor D-m2 (`notes/phase43/w1-partitions-sol.md:114`) — Boundary quantifier for stage minima in §4:**
  - *Issue:* Line 114 states `"Consequently the stage \(i\) minimum is exactly \(X_{i-1}+1\) eventually. At every stage the minimum is greater than the preceding cutoff."` Stage $i=0$ has $u_0 = 1$ with no preceding cutoff; moreover, once $X_0$ is chosen sufficiently large, $X_{i-1} + 1 < T_0$ holds even for $1 \le i < K$, so $u_i = X_{i-1} + 1$ actually holds for *all* $i \ge 1$ (which also ensures no early stage $i \ge 1$ can be empty).
  - *Drop-in repair:* Clarify `"At every stage \(i\ge1\) the seed contains \(X_{i-1}+1\) for \(X_0\) sufficiently large, so \(u_i=X_{i-1}+1\) for all \(i\ge1\)"`.

---

## 2. Audit of Tracks G, H & J — Lambert & Cap-M Frontiers (`214ebf4`)

**Files audited:** `notes/phase43/w1-lambert-frontiers-sol.md` (225 lines), `scripts/phase43_lambert_frontiers_sol.py` (370 lines).

### 2.1 Proof-by-Proof & Code Verification Summary

- **Track G1–G2 (`w1-lambert-frontiers-sol.md:13–43`, `phase43_lambert_frontiers_sol.py:73–206`) — Squarefree Lambert ceiling $D^+(E^*(2); 2) \le 0.994137369$:**
  - *Right-cut charge $\Lambda_b$ (`:20–24`):* Verified identically for every deterministic integer $T \ge 0$ (splitting $t = 0$, $1 \le t \le b$, and $t > b$): $\mathbb{E}[(T-b)_+ + 2^{-(b-T)_+}] = 2^{-b}(1 + M_0) + \frac{1}{2}M_b + \sum_{i=1}^{b-1} 2^{-(b-i+1)} M_i$. Matches `leakage` in `phase43_lambert_frontiers_sol.py:176–179`.
  - *`motion_bounds` exactness and monotonicity (`phase43_lambert_frontiers_sol.py:73–117`):* Verified line by line. For nonincreasing $F_i(u)$, the left-rectangle upper envelope $\tilde{F}_i$ satisfies $\int_y^x \tilde{F}_i = \text{cdf\_to\_x}[i] - \text{cdf\_at\_y}[i] \ge \int_y^x F_i$, with conservative `ceil_ratio` upward rounding on the $2^{72}$ grid. For nondecreasing $M_i(u)$, $M_0$ uses the left-rectangle upper bound $\int_{x_{\text{prev}}}^x dt/t \le (x - x_{\text{prev}})/x_{\text{prev}}$ (hitting $x = \text{unit} = 128$ exactly before stepping), and $M_i$ ($i \ge 1$) splits into `y >= previous` (denominator $x - \text{unit} > 0$) and `y < previous` (denominator $x - \text{width} = \text{previous} > 0$), using right-rectangle integrals of upper bounds with `ceil_ratio`. Crucially, induction relies only on monotonicity of the *true* functions $F_i, M_i$.
  - *Reference recursion, path error, guard void, and arc transfer (`:28–42`, `:120–205`):* Verified. `lower_poisson = exponential_sum(-1, 25)` is an odd-degree alternating lower bound for $e^{-1}$; truncating $z \ge 16$, killing states $< -\text{cap}$, clipping above $+\text{cap}$, and floor-rounding on the $2^{72}$ grid all move strictly downward. In `discrepancy()`, `guard_error` uses $k!/k^k \le 2^{-\lfloor k/2 \rfloor}$ ($k = 170$ even) as a valid upper bound on the trim ratio, and `M_28(2^16)` validly bounds left-escape probability for the 10-site guard tail. The directed-run ratio $\min(a_1, s-1) + \min(a_0, s-1) \ge \frac{s}{H-1}\min(a_1+a_0, H-1)$ ($2 \le s < H$, $a_1, a_0 \ge 1$), the 32-hit doubling-chain exclusion (range $3\ell < 1$ forces $|\tilde{x}_0 - m| \le \ell/(2^{31}-1)$, hence $|y - m| \le \ell/\eta$), and final outward rounding via `ceil_ratio` to $994{,}137{,}369 / 10^9$ are all exact. External inputs (Billingsley, Mertens) are explicitly separated.

- **Track G3 & H1 (`:44–64`, `:208–241`):** Verified. The periodic rows $2\,1^a\,0\,1^b$ and $2\,1^b\,0\,1^a$ ($a = W, b = 7W+6$) have identical width-$\le W$ cylinder laws and identical unweighted block-sum laws at every width, deterministic discrepancy $\le 1$, and exact carry means $7/8$ vs $1/8$; the plateau-mixture controls for $E(4)$ at $m \in (1/2, 1)$ are sound.

- **Track G4 (`:65–95`, `:244–266`) — Exponential carry tail and $O(\log(w+2))$ collision-entropy gap:**
  - *Raw column tail $\Pr(A_j \ge K) \le 2^{-K/32}$ ($K = 2^n, n \ge 16$):* Verified, including inductive persistence of all 7 parameter inequalities in `tail_certificate()` under $K \mapsto 2K$ (and $(t-b)_+ \le 2^{t-b-1}$ paired with $\limsup \mathbb{E}[2^T] \le 2^q$ from Mertens / stick-breaking).
  - *Carry tail $\Pr(C \ge 2K) \le 2 \cdot 2^{-K/32}$:* Verified. Tail-sum slicing $\sum_{m>K}\Pr(A_j \ge m) \le \sum_{i\ge 0} 2^i K \cdot 2^{-2^i K/32}$ has consecutive ratios $\le 2 \cdot 2^{-K/32} \ll 1/2$, giving $\mathbb{E}(A_j-K)_+ \le 2K\cdot 2^{-K/32}$; convexity of $(x-K)_+$, Jensen on $Y_j = \sum_{h\ge 1} 2^{-h} A_{j+h}$, and Markov on $(Y_j - K)_+ \ge K$ yield $\Pr(C \ge 2K) \le 2\cdot 2^{-K/32}$ (with $C \le Y_j$ a.s. in any stationary limit via Borel–Cantelli on $2^{-m} c_{j+m}$).
  - *Collision probability transfer:* Verified. Slicing $p_D(x) = \sum_{c=0}^{H-1} q_c(x-c) + q_{\ge H}(x)$ in $\ell^2(\mathbb{Z}/2^w\mathbb{Z})$ gives $\|p_D\|_2 \le \sum_{c<H}\|q_c\|_2 + \|q_{\ge H}\|_1 \le \sqrt{H J(R)} + \Pr(C \ge H)$ (since $\sum_c q_c(x)^2 \le (\sum_c q_c(x))^2 \le p_R(x)^2$). With $H = 2K$, $K \ge \max(2^{16}, 32(w+2))$, $\Pr(C \ge H) \le 2^{-w-1} \le \sqrt{H J(R)}$, giving $(4H)^{-1} J(R) \le J(D) \le 4H J(R)$ and additive collision-entropy gap $\le \log_2(4H) = O(\log(w+2))$.

- **Track G5 (`:97–115`), H2 (`:116–128`), H4 (`:155–188`):** All verified. Six-bit exhaustive bounds for $(2, 3/5)$ and $(3, 11/20)$, signed-floor identity $\lfloor P - Q \rfloor = \lfloor P \rfloor - \lfloor Q \rfloor - \mathbf{1}_{\{P\}<\{Q\}}$, sharp coupling witnesses, and Taylor remainder $|R_s| \le 2^s \binom{G}{s}$ on $\prod(1 + y z_k)$ are exact.

- **Track H3 (`:129–154`, `:299–339`) — Arbitrarily-many-source octal recoding packet theorem:**
  - Verified completely by hand and against `octal_packets()`. Cyclic subadditivity $v_{i+1} \le 2 v_i$ for $p=(1,2,4)$ and $m=(6,5,3)$ plus cancellation ($p_i + m_i = 7$) reduces any finite signed representation (even with negative exponents) to digits in $\{-1,0,1\}$ on $e \ge 0$, yielding exact local 3-bit prices $c(s) = s$ ($0 \le s \le 7$) and $c(-1,\dots,-7) = (6,5,4,3,9,8,14)$ and exact recursion $g(8u+a) = \min(c(-a)+g(u), c(8-a)+g(u+1))$, $g(8u) = g(u)$, $g(0) = 0, g(1) = 6$.
  - For the $(L+4)$-source packet $\{-1\} \cup \{-4\cdot 8^i : 0 \le i < L\} \cup \{-4\cdot 8^L \text{ (mult. 3)}\}$ of span $3L+2$: base values at $u \in \{0, 4, 8, 12\}$ are $(g,\Delta) = (0,6),(3,6),(6,6),(9,-1)$. Appending digit $0$ ($u \mapsto 8u$) preserves $g$ and resets $\Delta(8u) = \min(6, 7+\Delta(u)) = 6$; appending digit $4$ ($u \mapsto 8u+4$) adds $3$ to $g$ and preserves $\Delta(8u+4) = \min(9, 3+\Delta(u)) - 3 = \Delta(u)$. Hence every subset without $-1$ has saving $0$, and adding $-1$ saves $6 - \Delta(n) = 7$ if and only if $a_L = 3$ and $a_i = 1$ for all $0 \le i < L$ (the full packet), and saves $6 - 6 = 0$ on every proper subset.

- **Track J (`:189–216`, `:342–355`) — Mixed-radix growing-block TV bound and dimension covering bound:**
  - *TV upper bound:* Verified. Real linear independence of $f'_1, \dots, f'_r$ on $I$ and compactness of $S^{r-1}$ give $\|(\sum v_i f_i)'\|_I \ge c \max_i |v_i|$, so any nonzero $h \in \mathbb{Z}^r$ has coefficient norm $\ge D = \min_i b_i^{n_i}$ and GF-262 (verified against `notes/phase41/w3-cross-track-exploitation-astra.md:160–178`) yields $|\widehat{\lambda}(h)| \le C_0 D^{-\eta}$. On any cell union $U$, the periodic tent-kernel sandwich $\mathbf{1}_{U^-} * K_\delta \le \mathbf{1}_U \le \mathbf{1}_{U^+} * K_\delta$ holds pointwise everywhere (including grid cuts), changes Haar measure by $\le 2r\epsilon$, and has Fourier $\ell^1$ sum $O_r(\epsilon^{-r} Q)$. Balancing $\epsilon = (Q D^{-\eta})^{1/(r+1)}$ proves $\|\mathcal{P} - \operatorname{Unif}\|_{\rm TV} \le \min(1, C(Q D^{-\eta})^{1/(r+1)})$.
  - *Complementary dimension lower bound:* Verified. Stopping cylinders at diameter $\le V^{-1}$ ($V = \max_i b_i^{n_i+\ell_i}$) gives comparable diameters $\asymp V^{-1}$; the $d$-conformal limit measure $\mu_d$ constructed at the pressure root $d$ satisfies $\mu_d(T_u(I)) \asymp (\operatorname{diam} T_u(I))^d$, bounding the stopped cover size by $O(V^d)$. Each stopped cylinder maps under $b_i^{n_i} f_i$ to an interval of length $O(1/q_i)$, hitting $O(1)$ cells along each axis, hence $O(V^d)$ joint words in total and $\|\mathcal{P} - \operatorname{Unif}\|_{\rm TV} \ge 1 - C' V^d / Q$.
  - *Finite witness (`:213`, `cap_m_witness()`):* Verified. Working inside cap $M = 3$ puts the invariant interval at $I = [1/4, 4/5]$ containing the Lagrange nodes $1/4, 3/8, 1/2$ (whereas cap $M=2$ would give $[1/3, 3/4]$). Exact row-sum bounds are $17, 48, 128/3 \le 128$.

### 2.2 Tracks G, H & J Findings

- **Minor GHJ-m1 (`notes/phase43/w1-lambert-frontiers-sol.md:24`) — Imprecise scope and phrasing in the `01`-forcing step:**
  - *Issue:* Line 24 writes `"For the last implication, if 01 is absent, zeros in the trial have positive succeeding carries. Otherwise zero digits would propagate a zero carry and zero arrivals through the guard. If the trial begins with ones, the first zero also forces a positive preceding carry by parity."` Two minor precision points: (1) the hypothesis is that `01` is absent from the *trial together with the following guard* (the full $H$-digit window), not merely the trial alone; (2) at the first zero $d_{p+1} = 0$, $2 c_p = A_{p+1} + c_{p+1} \ge c_{p+1} \ge 1$ already forces $c_p \ge 1$ by integrality (invoking "parity" is unnecessary / slightly oblique).
  - *Drop-in repair:* Change to `"if 01 is absent from the trial and following guard, zeros in the trial have positive succeeding carries (otherwise a zero carry would force zero digits and zero arrivals through the guard). If the trial begins with ones, the first zero also forces a positive preceding carry since \(2c_p=A_{p+1}+c_{p+1}\ge c_{p+1}\ge1\)."`.

- **Minor GHJ-m2 (`notes/phase43/w1-lambert-frontiers-sol.md:75`) — Explicit tail-sum formula for $\mathbb{E}(A_j-K)_+$:**
  - *Issue:* Line 75 states `"Summing the raw bound in dyadic intervals gives \(\mathbb E(A_j-K)_+\le 2K\,2^{-K/32}\) for these \(K\). The bounding terms \(2^i K\,2^{-2^i K/32}\) have successive ratio at most \(1/2\)."`: a naive interval-value bound on $[2^i K, 2^{i+1} K)$ would give $(2^{i+1}-1)K$ rather than $2^i K$. The stated $2^i K$ factor comes specifically from the tail-sum identity $\mathbb{E}(A_j-K)_+ = \sum_{m>K}\Pr(A_j\ge m) = \sum_{i\ge0}\sum_{m=2^i K+1}^{2^{i+1}K}\Pr(A_j\ge m)$, where each block has exact cardinality $2^i K$.
  - *Drop-in repair:* Replace `"Summing the raw bound in dyadic intervals"` with `"Summing \(\mathbb E(A_j-K)_+=\sum_{m>K}\Pr(A_j\ge m)\) in dyadic blocks \(2^i K<m\le 2^{i+1}K\)"`.

---

## 3. Audit of Track T — Arithmetic Research Engine (`6e73342`)

**Files audited:** `notes/phase43/w1-engine-integration-sol.md`, `scripts/arithmetic_engine/{cli,dashboard,discovery,ingest,math_adapters,migration,resources,schema.sql,search,store,verifier,workers}.py`, `scripts/representation_synthesis.py` (diff), `scripts/benchmark_arithmetic_engine.py`, `docs/engine/{README,architecture,capabilities,migration-and-rollback,verification}.md`, `scripts/test_arithmetic_{engine,integration,dashboard}.py`.

### 3.1 Core Verification Checklist

1. **Zero-float exact verification discipline on all 8 Phase 42 adapters and new adapters:**
   - Independent AST scan across all 12 Python files in `scripts/arithmetic_engine/` confirmed **zero** float/complex constants and **zero** `float`/`complex` calls in `math_adapters.py`, `discovery.py`, `verifier.py`, `search.py`, `store.py`, `ingest.py`, `migration.py`, `workers.py`, `cli.py`, and `resources.py`. (Only `dashboard.py` converts exact `Fraction` endpoints to `float` for SVG plotting alongside `"exact": [str(lo), str(hi)]`, plus `timeout=0.4` on SQLite connect.)
   - Every `/` (`ast.Div`) operator in `discovery.py` (lines 121, 166, 168, 179, 180) and `math_adapters.py` (22 occurrences) operates on `Fraction` operands, preserving exactness; `verifier.json_keys()` rejects any non-`int`/`bool`/`str`/`None`/`Fraction` scalar; `verifier.decode()` passes `parse_float=reject_inexact, parse_constant=reject_inexact`.
   - All 8 Phase 42 operations (`log-identity`, `log-pareto`, `log-dual`, `dyadic-packet`, `quadratic-word-law`, `coupled-recoding`, `stern-residues`, `kempner-mahler`) remain under `representation_synthesis.audit_exact_sources()`.
   - **However, `log_chamber` (`math_adapters.py:677–685`) has a Moderate exact-enclosure sign bug (Finding T-M1 below).**

2. **Genuine non-destructive transaction-safe SQLite snapshot ingestion (`ingest.py`):**
   - Verified. `export_snapshot()` opens the source `?mode=ro`, runs `sqlite3.Connection.backup()` into a temporary file, switches journal mode to `DELETE`, and publishes atomically via no-clobber `os.link()`.
   - `ingest_snapshot()` refuses same-file destination, refuses snapshots with `-journal`/`-wal`/`-shm` sidecars, opens the snapshot `?mode=ro&immutable=1` (guaranteed read-only; verified byte-identical after import), runs `PRAGMA quick_check` and `PRAGMA foreign_key_check`, validates job totals against `Domain(config).count`, wraps all destination writes in one `BEGIN IMMEDIATE` transaction, re-verifies every candidate from exact inputs (rejecting tampered same-checker records and reissuing recognized `BASELINE_CHECKER` inputs without trusting stored scores/claims), deduplicates via `ingestion_sources` / `ingested_candidates` / `candidates`, and aborts atomically on corrupt job metadata or mutated source digests.

3. **Schema v2 migration & rollback safety (`migration.py`):**
   - Verified. `migrate()` runs in a single `BEGIN IMMEDIATE` transaction, refuses unversioned populated DBs, creates v1 tables if empty, verifies all 4 v1 tables exist before adding `ingestion_sources` and `ingested_candidates`, and sets `PRAGMA user_version = 2` atomically. Failed migrations roll back cleanly to v1.
   - `rollback()` runs in a single `BEGIN IMMEDIATE` transaction and refuses if `ingestion_sources` is non-empty, preventing provenance loss. (See Minor T-m1 for checking `ingested_candidates` too.)

4. **Deterministic multi-worker execution (`workers.py`, `search.py`, `store.py`):**
   - Verified. `Domain` maps integer indices deterministically to work units; `Workers.batch()` places worker results back into `results[index - start]`, and `Store.publish()` commits ordered batches in a single `BEGIN IMMEDIATE` transaction checking `job["cursor"] == start`. Independent benchmark execution (`benchmark_arithmetic_engine.py --workers 1 2 --case phase42-frontier stern-discovery logarithms`) confirmed identical candidate IDs, frontier tables, counters, and even identical SQLite file sizes across 1 and 2 workers.

5. **No hidden `ln 2` assumptions in multi-target search:**
   - Verified. Audited all occurrences of `"ln 2"`, `{2: ...}`, and `log_near_one(2, ...)` across `scripts/arithmetic_engine/` and the `representation_synthesis.py` diff. `Domain.prepare_log()` / `log_candidates()`, `log_check()`, `log_identity_check()`, `multicutoff()`, `cutoff_bands()`, `frontier_row()`, and `exponent_vector()` all operate on arbitrary rational prime-exponent vectors and arbitrary radices `b >= 2`. `log_near_one(2, ...)` enters solely as the unit conversion factor between binary digits and nats when `b == 2` (`math_adapters.py:341`, `representation_synthesis.py:2208,4010,4099`). An independent multi-target search over `["ln 3", "ln 5", "ln 3/2"]` in radix `b = 3` (no `ln 2` anywhere) succeeded cleanly with exact prime-band rates. (`dashboard.py:63` explicitly restricts its 2D plot to `ln 2`, `b = 2` as documented.)

### 3.2 Track T Findings

- **Moderate T-M1 (`scripts/arithmetic_engine/math_adapters.py:677–685`) — `log_chamber` certifies negative or wildly understated cutoffs and clearing depths for dyadic contractions close to $\pm 1$:**
  - *Issue:* In `log_chamber`:
    ```python
    def cutoff_bound(group):
        return max(1 / toolbox.cutoff_precision([row], [F(1)])[0][0] for row in group)
    ```
    For any dyadic node $x$ with $|x|$ not of the form $2^{-k}$, `toolbox.cutoff_precision` (`representation_synthesis.py:2215–2217`) computes the lower precision slope by subtracting two separate 16-term `log_integer` enclosures (`nlo - dhi`). Whenever $1 - |x| \lesssim 10^{-16}$, `nlo - dhi` becomes **strictly negative**, making `1 / lo` negative!
  - *Independent reproduction (exact, zero files created):*
    - Take the smooth dyadic contraction $x_1 = -(2^{60}-1)/2^{60}$ (so $1 + x_1 = 2^{-60}$) and $x_2 = -(2^{59}-1)/2^{59}$ ($1 + x_2 = 2^{-59}$).
    - **Case 1 (silent understatement):** `target = "ln 2"`, `short = [[x1, "-1/60"]]`, `long = [["-1/2", 1], ["-1/2", -1]]`, `chamber = 1`. Because `1 / lo < 0` loses `max(..., minimum_long / 2)`, `certify("log-chamber", ...)` returns `status = "exact_identity_verified"`, `theorem_ids = ["GF-265"]`, `short_cutoff = 1/2`, `long_cutoff = 1`, `clearing_depth_upper = 30`, whereas the true required `short_cutoff` is $\ge 7.9914 \times 10^{17}$!
    - **Case 2 (negative certified cutoffs and depth on a non-cancelling `ln 2` identity):** Setting `a1 = x2`, `a2 = -x1` (so `a1*x1 + a2*x2 = 0`, distinct non-cancelling nodes in `long`) and `a_short = (1 - (-60*a1 - 59*a2)) / (-60)` in `short = [[x1, a_short]]`, `certify("log-chamber", ...)` returns `status = "exact_identity_verified"`, `theorem_ids = ["GF-265"]` with `short_cutoff = -4.715e14`, `long_cutoff = -4.715e14`, and `clearing_depth_upper = -2.782e16`.
  - *Drop-in repair:* Replace `cutoff_bound` in `scripts/arithmetic_engine/math_adapters.py:677–678` using `toolbox.log_precision_enclosure(abs(x))[0]` (which directly encloses $-\log_2 |x| > 0$ via `1 / (|x| * 2^bits)` and returns `lo = 1.251338478e-18`, `1 / lo = 7.991442903e+17` on $x_1$), plus an explicit positivity guard:
    ```python
    def cutoff_bound(group):
        bounds = []
        for x, _ in group:
            lo = toolbox.log_precision_enclosure(abs(x))[0]
            if lo <= 0:
                raise toolbox.SearchLimit("contraction precision enclosure did not separate from zero")
            bounds.append(1 / lo)
        return max(bounds)
    ```
    In addition, collapse duplicate nodes within `short` and `long` and reject empty collapsed groups or `target == {}` before stamping `theorem_ids=["GF-265"]`, and add a regression test with $x = -(2^{60}-1)/2^{60}$ to `scripts/test_arithmetic_integration.py`.

- **Moderate T-M2 (`notes/phase43/w1-engine-integration-sol.md:1,11,54–55`, `docs/engine/capabilities.md:12–13,24`, `docs/engine/verification.md:7`) — UTF-8 punctuation and mathematical symbols corrupted to literal ASCII `?`, including in the Wave IV `site_pages.py` diff:**
  - *Issue:* Multiple non-ASCII UTF-8 characters were replaced by literal ASCII `?` (0x3F):
    - `notes/phase43/w1-engine-integration-sol.md:1` (`Wave I ? Arithmetic`), `:11` (`Kempner?Mahler`), `:54–55` (`' ? '` instead of `' · '` inside the Wave IV diff for `scripts/site_pages.py`).
    - `docs/engine/capabilities.md:12` (`1 + x?d`, `d?x? < 1`, `BC-24?BC-26`), `:13` (`named ? target requires the standard ? reference slots`), `:24` (`classical logarithms, ? and`, `Pad?`).
    - `docs/engine/verification.md:7` (`Kempner?Mahler`, `[Track T handoff](...) ? [Integration tests](...)`).
    The corrupted `site_pages.py` diff lines (`:54–55`) will either fail to apply or corrupt the public tools page separators if Wave IV copies them verbatim.
  - *Drop-in repair:* Restore the original UTF-8 characters (`·`, `–`, `√`, `²`, `π`, `é`) in all three Markdown files prior to Wave IV.

- **Minor T-m1 (`scripts/arithmetic_engine/migration.py:62`, `scripts/arithmetic_engine/cli.py:207`) — Defensive rollback provenance check:**
  - *Issue:* `rollback(db)` checks only `ingestion_sources` before dropping both `ingested_candidates` and `ingestion_sources`, and `cli.py:207` opens SQLite without `PRAGMA foreign_keys = ON`.
  - *Drop-in repair:* In `migration.py:62`, check both tables:
    ```python
    if (db.execute("SELECT 1 FROM ingestion_sources LIMIT 1").fetchone()
            or db.execute("SELECT 1 FROM ingested_candidates LIMIT 1").fetchone()):
        raise ValueError("rollback would discard provenance; restore the pre-migration backup instead")
    ```

- **Minor T-m2 (`scripts/arithmetic_engine/math_adapters.py:648–651`) — Cutoff ceiling mismatch between `log_identity` and delegated `log_check`:**
  - *Issue:* `log_identity` accepts `shift <= 4096` and `h <= 4096`, whereas `log_identity_check` delegates finite profiling to `log_check(..., max_cutoff=2048)` (`log_parameters`'s hard cap). Valid `log-identity` inputs with `sample["iterations"] * max(slopes) > 2048` will therefore raise `SearchLimit` even after `log_identity` succeeded.
  - *Drop-in repair:* Either catch `toolbox.SearchLimit` around the `log_check` call in `log_identity_check` and return `wrapped` with an explicit `missing_hypotheses` note explaining that the finite replay exceeded `max_cutoff = 2048`, or document the 2048 ceiling in `docs/engine/capabilities.md`.

- **Minor T-m3 (`scripts/representation_synthesis.py:4886–4913`) — Extend mechanical AST zero-float audit to `scripts/arithmetic_engine/` checkers:**
  - *Issue:* `audit_exact_sources()` mechanically audits `representation_synthesis.py` and `research_tools.py`, but does not yet cover `scripts/arithmetic_engine/{math_adapters,discovery,verifier}.py`. Our manual/AST check confirmed zero float usage today, but adding an AST check in `test_arithmetic_integration.py` (rejecting float/complex literals and names across the engine checker modules) prevents future regressions.

---

## 4. Independent Verification Log

All required verification suites and supplementary adversarial checks were executed in the clean worktree (zero stray files left behind):

1. `python -B scripts/phase43_partitions_sol.py` — **PASS** (`EXIT:0`): AST audit, scalar/mixed/composite bank scans, 29-atom `(699051, 699031)` drop-20 witness + 7 CRT seeds, cap-$K$ prefixes ($K=2,3,4$), dissected/synchronized/character-block/BC-26/polylog certificates all passed.
2. `python -B scripts/phase43_lambert_frontiers_sol.py` — **PASS** (`EXIT:0`): AST audit, G1–G2 ceiling `994137369` (reference `375200923`, directed floor `318680305`), G3/H1 reflection controls, G4 dyadic tail constants, G5 six-bit short-gap tests, H2 signed margins/couplings, H3 octal induction + exhaustive subset checks through $L=8$, and J Lagrange witness all passed.
3. `python -B -m unittest discover -s scripts -p "test_arithmetic_*.py"` — **PASS** (`EXIT:0`): 32 tests discovered, 30 passed, 2 skipped on Windows (`test_sigint_after_checkpoint`, `test_recovers_after_worker_process_loss`, Linux-only POSIX/procfs).
4. `python -B scripts/portal.py check` — **PASS** (`EXIT:0`): 461 registered results, 331 Markdown files, links, anchors, identifiers, topics and figures verified.
5. **Supplementary adversarial probes (in-memory via `python -B -c`):**
   - `benchmark_arithmetic_engine.py --workers 1 2 --case phase42-frontier stern-discovery logarithms` — **PASS**: identical candidate IDs, frontiers, stats, and SQLite byte counts across 1 and 2 workers.
   - AST scan of `scripts/arithmetic_engine/*.py` — confirmed zero floats in all checker/search/store/ingest/migration modules.
   - Multi-target non-`ln 2` search (`["ln 3", "ln 5", "ln 3/2"]`, `b = 3`) — confirmed 4 exact identities with zero `ln 2` dependency.
   - Multi-job shared-candidate snapshot ingest — confirmed clean deduplication and provenance recording.
   - `log_chamber` reproduction with $x_1 = -(2^{60}-1)/2^{60}$ — reproduced **Moderate T-M1** and confirmed `toolbox.log_precision_enclosure(abs(x))[0]` eliminates the negative-enclosure bug.
