# Phase 65 Wave II Cross-Track Exchange W2-Ex-E2E3-Neon: Multi-Lag Sparsity, the Four-Regime Deficit Map, and 2-Adic Padé Isometry for *e*

- **Track & Role:** Phase 65, Wave II Cross-Track Exchange **W2-Ex-E2E3-Neon** (repaired under **W2-Ex-E2E3-Repair-Neon**, Antigravity Gemini 4 Neon, xhigh)
- **Branch & Base Commit:** `research/phase-65-classical-repetitions` at `250deacac3e2a771e6ea40e00ef4a8fb92737f57`
- **Owned Deliverables:** this note and exact zero-float verifier [`scripts/phase65_w2_ex_e2e3_neon.py`](../../scripts/phase65_w2_ex_e2e3_neon.py)
- **Audited Wave I Inputs & Review (read-only, unmodified):**
  - E2: [`w1-e2-euler-lags-astra.md`](w1-e2-euler-lags-astra.md) and [`r1-e2-euler-lags-review-neon.md`](r1-e2-euler-lags-review-neon.md)
  - E3a: [`w1-e3a-euler-literal-opus.md`](w1-e3a-euler-literal-opus.md) and [`r1-e3a-euler-literal-review-grok.md`](r1-e3a-euler-literal-review-grok.md)
  - E3b: [`w1-e3b-euler-greedy-astra.md`](w1-e3b-euler-greedy-astra.md) and [`r1-e3b-euler-greedy-review-opus.md`](r1-e3b-euler-greedy-review-opus.md)
  - Wave II hostile referee report addressed in §6: [`r2-ex-e2e3-review-astra.md`](r2-ex-e2e3-review-astra.md)

**Scope & Governance.** Every conclusion below is derived strictly from the stated audited Wave I inputs and named kernel-verified declarations; no two conditional statements discharge one another, and all failed branches and revised constants are preserved explicitly. No Lean declaration is added and **no benchmark status changes**: [`OB-15`](../../docs/benchmarks/occurrence-benchmarks.toml#L308) already records infinite occurrence of both binary digits of $e$, while its superlogarithmic binary transition target $T_2(N)/\log N \to \infty$ — together with [`BC-16`](../../docs/benchmarks/classical-constants.toml#L397) normality/discrepancy, [`OB-16`](../../docs/benchmarks/occurrence-benchmarks.toml#L329) prescribed ternary digit occurrence, $\mu_*(e; b) < 2$, and $C((b-1)b^n) \to \infty$ — all remain `Open`. Every digit or bit-run table below is a finite measurement only. Cross-provider AI review is internal review and **not independent human peer review**.

---

## Executive Verdict & Evidence Ledger

| Result / Question | Outcome | Evidence Label |
|---|---|---|
| **Lemma 1.1** — Radix-difference coincidence multiplicity: for integral $1 \le g \le G$, at most $\lfloor\log_b G\rfloor + 2$ endpoints $j$ and $(\lfloor\log_b G\rfloor + 2)^2$ pairs $(i,j)$ satisfy $b^j - b^i = g Q$ | **Proved** (bypasses E2 §3.5 general-$g$ obstruction for radix differences; 720 distinct triples in `[C5]`) | `Paper proof`, `Finite certificate` |
| **Theorem 1.2 & Cor. 1.3** — Unrestricted all-lag / multi-period near-doubling endpoint sparsity: $|\mathcal{J}_{b,\alpha}(X,K)| \ll_{b,\alpha} b^K(K+1)(1+\log^* X)$ for Padé-unit bases (all $\gcd(b,30)>1$, plus $17,19,\dots$), and $+ O_{b,\alpha}(\log X)$ in **every** base $b \ge 2$; density $0$ up to $K=(1-\epsilon)\log_b X$ in every base | **Proved** (upgrades E3a Cor. 8.1 from lag $1$ to all periods $r \le j - j^\alpha$ simultaneously at $j' = t_j + 1$ with 2-unit deficit shift) | `Paper proof`, `Finite certificate` |
| **Theorem 1.4(a)** — Explicit all-$n$ tail first-repeat theorem: $r_0(n; i_*(n; b)) \ge n + 1$ for **every** integer $n \ge 1$ and $b \in \{2,3,4,5,6,10\}$ ($i_*(n;b) = \frac{\log n - \log\log n}{\log\beta(b)} + O_b(1)$); plus eventual $B=9$ all-lag and eligible-lag $B=17$ refinements | **Proved** (0 failures for $1 \le n \le M_0(b)$, E2 Eq. (7) for $n > M_0(b)$) | `Lean-supported paper proof` ($b\in\{2,3,4,6\}$) / `Paper proof` ($b\in\{5,10\}$), depends on `Finite certificate` |
| **Theorem 1.4(b)** — Density-1 super-doubling tail first-repeat: $\#\{n \le X : r_0(n; n^\alpha) < n + (1-\epsilon)\log_b n\} \ll_{b,\alpha,\epsilon} X^{1-\epsilon}(\log X)^2(1+\log^* X)$ in **every** base $b \ge 2$ | **Proved** (zero external inputs; breaks $r_0 = n$ by $+(1-\epsilon)\log_b n$ on a density-1 set) | `Paper proof` |
| Unrestricted $r_0(n)$ or $p(n)$ improvement over Davis (1978) / Bugeaud–Kim (2026) | **Failed branch (preserved)** — deleting the logarithmic strip $i_*(n;b) \sim \frac{\log n}{\log\beta(b)}$ leaves $n + 1 - i_*(n;b)$ distinct factors ($< n+1$) and misses $i=0$ (binary $r_0(4)=3<4$) | `Paper proof`, `External input` (comparison only) |
| **Prop. 2.1 & 2.2** — E2 B3 $\to$ E3b negative transfer: B3 and the absolute-error estimates $64U^2/k \le U$ / $U_{\mathrm{coord}}^2 \le k$ are confined to $d \le \log_b n - \log_b\log_b n + O_b(1)$ (while cancellation in $\Delta_k$ is possible: $\alpha=\beta=k$ gives $|\Delta_k|\to 1/4, C(q)\sim k^2/2$); on E3b's chain ($J \gg \log N$ unconditionally), $b^D(D+1)(1+\log^* N) = o(\log N)$ is sufficient for $o(J)$; multi-step carry combinations $(b^{r-n}-\Delta)q_n$ and late exceptional differences $b^v - b^u$ suffer exponential cost blowup | **Proved** (no new E3b greedy-chain edge regime excluded by B3) | `Paper proof`, `Finite certificate` |
| **Theorem 2.3** — Four-regime deficit map on $e$ (Regimes 1–4 across E1/E2 B1–B2, E2 B3 / GF-550, E3b effective & asymptotic, and `OB-15` / $\mu_* < 2$) | **Synthesized** (separates deficit conventions, denominator populations, thresholds, evidence labels, and base-2 proxy comparisons) | `Paper proof`, `Finite certificate` |
| **Theorem 3.1 & Cor. 3.2** — Sharpened Theorem 4.2 piecewise floor: Grok's universal `7/8` ($k \ge 0$, revising `r1-e3a` line 158's `> 7/5` slip to exact global minimum $1/(e-2) \in (139/100, 7/5)$) upgraded for every $k \ge 1$ to piecewise $C_k$ ($C_1 = 35/22$, $C_k = \frac{(8k+4)(4k+6)}{(4k+3)(4k+7)} \ge 56/33$ for $k \ge 2$, $\nearrow 2$ sharply); forces universal basis-independent lower bound $\|L\|_\infty > \frac{35(b-1)}{22(b+1)} b^{\max(d,m)}$ ($k \ge 2$; $7/8$ at $k=1$), complemented at balanced $k$ by E3b's upper bound $\le 64(z+2)^2 b^{\max(d,m)}$ | **Proved** (splits universal lower bound from balanced upper bound; compares $x_*$ on doublings and $d \ge \delta n$ departures to E3b's $\exp(O(n^{1/80}(\ln n)^{79/80}))$ budget) | `Paper proof` (from kernel-verified `pade_determinant`, `pade_error_lt`), `Finite certificate` |
| **Theorem 3.3** — Exact 2-adic isometry $v_2(Q_k - Q_l) = 1 + v_2(k - l)$ ($k \equiv l \bmod 4$), single-column $\pm 1$ valuation law, and exact mod-$2^m$ bijection $Q_{4t+\rho} : \mathbb{Z}/2^{m-3}\mathbb{Z} \xrightarrow{\sim} \epsilon_\rho + 8(\mathbb{Z}/2^{m-3}\mathbb{Z})$ ($m \ge 3$) | **Proved** (10-line proof via $B_n = \lfloor n/2\rfloor + s_2(n) \ge 4$ for $n \ge 5$ and exact degree-8 truncated polynomial check) | `Paper proof` (from kernel-verified `padeDenominator_eq_signed_sum`), `Finite certificate` |
| **Corollary 3.4** — `GF-469` vs E3a Prop. 5.2(3) bit runs in $Q_{k'}$: boundary **$h = 1$** ($|\beta'| = 1$; also $h = 2$ since $\pm 3 \not\equiv \pm 1 \bmod 8$) is eventually **excluded** ($v_2(Q_{k'}\mp 1) \le 1+\log_2(k'+2) = o(g_j)$), while arbitrary bounded $h \ge 2$ (from $h = 3$, target $\pm 7$) is **`Open` / unresolved**; for fixed $\lambda \in (\sqrt{2}-1, 1)$, Theorem 3.3(3) refutes **single-column image prohibitions over unrestricted indices** (excluding only even residues and $3,5\bmod 8$), while balanced-index & joint-column constraints remain **`Open`** | **Proved** (scoped single-column image refutation + $h=1$ exclusion; mixed Archimedean–2-adic balanced-index problem stays `Open`) | `Paper proof`, `Finite certificate` (`Open` for general bounded $h \ge 2$ & balanced fixed $\lambda$) |
| Finite bit-run scan of $Q_2, \dots, Q_{500}$ ($1{,}102{,}734$ bits) | Max equal-bit run = max centered-residue drop = **19** at $k=301, g=337$ (`bl=2646`, bits `318..336` all `1`); 460/460 indices $41 \le k \le 500$ ($485 \le v+w \le 9{,}544$, $3 \le g \le B$ certified) exclude E3a Prop. 5.2(3) at $\lambda=1/2$ | `Finite certificate` (finite measurement only) |
| `OB-15` ($T_2(N)/\log N \to \infty$), `OB-16`, $\mu_*(e;b) < 2$, $C((b-1)b^n) \to \infty$, `BC-16` normality/discrepancy | **Not proved** (no benchmark status changes; `OB-15` already records infinite occurrence of both binary digits) | `Open` |

---

## 1. E2 B3 $\to$ E3a: All-Lag Near-Doubling Sparsity, Coincidence Multiplicity, and Tail First-Repeat Complexity

### 1.1 Alignment of E2 and E3a Notations

Recall the audited notation across E2 ([`w1-e2-euler-lags-astra.md`](w1-e2-euler-lags-astra.md#L5)) and E3a ([`w1-e3a-euler-literal-opus.md`](w1-e3a-euler-literal-opus.md#L37-L44)):

- Write $d_1, d_2, \dots$ for the fractional base-$b$ digits of $e$ ($b \ge 2$). For $0 \le i < j$, $L_e(i, j)$ is the length of the longest common prefix of $(d_{i+1}, d_{i+2}, \dots)$ and $(d_{j+1}, d_{j+2}, \dots)$, with lag $r = j - i \ge 1$.
- For $j \ge K$, the inequality $L_e(i, j) \ge j - K$ holds if and only if the block of fractional digits on positions $i+1, \dots, j + \lceil j - K \rceil$ is purely periodic with period $r = j - i$ (not necessarily least period).
- By E2 Eq. (5) (`Paper proof`), setting $q = b^j - b^i = b^i(b^r - 1)$,
  ```math
  b^{j-1} \le (b-1)b^{j-1} \le q < b^j, \qquad C(q) = q\|qe\| < (1 - b^{-r})b^{j - L_e(i, j)} < b^{j - L_e(i, j)}.
  ```
- Literal changes $t_1 < t_2 < \dots$ of E3a ($d_{t_j} \ne d_{t_j+1} = \dots = d_{t_j+g_j} \ne d_{t_j+g_j+1}$, $g_j = t_{j+1} - t_j$) correspond precisely to lag $r = 1$ at $(i, j') = (t_j, t_j + 1)$: here $q = b^{t_j+1} - b^{t_j} = (b-1)b^{t_j} = q_j$ and $L_e(t_j, t_j + 1) = g_j - 1$, so $g_j \ge t_j - K$ is equivalent to $L_e(t_j, t_j+1) \ge (t_j + 1) - (K + 2)$.
- E3a Corollary 8.1 (`Paper proof`, from `GF-550` (1)) counts near-doubling literal changes (lag $r = 1$ only) in every base $b \ge 2$ because literal changes satisfy $b \nmid P_j$ (E3a Lemma 1.1(4)) and nearestness for $g_j \ge 2$ (E3a Corollary 1.3), making them automatically primitive hits for the single fixed multiplier $s = b - 1$.

E2's B3 theorem ([`w1-e2-euler-lags-astra.md`](w1-e2-euler-lags-astra.md#L176-L192)) counts **all** denominators $q$ simultaneously across all multipliers with $C_0 U \log_2(2U) \le H_q \le X$, $v_\ell(q) \ge \theta H_q^\alpha$, and $C(q) \le U$ (where $H_q = \log_2 q$), obtaining at most $2 D \ell^2 (16 U (1 + \ln(4U)) + 1)(1 + \log^* X)$ hits for $\ell \in \{2, 3, 5\}$ and more generally for every **Padé-unit prime** $\ell$ (a prime dividing no $Q_t$, tested via $0 \le t \le (\ell - 1)/2$; `[C4]` certifies all 17 Padé-unit primes $\le 100$: $2, 3, 5, 17, 19, 23, 29, 37, 43, 47, 53, 59, 61, 67, 73, 83, 89$, versus the 8 non-unit primes $7, 11, 13, 31, 41, 71, 79, 97$).

### 1.2 Bypassing the Non-Unit Prime Obstruction for Radix Differences

In E2 §3.5, for a non-unit prime such as $\ell = 7$ ($Q_2 = 7, Q_4 = 1001 = 7 \cdot 11 \cdot 13$), B3's conditional obstruction allows $\Theta(\sqrt{k})$ arbitrary denominators $q = g Q_k$ ($1 \le g \le \sqrt{k}$, $\ell \nmid g$) to share a single Padé denominator $Q_k$. When $q$ is restricted to **radix differences** $q = b^j - b^i$, that obstruction collapses completely:

**Lemma 1.1 (Radix-Difference Coincidence Multiplicity Lemma).** `Paper proof` (certified across 720 strictly distinct `(b, Q, G)` triples — 544 from the deduplicated grid plus 176 `Q = 1`/`G = 1` edge cases — in `[C5]`). *Fix any integer base $b \ge 2$, any positive integer $Q \ge 1$, and any real $G \ge 1$. Then:*
1. *The number of integers $j \ge 1$ admitting an integer $0 \le i < j$ and an **integer** $g \in \mathbb{Z}$ with $1 \le g \le G$ and $b^j - b^i = g Q$ is at most $\lfloor \log_b G \rfloor + 2$.*
2. *The total number of integer pairs $(i, j)$ with $0 \le i < j$ and $b^j - b^i = g Q$ for some **integer** $g \in \mathbb{Z}$ with $1 \le g \le G$ is at most $(\lfloor \log_b G \rfloor + 2)^2$.*

*Proof.*
1. Since $b^{j-1} \le b^j - b^i < b^j$ and $Q \le g Q \le G Q$, every qualifying $j$ satisfies $\log_b Q < j \le \log_b Q + \log_b G + 1$, an interval of length $\log_b G + 1$ containing at most $\lfloor \log_b G \rfloor + 2$ integers.
2. Factor $Q = Q' Q''$ uniquely so that every prime factor of $Q'$ divides $b$ and $\gcd(Q'', b) = 1$. Since $Q \mid b^i(b^{j-i} - 1)$ with $\gcd(b^i, b^{j-i} - 1) = 1$, we must have both $Q' \mid b^i$ and $Q'' \mid (b^{j-i} - 1)$.
3. From $Q' \mid b^i$ we get $b^i \ge Q'$, so $i \ge \log_b Q'$. Combining with $j \le \log_b Q' + \log_b Q'' + \log_b G + 1$ bounds the lag $r = j - i \ge 1$ by $1 \le r \le \log_b Q'' + \log_b G + 1$.
4. If $Q'' = 1$, there are at most $\lfloor \log_b G \rfloor + 1$ choices for $r$ (hence $i$) for each fixed $j$. If $Q'' \ge 2$, let $d = \operatorname{ord}_{Q''}(b) \ge 1$; then $Q'' \mid (b^d - 1)$ implies $b^d \ge Q'' + 1 > Q''$, so $d > \log_b Q''$ as well as $d \ge 1$. Since $d \mid r$, the number of admissible lags $r$ for each fixed $j$ is at most
   ```math
   \left\lfloor \frac{\log_b Q'' + \log_b G + 1}{d} \right\rfloor < 1 + \frac{\log_b G + 1}{d} \le \log_b G + 2,
   ```
   hence at most $\lfloor \log_b G \rfloor + 2$ integers $r$. Multiplying by the at most $\lfloor \log_b G \rfloor + 2$ choices of $j$ yields (2). $\square$

### 1.3 Unrestricted All-Lag and Multi-Period Near-Doubling Sparsity

Notice an essential distinction when lifting E2 B3 §3.6 from **pairs** $(i, j)$ to **second endpoints** $j$: for growing $K$, E2 §3.6 warns that pairs below the B3 height cutoff $j_0(K) := 1 + C_0 b^K \log_2(2 b^K) / \log_2 b$ incur a quadratic trivial cost $\binom{\lfloor j_0(K)\rfloor}{2} = O_{b,\alpha}(b^{2K}(K+1)^2)$. Counting **distinct second endpoints** $j$ eliminates that squaring completely because there are at most $\lfloor j_0(K) \rfloor = O_{b,\alpha}(b^K(K+1))$ integers $j < j_0(K)$.

Define for every $b \ge 2$, $\alpha \in (0, 1)$, $X \ge 2$, and real $K \ge 0$ the **all-lag near-doubling second-endpoint set** (using an existential integer start $i$, so endpoints with empty start sets such as $j = 2$ at $\alpha = 1/2$ are never counted)
```math
\mathcal{J}_{b,\alpha}(X, K) := \left\{ 1 \le j \le X : \exists\, i \in \mathbb{Z}\ \text{with}\ j^\alpha \le i < j\ \text{and}\ L_e(i, j) \ge \lceil j - K \rceil \right\}
```
(for $j > K$, equivalently the set of indices $j \le X$ at which $e$ admits a periodic block of **some** period $r = j - i \in [1, j - j^\alpha]$ extending through position $j + \lceil j - K \rceil$; since $L_e(i, j) \in \mathbb{Z}_{\ge 0}$, $L_e(i, j) \ge j - K$ is equivalent to $L_e(i, j) \ge \lceil j - K \rceil$, which is vacuous for $j \le K$).

**Theorem 1.2 (All-Lag / Multi-Period Near-Doubling Sparsity in Every Base).** `Paper proof` (from E2 §3.5–§3.6 + Lemma 1.1). *Fix any integer base $b \ge 2$ and $\alpha \in (0, 1)$. Uniformly for all $X \ge 2$ and real $K \ge 0$:*
1. *If $b$ is divisible by at least one Padé-unit prime $\ell$ (in particular whenever $\gcd(b, 30) > 1$, or $17 \mid b$, $19 \mid b$, etc.), then*
   ```math
   |\mathcal{J}_{b,\alpha}(X, K)| \ll_{b,\alpha} b^K (K + 1)(1 + \log^* X).
   ```
2. *For **every** integer base $b \ge 2$ (including bases prime to $30$ with no Padé-unit prime factor, such as $b = 7, 11, 13$),*
   ```math
   |\mathcal{J}_{b,\alpha}(X, K)| \ll_{b,\alpha} b^K (K + 1)(1 + \log^* X) + \log X.
   ```
3. *For the full **pair count** $\mathcal{P}_{b,\alpha}(X, K) := \#\{(i, j) \in \mathbb{Z}^2 : j^\alpha \le i < j \le X,\ L_e(i, j) \ge \lceil j - K \rceil\}$:*
   - *above the B3 cutoff $j \ge j_0(K)$, the count is $O_{b,\alpha}(b^K(K+1)(1 + \log^* X))$ for Padé-unit bases, and $O_{b,\alpha}(b^K(K+1)(1 + \log^* X) + (\log X)^2)$ for every $b \ge 2$;*
   - *unrestricted over all $1 \le j \le X$, adding the trivial early-pair bound $\binom{\lfloor j_0(K)\rfloor}{2}$ yields $O_{b,\alpha}(b^{2K}(K+1)^2 + b^K(K+1)(1+\log^* X))$ for Padé-unit bases (plus $O_{b,\alpha}((\log X)^2)$ in general).*

*Proof.* Set $U = b^K \ge 1$ and pick any prime $\ell \mid b$ (a Padé-unit prime if one divides $b$). Take $\theta = v_\ell(b)/(\log_2 b)^\alpha$ and $C_0 = C_0(\ell, \alpha, \theta)$ from E2 (8), with $j_0(K) = 1 + C_0 U \log_2(2U)/\log_2 b$.
- **Early endpoints ($j < j_0(K)$):** There are at most $\lfloor j_0(K) \rfloor \ll_{b,\alpha} b^K(K+1)$ integers $j$, and at most $\binom{\lfloor j_0(K)\rfloor}{2} \ll_{b,\alpha} b^{2K}(K+1)^2$ pairs $(i, j)$.
- **Late noncoincident hits ($j_0(K) \le j \le X$, $P(q)/q \ne E_t/Q_t$):** Every qualifying pair $(i, j)$ gives $q = b^j - b^i$ with $(j-1)\log_2 b \le H_q < j\log_2 b \le X\log_2 b$, $v_\ell(q) = i v_\ell(b) \ge \theta H_q^\alpha$, and $C(q) < U$. Since $(i, j) \mapsto q$ is injective (whole-base valuation recovers $i$, then $q + b^i$ recovers $j$), E2 §3.5 bounds all noncoincident pairs by $O_{b,\alpha}(U\log(2U)(1 + \log^* X))$ for **every** prime $\ell$.
- **Late coincident hits ($j_0(K) \le j \le X$, $q = g Q_t$):** If $\ell$ is a Padé-unit prime, $\ell \nmid Q_t$ excludes coincidences completely via E2 (10)–(11), proving (1) and the Padé-unit case of (3). For an arbitrary prime $\ell$, for each distinct coincident index $t$ that occurs, select the qualifying pair whose denominator $q(t)$ has the **largest** height $H_{q(t)}$. By E2 (10) and $H_q \ge 600 U$, every hit sharing $Q_t$ has $1 \le g < H_q \le H_{q(t)}$. Applying E2 §3.5 (with `r1-e2` clarification `m1`: applying E2 (11) at each $H_{q(t)}$ individually to get $v_\ell(Q_t) - m \ge \theta H_{q(t)}^\alpha / 2$) to the single pair $(a', h') = (1, 0)$ partitions the distinct coincident $t$'s into at most $2 D \ell^2$ ordered sublists whose heights $600 \le H_0 < H_1 < \dots < H_{L-1} \le X \log_2 b$ satisfy the two-step tower jump $H_{r+1} \ge 2^{H_r}$ (with $L \le 1 + \log^*(X \log_2 b)$). Because $x \ge 2\log_2 x$ for all $x \ge 4$, we have $\log_2 H_r \le \frac{1}{2} H_r \le \frac{1}{2}\log_2 H_{r+1}$, so by Lemma 1.1 with $G = H_{q(t)}$, the coincident contribution to $|\mathcal{J}_{b,\alpha}(X, K)|$ per sublist is at most
  ```math
  \sum_{r=0}^{L-1} (\log_b H_r + 2) \le 2\log_b(X \log_2 b) + 2(1 + \log^*(X \log_2 b)) \ll_b \log X,
  ```
  and the coincident contribution to pairs per sublist is at most $\sum_{r=0}^{L-1} (\log_b H_r + 2)^2 \le \frac{8}{3}(\log_b(X\log_2 b))^2 + 8(1 + \log^*(X\log_2 b)) \ll_b (\log X)^2$. Summing over the at most $2 D \ell^2$ sublists proves (2) and (3). $\square$

**Corollary 1.3 (Growing $K$ and All-Period Literal-Change Sparsity — Upgrading E3a Cor. 8.1).** `Paper proof`. *Fix $\alpha \in (0, 1)$.*
1. *(Natural density zero in every base $b \ge 2$.)* For every fixed $\epsilon \in (0, 1)$ and $K = (1-\epsilon)\log_b X$,
   ```math
   |\mathcal{J}_{b,\alpha}(X, (1-\epsilon)\log_b X)| \ll_{b,\alpha} X^{1-\epsilon}\log X\,(1 + \log^* X) = o(X),
   ```
   and the total pair count satisfies $\mathcal{P}_{b,\alpha}(X, (1-\epsilon)\log_b X) = O_{b,\alpha}(X^{2-2\epsilon}(\log X)^2) = o(X^2)$ (and for fixed $0 < \epsilon \le \frac{1}{2}$ with $K = (\frac{1}{2}-\epsilon)\log_b X \ge 0$, $\mathcal{P}_{b,\alpha}(X, K) = o(X)$; the same holds for larger $\epsilon$ by monotonicity from $K = 0$).
2. *(Polylogarithmic growth.)* For every fixed $c > 0$ and $K = \lfloor c \log_b \log X \rfloor$, $|\mathcal{J}_{b,\alpha}(X, K)| \ll_{b,\alpha,c} (\log X)^c (\log\log X)(1 + \log^* X) + \log X$.
3. *(Change-index density zero across all periods simultaneously.)* Let $t_1 < t_2 < \dots < t_m$ be the base-$b$ literal changes of $e$. By E3a Proposition 2.3, $\log^*(t_m + 1) = \log^* m + O_b(1)$. Because the lag-$1$ long match of change $t_j$ lives at second endpoint $j' = t_j + 1$ with $L_e(t_j, t_j + 1) = g_j - 1$ (whereas $L_e(t_j - 1, t_j) = 0$), applying Theorem 1.2(1) at $X = t_m + 1$ and $K = (1 - \epsilon)\log_b m + 2$ whenever $b$ has a Padé-unit prime factor (including every base with $\gcd(b, 30) > 1$) yields
   ```math
   \#\left\{j \le m : \exists\, i \in \mathbb{Z}\ \text{with}\ (t_j + 1)^\alpha \le i < t_j + 1\ \text{and}\ L_e(i, t_j + 1) \ge (t_j + 1) - \big((1-\epsilon)\log_b m + 2\big)\right\} \ll_{b,\alpha} m^{1-\epsilon}\log m\,(1 + \log^* m) = o(m).
   ```
   For every $j$ with $(t_j + 1)^\alpha \le t_j$, taking $i = t_j$ gives $L_e(t_j, t_j + 1) = g_j - 1 \ge (t_j + 1) - ((1-\epsilon)\log_b m + 2) \iff g_j \ge t_j - (1-\epsilon)\log_b m$, directly recovering E3a Corollary 8.1 while simultaneously controlling all other lags $r = (t_j + 1) - i$ with $i \ge (t_j + 1)^\alpha$.
   *Preserved limitation for non-unit bases:* If $b$ has no Padé-unit prime factor (e.g. $b = 7, 11, 13$), E3a Corollary 8.1 still gives $o(m)$ for lag $r = 1$ (using $b \nmid P_j$ primitivity in `GF-550`), whereas Theorem 1.2(2) at $X = t_m + 1$ incurs $+\log(t_m + 1)$, which is $o(m)$ if and only if $(\log t_m)/m \to 0$ (i.e. `OB-15` in base $b$ — an `Open` condition not assumed here).

*Finite scan (`[C2]`, `Finite certificate`, finite measurements only):* Across $2 \le j \le 600$ with $\alpha = 1/2$ (rejecting empty start set $j = 2$ where $\lceil \sqrt{2}\rceil = 2$), exact endpoint counts $|\mathcal{J}_{b,1/2}(600, K)|$ and pair counts $\mathcal{P}_{b,1/2}(600, K)$ for $K = (0, 2, 4, 8)$ are:

| Base $b$ | $\max L$ | $\min_{j \ge 32}(j - L)$ | Endpoints $|\mathcal{J}_{b,1/2}(600, K)|$ ($K=0,2,4,8$) | Pairs $\mathcal{P}_{b,1/2}(600, K)$ ($K=0,2,4,8$) |
|---:|---:|---:|---|---|
| 2 | 18 | 24 | `(0, 2, 5, 7)` | `(0, 2, 7, 22)` |
| 3 | 12 | 27 | `(0, 1, 3, 8)` | `(0, 1, 4, 19)` |
| 4 | 9 | 30 | `(0, 0, 2, 8)` | `(0, 0, 3, 20)` |
| 6 | 7 | 29 | `(0, 0, 3, 7)` | `(0, 0, 4, 19)` |
| 10 | 6 | 31 | `(0, 0, 2, 6)` | `(0, 0, 3, 17)` |
| 7 | 6 | 30 | `(0, 0, 2, 7)` | `(0, 0, 3, 18)` |

### 1.4 Initial Non-Repetitive Complexity and Tail First-Repeat Consequences

For an infinite base-$b$ digit word, recall the unrestricted first-repeat position (initial non-repetitive complexity) $r_0(n) := \min\{j \ge 1 : \exists\, 0 \le i < j,\ L_e(i, j) \ge n\}$ (so Bugeaud–Kim's first-return function is $r(n) = n + r_0(n)$) and define for any real $I \ge 0$ the **tail first-repeat position** using integral starts $i \ge \lceil I \rceil$:
```math
r_0(n; I) := \min\left\{j \in \mathbb{Z} : j > \lceil I \rceil,\ \exists\, i \in \mathbb{Z}\ \text{with}\ \lceil I \rceil \le i < j\ \text{and}\ L_e(i, j) \ge n\right\}.
```
For any base $b$ with $\gcd(b, 30) > 1$, let $K_b(j) = \max\{k : Q_k < 4 b^j\}$, let $A(2) = 8, A(3) = A(5) = 1$, and let
```math
i_*(j; b) := \min_{p \in \{2, 3, 5\},\, p \mid b} \left\lceil \frac{1 + \lfloor \log_p(A(p)(K_b(j) + 1)) \rfloor}{v_p(b)} \right\rceil = \frac{\log j - \log\log j}{\log \beta(b)} + O_b(1),
```
where $\beta(b) := \max_{p \in \{2,3,5\},\, p \mid b} p^{v_p(b)}$ (so $\beta = 2, 3, 4, 5, 3, 5$ for $b = 2, 3, 4, 5, 6, 10$). For even bases $b$ and $B \in \{9, 17\}$, define the E2 Eq. (6) 2-adic strip cut with $A_9 = 16$, $A_{17} = 32$ by
```math
i_B(x; b) := \left\lceil \frac{1 + \lfloor \log_2(A_B(K_b(x) + 1)) \rfloor}{v_2(b)} \right\rceil.
```

**Theorem 1.4 (Tail First-Repeat Breakthroughs from B2 and B3).**
- **(a) Explicit All-$n$ Tail First-Repeat Theorem.** `Lean-supported paper proof` ($b \in \{2, 3, 4, 6\}$, using E2 Eq. (7) from kernel-verified `GF-469`, `pade_valuation_three_add`/`sub`, and `pade_general_half_integer`) and `Paper proof` ($b \in \{5, 10\}$ via E2 §2.4's 5-adic proof; note that the $p=2$ branch alone for $b = 10$ is already a `Lean-supported paper proof`), both depending on the `Finite certificate` `[C1]`. *For **every integer $n \ge 1$** and every $b \in \{2, 3, 4, 5, 6, 10\}$,*
  ```math
  r_0\big(n;\, i_*(n; b)\big) \ge n + 1.
  ```
  *Moreover, by E2 Eq. (6): (i) with $B = 9$ (no divisibility side condition, covering **all lags**), for every even base $b$ and every integer $c \ge 0$ with $2 b^c < 9$, eventually $r_0(n; i_9(n + c; b)) \ge n + c + 1$ (giving all-lag additive surplus $+3$ in base $2$ at $c = 2$ and $+2$ in base $4$ at $c = 1$); (ii) with $B = 17$, over any lag class in which **every** candidate pair $(i, j)$ satisfies $3 \mid (b^j - b^i)$ — namely all lags with $i > 0$ when $b \equiv 0, 1 \pmod 3$, and **even lags** $r = j - i \in 2\mathbb{Z}$ when $b \equiv 2 \pmod 3$ — every integer $c \ge 0$ with $2 b^c < 17$ satisfies the corresponding eventual lower bound $\ge n + c + 1$ (in particular in base $2$ at $c = 3$, the even-lag tail first-repeat satisfies $r_0^{\mathrm{even}}(n; i_{17}(n + 3; 2)) \ge n + 4$ eventually).*
- **(b) Density-1 Super-Doubling Tail First-Repeat Theorem (Zero External Inputs).** `Paper proof`. *For **every integer base $b \ge 2$**, every $\alpha \in (0, 1)$, and every $\epsilon \in (0, 1)$,*
  ```math
  \#\left\{1 \le n \le X : r_0(n;\, n^\alpha) < n + (1 - \epsilon)\log_b n\right\} \ll_{b,\alpha,\epsilon} X^{1-\epsilon}(\log X)^2(1 + \log^* X) = o(X).
  ```
  *In particular, $r_0(n; n^\alpha) \ge n + (1 - \epsilon)\log_b n$ holds on a set of integers $n$ of natural density $1$.*

*Proof of (a).* Let $j_0(b)$ be the least integer with $b^{j_0 - 1} \ge Q_{128}$, and set $M_0(b) := \max_{0 \le i < j < j_0(b)} L_e(i, j)$. Section `[C1]` certifies exact values:
- $b = 2$: $j_0 = 969$, $M_0 = 18$ at $(232, 512)$;
- $b = 3$: $j_0 = 612$, $M_0 = 12$ at $(122, 274)$;
- $b = 4$: $j_0 = 485$, $M_0 = 9$ at $(116, 256)$;
- $b = 5$: $j_0 = 418$, $M_0 = 7$ at $(60, 68)$;
- $b = 6$: $j_0 = 376$, $M_0 = 7$ at $(25, 64)$;
- $b = 10$: $j_0 = 293$, $M_0 = 4$ at $(1, 5)$.

For $1 \le n \le M_0(b)$, if $i_*(n; b) \ge n$ then $r_0(n; i_*(n; b)) \ge i_*(n; b) + 1 \ge n + 1$ automatically; for $i_*(n; b) < n \le M_0(b)$, `[C1]` exhaustively certifies zero pairs $(i, j)$ with $i_*(n; b) \le i < j \le n$ and $L_e(i, j) \ge n$. For $n > M_0(b)$, suppose $i \ge i_*(n; b)$ and $j > i$ satisfy $L_e(i, j) \ge n$. By definition of $M_0(b)$, we must have $j \ge j_0(b)$. If $j \le n$, then monotonicity of $K_b$ yields $i \ge i_*(n; b) \ge i_*(j; b)$, whence E2 Eq. (7) gives $L_e(i, j) < j \le n$, contradiction. Thus $j \ge n + 1$. The eventual $+c+1$ refinements follow identically from E2 §2.2 Eq. (6) with $j \le n + c$ (using $B = 9$ uniformly over all lags, and $B = 17$ only over lag classes where every candidate pair satisfies $3 \mid (b^j - b^i)$). $\square$

*Proof of (b).* Partition $n \in [N_0, X]$ into dyadic intervals $n \in (Y/2, Y]$ with $Y \ge N_0(b, \alpha, \epsilon)$, and put $K_Y = \lfloor (1 - \epsilon)\log_b Y \rfloor$. For $Y$ sufficiently large, $K_Y \le Y/2$, so any $n \in (Y/2, Y]$ with $r_0(n; n^\alpha) < n + (1 - \epsilon)\log_b n$ admits integers $i, j$ with $n^\alpha \le i < j \le n + K_Y \le 2n \le 2Y$ and $L_e(i, j) \ge n \ge j - K_Y$. Then $i \ge (j/2)^\alpha = 2^{-\alpha} j^\alpha$. By E2 §3.1 (elementary Padé lower bound without external inputs), every $q \ge 1$ satisfies $C(q) > 1/(32\log_2 q + 120)$, so E2 Eq. (5) forces $L_e(i, j) < j + \log_b j + O_b(1)$ (and for $\gcd(b, 30) > 1$, E2 B2 already gives $L_e(i, j) < j$). Hence each qualifying endpoint $j \le 2Y$ (counting all $1 \le j \le 2Y$, including possible $j \le Y/2$) can serve as witness for at most $K_Y + \log_b(2Y) + O_b(1) \ll_b \log Y$ integers $n \in (Y/2, Y]$ (since $j - K_Y \le n \le L_e(i, j) < j + \log_b j + O_b(1)$). Applying Theorem 1.2 (with $\theta$ scaled by $2^{-\alpha}$) bounds the number of qualifying $j \le 2Y$ by $O_{b,\alpha}(Y^{1-\epsilon}\log Y (1 + \log^* Y) + \log Y)$. Multiplying by $O_b(\log Y)$ and summing the geometric series over dyadic $Y = X, X/2, \dots \ge N_0$ gives $O_{b,\alpha,\epsilon}(X^{1-\epsilon}(\log X)^2(1 + \log^* X))$. $\square$

**Honest Comparison Against Davis (1978) and Bugeaud–Kim (2019/2026) (`External input`, comparison only):**

| Source | Scope of Starts $i$ | Return / First-Repeat Bound | Subword Complexity $p(n)$ |
|---|---|---|---|
| **Davis (1978)** (`External input`) | Unrestricted ($i \ge 0$) | $r_0(n) \ge n - \log_b n + \log_b\log n - O_b(1)$ (negative $-\log_b n$ deficit) | $\liminf p(n)/n \ge 1$ |
| **Bugeaud–Kim (2019/2026)** (`External input`) | Unrestricted ($i \ge 0$) | $\liminf r(n)/n \ge 2$ (asymptotic ratio only) | $\liminf p(n)/n \ge 8/7$, $\limsup p(n)/n \ge (1+\sqrt{2})/2$ |
| **Theorem 1.4(a)** (E2 B2 + `[C1]`) | Tail $i \ge i_*(n; b) \sim \frac{\log n}{\log\beta(b)}$ | **$r_0(n; i_*(n; b)) \ge n + 1$ for all $n \ge 1$** ($+3$ all-lag eventually in base 2 for $i \ge i_9(n+2; 2)$ via $B=9$; $+4$ even-lag for $i \ge i_{17}(n+3; 2)$ via $B=17$) | **No gain** (only $n + 1 - i_*(n;b)$ distinct factors, $< n+1$) |
| **Theorem 1.4(b)** (E2 B3 + Thm 1.2) | Tail $i \ge n^\alpha$ ($\forall \alpha > 0$) | **$r_0(n; n^\alpha) \ge n + (1-\epsilon)\log_b n$ on density-1 $n$** | **No gain** (density-1 & tail only) |

*Preserved failed branch:* Neither B2 nor B3 improves unrestricted $r_0(n)$ or $p(n)$. Indeed, binary $e$ concretely violates $r_0(n) \ge n + 1$ at $n = 3, 4$ because $(i, j, L) = (0, 3, 4)$ gives $r_0(4) = 3 < 4$, while $r_0(5) = 6$ comes from $i = 5$ (`[C3]`); deleting the first $i_*(n; 2)$ bits immediately lifts $r_0(n; i_*(n; 2))$ to $6, 6, 6, 6, 16$ at $n = 1, \dots, 5$. Thus B2 yields an exact **dichotomy** for unrestricted $r_0(n)$: for all $n \ge 1$ ($b \in \{2,3,4,5,6,10\}$), either $r_0(n) \ge n + 1$, or the earliest repeated length-$n$ word of $e$ begins inside the **logarithmic** initial strip $0 \le i < i_*(n; b)$ (of width $\Theta_b(\log n)$ with leading constant $1/\log\beta(b)$).

---

## 2. E2 B3 $\to$ E3b: Negative Transfer Proof and the Four-Regime Deficit Map on *e*

In E3b ([`w1-e3b-euler-greedy-astra.md`](w1-e3b-euler-greedy-astra.md#L5-L17)), fix $b \in \{2, 3\}$, $s = b - 1$, $q_j = s b^j$, $f_j = |q_j e - P_j|$, $\eta = 1/(b+1)$, first hit $t(n) = \min\{j \ge n : f_j \ge \eta\}$, and greedy deficit $d = 2n - t(n)$. By E3b §1, $\eta b^{n - t(n)} \le f_n < b \eta b^{n - t(n)}$, so
```math
\frac{b-1}{b+1}\, b^d \le C(q_n) < \frac{b(b-1)}{b+1}\, b^d \qquad \Longrightarrow \qquad d = \log_b C(q_n) + O_b(1).
```
We test rigorously whether E2's multi-multiplier bound B3 excludes any new regime of greedy-chain edges or multi-step carry denominators in E3b. The answer is **no**, for two structural reasons proved below.

**Proposition 2.1 (Logarithmic Ceiling of B3 on E3b's Greedy Chain).** `Paper proof`.
1. *(Single-departure height cutoff for B3 and absolute error estimates.)* Applying E2 B3 (8) to $q_n = (b - 1)b^n$ (with $H_{q_n} = n\log_2 b + O_b(1)$ and $U \ge C(q_n) \ge \frac{b-1}{b+1} b^d$) requires $C_0 U \log_2(2U) \le H_{q_n}$. Because $x\log_2(2x)$ is increasing for $x \ge 1$, for fixed $C_0$ this forces $U = O_b(n/(C_0 \log n))$ asymptotically and hence
   ```math
   d \le \log_b n - \log_b \log_b n - \log_b C_0 + O_b(1).
   ```
   The same logarithmic ceiling governs the specified one-pair absolute error estimates: in E2 §3.2, keeping the single-pair remainder bound $64 U^2 / k$ below $U$ forces $k \ge 64 U$ (and E3a Proposition 4.4's sufficient triangle-inequality criterion $U_{\mathrm{coord}}^2 \le k$ combined with Theorem 4.2 gives $C(q) < \frac{8}{7} k$), while the two-sided scale bounds $Q_k/4 \le q_n \le 4 U Q_k$ (or balanced $Q_k \le b^{t/2} < Q_{k+1}$) pin $k \sim n \log b / \log n$ in this range.
   *Scope note (cancellation in the actual remainder $\Delta_k$):* This ceiling applies strictly to E2 B3 and the specified absolute error estimates above, **not** to every conceivable one-pair Padé linear-form argument. Indeed, cancellation in the actual remainder $\Delta_k = 4q(qe - P) - 2(-1)^k \alpha_k \beta_k$ is possible: taking $\alpha = \beta = k$ in E3a's normalization gives integers $q = k(Q_k + Q_{k+1})/2$ and $P = k(E_k + E_{k+1})/2$ ($P$ nearest for large $k$); setting $x = Q_k/Q_{k+1} = (4k + 2 + O(1/k))^{-1}$ and $y = |\varepsilon_{k+1}/\varepsilon_k| = (4k + 6 + O(1/k))^{-1}$ yields
   ```math
   (-1)^k \Delta_k = 2 k^2 \frac{x - y - 2xy}{1 + xy} \longrightarrow \frac{1}{4} \qquad \text{while}\quad C(q) \sim \frac{k^2}{2} \gg k
   ```
   (verified at $k = 50, 100$ in `[B]`). Those denominators need not be radix powers; the ceiling for B3 applied to $q_n$ stands unchanged.
2. *(Frozen greedy-chain share threshold.)* On E3b's frozen chain at horizon $N$ ($X = \log N$), E3b §1 proves the **unconditional** lower bound $J \gg \log N$ (while an upper bound $J \le C \log N + 1$ holds only under an additional transition-count hypothesis along a subsequence). For nonnegative deficit threshold $D$, B3 yields an upper count $O_{b,\alpha}(b^D(D+1)(1 + \log^* N))$, so the condition $b^D(D+1)(1 + \log^* N) = o(\log N)$ — i.e.,
   ```math
   D \le \log_b \log N - \log_b\log\log N - \log_b(1 + \log^* N) - \omega(1)
   ```
   (which includes `GF-550` §6's choice $V = X/(\log X)^2$ at $X = \log N$; [`w1-e3b-euler-greedy-astra.md`](w1-e3b-euler-greedy-astra.md#L40)) — is **sufficient** unconditionally for B3's upper bound to be $o(J)$. If one additionally assumes the transition-count upper bound $J \le C \log N + 1$, this same threshold is the ceiling beyond which B3's upper bound ceases to be $o(J)$ (noting that an upper bound failing to be $o(J)$ does not itself lower-bound the true count).
3. *(Strict asymptotic dominance by E3b Theorem (1) on consecutive waits.)* E3b's **effective** $k \ge 4096$ cubic certificate ($1024 b^{\max(d, m)} \le z^3$, $z = 4k$, at the balanced index $Q_k^2 \le b^{t(n)} < Q_{k+1}^2$) covers $\max(d, m) \le 3 \log_b z - \log_b 1024 = 3\log_b n - 3\log_b\log_b n - O_b(1)$ (three times the leading log coefficient of B3's single-departure ceiling), while E3b's asymptotic Theorem (1) extends to the polynomial strip $\max(d, m) \le c_b n^{1/80}(\ln n)^{79/80}$ (down to $d = 0$, with unspecified constants $c_b, C_b$).

**Proposition 2.2 (Multi-Step Carry Linear-Combination Blowup).** `Paper proof` (certified across 32 signed `(b, n, m, Delta)` tests on 11 distinct delayed edges — 4 binary, 7 ternary — in `[D2]`). *Let $(n, t, r)$ be a delayed greedy edge with $t = t(n) > n$, $r = t + m$ ($m \ge 1$), and $f_r \le \frac{1}{4} f_n$.*
1. *For every nonzero integer shift $\Delta$ with $b^{r-n} > |\Delta|$ and $|\Delta| f_n + f_r < \frac{1}{4}$, the multi-step denominator $q_{\mathrm{lin}} = (b^{r-n} - \Delta) q_n = q_r - \Delta q_n$ satisfies*
   ```math
   C(q_{\mathrm{lin}}) = q_{\mathrm{lin}} |R_r - \Delta R_n| > \frac{1}{4}\, |\Delta|\, \frac{b-1}{b+1}\, b^{n + m},
   ```
   *because $q_r = s b^{t+m}$ multiplies $|R_n| \ge \eta b^{n-t}$, cancelling $t$ completely and leaving an **exponential** cost $\gg |\Delta| b^{n+m}$ outside B3's $O(H_{q_{\mathrm{lin}}}/\log H_{q_{\mathrm{lin}}})$ cutoff (note that $t \le 2n + O_b(1)$ keeps $H_{q_{\mathrm{lin}}} = O_b(n + m)$, so the exponential cost beats B3's cutoff even for unbounded $m$).*
2. *Similarly, for two late exceptional greedy starts $u < v$ (in E3b §1's sense $f_j < \gamma_j = b\eta b^{-7j/8}$) with $v \ge t(u) + K$ ($K \ge 0$), put $a = t(u) - u \le u + O_b(1)$ so $v \ge u + a + K \ge 2a + K - O_b(1)$ and $a \le \frac{v}{2} + O_b(1)$. Combining exceptionality at $v$ with the first-hit lower bound $f_u \ge \eta b^{-a}$ gives $f_v / f_u < b^{1 + a - 7v/8} \le b^{1 - 3v/8 + O_b(1)} = o(1)$. For $q = b^v - b^u$ ($sq = q_v - q_u$), the circle triangle inequality gives $s\|qe\| \ge \|sqe\| = \|(q_v - q_u)e\| \ge f_u - f_v \gg_b b^{-a}$, whence*
   ```math
   C(b^v - b^u) = (b^v - b^u)\|(b^v - b^u)e\| \gg_b b^{v - a} \ge b^{u + K},
   ```
   *exponentially above B3's cutoff without assuming a common run digit or comparing $t(u)$ to $u + H_u$ (indeed at binary $u = 5$, $H_5 = 6$ while $t(5) = 10 < 11$, certified in `[D2]`).*

*Why E3b escapes Regime 2's logarithmic ceiling:* E1, E2 B1–B3, and `GF-550` operate on a single adjacent Padé pair $(Q_k, Q_{k+1})$ and bound the quadratic remainder by absolute estimates $|\Delta_k| \ll U^2/k$ (without cancelling terms), which caps $U \ll k \asymp n/\log n$ in those methods. E3b instead lifts $2 q_n R_n = (-1)^k (0, a^2, ah, h^2) \cdot F(z)$ to an **exact** 4-dimensional linear form with zero discarded remainder, and builds simultaneous Siegel approximants of growing degree $D = 7l/2$ ($l \le z^{1/80}$), expanding the height budget from $O(z)$ to $z^{l/32} \le \exp(\frac{1}{32} z^{1/80}\ln z)$ — trading an all-denominators count for a single consecutive-wait exclusion.

### 2.1 Theorem 2.3: Four-Regime Deficit Map on *e* (Phase 64–65 Unified Landscape)

**Deficit conventions (separated explicitly).** The three tracks use three distinct deficits below doubling:
- **Greedy deficit** (E3b, $b \in \{2, 3\}$): $d_{\mathrm{greedy}} = 2n - t(n)$, with two-sided equivalence $\frac{b-1}{b+1} b^{d_{\mathrm{greedy}}} \le C(q_n) < \frac{b(b-1)}{b+1} b^{d_{\mathrm{greedy}}}$.
- **Literal-change deficit** (E3a, all $b \ge 2$): $d_{\mathrm{literal}} = t_j - g_j$, with two-sided equivalence $C(q_j) \asymp_b b^{d_{\mathrm{literal}}}$ (E3a Lemma 1.4).
- **All-lag E2 deficit** (E2, all $b \ge 2$): $d_{\mathrm{E2}} = j - L_e(i, j)$, which gives only the **one-sided** upper bound $C(b^j - b^i) < b^{d_{\mathrm{E2}}}$ (E2 Eq. (5)). Even for lag-$1$ literal changes, $(i, j) = (t_j, t_j + 1)$ and $L_e(t_j, t_j + 1) = g_j - 1$ give $d_{\mathrm{E2}} = d_{\mathrm{literal}} + 2$ (**shift of 2**). Thus `GF-489`'s eventual binary run cap $H_n \le n - 8$ gives $d_{\mathrm{literal}} \ge 8$ and $d_{\mathrm{E2}} \ge 10$ at those starts, while in the greedy convention $C(q_n) < \frac{2}{3} 2^{d_{\mathrm{greedy}}}$ combined with `GF-503`'s binary liminf $\ge 353/2$ excludes $d_{\mathrm{greedy}} \le 8$ eventually.

| Regime | Tools & Inputs | Deficit Window (with Convention) | Cost Scale $U$ | Denominator / Lag Scope | Output Type | Evidence & Threshold Scope |
|---|---|---|---|---|---|---|
| **1. Bounded Deficit** | (a) E2 B1–B2 (Eq. (4), (6), (7)); (b) E1 (`GF-547` + W1-E1); (c) `GF-476`/`GF-482`/`GF-489`/`GF-503` | (a) $d_{\mathrm{E2}} \le 0$ for $\gcd(b,30) > 1$ (Eq. (7)); $d_{\mathrm{E2}} \le 2$ base $2$ / $d_{\mathrm{E2}} \le 1$ base $4$ all-lag ($B=9$, Eq. (6)); $d_{\mathrm{E2}} \le 3$ base $2$ even-lag ($B=17$); (b) decimal lag-$1$ window $n \ge 2$; (c) binary lag-$1$ eventual $d_{\mathrm{literal}} \ge 8$ (`GF-489`, i.e. $d_{\mathrm{E2}} \ge 10$) and $d_{\mathrm{greedy}} \le 8$ excluded (`GF-503`) | (a) Eq. (4) floor $B/2 - 16B^2/(J+1)$ ($B=9$, or $B=17$ when $3 \mid q$); (b) E1 explicit $418/5$ ($n \ge 41{,}682$) vs ineffective liminf $257/2$; (c) binary liminf $3/2, 9/2$ (unsigned Lean), $15/2$ (Lean for $2^n e - p > 0$), and $353/2$ (`GF-503`, paper) | (a) Eq. (4): $2^v \mid q$ with $2^v > A_B(K(q)+1)$ together with $J \ge 4$ and $Q_{J+1} \le q$ ($3 \mid q$ for $B=17$); Eq. (7): minimum prime cut over $p \in \{2,3,5\}, p \mid b$ ($c = 0$), larger $c$ uses its own Eq. (6) cut; (b–c) fixed lag-$1$ multipliers $9\cdot 10^n$, $2^n$ | Complete exclusion above explicit cut (E2 Eq. (6)–(7), E1 Thm 1, Thm 1.4(a)) or eventual liminf floor (`GF-547`, `GF-476`–`GF-503`) | (a) `Lean-supported paper proof` ($p \in \{2,3\}$) / `Paper proof` ($p = 5$); Thm 1.4(a) effective all $n \ge 1$ via `[C1]` `Finite certificate`; (b) `GF-547` `Kernel-verified`, W1-E1 Thm 1 ($n \ge 2$) & Thm 2 ($418/5$, $n \ge 41{,}682$) `Lean-supported paper proof` + `Finite certificate`; (c) `GF-476`/`GF-482` `Kernel-verified`, while `GF-489` & `GF-503` ($353/2$) are `Paper proof` with finite inputs and **ineffective threshold** |
| **2. Logarithmic Deficit** | `GF-550`, E3a Cor. 8.1, E2 B3 + **Thm 1.2** | $d_{\mathrm{greedy}}, d_{\mathrm{literal}} \le \log_b n - \log_b\log_b n - O_{b,\alpha}(1)$ ($D \le \log_b\log N - \log_b\log\log N - \log_b(1+\log^* N) - \omega(1)$ sufficient for $o(J)$ via $J \gg \log N$) | $1 \le U \le \frac{H_q}{C_0 \log_2(2U)} \ll \frac{n}{\log n}$ (ceiling of B3 and absolute estimates $64U^2/k \le U$, $U_{\mathrm{coord}}^2 \le k$; Prop. 2.1) | **Unit prime** $\ell \mid b$: B3 counts **all** qualifying $q$ above cutoff $C_0 U\log_2(2U) \le H_q \le X$. **Non-unit prime**: B3 covers only noncoincidences & distinct reduced fractions (general-$q$ coincidences `Open` / E2 §3.5 `Conditional`); Thm 1.2 counts **radix-difference endpoints** ($+O_{b,\alpha}(\log X)$), late pairs ($+(\log X)^2$), early pairs ($O(b^{2K}(K+1)^2)$) | Uniform iterated-log count $O_{b,\alpha}(b^K(K+1)(1+\log^* X))$ (endpoints $+O(\log X)$ in non-unit bases); density-0 endpoints up to $K=(1-\epsilon)\log_b X$ | `Paper proof` (explicit $C_0$, uniform in $U, X$); general-denominator non-unit coincidences `Open` (with E2 §3.5 `Conditional` obstruction) |
| **3. Consecutive-Wait Strip** | E3b 4-column Padé-product Siegel approximants ($F(z)$, Eq. (1) & §4 $l=24$ certificate) | **Effective ($k \ge 4096$, balanced $Q_k^2 \le b^{t(n)} < Q_{k+1}^2$):** $1024 b^{\max(d_{\mathrm{greedy}}, m)} \le z^3$ ($z = 4k$, $m \ge 0$). **Asymptotic:** $\max(d_{\mathrm{greedy}}, m) \le c_b n^{1/80}(\ln n)^{79/80}$ (unspecified $c_b, C_b$) | **Effective:** $b^{\max(d,m)} \le z^3/1024$. **Asymptotic:** $b^{\max(d,m)} \le \exp(c'_b n^{1/80}(\ln n)^{79/80})$ | Fixed multiplier $q_n = (b-1)b^n$, $b \in \{2, 3\}$, $m \ge 0$, balanced $k$ for $t(n)$, controlling the **consecutive wait** from $t(n) + m$ | Single consecutive-wait bound ($\le 78\log_b z$ effective; $\le C_b(\ln n + d + m)$ asymptotic); kills BA-290 / BA-292 shifted $B=0$ on the **reduced restart**; **neither** gives a single-departure count | Effective $k \ge 4096$: `Paper proof` (depends on upstream 109-polynomial `Finite certificate`); Asymptotic Eq. (1): `Paper proof` (unspecified constants; $10^{389}$ and $10^{2781}$ concern the displayed §3 proof's constants) |
| **4. Remaining Frontier** | E3a Thms 4.2, 7.4, Prop. 6.1, Prop. 10.1 & E3b $x_*$ control | Unresolved frontier between Regimes 1–3's sufficient strips and linear deficits (no established exact boundary). $x_*$ control has $d_{\mathrm{greedy}} \asymp \sqrt{n}$ **on doublings**; $\lambda$-marking alone gives only the upper bound $d_{\mathrm{literal}} \le (1-\lambda)t_j$ (an exponential lower bound needs an additional $d \ge \delta n$) | Stretched-exponential ($b^{\Omega(\sqrt{n})}$) to exponential ($b^{\delta n}$ when $d \ge \delta n$); Cor. 3.2(1) gives universal lower bound $\|L\|_\infty > \frac{35(b-1)}{22(b+1)} b^{\max(d,m)}$ ($k \ge 2$) | Literal changes / greedy chain / short multiplicative orbits $\{(b-1)b^u E_k \bmod Q_k\}$ of length $O(\log Q_k)$; note $x_*$ is a different real whose numerator need not be nearest to $q_n e$ (E3b line 259) | **Open** (`OB-15` $T_2(N)/\log N \to \infty$, `OB-16`, $\mu_*(e;b) < 2$, $C((b-1)b^n) \to \infty$); blocked against pure band/factorial/Padé-box rules by E3a Thm 7.4 and fixed-$M$ pairs by Prop. 6.1 | `Open` (barriers `Paper proof` + `Finite certificate`) |

**Base-2 proxy threshold comparison (`[D1]`, `Finite certificate` — parameter thresholds for candidate data, with no assertion that $e$ realizes them).** Write $L = \lfloor \log_2 n \rfloor$ and $k_0 = \lfloor n / (2L) \rfloor$, $z_0 = 4 k_0$. The first two threshold columns evaluate the **proxy** inequality $C_0 U (d + 1) \le n$ with $U = 2^d$ ($d \ge 0$; `—` means even $d = 0$ fails) for the loose floor $C_0 = 600$ and the exact binary direct-spacing B3 constant $C_0 = 2048^4 = 2^{44}$ ($D = 1, \theta = 1, \alpha = 1/2, c_* = 1/4$); note that $U = 2^d$ is a convenient proxy rather than forced, since greedy $C(q_n) < \frac{2}{3} 2^d$ allows $U = \frac{2}{3} 2^d$ (e.g. at $n = 10^6, d = 8$, $600 \cdot \frac{512}{3}\log_2(\frac{1024}{3}) < 921{,}600 < 10^6$). The cubic column evaluates $\lfloor \log_2(z_0^3/1024) \rfloor$ when $k_0 \ge 4096$, verifying $2 k_0 \operatorname{bitlen}(4 k_0) < 2n - d$ so $Q_{k_0}^2 < 2^{2n - d}$ holds at positive deficit $d$ (note $k_0$ is a conservative lower bound: at $n = 10^5$, $k_0 = 3125 < 4096$ fails the proxy test even though the true balanced index near $2^{10^5}$ already exceeds $4096$). The three 80th-root reference columns separate E3b's **natural-logarithm** scale $\lfloor (n(\ln n)^{79})^{1/80} \rfloor$ from the base-2 scales $\lfloor (n L^{79})^{1/80} \rfloor$ and $\lfloor (n(\log_2 n)^{79})^{1/80} \rfloor$ (all bracketed by exact integer 80th-power endpoints in `[D1]`):

| Scale $n$ | $L = \lfloor\log_2 n\rfloor$ | $600 U(d+1)$ proxy ($U=2^d$) | $2^{44} U(d+1)$ proxy ($U=2^d$) | Cubic at $k_0$ ($k_0 \ge 4096$) | $\lfloor(n(\ln n)^{79})^{1/80}\rfloor$ | $\lfloor(n L^{79})^{1/80}\rfloor$ | $\lfloor(n(\log_2 n)^{79})^{1/80}\rfloor$ | $\lfloor\sqrt{n}\rfloor$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $10^5$ | 16 | 4 | — | — ($k_0=3125$) | 12 | 17 | 18 | 316 |
| $10^6$ | 19 | 7 | — | 40 | 15 | 21 | 22 | 1,000 |
| $10^{12}$ | 39 | 25 | — | 96 | 37 | 52 | 53 | 1,000,000 |
| $10^{20}$ | 66 | 51 | 18 | 174 | 78 | 111 | 112 | 10,000,000,000 |

On the three sampled scales $n \in \{10^6, 10^{12}, 10^{20}\}$, the $k_0$-proxy cubic threshold ($40, 96, 174$) exceeds both the $600$-proxy ($7, 25, 51$) and the unscaled $n^{1/80}(\ln n)^{79/80}$ reference scale ($15, 37, 78$). No universal dominance across all scales holds: at $n = 10^5$ the conservative $k_0$-proxy does not reach $4096$, and well before $z \approx 10^{389}$ the unscaled reference $n^{1/80}(\ln n)^{79/80}$ overtakes the $3\log_2 z$ cubic threshold — specifically, `[D1]` certifies at $n = 10^{60}$ that $\lfloor (n(\ln n)^{79})^{1/80} \rfloor = 730$ and $\lfloor (n L^{79})^{1/80} \rfloor = 1{,}047$, both strictly above even $\lfloor \log_2((4(n+1))^3/1024) \rfloor = 593$ (using the trivial bound $k \le n + 1$).

---

## 3. Sharpened Theorem 4.2, E3b Row-Height Coupling, and the 2-Adic Isometry of $Q_k$

### 3.1 Sharpening Theorem 4.2 from `6/7` and `7/8` to the Piecewise Floor $C_k$ (`35/22` at $k = 1$, $A_k \to 2$ for $k \ge 2$)

In E3a Theorem 4.2, Opus proved $\max(|\alpha_k|, |\beta_k|)^2 > \frac{6}{7} q|qe - P|$ for all $k \ge 0$, and Grok ([`r1-e3a-euler-literal-review-grok.md`](r1-e3a-euler-literal-review-grok.md#L152-L158)) upgraded `6/7` universally to `7/8` using $Q_{k+2} \ge 7 Q_{k+1}$.

**Revised constant note on `r1-e3a` line 158 (`Paper proof` + `[B]`):** Grok's universal `7/8` bound is completely valid. At $k = 0$, putting $x = e - 2$ and $a = P - 2q$ gives $m = q + |a|$ and $q|R| = q|x q - a| \le x q^2 + q|a| \le x(q + |a|)^2 = x m^2$, strictly in the last step whenever $a \ne 0$ because $2x > 1$. Hence the exact **global** minimum of $m^2/(q|R|)$ over all $q \ge 1, P \in \mathbb{Z}$ at $k = 0$ is $1/(e - 2) = 1.392211\ldots$, attained precisely on the diagonal $a = 0$ ($\alpha = \beta > 0$). Using **both** enclosure endpoints of $e$, `[B]` certifies `139/100 < 1/(e - 2) < 7/5` — **below** `r1-e3a` line 158's slip `> 7/5` ($1.4$) — and independently confirms across all 576 same-parity positive-$q$ pairs with $\max(|\alpha|, |\beta|) \le 24$ that all 24 diagonal pairs equal $1/(e - 2)$ while every one of the 552 off-diagonal pairs has its lower ratio endpoint strictly above the diagonal upper ratio endpoint.

More importantly, for **every $k \ge 1$** — which includes **every balanced Padé basis** of every literal change in E3a and every greedy departure in E3b — the denominator step $Q_k + Q_{k+1} \le 2 Q_{k+1}$ loses a full factor of nearly $2$ because $Q_{k+1} > (4k+2)Q_k$:

**Theorem 3.1 (Sharpened Basis-Independent Piecewise Floor for $k \ge 1$).** `Paper proof` (from kernel-verified `pade_determinant` and `pade_error_lt`; certified in `[B]`). *For $k \ge 1$, set $A_k := \frac{(8k + 4)(4k + 6)}{(4k + 3)(4k + 7)} = 2\left(1 - \frac{1}{4k+3}\right)\left(1 - \frac{1}{4k+7}\right)$ and define the **piecewise coefficient***
```math
C_k := \begin{cases} \dfrac{35}{22}, & k = 1, \\[8pt] A_k = \dfrac{(8k + 4)(4k + 6)}{(4k + 3)(4k + 7)}, & k \ge 2. \end{cases}
```
*Then $A_1 = \frac{120}{77} < \frac{35}{22} = C_1 < C_2 = \frac{56}{33} < C_3 < \cdots \nearrow 2$, and for all integers $q \ge 1$, $P \in \mathbb{Z}$, and every $k \ge 1$, with $m = \max(|\alpha_k|, |\beta_k|)$,*
```math
m^2 > C_k\, q|qe - P| \ge \frac{35}{22}\, q|qe - P| \qquad (\forall k \ge 1).
```
*The limit **$2$** as $k \to \infty$ is **asymptotically sharp** (attained along $q_k = (Q_k + Q_{k+1})/2$, $P_k = (E_k + E_{k+1})/2$, where $m = 1$ and $C(q_k) \to \frac{1}{2}$, verified through $k = 100$ in `[B]`).*

*Proof.* For $k \ge 2$, $Q_{k+1} = (4k+2)Q_k + Q_{k-1} > (4k+2)Q_k$ gives $Q_k + Q_{k+1} < \frac{4k+3}{4k+2} Q_{k+1}$, so $2q = \alpha_k Q_k + \beta_k Q_{k+1} \le m(Q_k + Q_{k+1})$ implies $m Q_{k+1} > \frac{8k+4}{4k+3} q$. Likewise $Q_{k+2} > (4k+6)Q_{k+1}$ and $|\varepsilon_s| < 2/Q_{s+1}$ give $|2R| < \frac{4k+7}{2k+3} \frac{m}{Q_{k+1}}$, so $\frac{m}{Q_{k+1}} > \frac{4k+6}{4k+7}|R|$. Multiplying these two strict positive inequalities yields $m^2 > A_k q|R|$ (which also holds at $k = 1$ with $A_1 = \frac{120}{77} < \frac{35}{22}$). At $k = 1$, exact $Q_1 + Q_2 = 8 = \frac{8}{7} Q_2$ gives the **weak** bound $m Q_2 \ge \frac{7}{4} q$ while exact $Q_3 = 71 > 10 Q_2$ with $|\varepsilon_s| < 2/Q_{s+1}$ gives the **strict** bound $m/Q_2 > \frac{10}{11}|R|$; multiplying them yields the strict inequality $m^2 > \frac{7}{4}\cdot\frac{10}{11} q|R| = \frac{35}{22} q|R|$. For $k \ge 2$, both factors of $A_k$ strictly increase with $A_2 = \frac{56}{33} > \frac{35}{22}$ and $\lim_{k\to\infty} A_k = 2$. Sharpness of $2$ follows from $4 q_k (q_k e - P_k) = 2(-1)^k + O(1/k)$. $\square$

**Corollary 3.2 (Universal Row-Height Lower Bound and Balanced-Index Upper Bound in E3b).** `Paper proof` (certified across 562 distinct `(b, n)` starts — 2,248 balanced `(b, n, m)` row tests, 2,248 distinct unbalanced lower-bound checks, and the explicit `k = 2` counterexample — in `[B]`). *In E3b Eq. (6), fix $b \in \{2, 3\}$, $m \ge 0$, and the integer row $L = (-2s b^{D_+} C, (-1)^k b^{D_-} a^2, (-1)^k b^{D_-} ah, (-1)^k b^{D_-} h^2)$ built from $(a, h) = (\beta_{k-1}, \alpha_{k-1})$:*
1. *(Universal basis-independent lower bound, every $k \ge 1$.)* *For **every** Padé index $k \ge 2$ (balanced or not),*
   ```math
   \|L\|_\infty > \frac{35(b-1)}{22(b+1)}\, b^{\max(d, m)},
   ```
   *and at $k = 1$ the same inequality holds with $\frac{7}{8}$ replacing $\frac{35}{22}$.*
2. *(Balanced-index upper bound.)* *When $k$ is E3b's **balanced** index ($Q_k^2 \le b^{t(n)} < Q_{k+1}^2$, $z = 4k$), E3b Eq. (6) complements (1) with*
   ```math
   \|L\|_\infty \le 64(z + 2)^2 b^{\max(d, m)}.
   ```
   *The upper bound (2) fails in general without balance: at $b = 2, n = 20, t = 22, m = 0$ and unbalanced index $k = 2$ ($P_{20} = 2{,}850{,}325$, $d = 18$, $a = 3 \cdot 2^{20} - P_{20} = 295{,}403$), `[B]` confirms $\|L\|_\infty \ge a^2 = 87{,}262{,}932{,}409 > 1{,}677{,}721{,}600 = 64(8 + 2)^2 2^{18}$.*
3. *(Scope against E3b's Siegel height budget.)* *By (1), re-indexing $k$ cannot remove the $b^{\max(d, m)}$ lower-bound factor on $\|L\|_\infty$ (while arbitrary re-indexing also changes any $k$-dependent height budget). Against E3b's current balanced-scale Siegel height budget $z^{l/32} = \exp(O(n^{1/80}(\ln n)^{79/80}))$, both E3b's $x_*$ control on doublings ($b^{\Omega(\sqrt{n})}$, which is itself sub-exponential) and any departure satisfying an explicit linear deficit lower bound **$d \ge \delta n$** ($\delta > 0$, giving an exponential lower bound $b^{\delta n}$) lie strictly outside that budget. Note that $\lambda$-marking alone implies only the upper bound $d \le (1 - \lambda)n$ and does not by itself supply a positive lower bound $d \ge \delta n$.*

*Proof.* E3b's $(a, h)$ at column pair $(Q_k, Q_{k-1})$ coincides up to sign with E3a's $(\beta_{k-1}, \alpha_{k-1})$. Applying Theorem 3.1 at index $k - 1 \ge 1$ (or Grok's $\frac{7}{8}$ floor at $k - 1 = 0$) together with $C(q_n) \ge \frac{b-1}{b+1} b^d$ gives $\max(a^2, h^2) > C_{k-1} \frac{b-1}{b+1} b^d$. Multiplying by $b^{D_-}$ with $D_- + d = (m - d)_+ + d = \max(d, m)$ yields (1) for every $k \ge 1$; E3b Eq. (6) at the balanced index gives (2); comparing $b^{\Omega(\sqrt{n})}$ and $b^{\delta n}$ with $\exp(O(n^{1/80}(\ln n)^{79/80}))$ yields (3). $\square$

### 3.2 Exact 2-Adic Isometry of $Q_k$ and Scoped Analysis of E3a Proposition 5.2(3) vs `GF-469`

We now analyze the central exchange question between `GF-469` / E2 and E3a Proposition 5.2(3): **what does the exact 2-adic structure of Euler's Padé denominators $Q_k$ decide about the long equal-bit run in positions $h, \dots, g_j - 1$ of $Q_{k'}$ forced by an adjacent binary $\lambda$-marked pair with $\lambda > \sqrt{2} - 1$?**

To answer this cleanly, we first prove an exact 2-adic isometry theorem for single Padé columns $Q_k$ that simultaneously extends `GF-469` (adjacent sums/differences) and `Phase64DecimalEuler.padeDenominator_shift_congr` ($Q_{k+u} \equiv (-1)^u Q_k \bmod u$):

**Theorem 3.3 (Exact 2-Adic Isometry, Single-Column $\pm 1$ Law, and Mod-$2^m$ Bijection of $Q_k$).** `Paper proof` (from kernel-verified [`padeDenominator_eq_signed_sum`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1133); truncated-polynomial certificate `[E1]` and $31{,}125$-pair check `[E2]`). *Extend $Q_k$ to $k \in \mathbb{Z}$ by reflection $Q_{-m-1} = -Q_m$ (so $Q_{-2} = Q_{-1} = -1$, $Q_0 = Q_1 = 1$). Then:*
1. *(Exact 2-adic isometry.)* *For every pair of integers $k, l \in \mathbb{Z}$ with $k \equiv l \pmod 4$,*
   ```math
   v_2(Q_k - Q_l) = 1 + v_2(k - l).
   ```
   *Equivalently, for each $\rho \in \{0, 1, 2, 3\}$, the restricted 2-adic analytic function $f_\rho(t) = Q_{4t+\rho} \in \mathbb{Z}_2\langle t \rangle$ satisfies $v_2(f_\rho(r) - f_\rho(s)) = 3 + v_2(r - s)$ for all $r, s \in \mathbb{Z}_2$.*
2. *(Exact single-column $\pm 1$ valuation law.)* *For every integer $k \ge 2$:*
   - *if $k \equiv 0, 1 \pmod 4$, then $Q_k \equiv 1 \pmod 8$, $v_2(Q_k - 1) = 2 + v_2(\lfloor k/2 \rfloor)$, and $v_2(Q_k + 1) = 1$;*
   - *if $k \equiv 2, 3 \pmod 4$, then $Q_k \equiv 7 \pmod 8$, $v_2(Q_k + 1) = 2 + v_2(\lfloor k/2 \rfloor + 1)$, and $v_2(Q_k - 1) = 1$.*
3. *(Exact mod-$2^m$ bijection and surjectivity onto $\pm 1 \bmod 8$.)* *For every integer $m \ge 3$ and every $\rho \in \{0, 1, 2, 3\}$, setting $\epsilon_0 = \epsilon_1 = +1$ and $\epsilon_2 = \epsilon_3 = -1$, the map*
   ```math
   \Phi_{\rho, m} : \mathbb{Z}/2^{m-3}\mathbb{Z} \longrightarrow \epsilon_\rho + 8(\mathbb{Z}/2^{m-3}\mathbb{Z}), \qquad t \longmapsto Q_{4t+\rho} \bmod 2^m,
   ```
   *is a **bijection** (hence $Q_k \bmod 2^m$ has exact period $2^{m-1}$ and exact image $\{R \bmod 2^m : R \equiv \pm 1 \pmod 8\}$).*

*Proof.* By `padeDenominator_eq_signed_sum`, $f_\rho(t) = (-1)^\rho S(4t+\rho) = \sum_{n=0}^\infty T_{\rho, n}(t)$, where
```math
T_{\rho, n}(t) = \frac{(-1)^{n+\rho}}{n!} \prod_{u=1-n}^n (4t + \rho + u) \in \mathbb{Q}[t]
```
(which terminates at $n = |k|$ for $k \ge 0$ and at $n = |k|-1$ for $k < 0$, matching $Q_{-m-1} = -Q_m$). Among the $2n$ consecutive integers $u' = \rho + u$, exactly $n$ are even and at least $\lfloor n/2 \rfloor$ are divisible by $4$, so each linear factor $(4t + u')$ has 2-adic Gauss content at least $\min(2, v_2(u'))$, placing the product in $2^{n + \lfloor n/2 \rfloor}\mathbb{Z}[t]$. By Legendre's formula $v_2(n!) = n - s_2(n)$, every coefficient of $T_{\rho, n}(t)$ lies in $2^{B_n}\mathbb{Z}_2$ with
```math
B_n = n + \lfloor n/2 \rfloor - (n - s_2(n)) = \lfloor n/2 \rfloor + s_2(n).
```
For $n = 5, 6, 7$, $B_n = 4, 5, 6 \ge 4$, and for every $n \ge 8$, $\lfloor n/2 \rfloor \ge 4$ and $s_2(n) \ge 1$ give $B_n \ge 5 > 4$. Hence $f_\rho(t) = \sum_{j=0}^\infty c_{\rho, j} t^j \in \mathbb{Z}_2\langle t \rangle$ satisfies $c_{\rho, j} \equiv p_{\rho, j} \pmod{16\mathbb{Z}_2}$ for every $j \ge 0$, where $P_\rho(t) = \sum_{n=0}^4 T_{\rho, n}(t) = \sum_{j=0}^8 p_{\rho, j} t^j \in \mathbb{Z}[\frac{1}{3}][t]$. Exact rational expansion of the truncated polynomials $P_\rho$ (`[E1]`) certifies for $\rho = 0, 1, 2, 3$:

| $\rho$ | $p_{\rho, 0}$ | $p_{\rho, 0} \bmod 8$ | $p_{\rho, 1}$ | $v_2(p_{\rho, 1})$ | $\min_{2 \le j \le 8} v_2(p_{\rho, j})$ |
|---:|---:|---:|---:|---:|---:|
| 0 | $1$ | $1$ | $-40$ | **3** | **4** |
| 1 | $1$ | $1$ | $-56$ | **3** | **5** |
| 2 | $7$ | $7$ | $-120$ | **3** | **5** |
| 3 | $71$ | $7$ | $56$ | **3** | **4** |

Thus $v_2(c_{\rho, 1}) = 3$ and $v_2(c_{\rho, j}) \ge 4$ for all $j \ge 2$. Factoring $f_\rho(r) - f_\rho(s) = (r - s)(c_{\rho, 1} + \sum_{j \ge 2} c_{\rho, j} \sum_{i=0}^{j-1} r^i s^{j-1-i})$ gives $v_2(f_\rho(r) - f_\rho(s)) = 3 + v_2(r - s)$ by the ultrametric triangle inequality, proving (1) since $v_2(4r - 4s) = 2 + v_2(r - s)$. Part (2) follows immediately from (1) by setting $l = 0, 1, -2, -1$ for $\rho = 0, 1, 2, 3$ respectively. For (3), $f_\rho(r) \equiv f_\rho(s) \pmod{2^m} \iff v_2(r - s) \ge m - 3 \iff r \equiv s \pmod{2^{m-3}}$, so $\Phi_{\rho, m}$ is an injective map between two finite sets of cardinality $2^{m-3}$, hence a bijection. $\square$

**Corollary 3.4 (Scoped Consequences of Theorem 3.3 for E3a Proposition 5.2(3)).** `Paper proof` (with free-index Hensel witnesses `[E3]` and finite scan `[E4]`; balanced-index and bounded-$h \ge 2$ questions remain `Open`). Write $u = t_j$, $v = t_{j+1}$, $g = g_j = v - u$, $w = g_{j+1}$, and let $k'$ be the balanced index $Q_{k'}^2 \le 2^{v+w} < Q_{k'+1}^2$. For a late adjacent binary $\lambda$-marked pair ($\lambda > \sqrt{2} - 1$), E3a Proposition 5.2(3) forces the centered residue $r$ of $Q_{k'}$ modulo $2^g$ to satisfy $|r| < 3 \cdot 2^{(v-w)/2}$ (rounding to $h = \lceil (v - w)/2 + \log_2 3 \rceil$ gives the necessary bit test $|r| < 2^h$, i.e. bits $h, \dots, g - 1$ of $Q_{k'}$ all equal; marking gives only the upper bound $h \le (1-\lambda)v/2 + O(1)$).
1. **Boundary case $h = 1$: EVENTUALLY EXCLUDED; arbitrary bounded $h \ge 2$: `Open` / UNRESOLVED.**
   - At $h = 1$, the only odd centered targets in $(-2, 2)$ are $\pm 1$, i.e. $|\beta'| = 1$ ($Q_{k'} \equiv \pm 1 \pmod{2^g}$). Theorem 3.3(2) forces $v_2(Q_{k'} \mp 1) \le 1 + \log_2(k' + 2) = O(\log v) = o(g)$ for late $\lambda$-marked pairs, unconditionally excluding $h = 1$ eventually (the same reduction applies at $h = 2$, since $\pm 3 \not\equiv \pm 1 \pmod 8$ leaves only $\pm 1$).
   - **Separation from E2's small-product sieve:** `GF-469` + E2 B1–B2 (Regime 1) excludes $|\alpha'\beta'| < 9$ (or $< 17$ when $3 \mid q$), which is a **different** condition from bounded $|\beta'|$. Having $|\beta'| < 2^h$ bounded together with E3a Theorem 4.1's $|\alpha'| = O(k' 2^h)$ bound does **not** imply $|\alpha'\beta'| < 9$. Already at $h = 3$, the targets $\pm 7 \equiv \mp 1 \pmod 8$ enter the rounded test $|r| < 2^h$, and larger fixed $h$ admit further targets. Therefore **general bounded $h \ge 2$ (from $h = 3$, target $7$, onward) remains `Open` / unresolved** by this argument.
2. **Single-column image over unrestricted indices: NO PROHIBITION ON LONG RUNS (but NO blanket exclusion of all 2-adic methods).**
   - *Exact single-column image:* By Theorem 3.3(3), over **unrestricted** indices $k$, $Q_k \bmod 2^g$ excludes all even residues and $3, 5 \pmod 8$ among odd residues (note that a long equal-bit run alone does not guarantee membership, as $3 \bmod 2^{40}$ shows), and hits **every** residue $R \equiv \pm 1 \pmod 8$ — including every such residue whose bits $h, \dots, g - 1$ are all `0` or all `1` for arbitrary $3 \le h < g$ — via a unique $k \bmod 2^{g - 1}$ in each matching mod-4 class. Consequently, no prohibition on long equal-bit runs can follow from the **image of the single column $Q_k \bmod 2^g$ over unrestricted indices** alone.
   - *Free-index Hensel witnesses and second-column coupling (`[E3]`):* Exact Hensel lifting of the truncated 2-adic series (`eval_Q_mod_2pow`) gives free-index witnesses modulo $2^{40}$ together with their determined second columns:
     ```math
     \begin{aligned}
     k = 375\,937\,624\,308 \equiv 0 \pmod 4 &: \quad (Q_k,\, Q_{k+1}) \equiv (9,\; 49\,449\,855\,433) \pmod{2^{40}}, \\
     k = 320\,274\,996\,778 \equiv 2 \pmod 4 &: \quad (Q_k,\, Q_{k+1}) \equiv (-9,\; -478\,515\,202\,121) \pmod{2^{40}}.
     \end{aligned}
     ```
     Both runs on bits `4..39` are real, and both witnesses illustrate why **neither** a blanket refutation of all 2-adic methods **nor** an unrestricted construction follows: (i) actual balanced indices satisfy $Q_{k'}^2 \le 2^{v+w} < Q_{k'+1}^2$ (e.g. at $\lambda = 1/2, g = 40$, $u \le 80, v \le 120$, and even $w \le v + 1$ gives $v + w \le 241$, vastly incompatible with either enormous witness index above); (ii) fixing a mod-4 class and the first-column residue $Q_k \bmod 2^g$ uniquely fixes $k \bmod 2^{g-1}$ and hence **determines the second column $Q_{k+1} \bmod 2^g$ as well** (so freely choosing low bits of $\alpha'$ after fixing $\beta'$ is invalid; `GF-469` constrains valuations of $Q_{k'+1} \pm Q_{k'}$, which alone does not realize the joint congruences of Proposition 5.2(1) with the required coordinate sizes).
3. **Surviving open problem — mixed Archimedean–2-adic balanced-index test (`Open`).**
   - For each admissible $(u, v, w)$ with balanced index $k' = 4t' + \rho$, Proposition 5.2(3) requires comparing the **actual** reduced index $t' \bmod 2^{g - 3}$ with the unique $\Phi_{\rho, g}$-preimage of the strict centered target $r = (-1)^{k'}\sigma_j \beta'$ ($|r| < 3 \cdot 2^{(v-w)/2}$, $r \equiv \epsilon_\rho \pmod 8$), together with the coupled second-column size bound on $\alpha'$.
   - *No naive interval-avoidance equivalence:* Demanding that the preimages of *all* small targets $r \in (-2^h, 2^h)$ ($r \equiv \epsilon_\rho \pmod 8$) avoid $[0, k'/4]$ is **not** equivalent and in fact **fails directly** — at $\rho = 0$, the allowed small target $r = 1$ has preimage $t = 0$ for every $g \ge 3$ and $h \ge 1$ (`[E3]`), lying inside every interval $[0, k'/4]$, and fixed small positive indices likewise persist as $h$ grows. Avoidance on a larger set is at most a **sufficient** condition: excluding the necessary bit pattern would exclude the pair, whereas realizing the bit pattern alone does not construct a pair of literal changes of $e$. The mixed Archimedean–2-adic balanced-index problem stays **`Open`**.

**Finite Certificate on $Q_2, \dots, Q_{500}$ (`[E4]`, `Finite certificate`, finite measurement only):** Across all $Q_2, \dots, Q_{500}$ ($1{,}102{,}734$ total bits), the global maximum equal-bit run anywhere in $Q_k$ — and simultaneously the global maximum centered-residue drop $g - \operatorname{bitlen}(|r|)$ across all $3 \le g \le \operatorname{bitlen}(Q_k)$ — is **19**, attained at $k = 301$ ($\operatorname{bitlen}(Q_{301}) = 2{,}646$, $g = 337$, bits `318..336` all `1`), close to the random-bit scale $\log_2(1{,}102{,}734) \approx 20.07$.

*Explicit finite bridge for $41 \le k' \le 500$ at $\lambda = 1/2$:* Write $B = \operatorname{bitlen}(Q_{k'})$ ($B \ge 243$ for $k' \ge 41$) and $Q_{k'}^2 \le 2^{v+w} < Q_{k'+1}^2$.
- *Lower bound on $g - h$:* For $\lambda = 1/2$, $g \ge u/2 \implies g \ge v/3$ and $w \ge v/2$, whence $2g - v + w \ge \frac{1}{9}(v + w)$ and $g - h \ge \frac{v+w}{18} - 1 - \log_2 3 \ge \frac{B-1}{9} - 1 - \log_2 3$. Since $g - h \in \mathbb{Z}$ and $1 + \log_2 3 < 3$, this gives $g - h \ge \lfloor (B - 1)/9 \rfloor - 2 > \lfloor (B - 1)/16 \rfloor - 2$ for every $k' \ge 41$.
- *Upper scan endpoint $3 \le g \le B$:* By the all-start binary cap recorded at [`OB-15`](../../docs/benchmarks/occurrence-benchmarks.toml#L308) (`GF-469`: $H_N \le N + 1$ for $N \ge 1, N \ne 5$), $g \le u + 1$ (so $g \le (v+1)/2$) and $w \le v + 1$. Balance gives $2v + 1 \ge v + w \ge \operatorname{bitlen}(Q_{41}^2) = 485$, so $v \ge 242$ and $u = v - g \ge 120 > 5$ (excluding $N = 5$). Conversely $w \ge v/2$ and $Q_{k'+1} \le (4k'+3)Q_{k'} < 2^{11} Q_{k'}$ ($k' \le 500$) give $\frac{3}{2}v \le v + w < \operatorname{bitlen}(Q_{k'+1}^2) \le 2B + 22$, hence $\frac{3}{4}v < B + 11$ and $3 \le g \le (v+1)/2 \le B$. Section `[E4]` certifies $3 \le g_{\max}(k') \le B$ directly from exact $Q_{k'+1}^2$ at all 460 indices $41 \le k' \le 500$, covering the exact integer range **$485 \le v + w \le 9{,}544$** (the previously quoted `9,522` was conservative).
- At all **460/460** indices $41 \le k' \le 500$, even the longest equal-bit run of $Q_{k'}$ sits at least `3` below the coded threshold $\lfloor (B - 1)/16 \rfloor - 2$ (and further below $\lfloor (B - 1)/9 \rfloor - 2$), excluding E3a Proposition 5.2(3) at $\lambda = 1/2$ across this finite range only, with no asymptotic implication.

---

## 4. Preserved Failed Branches, Revised Constants, and Open Frontier

To comply strictly with the Wave II mandate, every failed branch and constant revision discovered during this exchange is preserved here:

| Branch / Constant | Status | Exact Outcome & Reason |
|---|---|---|
| Feeding E2 B3 into E3b greedy edges or multi-step carry denominators $(b^{r-n}-\Delta)q_n$ | **Failed branch** | B3 and its absolute error estimates $64U^2/k \le U$ are confined to $d \le \log_b n - \log_b\log_b n$ (Prop. 2.1; cancellation in $\Delta_k$ can still occur for non-radix denominators), and $(b^{r-n}-\Delta)q_n$ and late exceptional $b^v - b^u$ suffer exponential cost blowup (Prop. 2.2) |
| Improving unrestricted $r_0(n)$ or $p(n)$ beyond Davis (1978) / Bugeaud–Kim (2026) via B2 + B3 | **Failed branch** | Deleting the logarithmic strip $i_*(n; b) \sim \frac{\log n}{\log\beta(b)}$ leaves $n + 1 - i_*(n; b)$ distinct factors ($< n+1$); $i=0$ remains outside B2/B3 (binary $r_0(4) = 3 < 4$) |
| All-lag change-index density zero $o(m)$ in bases with no Padé-unit prime ($b = 7, 11, 13$) | **Partial / open branch** | Natural density zero $o(X)$ holds in **every** base $b \ge 2$ (Cor. 1.3(1)), and lag-1 change-index $o(m)$ holds by E3a Cor. 8.1, but all-lag at $X = t_m + 1$ incurs $+\log(t_m + 1)$ (requires `OB-15` in base $b$ to be $o(m)$) |
| Ruling out E3a Prop. 5.2(3) ($\lambda > \sqrt{2}-1$) via single-column mod-$2^g$ image of $Q_k$ | **Refuted for free-index single-column image; balanced/joint case `Open`** | Exact mod-$2^m$ bijection onto $\pm 1 \bmod 8$ (Thm 3.3(3)) shows no prohibition on long equal-bit runs in $Q_k \bmod 2^g$ over unrestricted $k$ (only even residues and $3,5\bmod 8$ are excluded); boundary $h = 1$ (and $h = 2$) is excluded eventually, while general bounded $h \ge 2$ (from $h = 3$, target $\pm 7$) and balanced-index / joint-column constraints remain `Open` (Cor. 3.4) |
| `r1-e3a` line 158 remark `$1/|e - 2| > 7/5$` at $k = 0$ | **Revised constant** | Exact global $k = 0$ minimum (attained on the diagonal $\alpha = \beta > 0$) is $1/(e - 2) \approx 1.3922 \in (139/100, 7/5)$; Grok's universal `7/8` floor remains completely valid |
| E3a Theorem 4.2 universal constant (`6/7` $\to$ `7/8` $\to$ piecewise $C_k$) | **Sharpened constant** | Universal $k \ge 0$: `7/8`; for every $k \ge 1$: piecewise $C_k$ with $C_1 = 35/22$ (exact $k = 1$; note $A_1 = 120/77 < 35/22$) and $C_k = A_k = \frac{(8k+4)(4k+6)}{(4k+3)(4k+7)} \ge 56/33$ for $k \ge 2$, increasing monotonically to the asymptotically sharp limit `2` (Thm 3.1) |

**Open targets (unchanged):** `BC-16` normality/discrepancy, `OB-15` superlogarithmic binary transition count ($T_2(N)/\log N \to \infty$, while infinite occurrence of both binary digits is already proved), `OB-16` (prescribed ternary digit of $e$), $\mu_*(e; b) < 2$, and $C((b-1)b^n) \to \infty$ remain `Open`. Both E3b's $x_*$ sparse-packet control ($d_{\mathrm{greedy}} \asymp \sqrt{n}$ on doublings, certified over $320 \le j < 600$ in `[F1]`) and E3a's 400-bit hybrid control (leaving $e$'s Padé box only at $(400, 200, 48)$; 200 internal change rows for $t < 900$ and 199 successor shadow pairs certified in `[F2]`) stand unrefuted in Regime 4, alongside the finite-prefix Fibonacci word contrast (`[F3]`: $112, 212, 556$ pairs with $i^2 \ge j, L \ge j$ through $j \le 300, 600, 1200$ versus $0, 0, 0$ for binary $e$, confined to those prefixes).

---

## 5. Dual-Mode Verification Receipt

Executed locally on Windows AMD64 (CPython 3.13) from repository root `C:\Users\chaos\MathematicsResearch` with zero external inputs and zero random sampling:

```powershell
python -I -B scripts/phase65_w2_ex_e2e3_neon.py
python -I -B -O scripts/phase65_w2_ex_e2e3_neon.py
```

| Metric | `python -I -B` | `python -I -B -O` | Status |
|---|---|---|---|
| Exit code | `0` | `0` | Pass |
| `stderr` bytes | `0` | `0` | Pass (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) |
| `stdout` bytes | `4,065` | `4,065` | Pass (byte-identical) |
| `stdout` LF / CR | `34` / `0` | `34` / `0` | Pass (pure ASCII, pure LF) |
| `stdout` SHA-256 | `5153a8cf1a1c56aba4964566e6e1d5b56d5fdd84c5bce82f9cda59bc1a6da019` | `5153a8cf1a1c56aba4964566e6e1d5b56d5fdd84c5bce82f9cda59bc1a6da019` | Exact match |
| Exact checks | `1,822,359` | `1,822,359` | Pass (`0` `ast.Assert`, all active under `-O`) |
| Wall time | `6,361` ms | `6,365` ms | — |

| File | Bytes | LF / CR / BOM | SHA-256 |
|---|---:|---|---|
| `scripts/phase65_w2_ex_e2e3_neon.py` | `63,072` | `1,470` / `0` / No (pure ASCII) | `d80c3dfcd1509b8ea6e6aa8e206a90d4ad3a4f497ba0333387908126e02a2a54` |

*Independent AST audit (`12,623` nodes) confirmed `0` float/complex constants, constructors, names, or attributes, `0` `ast.Div`, `0` `ast.Assert`, `0` `ast.Pow`, `12/12` negative AST fixtures rejected, and live `-O` failure paths verified. All audited Wave I inputs remain unmodified. Cross-provider AI review is internal review and is **not independent human peer review**.*

---

## 6. Repair Ledger (`R2-Ex-E2E3-Astra` $\to$ `W2-Ex-E2E3-Repair-Neon`)

Every retained finding from [`r2-ex-e2e3-review-astra.md`](r2-ex-e2e3-review-astra.md) is closed below (cross-provider AI review is internal review and **not independent human peer review**):

| ID | Severity | Exact Locators (`N` / `S`) | Resolution in `w2-ex-e2e3-neon.md` (N) & `phase65_w2_ex_e2e3_neon.py` (S) |
|---|---|---|---|
| **C1** | Critical | N29, N323–339, N359; S1171–1189 (`[E3]`) | Restricted Cor. 3.4(2) refutation strictly to the single-column image $Q_k \bmod 2^g$ over unrestricted indices (excluding all even residues and $3, 5 \bmod 8$, hitting all $\pm 1 \bmod 8$); added determined second-column residues `(49449855433, -478515202121)` and balanced-index size gap in Cor. 3.4(2) & `[E3]`; removed false interval-avoidance equivalence (recording the $\rho = 0, r = 1 \implies t = 0$ counterexample in Cor. 3.4(3) & `[E3]`) and blanket pure-2-adic exclusion; kept mixed Archimedean–2-adic balanced-index problem `Open`. |
| **M1** | Major | N29, N324–326, N359 | Retained eventual $h = 1$ (and $h = 2$, forcing $|\beta'| = 1$) exclusion via Thm 3.3(2) in Cor. 3.4(1); separated E2's small-product sieve ($|\alpha'\beta'| < 9$) from bounded $|\beta'|$ with $|\alpha'| = O(k' 2^h)$; marked arbitrary bounded $h \ge 2$ (from $h = 3$, target $\pm 7$) explicitly `Open` / unresolved. |
| **M2** | Major | N25, N188–197, N217, N229, N356; S402–415 (`[B]`) | Scoped Prop. 2.1(1), §2 commentary, and Thm 2.3 Regime 2 strictly to E2 B3 and the specified absolute error estimates ($64U^2/k \le U$, $U_{\mathrm{coord}}^2 \le k$) with two-sided scale bounds $Q_k/4 \le q_n \le 4 U Q_k$; removed blanket "Every one-pair Padé linear-form method" claim and added the $\alpha = \beta = k$ cancellation example ($|\Delta_k| \to 1/4$, $C(q) \sim k^2/2$, certified at $k = 50, 100$ in `[B]`). |
| **M3** | Major | N25, N198–202, N229 | Replaced `$J \asymp \log N$` / "only when" in Prop. 2.1(2), Ledger, and Thm 2.3 with the unconditional lower bound $J \gg \log N$: stated $b^D(D+1)(1+\log^* N) = o(\log N)$ as **sufficient** for $o(J)$ unconditionally, with ceiling interpretation for B3's upper estimate only under the explicit transition-count hypothesis $J \le C \log N + 1$. |
| **M4** | Major | N25, N211–215, N356; S915–945 (`[D2]`) | Removed unsupported `$L_e(u, v) \le H_u \le v - u - K$` and common-run assumption in Prop. 2.2(2); replaced with the direct two-distance proof ($f_v/f_u < b^{1 + a - 7v/8} = o(1)$, $s\|qe\| \ge f_u - f_v \gg_b b^{-a}$, $C(b^v - b^u) \gg_b b^{u+K}$) and certified binary $u = 5$ ($H_5 = 6, t(5) = 10 < 11$) in `[D2]`. |
| **M5** | Major | N1, N26, N219–231 | Renamed Thm 2.3 to Four-Regime Deficit Map; separated deficit conventions ($d_{\mathrm{greedy}}$, $d_{\mathrm{literal}}$, $d_{\mathrm{E2}} = j - L$, explicit lag-1 shift of $2$), denominator populations (unit primes vs non-unit primes / endpoints vs pairs), thresholds, and evidence labels (`GF-489`/`GF-503` as `Paper proof` with finite inputs and ineffective threshold; E1 $418/5$ vs $257/2$; E3b reduced restart; Regime 4 frontier with $x_*$ nearestness note). |
| **M6** | Major | N233–242; S808–911 (`[D1]`) | Renamed `[D1]` and §2.1 numerical table to base-2 proxy thresholds for candidate data; distinguished $600$-proxy vs exact direct-spacing $C_0 = 2^{44}$ and greedy $U = \frac{2}{3} 2^d$; verified $2 k_0 \operatorname{bitlen}(4k_0) < 2n - d$ for positive-$d$ balance; separated $\lfloor(n(\ln n)^{79})^{1/80}\rfloor$ (E3b's natural log), $\lfloor(n L^{79})^{1/80}\rfloor$, and $\lfloor(n(\log_2 n)^{79})^{1/80}\rfloor$ with exact two-endpoint integer brackets; removed universal dominance claim and certified the $n = 10^{60}$ crossover (`730`/`1047` vs `593`). |
| **M7** | Major | N27, N268–281; S417–520 (`[B]`) | Split Cor. 3.2 into (1) universal basis-independent lower bound (every $k \ge 2$ with $35/22$, $k = 1$ with $7/8$, verified on 2,248 distinct unbalanced checks in `[B]`), (2) balanced-index upper bound (recording the verified unbalanced counterexample $b = 2, n = 20, t = 22, m = 0, k = 2$ in Cor. 3.2(2) & `[B]`), and (3) explicit comparison to E3b's $\exp(O(n^{1/80}(\ln n)^{79/80}))$ budget with explicit $d \ge \delta n$ hypothesis for exponential lower bounds. |
| **m1** | Minor | N27, N248, N256–266, N361; S346–381 (`[B]`) | Replaced false `$A_k \ge 35/22$` displays in Ledger, Thm 3.1, §4, and `[B]` with piecewise $C_k$ ($C_1 = 35/22$ from weak $\times$ strict exact $k = 1$ bounds, noting $A_1 = 120/77 < 35/22$; $C_k = A_k \ge 56/33$ strictly increasing to $2$ for $k \ge 2$). |
| **m2** | Minor | N116–125, N367–391; S616–650 (`[C2]`) | Fixed `best_L_j = -1` empty-start-set bug at $j = 2$ in `[C2]`; regenerated all 12 affected endpoint cells (`(0,2,5,7)`, `(0,1,3,8)`, `(0,0,2,8)`, `(0,0,3,7)`, `(0,0,2,6)`, `(0,0,2,7)`), added the `[C2]` table in §1.3, and refreshed the verification receipt. |
| **m3** | Minor | N137–147, N162, N172 | Defined $i_B(x; b)$ explicitly via E2 Eq. (6) ($A_9 = 16, A_{17} = 32$) in §1.4; scoped all-lag refinement in Thm 1.4(a) to $B = 9$ ($+3$ base $2$, $+2$ base $4$) and quantified $3 \mid (b^j - b^i)$ over all candidate pairs for $B = 17$ (all lags for $b \equiv 0,1 \bmod 3$; even lags only for $b \equiv 2 \bmod 3$, giving $r_0^{\mathrm{even}} \ge n + 4$ in base $2$). |
| **m4** | Minor | N47, N109–114 | Shifted Cor. 1.3(3) to second endpoint $t_j + 1$ ($X = t_m + 1$, $K = (1-\epsilon)\log_b m + 2$, existential start $i \ge (t_j + 1)^\alpha$) with exact 2-unit adjustment $L_e(t_j, t_j + 1) = g_j - 1$, directly recovering E3a Cor. 8.1's lag-1 match. |
| **m5** | Minor | N30, N341–346; S1234–1276 (`[E4]`) | Added explicit finite bridge in §3.2 & `[E4]`: proved $g - h \ge \lfloor (B-1)/9 \rfloor - 2 > \lfloor (B-1)/16 \rfloor - 2$, certified upper scan endpoint $3 \le g_{\max}(k') \le B$ at all $41 \le k' \le 500$ via `OB-15`'s all-start binary cap and exact $Q_{k'+1}^2$, and updated exact $v + w$ range to $[485, 9{,}544]$. |
| **m6** | Minor | N20, N56, N205, N252, N268, N363; S307–344, S417–520, S732–801, S915–993, S1102, S1356–1420 | Certified $k = 0$ minimum $1/(e - 2)$ via direct algebraic proof and **both** enclosure endpoints in §3.1 & `[B]`; deduplicated `[C5]` to 720 distinct `(b, Q, G)` triples (544 grid + 176 `Q=1`/`G=1`); separated distinct inputs from repeated tests in `[B]` (562 starts / 2,248 rows), `[D2]` (11 distinct edges: 4 binary, 7 ternary / 32 signed tests), and `[F2]` (200 internal rows for $t < 900$, 199 shadow pairs); fixed `[E1]` label from `c` to truncated polynomial `p`. |
| **n1** | Nit | N20, N56–58, N74–89, N103–108 | Specified **integral** $1 \le g \le G$ in Lemma 1.1, existential starts and $\lceil j - K \rceil$ in $\mathcal{J}_{b,\alpha}(X, K)$ & $\mathcal{P}_{b,\alpha}(X, K)$, fixed $0 < \epsilon \le \frac{1}{2}$ for $K = (\frac{1}{2}-\epsilon)\log_b X$ in Cor. 1.3(1), and $\ll_{b,\alpha,c}$ in Cor. 1.3(2). |
| **n2** | Nit | N130–131, N164, N175 | Defined $r_0(n; I)$ with integral starts $i \ge \lceil I \rceil$, counted all qualifying $j \le 2Y$ (including possible $j \le Y/2$) in the dyadic proof of Thm 1.4(b), and replaced "sub-logarithmic" with **logarithmic** ($\Theta_b(\log n)$) for the initial strip $0 \le i < i_*(n; b)$. |
