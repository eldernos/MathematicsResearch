# Phase 84 · E · Independent adversarial review of the all-thin package

*Wave 2 review, written by Anthropic Opus 5.5 as an AI reviewer. Reviewed commit `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb`, tree `a3dde845a66f7aa6c224757d60237b427c074927`, both checked before any edit. The package itself entered the history at `08893f2acfb4e8e1bec8a7f4dbb173d0ea314fc7`. **Cross-model review is not independent human peer review.** Finite checks establish finite facts only. No benchmark status changes, and nothing here bears on the normality of ln 2 (`BC-09` unchanged).*

Inputs read: [`notes/phase84/Thin/`](../../notes/phase84/Thin/README.md) (`README.md`, `checker.py`, `inputs.json`, `expected_output.txt`), [dispatch §E](../../docs/phase84-dispatch.md#e--the-all-thin-target), [`BA-311`](../../docs/barriers.md#ba-311), [`BA-320`](../../docs/barriers.md), [Phase 78 Partitions](../../notes/phase78/Partitions/README.md) §§1–6, [Phase 80 Costs](../../notes/phase80/Costs/README.md) §§3.3, 5.6, [LS-28 §§2–3](../../notes/phase81/Selector/README.md#3-common-moving-block-lemma), and the `docs/results.md` entries `LS-16`, `LS-19`, `LS-21`, `LS-22`, `LS-28`, `LS-29`.

## 0. Verdict

**Overall: REVISE.** One claim fails as stated. Corollary 2.2 (E1.2) has a false inference, and an explicit all-thin partition satisfies its hypotheses but not its conclusion. The repair is a one-line strengthening of the hypothesis, and the intended application to $\mathcal L_{\mathrm{epoch}}$ with $X_\rho = T_\rho/\rho$ survives it. Every other proof was reconstructed step by step and holds. Several of them need precision repairs, and two passages in the summary and §6 claim more than the package proves. The Hail replay is byte-identical under both interpreter modes.

| ID | Claim | Verdict | Earliest failed step | Required repair |
|---|---|---|---|---|
| E1.1 | Tower-range slack bound (2.1) and birth bound (2.2) | **ACCEPT** | none | optional wording (§1.1) |
| E1.2 | Multi-epoch deferred-reuse laws: $\limsup\beta/X = 1/2$; base-729 failure at every $x$ | **REVISE** | Cor. 2.2 proof (1): "$T_{\rho-1} = o(X_\rho)$ implies $\rho T_{\rho-1} = o(X_\rho)$" | replace the hypothesis by $\rho\,T_{\rho-1} = o(X_\rho)$; counterexample in §1.2 |
| E2.1 | Positive-density all-thin partition escaping $(\mathrm H_{k,r})$ for all $k \ge 3$, $r \ge 1$ | **ACCEPT WITH MINOR REVISIONS** | none | correct the reported $k \le 7$ enumeration; add the boundary terms to the density count (§2.1) |
| E2.2 | Modulated progression steering $(\mathrm H_{k,M,a,r})$; refutation at $(6,8,4,1)$ in base $3^{48}$ | **ACCEPT WITH MINOR REVISIONS** | none in Thm 3.2 or Cor. 3.3 | delete or prove the summary claim that every periodically punctured positive-density layout is defeated (§2.2) |
| E3.1 | $\mathcal L_{\mathrm{cohort}}$: deterministic thinness, $\beta = O(X/L)$, stabilizing normality | **ACCEPT** | none | optional: itemize the boundary cohort (§3.1) |
| E3.2 | A.s. all-base normality on $S_{\mathrm{alt}}$ and countable cohort-split families | **ACCEPT WITH MINOR REVISIONS** | none, once the block is placed in the retained half | place $B^*(n)$ in $(l_n, B_n]$; state the width hypothesis; list external inputs (§3.2) |
| E3.3 | Deterministic cohort collapse on $S(T) = \bigcup_{q \in T}\mathcal K_q$ | **ACCEPT** | none | optional: name the trivial components (§3.3) |
| E4.1 | Exposure-sparsity lower bound (5.1), truncated and untruncated | **ACCEPT** | none | state the base-3 scope (§4.1) |
| E4.2 | Witness $S_*$; $\Omega(X/\ln X)$ floor at logarithmic lag; $\omega(\sqrt X)$ under progression Azuma | **ACCEPT WITH MINOR REVISIONS** | none | carry the hmean hypothesis into the "in particular" sentence and the ledger; rename the per-class budget; scope §6 (§4.2) |
| E5 | Existential all-thin $\mathcal T$ | **ACCEPT** (`Open`) | — | fix the `BA-311` justification in the §1 table (§5) |

## 1. E1 · Carry-forward slack and the multi-epoch adversary

### 1.1 Proposition 2.1 (E1.1): ACCEPT

Reconstruction. For $T_{\rho-1} < X < Y \le T_\rho$ we have $\max(1, L(X)) = \max(1, L(Y)) = \rho$, also for $\rho = 1$, where the range is $(1, 2]$. Every odd integer in $[1, X]$ lies in exactly one class born at or before $X$, so $\sum_{k \in \mathcal C_{\le X}} d_{I_k}(X) = \lceil\lfloor X\rfloor/2\rceil$. Thinness at $Y$ then gives

```math
C(X,Y) = \sum_{k \in \mathcal C_{\le X}} \bigl(d_{I_k}(Y) - d_{I_k}(X)\bigr) \le \sum_{k \in \mathcal C_{\le X}} \bigl(\rho - d_{I_k}(X)\bigr) = \rho\,\beta(X) - \lceil \lfloor X \rfloor / 2 \rceil .
```

The identity $\Sigma_\rho(X) = \sum (\rho - d_{I_k}(X)) \ge 0$ and the rearrangement (2.2) are exact.

Remarks, not required: (2.1) is an inequality, and only $\Sigma_\rho(X) = \sum(\rho - d)$ is an identity, so the heading "Identity" overstates it. With $C \ge 0$, (2.2) is Phase 78 Lemma 3.1 inside one tower range, and the prior-comparison table could say so.

### 1.2 Corollary 2.2 (E1.2): REVISE

**Earliest failed step.** In the proof of (1), the README infers "$T_{\rho-1} = o(X_\rho)$ implies $\rho T_{\rho-1} = o(X_\rho)$ (note $\rho \le T_{\rho-1}$)". The bound $\rho \le T_{\rho-1}$ gives only $\rho T_{\rho-1} \le T_{\rho-1}^2$, which is not $o(X_\rho)$. The same inference is reused in (2), where "$\rho\lceil T_{\rho-1}/2\rceil = o(J_\rho)$" fails for the same reason.

**The conclusion is false under the stated hypothesis.** Put $g_\rho = \lfloor \sqrt\rho / 2 \rfloor$ and $X_\rho = g_\rho T_{\rho-1}$ for large $\rho$. Then $T_{\rho-1}/X_\rho \to 0$, while $\rho T_{\rho-1}/X_\rho \to \infty$. Build an all-thin partition range by range:

1. On $(T_{\rho-1}, X_\rho]$, open no class. First give one element to each existing class, then hand out the remaining odd integers as continuations of earlier classes that still have room below $\rho$.
2. On $(X_\rho, T_\rho]$, open new classes in consecutive groups of $\lfloor\sqrt{\rho+1}\rfloor \le \rho$ elements.

Classes opened in range $\rho - 1$ number about $T_{\rho-1}/(2\sqrt\rho)$, and each has room about $\rho - \sqrt\rho$. Their total room, about $(\sqrt\rho - 1)\,T_{\rho-1}/2$, exceeds the roughly $g_\rho T_{\rho-1}/2 \approx \sqrt\rho\,T_{\rho-1}/4$ odd sites in $(T_{\rho-1}, X_\rho]$, so step 1 is feasible. By construction every class is thin and every class is infinite, because it gains at least one element in every later range. The hypothesis "every class born in $(T_{\rho-1}, X_\rho]$ has at most one element there" holds vacuously, because no class is born there. However:

- $\beta(X)/X \lesssim 1/(2\sqrt\rho)$ for every $X$ in range $\rho$, so $\limsup \beta(X)/X = 0$, not $1/2$. Conclusion (1) fails.
- $(T_{\rho-1}, X_\rho]$ contains no births at all, and $\beta = o(X)$ forces $U_6$ to have density zero. Conclusion (2)'s density-one claim fails, and Phase 78 Theorem 4.2 cannot be applied.

**Repair.** Replace $T_{\rho-1} = o(X_\rho)$ by $\rho\,T_{\rho-1} = o(X_\rho)$. The sharp form is $\Sigma_\rho(T_{\rho-1}) = o(X_\rho)$, which (2.1) shows is exactly the amount of continuation the old classes can supply. With the repaired hypothesis:

- (1) The births in $(T_{\rho-1}, X_\rho]$ number at least $\#(\mathcal O \cap (T_{\rho-1}, X_\rho]) - (\rho-1)\lceil T_{\rho-1}/2\rceil$. The stated bound $\beta(X_\rho) \ge \tfrac12 X_\rho - \tfrac\rho2 T_{\rho-1} - 1$ holds; I rechecked it using that $T_{\rho-1}$ is even for $\rho \ge 2$. The upper bound $\beta(X) \le (X+1)/2$ gives the equality $\limsup = 1/2$.
- (2) This argument is correct once the $o(J_\rho)$ count holds. Each window $W_{6,j}$ inside $(e(T_{\rho-1}), e(X_\rho)]$ contains two odd sites, because its $e$-length $6 - \log_3(27/5) > 4.46$. If a window holds an element of a class born in $(T_{\rho-1}, X_\rho]$, that element is the class's only element there, so it is its birth. The density-one set of served cuts satisfies $(\mathrm H_{6,1})$, Phase 78 Theorem 4.2 makes $d_{j+1} \ne 0$ off finitely many $j \in U_6$, and the lower frequency of digit 0 in base 729 is 0.

The intended $\mathcal L_{\mathrm{epoch}}$ with $X_\rho = T_\rho/\rho$ has $\rho T_{\rho-1} = \rho\log_2 T_\rho = o(T_\rho/\rho)$, so it falls under the repaired corollary. The repair must be applied in three places: Cor. 2.2, ledger row E1.2, and executive-summary item 2.

**Secondary repair.** The phrase "nonnormality in base 3 by Maxfield 1953 **or base-729 block counting**" should lose the alternative. To get from aligned base-729 digit frequencies to base-3 normality, one needs the classical $b$ versus $b^k$ equivalence, which is exactly the Maxfield input. Cite Maxfield alone, as `External input`. $\mathcal T$ needs only the admissible base 729.

## 2. E2 · Positive-density escape and progression steering

### 2.1 Proposition 3.1 (E2.1): ACCEPT WITH MINOR REVISIONS

I checked thinness at every real $X$, infinitude of every class, and failure of $(\mathrm H_{k,r})$ for every $k \ge 3$, $r \ge 1$.

- **Constants.** $P_s = \tfrac{128}{3}L_s^2$, and $L_s/P_s = 2^{-s-9}$ with $\sum_{s \ge 2} = 2^{-10}$. Both $P_s$ and $L_s$ are even, so each hole splits equally between the two $\nu$-parities. On one triadic interval, $\nu$ runs through a single parity class in steps of 2, and $\nu$ is strictly increasing on $\mathcal O$: it jumps by 3 at $m = 2\cdot 3^t + 1$.
- **Thinness at every real $X \ge 1$.** A class joins the queue only while its count is below $\max(1, L(m))$. Every class is re-queued at each tower jump. Since $\max(1, L)$ is nondecreasing and $d_{I_i}$ is constant between elements, $d_{I_i}(X) \le \max(1, L(X))$ holds at all real $X$, including $X = 1$ and the even cutoffs.
- **Queue never empty.** Take the least punctured $m \ge 33$ that finds the queue empty. All $\beta(m-2)$ classes are then full at $\rho = L(m) \ge 4$, which forces $\beta(m-2) \le (m-1)/8$. That contradicts $\beta(m-2) > 7m/32$. The argument is valid.
- **Every class infinite.** The queue is FIFO. At $T_\rho + 1$ all $\beta(T_\rho) \le (T_\rho+1)/2$ classes stand ahead of every later birth, and range $\rho+1$ has about $T_{\rho+1}/4 \gg T_\rho$ Stage-1 punctured sites. So every class gains an element in every range $\rho + 1 \ge 5$, and in range 4 the 8 early classes are served first.
- **$(\mathrm H_{k,r})$ fails.** Containment $W_{k,j} \subset (kj+1, kj+k-\tfrac17) \subset [48q, 48q+24)$ when $(kj \bmod 48) + k \le 24$; I rechecked $\log_3(9/2) > 1$ and $(6/5)^7 > 3$. For $3 \le k \le 23$, every $C_k$-th cut is unserved. For $8 \le k \le 23$, the bound $47/48 < 1 - 47/3^8 \le (1-3^{-k})^r$ holds. For $k \ge 24$, I reproduced the stage choice $3k \le L_s < 6k$, the bound $P_s < 1536k^2$, the unserved-cut density $\ge k/P_s$ (one cut per hole, one hole per period), and the Bernoulli margin $1536k(1536k+2) < 3^k$ for $k \ge 24$.

**Required repairs.**

1. *Enumeration for $3 \le k \le 7$.* The README reports maximum run lengths $9, 7, 29, 5, 31$ and densities $\le 9/16, 7/12, 29/48, 5/8, 31/48$, attributing them to "exact cycle enumeration (`checker.py` §B)". The checker's criterion, `(k*j % 48) + k <= 24` on the cycle $C_k$, actually gives maximum runs $8, 6, 6, 4, 5$ and served-cut densities $1/2, 1/2, 7/12, 1/2, 5/8$; I recomputed these independently. The README values are valid but weaker upper bounds, so the conclusion stands. They are not what the checker computes, and the checker does not print them. Report the checker's values or explain the README's.
2. *Density count.* The bounds "$\lceil\nu/P_s\rceil L_s/2 \le \tfrac{17}{16}2^{-s-10}\nu$ sites of that parity" and the claim $\beta(m-2) > \tfrac{7}{32}m$ for every $m \ge 33$ leave out the $O(\log m)$ boundary terms from triadic parity switches, $L_s$ per interval. They do not affect the conclusion, because $L_s \le \sqrt{P_s} \le \sqrt\nu$ on active stages, but a stated uniform inequality should carry them. The phrase "checked directly for $33 \le m \le 500$" is not a separate checker item. The checker certifies `forced_hole_births == 0` through $X = 120001$, which is the needed queue-nonemptiness fact, plus $\beta(120001)/120001 > 7/32$ at one cutoff. Say that instead.

### 2.2 Theorem 3.2 and Corollary 3.3 (E2.2): ACCEPT WITH MINOR REVISIONS

**Theorem 3.2.** The steering is Phase 78 Theorem 4.2 restricted to the cuts $j \equiv a \pmod M$, and the Theorem 4.2 union already gives $d_{j+1} \ne 0$ for all but finitely many $j \in U_k$. Base-$b$ digit $D_{q+1}$, with $b = B^M$, has base-$B$ sub-digits $d_{qM+1}, \dots, d_{qM+M}$, so $d_{qM+a+1}$ is its $(a+1)$-st sub-digit. The set $\mathcal A$ of base-$b$ digits with that sub-digit nonzero has $|\mathcal A|/b = 1 - 1/B$. Simple normality would give $\mathcal A$ frequency $1 - 1/B$. Full normality would give the cylinder $\mathcal A^r$ frequency $(1-1/B)^r$. Both contradict $(\mathrm H_{k,M,a,r})$. With $M = 1$, $a = 0$ the hypothesis is exactly $(\mathrm H_{k,r})$, so the theorem genuinely extends LS-21.

**Corollary 3.3.** $W_{6,8q+4} \subset [48q+25.36, 48q+29.84)$, so $\nu \in \{48q+25, \dots, 48q+29\}$, which misses the Stage-1 hole. The window has $e$-length $> 4.46$ and so contains two odd sites. For $s \ge 2$, $48 \mid P_s$ and $48 \mid L_s$, so $48q \bmod P_s$ runs over multiples of 48, and the stage-$s$ hole can reach the window only when $48q \bmod P_s < L_s$, with density $L_s/P_s$. The union bound gives failure density $\le 1/1024$, and $1023/1024 > 728/729$. Valid.

**Maxfield.** Maxfield 1953 is correctly marked `External input` and is optional. The $\mathcal T$ refutation needs only the admissible base $3^{48}$. Only the base-3 corollary uses Maxfield. I did not re-verify the bibliographic data online. If E2.2 is registered with its base-3 clause, the external input must be registered with it.

**Required repair (overclaim).** Executive-summary item 3 says Theorem 3.2 "defeats every finitely- or multi-scale-periodically punctured positive-density layout" and is "closing the open regime" of Phase 78 Remark 4.5. Neither is proved. The package proves Theorem 3.2 under $(\mathrm H_{k,M,a,r})$ and verifies that hypothesis for the single layout of Proposition 3.1. No proposition shows that every positive-density layout, periodic or not, satisfies some $(\mathrm H_{k,M,a,r})$. The obvious obstacle is a layout whose long holes fall equidistributed across every residue class of cuts, for example holes placed by an irrational rotation or at random offsets. Whether such a layout can keep positive birth density and escape every $(\mathrm H_{k,M,a,r})$ is open, and it is a natural next test. Restrict item 3 to "E2.1's layout and every layout satisfying some $(\mathrm H_{k,M,a,r})$".

## 3. E3 · The cohort-permuted staircase law

### 3.1 Theorem 4.1 (E3.1): ACCEPT

- **Thinness, deterministic.** Each $J$-label lies in exactly one cohort or one remainder singleton, so it receives at most $\mu_q \le \min(\rho, j(U_q)+1) \le \min(\rho, l+1)$ residual elements, all in range $\rho$. Such an element is $\le X$ only if $L(X) \ge \rho$. Combined with $d_{\mathrm{col}_l}(X) \le \max(0, L(X)-1-l)$, the two cases $L(X) \le l+1$ and $L(X) > l+1$ give $d_{I_l}(X) \le \max(1, L(X))$. At $X = 1$ the allowance $\max(1, 0)$ covers $\{1\} \to j(0)$. Thinness holds for every permutation outcome, since it does not depend on $\pi$.
- **Infinitude.** Every $\mathrm{col}_l$ is infinite by (T)(1), so all classes are infinite, including those off $J$.
- **$\beta$ bounds.** The lower bound is Phase 78 Lemma 3.1. The upper bound accounting is correct in order, and the checker verifies the stronger constant $2L^2 + 2L + 2$ at $X = 200001$. Optional: list explicitly the cohort that straddles $X$ (up to $w_L$ labels born by its first block).
- **Stabilizing normality.** Every $R_l$ is finite, so $U(R_l) \in \mathbb Q$, and with $U(\mathrm{Res}) = \ell - \sum U(\mathrm{col}_l)$ the regrouping reduces to Phase 78 Theorem 6.1(c, d). The rational $q_\omega$ depends on $\omega$, but Phase 76 `normal` is applied with the list enlarged by $\mathbb Q$, so the conclusion holds for every outcome.

### 3.2 Lemma 4.2 and Theorem 4.3 (E3.2): ACCEPT WITH MINOR REVISIONS

**Lemma 4.2.** I rederived the exposure step. Given $s-1$ preimages, the last one is uniform on a uniformly random $k$-subset, $k = w - s + 1 \ge (w+2)/2$. I recomputed the subset second moment,

```math
\mathbb E\Bigl|\frac1k\sum_{m\in S'} z_m\Bigr|^2 = \frac{w-k}{k(w-1)} + \frac{(k-1)\,w}{k(w-1)}\,|M_B|^2 \le \frac1k + |M_B|^2 ,
```

from $\mathbb P(i, j \in S') = k(k-1)/(w(w-1))$. Complementation handles $s > \lfloor w/2 \rfloor$. The lemma is correct, and checker §C verifies it exactly over $S_2$, $S_4$, $S_6$.

**Interaction of columns and cohorts.** $S$ is fixed before the draw. The columns are deterministic, and so are the cohort label sets $\mathcal K_q$, which depend only on $J$ and $\mathrm{Res}$. So $y_S = x + U(\mathrm{col}_S)$ is one real number, "eventually cohort-split" is a deterministic property, and only the residual subsum $U(R_S(\omega))$ is random. The structure is sound. Every run of $w_\rho$ consecutive $J$-indices contains $w_\rho/2$ even ones, even after a remainder advances $U$ by an odd amount, so $S_{\mathrm{alt}}$ is split on every cohort of range $\ge 2$.

**Filtration.** With $\mathcal F_l$ generated by the permutations of blocks meeting $[1, l]$, a complete $B^*(n) \subset (l_n, u_n]$ is independent of $\mathcal F_{l_n}$. Then $Z_n$ is $\mathcal F_{l_{n'}}$-measurable once $u_n \le l_{n'}$, which the step-$\Theta_b(K_r)$ progressions of `windowBase_cut_nesting` provide. Azuma over $O_b(K_r)$ progressions of length $\Theta_b(3^r/K_r)$ gives a summable failure probability.

**Required repairs (moving-block hypotheses).**

1. *Block position.* The README picks "at least one complete block $B^*(n) \subset (l_n, u_n]$" and then invokes LS-28 §3. LS-28 §3 bounds $\sum_n |M_n|$ only for complete blocks retained in the left part $(l_n, B_n]$, whose exponents form an interval $I_n \subset [0, K)$ (LS-28 §2). By the third clause of `BA-320`, a block reaching toward $u_n$ forces $|M_n| \to 1$ on a positive proportion of starts. The proof must choose $B^*(n) \subset (l_n, B_n]$. Such a block exists: that half-window holds $K_r = 3L(3^{r+1})$ consecutive odd sites and $w \le K_r/3$, off the $O(L^3)$ exceptional shifts.
2. *Width hypothesis.* LS-28 (1) uses $K/5 \le w \le K/3$ with $M_n$ normalized by $w$. Here $w_\rho = 2\lfloor\rho/2\rfloor \ge \rho - 1$, $K_r = 3L(3^{r+1}) \le 3(\rho+1)$, and $\rho - 1 \ge 3(\rho+1)/5$ for $\rho \ge 4$, so the hypothesis holds. In the single shell per tower level that contains $T_\rho$, two widths occur. Split the shell sum by width and apply LS-28 (1) to each part. State this.
3. *Exceptional count.* "At most 1 tower boundary $T_\rho$ below $3^{r+1}$" should read "in the shell $[3^r, 3^{r+1})$".
4. *Evidence label.* Following the LS-29 precedent, list Azuma–Hoeffding (Zhao 2022, Thm 9.2.8) and Weyl's criterion as `External input`.
5. *Summary.* Item 1's "any prescribed countable list of cohort-split oscillating patterns" should say **binary** (subsets $S$). Lemma 4.2 does not cover integer patterns.

With these repairs the proof is the LS-29 mechanism with rotating pools, and the claim holds almost surely in every integer base $b \ge 2$, for countably many $S$ fixed before the draw.

### 3.3 Proposition 4.4 (E3.3): ACCEPT

(1) is immediate: if $q \in T$ then $\pi^{-1}(S(T) \cap A_t) = B_t$, otherwise it is empty, for every $\omega$. (2) holds because the cohorts $M_q$ occupy consecutive, non-interlaced stretches of $\mathrm{Res}$, each with at most $\rho w_\rho \le L^2$ elements. The first-mismatch separation $\tfrac78 a_m > 2\cdot 3^{-4N}$ for $m \le X'$ gives $\ln N_{\mathrm{net}} \ge (2\ln 2 - o(1))N/L(4N)^2$. The proposition limits the method. It does not establish nonnormality, and the README correctly claims none. Optional: name $\mathcal K_0 = \{j(0)\}$ and the remainder singletons as trivial components.

## 4. E4 · Exposure-lag floors

### 4.1 Theorem 5.1 (E4.1): ACCEPT

I audited every step, for $u_n \le n+1$, for finite $u_n > n+1$, and for $u_n = \infty$.

- **Tail.** The odd $m > n+1$ satisfy $m_i \ge n+2+2i$, so $3^n\sum a_m \le \tfrac{2}{9(n+2)}\cdot\tfrac98 = \tfrac{1}{4(n+2)} < \tfrac{1}{4N}$. With $|\mathbf e(t) - 1| \le 2\pi|t|$ this costs $\pi|h|/(2N)$ pointwise, and the loss passes to conditional means.
- **Lag.** $l_n = \min(\tilde u_n, \max(0, n+1-\Delta_r)) \le n+1-\Delta_r$, so the prefix factor is $\mathcal G_{r,n}$-measurable with modulus 1. The interval $(l_n, \tilde u_n]$ is empty or lies inside $(n+1-\Delta_r, n+1]$, and $|\mathbb E[\xi_n \mid \mathcal G]| \ge 1 - 2\,\mathbb P(\text{hit} \mid \mathcal G)$.
- **Incidence.** Each $m \in D$ meets at most $\Delta_r$ shifts, namely $m-1 \le n \le m+\Delta_r-2$, and each such $m$ is at most $3N$. So the bound holds pointwise in $\omega$.

**Hidden assumptions.** None was smuggled in. The proof uses no independence, exchangeability or product structure. It needs only:

- measurability of $\omega \mapsto (I_k(\omega))$, so that $\mathbb E[d_D]$ and the conditional expectations exist;
- the lag-$\Delta_r$ exposure condition, which defines the class $\mathfrak M(\Delta)$ and is therefore a statement about the proof method, not about the law.

A filtration that reveals less than $D \cap [1, n+1-\Delta_r]$, such as the trivial one, is outside the theorem, and the README never claims otherwise. Required wording: the theorem is stated for base-3 phases on $n \in [N, 3N)$. Say so, or note the routine extension to the shells $N \le \alpha n < 3N$.

Checker §D detail: the general floor test passes with a margin of $10^{-9}$ added to a downward-rounded $|\cdot|$. That is a near-exact check, certifying (5.1) up to $10^{-9}$ on those finite spaces. The $r = 5$ test "$> 4/5$" is exact. Theorem 5.1 itself is proved, so this affects only the wording "confirms directly".

### 4.2 Theorem 5.2 and Corollary 5.3 (E4.2): ACCEPT WITH MINOR REVISIONS

**Theorem 5.2** is correct. (5.2) has $\liminf = 0$, so suitable $r_m$ exist. Disjointness gives $\sum_u \mathbb E[d_{I_{j(2u)}}(3^{r_i+1})] \le (3^{r_i+1}+1)/2$, so the terms tend to 0. The three-way split at shell $r_m$ is bounded by $2^{-m-1} + 2^{-m-1} + \sum_{i>m} 2^{-i-1}$; the condition for $u_i$ covers $r_m$ whenever $m \le i$. Monotone convergence handles the countable union. $S_*$ depends only on the law, not on $\omega$, and both $S_*$ and $J \setminus S_*$ are infinite. Measurability for $D = E_{S_*}$ follows from countable unions.

**Corollary 5.3(1)** is correct as a contrapositive. A positive $\liminf$ gives $c_F$ and $r_0$. Averaging over the finite set $F$ and bracketing $3^{r+1} \le X < 3^{r+2}$ yields $c\,X/\ln X$. **Corollary 5.3(2)** is correct as a method floor. Failure of (5.2) gives $\Delta_r \gtrsim 3^r/\beta(3^{r+1})$. Phase 80 Prop. 5.6, which holds uniformly in $\omega$ under a deterministic per-class budget, together with the requirement $H_r = o(N/\Delta_r)$, gives $\Delta_r = o(\beta(4\cdot 3^r))$. Multiplying and using monotonicity yields $\beta(X) = \omega(\sqrt X)$. Expectation-level hmean is weaker than almost-sure hmean, by bounded convergence, so the floor is the stronger form.

**Required repairs.**

1. *Hypothesis carried through.* "In particular, **no** law in $\mathfrak M(\Delta)$ with $\Delta_r = O(\ln X)$ satisfies $\mathbb E[d_{I_l}(X)] = o(X/\ln X)$ for all $l$" is false read alone. Any deterministic thin partition, such as LS-22, is a law in $\mathfrak M(\Delta)$. The sentence must repeat "satisfying hmean on every non-stabilizing binary union $S \subset J$". The same qualifier is needed in ledger row E4.2 ("for all logarithmic-lag laws in $\mathfrak M(\Delta)$") and in executive-summary item 4.
2. *Notation clash.* In Corollary 5.3(2), and in the summary's "$\beta(X) = \omega(\sqrt X)$", $\beta$ means the deterministic **per-class budget** of Phase 80 Prop. 5.6. Everywhere else in the README, $\beta$ is the **birth count**. Rename the budget, for example $\kappa(X)$. As written, a reader will take (5.5) as a lower bound on births.
3. *Cutoff phrase.* "For every real cutoff $X \ge 3$ … (for $X \ge X_0$)" is self-contradictory. Keep "$X \ge X_0$".
4. *Scope of §6.* "Theorem 5.2 shows why any positive proof of $\mathcal T$ cannot come from modifying the block-permutation / exposure-martingale machinery of Phases 80–83" overstates the result. The floors cover hmean at logarithmic lag, and hmean plus a step-$\Delta_r$ progression Azuma union bound at any lag. They do not cover large-lag laws with other concentration arguments, such as the conditional second-moment route of LS-28 (S′). Scope the sentence accordingly.
5. *§E certificate.* "Capacity ratio $> 10^{74}$ at $r = 160$" compares the $\log_2$ net lower bound with the progression length $\lceil 2N/\Delta\rceil$ at $\Delta = \lceil N/(2L(3N))\rceil$. Label it an illustration of (5.5) on finite data, not a check of the asymptotic statement.

## 5. E5 · Open status and BA-311: ACCEPT

$\mathcal T$ stays honestly `Open`. Every refutation in the package works at positive birth density. E1 needs the repaired hypothesis, and E2 needs density $\ge 511/2048$. These are regimes where `BA-311` says nothing, because `BA-311` concerns birth positions and the three size inequalities at density zero. E3.3 and E4 limit methods and refute nothing. That matches `BA-311`, LS-22 and the dispatch stop rule: an adversary for a precisely defined regime, a cost floor for a named class of laws, and a documented gap.

Required wording: the §1 table says that E2–E4 "respect `BA-311`" because "our obstructions use actual discrete partition structure". For E1 and E2 that reason is inaccurate. Their steering uses only births and the three size bounds, which are exactly `BA-311`'s ingredients. They respect `BA-311` because they operate at positive birth density. In §7, $m'$ in $\mathrm{ord}_{m'}(3)$ is undefined.

## 6. Hail independent replay

I exported the exact tree of `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb` with `git archive … notes/phase84/Thin` and piped it over `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/p84_Erev.XXXXXX`. The directory was `/tmp/p84_Erev.02EFsK`, removed by `trap 'rm -rf -- "$T"' EXIT`, and a post-run listing found 0 remaining `/tmp/p84_Erev.*` directories. No WSL was used, and `~/wave3b-timing` and `~/phase83-hail` were not touched.

| Item | Result |
|---|---|
| Host | `Linux 7.0.0-43-generic x86_64`, `Python 3.14.4` |
| `python3 -I -B checker.py` | exit 0, 0 bytes on stderr |
| `python3 -I -B -O checker.py` | exit 0, 0 bytes on stderr |
| `cmp` against `expected_output.txt` | identical in both modes |
| Output | 10 lines, 840 bytes, `checks: 562699  failures: 0`, SHA-256 `1f253185a39a4a9c037badf4b6dfb23a930b76e4b8e3c3ed481dad62a0ba29ae` (both modes) |
| CR bytes | 0 in `checker.py`, `inputs.json`, `expected_output.txt` |
| `assert` statements in `checker.py` | 0 |

| File (LF, as replayed) | SHA-256 | Matches README §8 |
|---|---|---|
| `.gitattributes` | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` | yes |
| `inputs.json` | `f85659e9181db317ffccd970a04e28aee3ce0e028fdeaa0998507e9ecbbdca7a` | yes |
| `checker.py` | `d2909755f8305d81c3f3734f61e20a61bec16fc78b03b1fa05a5a668b96ab5b0` | yes |
| `expected_output.txt` | `1f253185a39a4a9c037badf4b6dfb23a930b76e4b8e3c3ed481dad62a0ba29ae` | yes |
| `README.md` | `012ee81e909103da0deb9148a8ef7eacf23a8c4f73b65e75e24f3ad250857883` | (not listed) |

The replay certifies only the finite arithmetic. For E1.2 in particular, the checker tests one specific $\mathcal L_{\mathrm{epoch}}$ prefix with $\rho = 4$, which satisfies the repaired hypothesis. It cannot detect the gap in §1.2.

## 7. Required repairs, in order

1. **E1.2.** Strengthen the hypothesis to $\rho\,T_{\rho-1} = o(X_\rho)$, or $\Sigma_\rho(T_{\rho-1}) = o(X_\rho)$, in Cor. 2.2, the ledger and summary item 2. Drop "base-729 block counting".
2. **E2.2 and summary item 3.** Remove "defeats every finitely- or multi-scale-periodically punctured positive-density layout" and "closing the open regime", or prove them. Record the equidistributed-hole layout as an open next test.
3. **E3.2.** Choose $B^*(n)$ in LS-28's retained half $(l_n, B_n]$. State $K_r/5 \le w \le K_r/3$ and split the boundary shell by width. List the external inputs. Say "binary" in summary item 1.
4. **E4.2.** Carry the hmean hypothesis into the "in particular" sentence, the ledger and summary item 4. Rename the per-class budget. Fix "$X \ge 3$ / $X \ge X_0$". Scope the §6 response.
5. **E2.1.** Report the checker's actual $k \le 7$ enumeration. Add the triadic boundary terms to the density estimate. Describe the finite queue certificate accurately.
6. **E4.1, E5, minor.** State the base-3 scope. Mention the $10^{-9}$ tolerance in checker §D. Correct the `BA-311` rationale in the §1 table. Define $m'$ in §7.

After repair 1, no remaining claim has a failed step. Cross-model review is not independent human peer review.
