# Phase 65 Wave I · Team L & P (Neon) · Mode-by-Mode $D^- < 1$ Criterion, Literal $\ln 2$ and $\pi$ Reports, and Baker Slope Replacement

**Scope.** Phase 65 Brief §5.3 on base commit `250deacac3e2a771e6ea40e00ef4a8fb92737f57` (`research/phase-65-classical-repetitions`), revised in **W1-LP-Repair-Neon** to close all eleven findings (`R1-01`–`R1-11`) from [r1-lp-ln2-pi-review-sol.md](r1-lp-ln2-pi-review-sol.md). Sources audited: [Phase 64 L & P (`GF-552`)](../phase64/w1-lp-ln2-pi-opus.md), [Phase 64 A2 curve periods](../phase64/add2-curve-periods-astra.md), [Phase 63 B × D exchange](../phase63/w2-ex-ln2-pi-bd-sol.md), [Phase 63 B2 countermodels](../phase63/w1-b2-ln2-countermodels-astra.md), [BA-294 and BA-298](../../docs/atlas/barriers.toml), [classical-constants.toml](../../docs/benchmarks/classical-constants.toml), [Phase63DoublingWindowDiscrepancy.lean](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean), [Phase60AllRadixDiscrepancy.lean](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean), [Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean), [ConvergenceDynamics.lean](../../NormalityChecker/ConvergenceDynamics.lean), and [BinaryDiscrepancy.lean](../../NormalityChecker/BinaryDiscrepancy.lean). Verifier: [phase65_w1_lp_ln2_pi_opus.py](../../scripts/phase65_w1_lp_ln2_pi_opus.py) (kept byte-identical across this repair pass). **Cross-provider AI review is internal review and is not independent human peer review.**

> **Benchmark-ID note.** In [classical-constants.toml](../../docs/benchmarks/classical-constants.toml), the permanent roster assigns **`BC-08`** to $\pi$ and **`BC-09`** to $\ln 2$ (whereas `BC-15` is $2^{\sqrt{2}}$ and `BC-17` is $1/e$). This note uses the canonical roster IDs `BC-08` ($\pi$) and `BC-09` ($\ln 2$). **No benchmark status changes.**

## Executive Verdict

| Target | Verdict | Evidence Label |
|---|---|---|
| Mode-by-mode $D^-(x; b) < 1$ criterion (even $b \ge 2$, every $x \in \mathbb{R}$, any tie rule) | **Proved** via exact prefix stability (sharp one-step jump threshold $1/2$ for all $N \ge 1$) and three quantitative finite bounds `(1.1)`, `(1.2)`/`(1.2')` (sharp cutoff $1/(b+1)$), `(1.2'')` (zero additive error, factor $1$ for $N \ge 2$). Lookahead $K \ge 2$ is eliminated completely. | **Paper proof** + **Finite certificate** |
| Analogous limsup criterion for $D^+(x; b) < 1$ | **Refuted** by explicit irrational factorial-block witnesses ($b = 2, 4, 16$) with $\limsup a_h = 1$ for every admissible mode yet $D^+ = 1$. The exact $D^+$ dual is $\forall h,\ \liminf a_h(N) > 0$. | **Paper proof** + **Finite certificate** |
| Odd-base $b \ge 3$ edge cases | With $\beta = 1/2$, all three naive $K=1$ variants fail (strict $|h| < (b-1)/2$ at $x = 1/2$; unpooled $|h| \le (b-1)/2$ on alternating $1/2 \pm 3^{-10k^2}$; pooled $K=1$ on $x = (b-1)/(2(b+1))$). **Repaired** in two ways: shifted rounding $\beta = b/(2(b-1))$ restores Theorem 1 verbatim at $K=1$ (arbitrary tie rule, zero lookahead); keeping $\beta = 1/2$ with pooled $K=2$ on $\pm(b-1)/2$ works for every irrational $x$ and under any constant tie-breaking rule at $1/2$ (proved in full in §1.4; an arbitrary switching tie rule defeats pooling at $x = 1/2$, and pooled $K=2$ uses $\Delta_N$ for the final start). | **Paper proof** + **Finite certificate** |
| Lag disagreement route & averaged identity | **Proved equivalent** to the mode-by-mode criterion up to constants: $\frac{1}{2}\min(N m(N), \lfloor N/2 \rfloor) \le \max_{1 \le r < N} \operatorname{dis}_r(N) \le 2 N m(N)$ (with empty-lag convention $\max_{1 \le r < 1} \operatorname{dis}_r(1) := 0$; lower bound uses the orbit law that $\pm b/2$ never repeats with the same sign). Hence blocked equally by `BA-294`. | **Paper proof** + **Finite certificate** |
| Literal $\ln 2$ (`BC-09`, $b = 4$): $D^-(\ln 2; 4) < 1$ | **Open.** Exact signed increments certified independently from unmodified Taylor and $\operatorname{atanh}(1/3)$ for $R_0 \dots R_{8256}$ ($\Delta_0 \dots \Delta_{8255}$), plus simultaneous unrelaxed rational rounding for $R_0 \dots R_{48}$ and $\Delta_0 \dots \Delta_{47}$. Checked-input rates: $V_h(N, 1) \ge (0.793 - o(1))\ln N$, $\max_r \operatorname{dis}_r \ge (0.396 - o(1))\ln N$, $W_N \ge (0.572 - o(1))(\ln N)^2$ (from in-repo `GF-72`, $\mu_2 \le 3.527898$; published Marcovecchio $\mu < 3.574554$ gives $0.785, 0.392, 0.566$; unrefereed Krisman `LogSmoothBound` gives **Conditional** $\omega$-rates). Blocked by mode-uniform `BA-294` substitutes ($h \in \{-1,0,1\}$) and the per-position run-cap barrier. | **Open** (`D^- < 1`); **Paper proof** / **Lean-supported paper proof** (`GF-72` and published **External input**); **Conditional** (unrefereed **External input**); **Finite certificate** (finite measurements only) |
| Literal $\pi$ (`BC-08`, $b = 16$): $D^-(\pi; 16) < 1$ | **Open.** Exact signed increments certified independently from unmodified BBP and Machin for $R_0 \dots R_{8256}$ ($\Delta_0 \dots \Delta_{8255}$), plus simultaneous unrelaxed rational rounding for $R_0 \dots R_{32}$ and $\Delta_0 \dots \Delta_{31}$ (zero BBP head crossings through row 1,024). Checked-input rates: $V_h(N, 1) \ge (0.510 - o(1))\ln N$, $\max_r \operatorname{dis}_r \ge (0.255 - o(1))\ln N$, $W_N \ge (0.183 - o(1))(\ln N)^2$ (from published Zeilberger–Zudilin $\mu \le 7.103206$; unrefereed Yu `SmoothBound π` gives **Conditional** $\omega$-rates). Blocked by mode-uniform `BA-294` substitutes ($h \in \{-7,\dots,7\}$) and the base-16 per-position barrier. | **Open** (`D^- < 1`); **Paper proof** / **Lean-supported paper proof** + published **External input**; **Conditional** (unrefereed **External input**); **Finite certificate** (finite measurements only) |
| Baker replacement in A2 ([add2-curve-periods-astra.md](../phase64/add2-curve-periods-astra.md) §§2–3) | **Proved** via Baker's theorem (Baker 1966–1967; Waldschmidt 2000, Theorem 1.6, p. 3, cross-referenced from §11.1, p. 377): $1, \pi, \ln 2$ are $\overline{\mathbb{Q}}$-linearly independent, discharging `MixedTate.NumericalPeriods` for both two-string orders at all lags $h \ge 0$ (including $h = 0$) and for $\pi + \ln 2$. The all-lag repetition and discrepancy claims stay **Conditional** on unrefereed `CurvePeriods.integer_subspace`; algebraic independence and $\pi \ln 2$ are **not** supplied by Baker. | **Paper proof** + **External input** (Baker); **Conditional** on `C` (all-lag) |
| Lean 4 formalization blueprint | Stage 1 (even $b$, half-up, with floor-prefix bridge and `admissibleModes_nonempty`) plus Stage 2 parameterization (arbitrary ties and shifted odd bases) ready for Wave III on `NormalityChecker` (~280–400 lines for Stage 1; theorem bodies unfilled, no new Lean verification claimed). | Proposal |

---

## 1. Mode-by-Mode $D^-(x; b) < 1$ Criterion

### 1.1 Setting, notation, and orbit exclusion of repeated $\pm b/2$

Fix an integer base $b \ge 2$, a rounding offset $\beta \in (0, 1)$ (primarily $\beta = 1/2$ for even $b$), and any real $x \in \mathbb{R}$. Following `GF-552` ([Phase 64 L & P](../phase64/w1-lp-ln2-pi-opus.md)), set
$$
R_i = \lfloor b^i x + \beta \rfloor \quad (\text{half-up; or arbitrary tie-breaking with } e_i := b^i x - R_i \in [-\beta, 1 - \beta]),
$$
and define the signed nearest-integer increments $\Delta_i := R_{i+1} - b R_i = b e_i - e_{i+1} \in \mathbb{Z}$. For $\beta = 1/2$ and even $b \ge 2$, the alphabet is $\Delta_i \in \{-b/2, \dots, b/2\}$, the **admissible modes** are
$$
H_b := \{h \in \mathbb{Z} : |h| < (b - 1)/2\} = \{-(b - 2)/2, \dots, (b - 2)/2\}, \qquad |H_b| = b - 1,
$$
forming a complete residue system modulo $b - 1$, with fixed points $h/(b - 1)$ at minimum clearance $1/(2(b - 1)) > 0$ from $\pm 1/2$. Put $c_b := (2b - 3)/(b - 1) \in [1, 2)$. For each mode $h \in H_b$ and $N \ge 1, K \ge 1$:

- $V_h(N, K) := \#\{0 \le i < N : \text{fewer than } K \text{ consecutive increments } h \text{ start at } i\}$ (true lookahead);
- $a_h(N) := V_h(N, 1)/N = 1 - n_h(N)/N$, where $n_h(N) := \#\{0 \le i < N : \Delta_i = h\}$ (**no lookahead needed**);
- $m(N) := \min_{h \in H_b} a_h(N)$ and $V_{\min}(N, 1) := N m(N)$;
- $F_N := \inf_{K \ge 1, h \in H_b} (V_h(N, K) + N b^{-K})$;
- $W_N := N(1 - D_N(x; b)) = \min_{I} (M + N \ell)$ over closed circular arcs $I$ of length $\ell \in [0, 1)$ with $M$ misses (`exists_minimizingClosedArc` and `windowDeficit_le_closedArcCost`, **Kernel-verified** in [Phase63DoublingWindowDiscrepancy.lean](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean)).
- $D^-(x; b) := \liminf_{N \to \infty} D_N(x; b)$ and $D^+(x; b) := \limsup_{N \to \infty} D_N(x; b)$, so $1 - D^-(x; b) = \limsup_{N \to \infty} (1 - D_N(x; b))$ and $1 - D^+(x; b) = \liminf_{N \to \infty} (1 - D_N(x; b))$.

**Lemma 1.0 (No repeated same-sign boundary increments).** **Paper proof.** For even $b \ge 2$, $\beta = 1/2$, any $x \in \mathbb{R}$, and any tie-breaking rule with $e_i \in [-1/2, 1/2]$, it is impossible to have $\Delta_i = \Delta_{i+1} = +b/2$ or $\Delta_i = \Delta_{i+1} = -b/2$.

*Proof.* If $\Delta_i = +b/2$, then $e_{i+1} = b(e_i - 1/2) \le 0$. On the other hand, $\Delta_{i+1} = +b/2$ forces $e_{i+1} = 1/2 + e_{i+2}/b \ge 1/2 - 1/(2b) = (b - 1)/(2b) > 0$, a contradiction. The case $-b/2$ is symmetric: $\Delta_i = -b/2$ forces $e_{i+1} = b(e_i + 1/2) \ge 0$, whereas $\Delta_{i+1} = -b/2$ forces $e_{i+1} = -1/2 + e_{i+2}/b \le -(b - 1)/(2b) < 0$. $\square$

### 1.2 Prefix stability and exact finite quantifier swap

We validate the quantifier swap between $\min_{h \in H}$ and $\limsup_{N \to \infty}$ rigorously via prefix stability—never by formally interchanging $\min$ and $\limsup$.

**Lemma 1.1 (One-step jump law and finite quantifier swap).** **Paper proof + Finite certificate.** Let $H$ be any finite nonempty set of distinct labels, and let $(\Delta_i)_{i \ge 0}$ be any sequence in $\mathbb{Z}$.

1. **Share step bound and continuous $3/4$ stability.** For every $h \in H$ and $N \ge 1$, $|a_h(N + 1) - a_h(N)| \le 1/(N + 1)$. Since $a_{h_1}(N) + a_{h_2}(N) \ge 1$ for $h_1 \ne h_2$, at most one mode occupies share $> 3/4$ (i.e. $a_h(N) < 1/4$); for $N \ge 3$, incrementing $N$ cannot move another mode from $a_{h_2}(N) > 3/4$ below $1/4$ (in fact $a_{h_2}(N + 1) > 3/4 - 1/4 = 1/2$).
2. **Exact integer one-step jump threshold is $1/2$ for every $N \ge 1$.** If $h_1 \ne h_2 \in H$ and $N \ge 1$, then $\max(a_{h_1}(N), a_{h_2}(N + 1)) \ge 1/2$. In particular, no $N \ge 4$ threshold is required, and the strict leader below $1/2$ can never switch in one step.
3. **Exact finite quantifier-swap inequality.** For every integer window $1 \le N_0 \le N_1$,
$$
\max_{N_0 \le N \le N_1} m(N) \;\ge\; \min\!\left(\frac{1}{2},\; \min_{h \in H} \max_{N_0 \le N \le N_1} a_h(N)\right).
$$
4. **Asymptotic quantifier swap (sharp cap $1/2$).** Passing $N_1 \to \infty$ and then $N_0 \to \infty$ gives
$$
\min\!\left(\frac{1}{2},\; \min_{h \in H} \limsup_{N \to \infty} a_h(N)\right) \;\le\; \limsup_{N \to \infty} m(N) \;\le\; \min_{h \in H} \limsup_{N \to \infty} a_h(N).
$$
For $|H| = 1$ (e.g. $b = 2$), $m(N) = a_0(N)$ holds directly with no $1/2$ cap. For $|H| \ge 2$, the cap $1/2$ is sharp.

*Proof.* For (2), suppose for contradiction that $a_{h_1}(N) < 1/2$ and $a_{h_2}(N + 1) < 1/2$ with $h_1 \ne h_2$. Equivalently $2 n_{h_1}(N) > N$ and $2 n_{h_2}(N + 1) > N + 1$. Because counts and $N$ are integers, $2 n_{h_1}(N) \ge N + 1$ and $2 n_{h_2}(N + 1) \ge N + 2$. Since $n_{h_1}(N + 1) \ge n_{h_1}(N)$ and $h_1 \ne h_2$,
$$
2(N + 1) \;\ge\; 2\bigl(n_{h_1}(N + 1) + n_{h_2}(N + 1)\bigr) \;\ge\; 2 n_{h_1}(N) + 2 n_{h_2}(N + 1) \;\ge\; (N + 1) + (N + 2) \;=\; 2N + 3,
$$
contradiction. Equality at $1/2$ is attained for every $N \ge 1$ by taking $n_{h_1}(N) = \lceil N/2 \rceil$, $n_{h_2}(N) = \lfloor N/2 \rfloor$, and $\Delta_N = h_2$.

For (3), let $M := \max_{N_0 \le N \le N_1} m(N)$. If $M \ge 1/2$ there is nothing to prove. Otherwise $m(N) < 1/2$ for every $N \in [N_0, N_1]$. By $a_{h_1}(N) + a_{h_2}(N) \ge 1$, each $N \in [N_0, N_1]$ has a unique $h(N) \in H$ with $a_{h(N)}(N) = m(N) < 1/2$. By (2), $h(N) = h(N + 1)$ for all $N_0 \le N < N_1$, so $h(N) \equiv h^*$ is constant on $[N_0, N_1]$. Hence $M = \max_{N_0 \le N \le N_1} a_{h^*}(N) \ge \min_{h \in H} \max_{N_0 \le N \le N_1} a_h(N)$.

For (4), the same dichotomy on $[N_0, \infty)$ gives $\sup_{N \ge N_0} m(N) \ge \min(1/2, \min_{h \in H} \sup_{N \ge N_0} a_h(N))$. Since $H$ is finite, $\min_{h \in H}$ commutes with $\lim_{N_0 \to \infty}$ of decreasing sequences, giving the lower bound; the upper bound is immediate from $m(N) \le a_h(N)$. To see sharpness of $1/2$ when $|H| \ge 2$, alternate two modes $h_0, h_1$ on factorial blocks $((k - 1)!, k!]$: then $n_{h_0}(N) + n_{h_1}(N) = N$ forces $m(N) \le 1/2$ for all $N$ (with equality at crossover points), while $\limsup a_{h_0} = \limsup a_{h_1} = 1$. $\square$

**Finite certificate (Section B).** Exhaustively verified over 19,828 `(count vector, next label)` states (alphabets 2, 3, 4; $N \le 60, 24, 12$), 23,600 $(N, \theta)$ integer checks ($N \le 400$), and 4,643 complete sequences covering 99,548 windows (equality at $1/2$ in 24,125 windows); the factorial-block witness reaches $\max m(N) = 1/2$ on $[120, 5040]$ while $\min_h \max a_h(N) \ge 859/1000$.

### 1.3 Quantitative Finite Theorem and Mode-by-Mode Equivalence

**Theorem 1 (Quantitative finite equivalence and mode-by-mode $D^- < 1$ criterion).** **Paper proof + Finite certificate.** Let $b \ge 2$ be even with $\beta = 1/2$ (or $b \ge 3$ odd with shifted rounding $\beta = b/(2(b - 1))$ and $H_b^{(\beta)} = \{-(b-1)/2, \dots, (b-3)/2\}$), let $x \in \mathbb{R}$ be **any** real number (rational or irrational), and allow **any** tie-breaking rule with $e_i \in [-\beta, 1 - \beta]$. Set $c_b = (2b - 3)/(b - 1)$. Then for every $N \ge 1$:

1. **Upper bound `(1.1)` (run-to-arc + exact union bound).** For every admissible mode $h$ and every $K \ge 1$,
$$
V_h(N, K) \;\le\; K\, V_h(N, 1) + (K - 1),
$$
and
$$
1 - D_N(x; b) \;\le\; \frac{V_h(N, K)}{N} + c_b b^{-K} \;\le\; K\, a_h(N) + \frac{K - 1}{N} + c_b b^{-K}. \tag{1.1}
$$
2. **Lower bound `(1.2)` (good pairs).**
$$
1 - D_N(x; b) \;\ge\; \min\!\left(\frac{1}{2b},\; \frac{m(N) - 1/N}{2}\right). \tag{1.2}
$$
3. **Lower bound `(1.2')` (three-hit edges, sharp cutoff).**
$$
1 - D_N(x; b) \;\ge\; \min\!\left(\frac{1}{b + 1},\; \frac{m(N) - 2/N}{2}\right). \tag{1.2'}
$$
For every even $b \ge 2$, the cutoff $1/(b + 1)$ cannot be raised: the period-2 orbit $x = b/(2(b + 1))$ has increments $\Delta_i = (-1)^i b/2$ (so $a_h(N) = 1$ for every $h \in H_b$ and $m(N) = 1$) while $1 - D_N = 1/(b + 1)$ at every even $N \ge 2$.
4. **Lower bound `(1.2'')` (per-hit bound, zero additive error, factor $1$).** For every $N \ge 2$,
$$
1 - D_N(x; b) \;\ge\; \min\!\left(\frac{1}{2 b^2},\; m(N)\right). \tag{1.2''}
$$
This sharpens `GF-552` §3.2's $\min(1/(2b^2), m(N)/4 - 3/(4N))$ by a factor of $4$ and eliminates the additive error completely. The requirement $N \ge 2$ is necessary: at $N = 1$, $x = b/(2(b + 1))$ has $W_1 = 0 < 1 = V_{\min}(1, 1)$.
5. **Mode-by-mode $D^- < 1$ criterion (and $D^+$ dual).** Put $\alpha^+(x; b) := \min_{h \in H} \limsup_{N \to \infty} a_h(N)$ and $\alpha^-(x; b) := \min_{h \in H} \liminf_{N \to \infty} a_h(N)$. Then:
$$
\max\!\left(\min\!\left(\frac{1}{2 b^2},\; \alpha^+(x; b)\right),\; \min\!\left(\frac{1}{b + 1},\; \frac{\alpha^+(x; b)}{2}\right)\right)
\;\le\; 1 - D^-(x; b) \;\le\; \inf_{K \ge 1} \bigl(K\, \alpha^+(x; b) + c_b b^{-K}\bigr),
$$
and consequently, for **every** $x \in \mathbb{R}$,
$$
D^-(x; b) < 1 \quad \Longleftrightarrow \quad \forall h \in H,\; \limsup_{N \to \infty} a_h(N) > 0,
$$
while for $D^+$,
$$
D^+(x; b) < 1 \quad \Longleftrightarrow \quad \forall h \in H,\; \liminf_{N \to \infty} a_h(N) > 0.
$$

*Proof.*

**Proof of (1).** A start $i \in [0, N)$ with fewer than $K$ consecutive increments $h$ has some mismatch $j \in [i, i + K - 1]$ with $\Delta_j \ne h$, so $i \in [j - K + 1, j]$. Each mismatch $j < N$ covers at most $K$ starts in $[0, N)$, contributing at most $K V_h(N, 1)$; any mismatch $j \ge N$ can only cover starts in $[N - K + 1, N - 1]$, contributing at most $K - 1$. Thus $V_h(N, K) \le K V_h(N, 1) + K - 1$ for every sequence. Next, write $f_j := e_j - h/(b - 1)$. Whenever $\Delta_j = h$, $f_{j+1} = b f_j$. Hence if $\Delta_i = \dots = \Delta_{i+K-1} = h$, then $f_i = b^{-K} f_{i+K}$ with
$$
|f_{i+K}| \;\le\; \max\!\left(1 - \beta - \frac{h}{b - 1},\; \frac{h}{b - 1} + \beta\right) \;\le\; 1 - \frac{1}{2(b - 1)} \;=\; \frac{c_b}{2},
$$
because every admissible fixed point $h/(b - 1)$ sits at distance $\ge 1/(2(b - 1))$ from both $-\beta$ and $1 - \beta$. Thus $\{b^i x\}$ lies in the closed circular arc centered at $h/(b - 1)$ of length $c_b b^{-K} < 1$ (since $c_2 \cdot 2^{-1} = 1/2 < 1$ and $c_b b^{-1} < 2/3 < 1$ for $b \ge 3$). Every start outside this arc is counted in $V_h(N, K)$, so `windowDeficit_le_closedArcCost` yields $W_N \le V_h(N, K) + N c_b b^{-K}$, giving `(1.1)`.

**Proof of (2), (3), (4).** Let $I = [a, a + \ell]$ ($0 \le \ell < 1$) be a minimizing closed arc from `exists_minimizingClosedArc`, so $W_N = M + N\ell$ where $M = N - |H_{\mathrm{hit}}|$ and $H_{\mathrm{hit}} = \{i < N : \{b^i x\} \in I\}$. For each $i \in H_{\mathrm{hit}}$, write $b^i x = a + v_i + k_i$ with $v_i \in [0, \ell]$ and $k_i \in \mathbb{Z}$. For any **good pair** $(i, i + 1)$ (both $i, i + 1 \in H_{\mathrm{hit}}$, $0 \le i \le N - 2$), subtracting $b^{i+1} x$ from $b(b^i x)$ gives the integer
$$
\eta_i := k_{i+1} - b k_i = (b - 1) a + b v_i - v_{i+1} \;\in\; [(b - 1)a - \ell,\; (b - 1)a + b\ell].
$$
Assume $W_N < N/(b + 1)$; then $N\ell \le W_N < N/(b + 1)$, so $(b + 1)\ell < 1$. The interval above has width $(b + 1)\ell < 1$, hence contains at most one integer: all good pairs share a **single** integer $\eta$.

- *Case 0 (no good pair).* Then adjacent hits never occur, so $M \ge \lfloor N/2 \rfloor$, whence $2 W_N + 1 \ge 2M + 1 \ge N \ge V_{\min}(N, 1)$, proving `(1.2)` and `(1.2')`. For `(1.2'')`, if $N \ge 2$ and $W_N < N/(2b^2) \le N/8$, then $2M \le 2 W_N < N/4 \le N - 1$ (including $N = 2, 3$ where $M < 3/8 \implies M = 0$), so Case 0 cannot happen.
- *Case 1 (at least one good pair, unique $\eta$).* Since $H$ is a complete residue system modulo $b - 1$, there is a unique $h^* \in H$ with $\eta = h^* + (b - 1) q$ ($q \in \mathbb{Z}$). Put $a' := a - q$. Using one good pair $(i_*, i_* + 1)$, $(b - 1)a' - h^* = -(b v_{i_*} - v_{i_*+1}) \in [-b\ell, \ell]$, so for **every** hit $i \in H_{\mathrm{hit}}$,
$$
b^i x - (k_i + q) = \frac{h^*}{b - 1} + \delta_i, \qquad \delta_i := a' - \frac{h^*}{b - 1} + v_i \;\in\; \left[-\frac{b\ell}{b - 1},\; \frac{b\ell}{b - 1}\right].
$$
Recall the clearance: $h^*/(b - 1)$ has distance at least $1/(2(b - 1))$ from both $-\beta$ and $1 - \beta$.
  - *Regime `(1.2'')`: $N \ge 2$ and $W_N < N/(2b^2)$.* Then $\ell < 1/(2b^2)$, so for every hit $i \in H_{\mathrm{hit}}$, $|\delta_i| \le b\ell/(b - 1) < 1/(2b(b - 1)) < 1/(2(b - 1))$. Hence $b^i x - (k_i + q) \in (-\beta, 1 - \beta)$ strictly, forcing $R_i = k_i + q$ and $f_i = \delta_i$ under every tie rule. Moreover,
$$
b^{i+1} x - (b R_i + h^*) = \frac{h^*}{b - 1} + b \delta_i, \qquad |b \delta_i| \le \frac{b^2 \ell}{b - 1} < \frac{1}{2(b - 1)},
$$
so $R_{i+1} = b R_i + h^*$ strictly, meaning $\Delta_i = h^*$ for **every** hit $i \in H_{\mathrm{hit}}$ (including $i = N - 1$ and hits followed by misses). Thus $V_{\min}(N, 1) \le V_{h^*}(N, 1) \le M \le W_N$.
  - *Regime `(1.2)`: $\ell < 1/(2b)$.* For every hit $i \in H_{\mathrm{hit}}$, $|\delta_i| \le b\ell/(b - 1) < 1/(2(b - 1))$, forcing $R_i = k_i + q$ strictly. Thus every good pair $(i, i + 1)$ gives $\Delta_i = (k_{i+1} + q) - b(k_i + q) = \eta - (b - 1)q = h^*$. Any $i < N$ with $\Delta_i \ne h^*$ has $i = N - 1$, $i \notin H_{\mathrm{hit}}$, or $i + 1 \notin H_{\mathrm{hit}}$, so $V_{h^*}(N, 1) \le 2M + 1 \le 2 W_N + 1$.
  - *Regime `(1.2')`: $1/(2b) \le \ell < 1/(b + 1)$ and $W_N < N/(b + 1)$.* For any **three-hit edge** $(i, i + 1, i + 2)$ with $i, i + 1, i + 2 \in H_{\mathrm{hit}}$, both $(i, i + 1)$ and $(i + 1, i + 2)$ share the same $\eta = h^* + (b - 1)q$, which forces $\delta_{i+2} = b \delta_{i+1} = b^2 \delta_i$. Therefore
$$
|\delta_{i+1}| = \frac{|\delta_{i+2}|}{b} \le \frac{\ell}{b - 1} < \frac{1}{(b + 1)(b - 1)} < \frac{1}{2(b - 1)}, \qquad |\delta_i| = \frac{|\delta_{i+1}|}{b} < \frac{1}{2(b - 1)},
$$
so $R_i = k_i + q$ and $R_{i+1} = k_{i+1} + q$ strictly, giving $\Delta_i = h^*$. Any $i < N$ with $\Delta_i \ne h^*$ fails to be a three-hit edge, so $V_{h^*}(N, 1) \le 3M + 2$. Since $M + N\ell < N/(b + 1)$ and $N\ell \ge N/(2b)$,
$$
M < \left(\frac{1}{b + 1} - \frac{1}{2b}\right) N = \frac{b - 1}{2b(b + 1)} N < \frac{N}{2b} \le N\ell < 2 N\ell,
$$
whence $V_{h^*}(N, 1) \le 3M + 2 < 2M + N\ell + 2 \le 2 W_N + 2$. Combining this with the $\ell < 1/(2b)$ regime yields `(1.2')`.

**Proof of (5).** Taking $\limsup_{N \to \infty}$ in `(1.1)` gives $1 - D^-(x; b) \le K \limsup a_h(N) + c_b b^{-K}$ for each $h \in H$ and $K \ge 1$; taking $\min_h$ and $\inf_K$ gives the upper bound. In particular, if $\limsup a_h = 0$ for some $h$, letting $K \to \infty$ gives $F_N/N \to 0$ and $D^-(x; b) = 1$. Conversely, taking $\limsup_{N \to \infty}$ in `(1.2')` and `(1.2'')` gives
$$
1 - D^-(x; b) \;\ge\; \max\!\left(\min\!\left(\frac{1}{2b^2},\; \limsup m(N)\right),\; \min\!\left(\frac{1}{b + 1},\; \frac{1}{2}\limsup m(N)\right)\right).
$$
By Lemma 1.1(4), $\limsup m(N) \ge \min(1/2, \alpha^+(x; b))$ (and equals $\alpha^+(x; b)$ when $b = 2$). For $b \ge 4$, $1/(b + 1) \le 1/5 < 1/4 = \frac{1}{2}\cdot\frac{1}{2}$ and $1/(2b^2) \le 1/32 < 1/2$, so the $1/2$ cap is absorbed into the outer cutoffs $1/(b + 1)$ and $1/(2b^2)$; for $b = 2$, no $1/2$ cap is present. This yields the quantitative lower bound and hence $D^-(x; b) < 1 \iff \alpha^+(x; b) > 0$. For $D^+$, take $\liminf_{N \to \infty}$ in `(1.1)` and `(1.2')` and use the elementary identity $\liminf_{N \to \infty} \min_{h \in H} a_h(N) = \min_{h \in H} \liminf_{N \to \infty} a_h(N)$ (no prefix stability needed). $\square$

**Remark on the logarithmic gap.** The upper bound $\inf_K (K \alpha + c_b b^{-K}) \asymp \alpha \log_b(1/\alpha)$ and lower bound $\Omega(\alpha)$ differ by a factor $\log_b(1/\alpha)$. This gap is genuine: on the family $x = 1/(4^L - 1)$ ($b = 4$, $N = 4L$), $m(N) = 1/L$ exactly while $(1 - D_N)/m(N)$ grows linearly in $\log_4 L$: Section C3 records $1000(1 - D_N)/m(N) = 988, 1499, 1999, 2499, 2999$ at $L = 4, 8, 16, 32, 64$.

**Finite certificate (Section C).** Checked across 152 targeted rational orbits ($b \in \{2, 4, 6, 8, 16\}$, both half-up and half-down ties, including ties at row 3, concentrated-then-tie, $x = 0, 1/2, 1/(b+1), 1/(b-1), b/(2(b+1))$): 223,664 `(1.1)`/run-arc/union instances, 4,196 `(1.2)`/`(1.2')`/`(1.2'')` instances, 1,742 minimizing-arc mechanisms (1,350 per-hit, 1,576 good-pair, 14 three-hit), and 1,368 brute closed-arc cross-checks. Plus an exhaustive sweep over all $x = P/q$ ($0 \le P < q \le Q_b$, both tie conventions for even $q$; $b = 2, 4, 6, 8$ with $Q_b = 40, 32, 24, 20$): 2,812 orbits, 252,488 `(1.1)` instances, 48,400 `(1.2)`/`(1.2')`/`(1.2'')` instances, 12,612 minimizing-arc mechanisms (4,582 per-hit, 9,304 good-pair, 496 three-hit), confirming least $W_N/N = 1/(b+1)$ when $m(N) = 1$ ($N \ge 4$).

### 1.4 Edge cases: exact half-integers, odd bases, and lookahead (`BA-298`)

1. **Exact half-integers (even $b$).** If $b^i x \in \mathbb{Z} + 1/2$, then $b^{i+1} x \in \mathbb{Z}$ (since $b$ is even), so an exact half-integer occurs at most once along any orbit. Every step of Theorem 1 uses only $e_i \in [-1/2, 1/2]$ and establishes strict interior membership in $(-1/2, 1/2)$ on hits, so Theorem 1 holds under every tie-breaking convention.
2. **Odd bases $b \ge 3$ under standard $\beta = 1/2$.** All three naive $K = 1$ formulations fail (**Paper proof + Finite certificate**, Section E1):
   - *Strict modes $|h| < (b - 1)/2$ fail:* $x = 1/2$ ($b = 3$) has $\Delta_i = -1$ for all $i$, so $a_0(N) = 1$ while $D_N = 1$.
   - *Unpooled widened modes $|h| \le (b - 1)/2$ fail:* the alternating witness $x = 1/2 + \sum_{k \ge 1} (-1)^k 3^{-10k^2}$ ($b = 3$) concentrates at $1/2$ from both sides, so $D_N \to 1$ ($W_N/N \to 0$) while both $\Delta_i = +1$ and $\Delta_i = -1$ occur on asymptotic density $1/2$ (at $N = 360$, $\min_{|h| \le 1} a_h(360) \ge 419/1000$ while $W_{360}/360 < 75/1000$).
   - *Pooled $K = 1$ mode $\{|\Delta_i| = (b - 1)/2\}$ fails:* for every odd $b \ge 3$, the period-2 orbit $x = (b - 1)/(2(b + 1))$ alternates $\Delta_i = \pm (b - 1)/2$ (verified for $b = 3, 5, 7$, i.e. $x = 1/4, 1/3, 3/8$), giving pooled $K = 1$ mismatch share $0$ for all $N$, yet $W_N/N = 2/(b + 1)$ for even $N$, so $D^-(x; b) = (b - 1)/(b + 1) < 1$!
   - **Two exact repairs:**
     (i) *Shifted rounding* $R_i^{(\beta)} = \lfloor b^i x + b/(2(b - 1)) \rfloor$ gives $b - 1$ modes $H_b^{(\beta)} = \{-(b-1)/2, \dots, (b-3)/2\}$ with clearance $1/(2(b - 1))$ from both endpoints and makes Theorem 1 hold verbatim at $K = 1$ under arbitrary tie-breaking, using only heads $R_0, \dots, R_N$ and increments $\Delta_0, \dots, \Delta_{N-1}$ (verified in Section E2 on 32 orbits in $b = 3, 5$: 22,784 `(1.1)` instances, 904 `(1.2)`/`(1.2')`/`(1.2'')` instances, 516 mechanisms including 426 per-hit).
     (ii) *Pooled $K = 2$ at standard rounding $\beta = 1/2$ (complete proof, **Paper proof**).* Fix odd $b \ge 3$, put $m := (b - 1)/2$, and assume a **constant tie-breaking rule** at $1/2$ (whenever $b^i x \in \mathbb{Z} + 1/2$, $e_i$ always takes the same fixed sign in $\{-1/2, +1/2\}$; this holds vacuously for every irrational $x$). Partition the $b - 1$ residue classes modulo $b - 1$ into the $b - 2$ interior modes $H_b^{\mathrm{int}} := \{-(m - 1), \dots, m - 1\}$ (whose fixed points $h/(b - 1)$ have clearance at least $1/(b - 1)$ from $\pm 1/2$) and a single pooled boundary mode $\mathrm{bd}$ representing $m \equiv -m \pmod{b - 1}$ (fixed point $1/2$). Define a single label sequence $(\widetilde{\Delta}_i)_{i \ge 0}$ on $\widetilde{H}_b \cup \{\bot\}$ (where $\widetilde{H}_b := H_b^{\mathrm{int}} \cup \{\mathrm{bd}\}$ and $\bot$ is an auxiliary failure label) by
     $$
     \widetilde{\Delta}_i := \begin{cases}
     h & \text{if } \Delta_i = h \in H_b^{\mathrm{int}}, \\
     \mathrm{bd} & \text{if } (\Delta_i, \Delta_{i+1}) \in \{(m, m), (-m, -m)\}, \\
     \bot & \text{otherwise.}
     \end{cases}
     $$
     The $b - 1$ good-start events $\{\widetilde{\Delta}_i = \tau\}$ ($\tau \in \widetilde{H}_b$) are pairwise disjoint. For $h \in H_b^{\mathrm{int}}$, $\tilde{a}_h(N) := \#\{i < N : \widetilde{\Delta}_i \ne h\}/N = a_h(N)$; for $\mathrm{bd}$, $\tilde{a}_{\mathrm{bd}}(N) := V_{\mathrm{bd}}(N, 2)/N$, where $V_{\mathrm{bd}}(N, K)$ ($K \ge 2$) counts starts $i \in [0, N)$ failing to begin a constant same-sign $K$-run $\Delta_i = \dots = \Delta_{i+K-1} \in \{+m, -m\}$. Set $\tilde{m}(N) := \min_{\tau \in \widetilde{H}_b} \tilde{a}_\tau(N)$. *(Lookahead note: evaluating $\widetilde{\Delta}_{N-1}$ for the final start $i = N - 1$ inspects $(\Delta_{N-1}, \Delta_N)$, so pooled $K = 2$ requires $\Delta_N$—unlike shifted $K = 1$ in (i), which needs no increment beyond $\Delta_{N-1}$.)*
     - *Forward upper bound on $1 - D_N$:* For $h \in H_b^{\mathrm{int}}$, `(1.1)` holds verbatim for every $K \ge 1$. For $\mathrm{bd}$ and every $K \ge 2$, consecutive overlapping $\mathrm{bd}$-good pairs chain to a single sign across all $K$ edges, so each failure $j$ spoils at most $K - 1$ starts (and failures $j \ge N$ spoil at most $K - 2$ starts), giving $V_{\mathrm{bd}}(N, K) \le (K - 1) V_{\mathrm{bd}}(N, 2) + (K - 2)$. Along a constant $K$-run of $+m$ (resp. $-m$), $e_{j+1} - 1/2 = b(e_j - 1/2)$ (resp. $e_{j+1} + 1/2 = b(e_j + 1/2)$), so $e_i - 1/2 \in [-b^{-K}, 0]$ (resp. $e_i + 1/2 \in [0, b^{-K}]$). In both signs $\{b^i x\}$ lies in the closed circular arc $[1/2 - b^{-K}, 1/2 + b^{-K}]$ of length $2 b^{-K} < 1$, so `windowDeficit_le_closedArcCost` yields
       $$
       1 - D_N(x; b) \;\le\; \frac{V_{\mathrm{bd}}(N, K)}{N} + 2 b^{-K} \;\le\; (K - 1)\tilde{a}_{\mathrm{bd}}(N) + \frac{K - 2}{N} + 2 b^{-K}.
       $$
       Hence if $\limsup_{N \to \infty} \tilde{a}_\tau(N) = 0$ for some $\tau \in \widetilde{H}_b$, letting $K \to \infty$ forces $D^-(x; b) = 1$.
     - *Converse lower bound on $1 - D_N$:* Let $I = [a, a + \ell]$ ($0 \le \ell < 1$) be a minimizing closed arc with $W_N = M + N\ell$ and hit set $H_{\mathrm{hit}}$, and assume the small-arc branch $W_N < N/(b + 1)$ (so $\ell < 1/(b + 1)$ and $(b + 1)\ell < 1$). Write $b^i x = a + v_i + k_i$ ($v_i \in [0, \ell]$, $k_i \in \mathbb{Z}$) for $i \in H_{\mathrm{hit}}$. If no good pair $(i, i + 1) \in H_{\mathrm{hit}}^2$ exists, then $M \ge \lfloor N/2 \rfloor$, whence $N \tilde{m}(N) \le N \le 2M + 1 \le 3M + 2$. Otherwise, as in Theorem 1, every good pair shares a single integer $\eta = k_{i+1} - b k_i \in [(b - 1)a - \ell, (b - 1)a + b\ell]$, whose residue class modulo $b - 1$ is either interior or boundary:
       1. *Interior class* ($\eta = h^* + (b - 1)q$, $h^* \in H_b^{\mathrm{int}}$): lifting with $a' = a - q$ gives $b^i x - (k_i + q) = h^*/(b - 1) + \delta_i$ with $|\delta_i| \le b\ell/(b - 1) < b/((b + 1)(b - 1)) < 1/(b - 1)$ on every hit $i \in H_{\mathrm{hit}}$. Because $h^*/(b - 1)$ has clearance $\ge 1/(b - 1)$ from $\pm 1/2$, every hit lies strictly in $(-1/2, 1/2)$, forcing $R_i = k_i + q$ and therefore $\Delta_i = h^*$ on every good pair $(i, i + 1)$. Hence at most $2M + 1 \le 3M + 2$ starts fail $\widetilde{\Delta}_i = h^*$.
       2. *Boundary class* ($\eta = m + (b - 1)q$, $q \in \mathbb{Z}$): lifting around $1/2 = m/(b - 1)$ with $a' = a - q$ gives $b^i x = (k_i + q) + \frac{1}{2} + u_i$ for every hit $i \in H_{\mathrm{hit}}$, where $u_i := a' - \frac{1}{2} + v_i$ satisfies $|u_i| \le b\ell/(b - 1) < b/((b + 1)(b - 1)) \le 3/8 < 1$. For any **three consecutive hits** $i, i + 1, i + 2 \in H_{\mathrm{hit}}$, both pairs $(i, i + 1)$ and $(i + 1, i + 2)$ satisfy $(k_{t+1} + q) - b(k_t + q) = m = (b - 1)/2$, forcing $u_{i+1} = b u_i$ and $u_{i+2} = b^2 u_i$: the three deviations around $1/2$ are $(u, bu, b^2 u)$ for a single real $u := u_i$ with $|b^2 u| = |u_{i+2}| < 1$. If $u > 0$, then $0 < u < bu < b^2 u < 1$, so all three $b^t x$ ($t \in \{i, i + 1, i + 2\}$) stay strictly on the upper side of the rounding discontinuity ($R_t = k_t + q + 1$), forcing two consecutive **equal** boundary increments $\Delta_i = \Delta_{i+1} = m - (b - 1) = -m$. If $u < 0$, then $-1 < b^2 u < bu < u < 0$, so all three stay strictly on the lower side ($R_t = k_t + q$), forcing $\Delta_i = \Delta_{i+1} = +m$. If $u = 0$ (a rational half-point; impossible for irrational $x$), then $b^t x = (k_t + q) + 1/2$ for all three $t$, and the **constant tie-breaking rule** assigns all three to the same side, again forcing $(\Delta_i, \Delta_{i+1}) \in \{(-m, -m), (+m, +m)\}$. Thus every three-hit start satisfies $\widetilde{\Delta}_i = \mathrm{bd}$, so at most $3M + 2$ starts in $[0, N)$ fail the $\mathrm{bd}$-good test.
       In every case of the small-arc branch, $N \tilde{m}(N) \le 3M + 2 \le 3 W_N + 2$, giving for all $N \ge 1$
       $$
       1 - D_N(x; b) \;\ge\; \min\!\left(\frac{1}{b + 1},\; \frac{\tilde{m}(N) - 2/N}{3}\right).
       $$
       Applying prefix stability (Lemma 1.1(4)) to the single sequence $(\widetilde{\Delta}_i)_{i \ge 0}$ and mode set $\widetilde{H}_b$ yields
       $$
       1 - D^-(x; b) \;\ge\; \min\!\left(\frac{1}{b + 1},\; \frac{1}{6},\; \frac{1}{3}\min_{\tau \in \widetilde{H}_b} \limsup_{N \to \infty} \tilde{a}_\tau(N)\right),
       $$
       establishing $D^-(x; b) < 1 \iff \forall \tau \in \widetilde{H}_b,\ \limsup_{N \to \infty} \tilde{a}_\tau(N) > 0$ (and $D^+(x; b) < 1 \iff \forall \tau \in \widetilde{H}_b,\ \liminf_{N \to \infty} \tilde{a}_\tau(N) > 0$). On the period-2 witness $x = (b - 1)/(2(b + 1))$ of Section E1, pooled $K = 2$ gives mismatch share $1$.
     - *Necessity of constant tie-breaking at rational half-points:* An arbitrary switching tie rule defeats pooling: for $b = 3$ and $x = 1/2$, alternating half-down on even $t$ ($R_{2j} = (3^{2j} - 1)/2$) and half-up on odd $t$ ($R_{2j+1} = (3^{2j+1} + 1)/2$) produces $\Delta = (2, -2, 2, -2, \dots)$, so $\tilde{a}_0(N) = \tilde{a}_{\mathrm{bd}}(N) = 1$ for every $N \ge 1$ despite $D_N(1/2; 3) = 1$.
3. **Lookahead (`BA-298`).** Because Theorem 1 uses only $K = 1$ mismatch counts $V_h(N, 1)$, it requires **zero lookahead**. By contrast, `BA-298` remains in force for $K \ge 2$: Section E3 confirms on a base-4 gap-2500 witness that truncating runs at $N \in \{64, 256, 1024\}$ leaves $V_0(N, 1)$ unchanged while inflating $V_0(N, K)$ by exactly $K - 1$ for every $2 \le K \le 8$.

### 1.5 Explicit irrational counterexample showing the limsup criterion fails for $D^+(x; b) < 1$

**Proposition 1.2.** **Paper proof + Finite certificate.** Let $b \ge 2$ be even and put $T_k := (k + 1)!$ ($k \ge 0$). Define $x = \sum_{n=1}^\infty u_n b^{-n}$ with $u_1 = 0$ and, on each block $n \in (T_{k-1}, T_k]$ ($k \ge 1$):

- if $k$ is even (A-block): $u_n = 0$;
- if $k$ is odd (B-block): $u_n = h_B := (b - 2)/2$ when $b \ge 4$, and $u_n = (n - T_{k-1}) \bmod 2$ (alternating $1, 0, 1, 0, \dots$) when $b = 2$.

Then $x$ is irrational, every admissible mode $h \in H_b$ satisfies $\limsup_{N \to \infty} a_h(N) = 1 > 0$ (and hence $D^-(x; b) < 1$), yet $D^+(x; b) = 1$.

*Proof.* Irrationality follows from arbitrarily long A-blocks of zeros punctuated by infinitely many nonzero digits. At A-block ends $N = T_{2m}$, put $g = \lceil \log_b N \rceil$: every index $i \in [T_{2m-1}, T_{2m} - g]$ has $0 \le \{b^i x\} \le b^{-g} \le 1/N$, so the arc $[0, 1/N]$ incurs at most $T_{2m-1} + g$ misses, giving $1 - D_{T_{2m}} \le (T_{2m-1} + g + 1)/T_{2m} \to 0$; hence $D^+(x; b) = 1$. For any $h \ne 0$, during A-blocks every $i \in [T_{2m-1}, T_{2m} - 3]$ has $\Delta_i = 0 \ne h$, so $a_h(T_{2m}) \to 1$. For $h = 0$, during B-blocks every $i \in [T_{2m}, T_{2m+1} - 4]$ satisfies $\Delta_i = h_B \ne 0$ when $b \ge 4$ (since $|\{b^i x\} - h_B/(b - 1)| \le b^{-2} < 1/(2(b - 1))$) and $\Delta_i = \pm 1 \ne 0$ when $b = 2$ (since $\{2^i x\}$ alternates between $[5/8, 11/16]$ and $[5/16, 3/8]$); hence $a_0(T_{2m+1}) \to 1$. $\square$

**Finite certificate (Section D).** Verified for $b = 2, 4, 16$ through $k = 6$ ($N = 5040$): at A-ends $N = 6, 120, 5040$, $1000\,W_N/N$ drops through $(458, 243, 127)$ ($b = 2$), $(248, 204, 125)$ ($b = 4$), $(195, 185, 124)$ ($b = 16$); $\min_h \max_k 1000\,a_h(T_k) = 1000$ ($b = 2$) and $859$ ($b = 4, 16$); `(1.2)`, `(1.2')`, `(1.2'')` hold at all crossover prefixes $N = 2 T_{k-1}$.

### 1.6 Exact averaged lag identity and lag/mode equivalence

For any prefix $(\Delta_0, \dots, \Delta_{N-1})$ with symbol multiplicities $n_c$ and lag disagreements $\operatorname{dis}_r(N) := \#\{0 \le i < N - r : \Delta_i \ne \Delta_{i+r}\}$ ($1 \le r < N$):

**Proposition 1.3 (Lag/mode equivalence).** **Paper proof + Finite certificate.** For every even $b \ge 2$, every $x \in \mathbb{R}$, and every $N \ge 1$ (with the empty-lag convention $\max_{1 \le r < 1} \operatorname{dis}_r(1) := 0$ and empty sum $0$ at $N = 1$),
$$
2 \sum_{r=1}^{N-1} \operatorname{dis}_r(N) = N^2 - \sum_c n_c^2, \qquad
\frac{1}{2}\min\!\bigl(N m(N),\; \lfloor N/2 \rfloor\bigr) \;\le\; \frac{1}{N} \sum_{r=1}^{N-1} \operatorname{dis}_r(N) \;\le\; \max_{1 \le r < N} \operatorname{dis}_r(N) \;\le\; 2 N m(N).
$$
Hence $D^-(x; b) < 1 \iff \limsup_{N \to \infty} N^{-1} \max_{1 \le r < N} \operatorname{dis}_r(N) > 0 \iff \limsup_{N \to \infty} N^{-2} \sum_{r=1}^{N-1} \operatorname{dis}_r(N) > 0$.

*Proof.* Counting unordered disagreeing pairs $\{i < j\}$ by lag $r = j - i$ and by symbol values gives $2 \sum_{r=1}^{N-1} \operatorname{dis}_r(N) = N^2 - \sum_c n_c^2$. For the upper bound, $\Delta_i \ne \Delta_{i+r}$ implies $\Delta_i \ne h$ or $\Delta_{i+r} \ne h$, so $\operatorname{dis}_r(N) \le 2 V_h(N, 1)$ for every $h \in H_b$ and $r$. For the lower bound, let $n_{\max} = \max_c n_c$ be attained at symbol $c^*$; then $2 \sum_r \operatorname{dis}_r(N) = N^2 - \sum_c n_c^2 \ge N(N - n_{\max})$. If $c^* \in H_b$, then $N - n_{\max} = V_{c^*}(N, 1) \ge N m(N)$. If $c^* = \pm b/2 \notin H_b$, Lemma 1.0 forbids adjacent occurrences of $c^*$, so $n_{\max} \le \lceil N/2 \rceil$ and $N - n_{\max} \ge \lfloor N/2 \rfloor$. Dividing by $2N$ gives the averaged lower bound, and $\max_{1 \le r < N} \operatorname{dis}_r(N) \ge \frac{1}{N-1}\sum_r \operatorname{dis}_r(N) \ge \frac{1}{N}\sum_r \operatorname{dis}_r(N)$ completes the chain (at $N = 1$ all terms are $0$). $\square$

**Finite certificate (Section E4).** Verified exhaustively over all 19,530 sequences of length $\le 6$ on $\{-2, -1, 0, 1, 2\}$ ($b = 4$): the identity and upper bound hold unconditionally; the averaged and max lower bounds hold on every sequence avoiding repeated $\pm 2$, and fail on 26 unconstrained sequences (minimal witness `(-2, -2)`).

---

## 2. Literal-Constant Report: $\ln 2$ (`BC-09`, $b = 4$)

### 2.1 Exact signed increments from unmodified Taylor and $\operatorname{atanh}(1/3)$

We use the two unmodified positive series aligned with base $4$:

1. **Unmodified Taylor ($\ln(1 - 1/2)^{-1}$):** $\ln 2 = \sum_{k=1}^\infty 1/(k 2^k)$. At base-4 row $n$, $4^n \ln 2 = H_n^{\mathrm{Tay}} + \tau_n^{\mathrm{Tay}}$, where $H_0^{\mathrm{Tay}} = 0$, $H_n^{\mathrm{Tay}} = 4 H_{n-1}^{\mathrm{Tay}} + \frac{2}{2n - 1} + \frac{1}{2n}$, and $0 < \tau_n^{\mathrm{Tay}} = \sum_{j=1}^\infty 2^{-j}/(2n + j) < 1/(2n + 1)$. *(By contrast, the alternating Mercator series $\sum_{k=1}^\infty (-1)^{k-1}/k$ has error $\asymp 1/M$, requiring $M \asymp 4^n$ terms per row and yielding no polynomial-size row head.)*
2. **Unmodified $\operatorname{atanh}(1/3)$:** $\ln 2 = 2 \sum_{j=0}^\infty 1/((2j + 1) 3^{2j + 1})$, with partial sum $A_m = 2 \sum_{j=0}^{m-1} 1/((2j + 1) 3^{2j + 1})$ satisfying $0 < \ln 2 - A_m < \frac{9}{4(2m + 1) 3^{2m + 1}}$.

**Finite certificate (Sections F1–F6 for $\ln 2$, finite measurements only):**

- **Dual independent certification (rows $0 \dots 8256$):** At precision $G = 16692$, unmodified Taylor (`width = 16693` units of $2^{-G}$) and unmodified $\operatorname{atanh}(1/3)$ (`width = 5267` units of $2^{-G}$) overlap and **each independently certifies** every nearest integer $R_n = \lfloor 4^n \ln 2 + 1/2 \rfloor$ for $0 \le n \le 8256$ ($R_0 = 1$, minimum clearance $\ge 2^{-15}$ to $\mathbb{Z} + 1/2$), yielding identical signed increments $\Delta_0, \dots, \Delta_{8255} \in \{-2, -1, 0, 1, 2\}$. Joint clearance exponents by dyadic row block $[2^{k-1}, 2^k)$: `3, 2, 3, 6, 9, 6, 11, 7, 8, 9, 10, 12, 15, 15`.
- **First 64 increments ($\Delta_0 \dots \Delta_{63}$):**
  `-1 -1 0 1 2 -1 1 -2 0 1 2 0 0 -1 2 0 -1 1 0 2 -1 1 0 -1 2 0 -2 2 -1 -1 -1 0 -1 1 -2 2 0 -2 1 0 -1 -1 1 0 -2 2 -2 0 0 0 1 0 0 -1 1 -1 0 -1 2 -1 -1 -1 0 -1`.
- **Literal Taylor head restoration (rows $\le 1024$):** Exact rational heads $H_n^{\mathrm{Tay}}$ plus certified tail enclosures reproduce every anchor increment. Raw half-up head rounding differs from true nearest rounding at rows `[0, 7, 46]` (5 increments differ); row `[1]` is an exact half-integer head ($H_1^{\mathrm{Tay}} = 5/2$).
- **Simultaneous unrelaxed dual-series rounding (Section F3b):** Computing exact rational $H_n^{\mathrm{Tay}}$ and exact rational $T_n^{\mathrm{atanh}} = 4^n A_{m(n)}$ (reaching $m = 35$ terms at row 48) directly with zero relaxation verifies $0 < T_n^{\mathrm{atanh}} - H_n^{\mathrm{Tay}} < 1/(2n + 1)$, nonempty interval intersection, strict avoidance of $\mathbb{Z} + 1/2$ (minimum clearance $\ge 1/1038$), and exact agreement with anchor $R_n$ at every row $0 \le n \le 48$ ($R_0, \dots, R_{48}$) and anchor $\Delta_n$ for every $0 \le n \le 47$ ($\Delta_0, \dots, \Delta_{47}$; certifying $\Delta_{48}$ requires $R_{49}$ and is covered by Sections F1 and F3, not F3b).
- **Prefix statistics ($N = 256 \dots 8192$, finite measurements only):**

| $N$ | Counts $(-2, -1, 0, 1, 2)$ | $V_{-1}, V_0, V_1$ | $\lfloor 1000\,m(N) \rfloor$ ($h^*$) | $W_N$ enclosure | $\lfloor 1000\,W_N/N \rfloor$ | $\max_r \operatorname{dis}_r$ ($r^*$) | $\min_{r \le 32} \lfloor \frac{1000\,\operatorname{dis}_r}{N - r} \rfloor$ |
|---:|---|---|---:|---|---:|---|---:|
| 256 | 31, 73, 61, 62, 29 | 183, 195, 194 | 714 ($-1$) | [236, 237] | [922, 923] | 208 ($r=1$) | 697 ($r=8$) |
| 512 | 63, 142, 122, 124, 61 | 370, 390, 388 | 722 ($-1$) | [485, 486] | [947, 948] | 420 ($r=1$) | 734 ($r=29$) |
| 1024 | 121, 261, 243, 271, 128 | 763, 781, 753 | 735 ($1$) | [987, 988] | [964, 965] | 834 ($r=1$) | 750 ($r=3$) |
| 2048 | 257, 516, 475, 551, 249 | 1532, 1573, 1497 | 730 ($1$) | [1980, 1981] | [967, 968] | 1686 ($r=1$) | 754 ($r=31$) |
| 4096 | 514, 1040, 970, 1091, 481 | 3056, 3126, 3005 | 733 ($1$) | [3994, 3995] | [975, 976] | 3317 ($r=1$) | 759 ($r=31$) |
| 8192 | 1019, 2052, 2045, 2051, 1025 | 6140, 6147, 6141 | 749 ($-1$) | [8117, 8118] | [990, 991] | 6671 ($r=1$) | 769 ($r=31$) |

At the **six dyadic cuts** $N \in \{256, 512, 1024, 2048, 4096, 8192\}$ (Section F4), all inequalities `(1.1)` ($K \le 12$), `(1.2)`, `(1.2')` (floor $200/1000 = 1/5$), `(1.2'')` ($32 W_{\mathrm{lo}} \ge N$), the exact lag identity, and the lag/mode bounds pass (with brute-vs-convolution lag cross-check at $N = 256$). Across **all prefixes** $1 \le N \le 8192$ (Section F5), the verifier computes $m(N)$ and `argm(N)` (breaking ties to the smallest mode $h \in H_4$), verifies the finite quantifier-swap inequality on all **13 dyadic windows** $[2^{k-1}, 2^k]$ ($1 \le k \le 13$), and records $\min_{N \in [4096, 8192]} \lfloor 1000\,m(N) \rfloor = 733$, 72 argmin switches (every switch between $N$ and $N + 1$ satisfies $\max(m(N), m(N + 1)) \ge 1/2$, matching Lemma 1.1(2); for $\ln 2$, the first switch occurs at $N = 12 \to 13$ and all 72 switches have both endpoints $> 1/2$), longest runs `-1: 7@3289`, `0: 5@1992`, `1: 6@165`, and stream SHA-256 `67c97883e608283314a7cfbd86c0ac572777da19e19fe199f666d4e19274c9dc`. **These are finite measurements only; they establish no asymptotic bound.**

### 2.2 Rates for $\ln 2$ ($b = 4$) from checked inputs (`GF-72`, Marcovecchio, Krisman)

**Proposition 2.1 (Mode-mismatch, lag, and discrepancy rates from uniform radix approximation bounds).** **Lean-supported paper proof.** Fix an even base $b \ge 2$, a real number $X \in \mathbb{R}$, and an exponent $\mu_0 > 1$. Suppose $X$ satisfies the uniform integer-numerator approximation bound: there exist constants $c > 0$ and $i_0 \ge 0$ such that
$$
\left|X - \frac{p}{(b - 1) b^i}\right| \;\ge\; c\, b^{-\mu_0 i} \qquad \text{for all } i \ge i_0 \text{ and all } p \in \mathbb{Z}
$$
(implied by $|X - p/((b - 1)b^i)| > ((b - 1)b^i)^{-\mu_0}$ for all sufficiently large $i$ and all $p \in \mathbb{Z}$, with $c = (b - 1)^{-\mu_0}$; conversely, the displayed uniform-$c$ bound implies the strict denominator-power bound at every larger exponent $\mu_0 + \varepsilon$). Then:
$$
V_h(N, 1; X, b) \;\ge\; \left(\frac{1}{\ln \mu_0} - o(1)\right) \ln N \quad (\forall h \in H_b), \qquad
\max_{1 \le r < N} \operatorname{dis}_r(N; X, b) \;\ge\; \left(\frac{1}{2 \ln \mu_0} - o(1)\right) \ln N,
$$
and
$$
W_N(X; b) \;\ge\; \left(\frac{1}{\ln b \cdot \ln \mu_0} - o(1)\right) (\ln N)^2.
$$
Consequently, if the uniform approximation bound holds for every $\mu_0 > \mu$ with $\mu > 1$, letting $\mu_0 \downarrow \mu$ yields the limiting coefficients $\frac{1}{\ln \mu}$, $\frac{1}{2 \ln \mu}$, and $\frac{1}{\ln b \cdot \ln \mu}$; if it holds for every $\mu_0 > 1$ (exponent $\mu = 1$), letting $\mu_0 \downarrow 1$ yields $V_h(N, 1; X, b) = \omega(\ln N)$, $\max_{1 \le r < N} \operatorname{dis}_r(N; X, b) = \omega(\ln N)$, and $W_N(X; b) = \omega((\ln N)^2)$.

*Proof.* For a run $\Delta_i = \dots = \Delta_{i+K-1} = h \in H_b$ starting at $i \ge i_0$, Theorem 1(1) gives $f_i = b^{-K} f_{i+K}$ with $|f_{i+K}| \le c_b/2$, whence $|X - ((b - 1)R_i + h)/((b - 1)b^i)| = b^{-i}|f_i| \le (c_b/2) b^{-(i+K)}$. Comparing with $c\, b^{-\mu_0 i}$ forces $K \le (\mu_0 - 1)i + O(1)$, so consecutive mismatches $j_r < j_{r+1}$ satisfy $j_{r+1} \le \mu_0 j_r + O(1)$, yielding $V_h(N, 1; X, b) \ge (\frac{1}{\ln \mu_0} - o(1))\ln N$. Proposition 1.3 then gives $\max_{1 \le r < N} \operatorname{dis}_r(N; X, b) \ge \frac{1}{2}\min(N m(N), \lfloor N/2 \rfloor) \ge (\frac{1}{2 \ln \mu_0} - o(1))\ln N$.

For $W_N(X; b)$, we supply the explicit **nonhit-run (`RadixHitWait`) bridge** to [Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L1089-L1094) (`eventually_radix_gap_of_wait`). Put $z := (b - 1)X$. A *displacement nonhit* at time $t \ge 0$ means $\operatorname{dist}_{\mathbb{Z}}(b^t z) < \frac{1}{b + 1}$, i.e. $b^t z = k_t + u_t$ with $k_t \in \mathbb{Z}$ and $|u_t| < \frac{1}{b + 1}$. If $t$ and $t + 1$ are consecutive displacement nonhits, then
$$
|k_{t+1} - b k_t| \;=\; |b u_t - u_{t+1}| \;\le\; b|u_t| + |u_{t+1}| \;<\; \frac{b}{b + 1} + \frac{1}{b + 1} \;=\; 1,
$$
forcing the integer equality $k_{t+1} = b k_t$. By induction, a displacement nonhit run of length $K + 1$ covering $t = i, i + 1, \dots, i + K$ forces $k_{i+K} = b^K k_i$, hence
$$
\left|z - \frac{k_i}{b^i}\right| \;<\; \frac{1}{(b + 1) b^{i + K}},
\qquad\text{equivalently}\qquad
\left|X - \frac{k_i}{(b - 1) b^i}\right| \;<\; \frac{1}{(b^2 - 1) b^{i + K}}
$$
(cf. **Kernel-verified** `exists_radix_approx_of_nonhits` in [Phase60AllRadixDiscrepancy.lean](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L44-L103)). For $i \ge i_0$, the uniform approximation bound $c\, b^{-\mu_0 i} \le |X - k_i/((b - 1)b^i)|$ forces $i + K < \mu_0 i + H$ with $H := \max(0, \lceil \log_b(1/(c(b^2 - 1))) \rceil)$. Thus every $p \ge i_0$ has a displacement hit $t \in [p, \lceil \mu_0 p \rceil + H]$ with $\operatorname{dist}_{\mathbb{Z}}(b^t(b - 1)X) \ge \frac{1}{b + 1}$. For initial positions $0 \le p < i_0$, applying this to $p' = i_0$ yields a hit $t \ge i_0 > p$ with $t \le \mu_0 i_0 + H + 1$. Setting $C := \mu_0 i_0 + H + 1 \ge 0$ establishes **`RadixHitWait b X μ₀ C`** ([Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L856-L858), mirroring `radixHitWait_of_radixApprox` in [Phase60AllRadixDiscrepancy.lean](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L106-L164)). Invoking the **Kernel-verified** theorem `eventually_radix_gap_of_wait` with $\eta = \mu_0 > 1$ yields $W_N(X; b) \ge (\frac{1}{\ln b \cdot \ln \mu_0} - o(1))(\ln N)^2$. Letting $\mu_0$ approach the upper exponent bound from above gives the stated limits. $\square$

Applying Proposition 2.1 to the specific inputs checked for $\ln 2$ (`BC-09`, $b = 4$; certified rational rate floors in Section F7 — newer unreviewed preprints claim sharper exponents for $\ln 2$ and are **not** audited here, so no global-best claim is made):

| Checked Input (Premise & Label) | Conclusion Label | $V_h(N, 1)$ ($\forall h \in \{-1, 0, 1\}$) | $\max_{1 \le r < N} \operatorname{dis}_r(N)$ | $W_N(\ln 2; 4)$ |
|---|---|---|---|---|
| `GF-72` Theorem D3.1 ($\mu_2(\ln 2 - h/3) \le 3.527898$ via $3 \mid L_M$) — **Paper proof** (in-repo) | **Paper proof** ($V_h, \operatorname{dis}_r$); **Lean-supported paper proof** ($W_N$) | $\ge (0.793 - o(1)) \ln N$ | $\ge (0.396 - o(1)) \ln N$ | $\ge (0.572 - o(1)) (\ln N)^2$ |
| Marcovecchio (2009), Theorem 1.1 ($\mu(\ln 2) < 3.574554$) — **External input** (published, refereed) | **Paper proof** / **Lean-supported paper proof** + **External input** | $\ge (0.785 - o(1)) \ln N$ | $\ge (0.392 - o(1)) \ln N$ | $\ge (0.566 - o(1)) (\ln N)^2$ |
| Krisman `LogSmoothBound` ($\mu_* = 1$) — **External input** (unrefereed) | **Conditional** (on Krisman `LogSmoothBound`) | $\omega(\ln N)$ | $\omega(\ln N)$ | $\omega((\ln N)^2)$ |

### 2.3 Ruthless barrier audit (`BA-294`, `BA-298`, per-position barrier) and exact obstruction

1. **Mode-uniform `BA-294` obstruction (all three modes).** In [Phase 63 B2](../phase63/w1-b2-ln2-countermodels-astra.md) §2, any $x$ within $|\Delta| < 3^{-200}/(28 \cdot 201^2)$ of $\ln 2$ admits modified positive-coefficient Taylor and $\operatorname{atanh}(1/3)$ series preserving every reduced scaled head denominator, every numerator mod $D/G_i$ (outside six primes), and both positive tail bounds. For **each** $h \in \{-1, 0, 1\}$, set $d_h := h \bmod 3 \in \{0, 1, 2\}$, $a = \lfloor 4^{200} \ln 2 \rfloor$, and
$$
x_h := \frac{a - 1}{4^{200}} + \sum_{j > 200} \frac{d_h}{4^j} + \sum_{k \ge 15} 4^{-(k^2 + 1)}.
$$
Then $0 < \ln 2 - x_h < 2 \cdot 4^{-200} < 3^{-200}/(28 \cdot 201^2)$ (checked exactly in Section G1), $d_h + 1 \le 3$ produces zero carries, and for every $N \ge 1$:
$$
V_h(N, 1; x_h) \le 200 + 2\lfloor \sqrt{N} \rfloor + 2, \qquad \max_{1 \le r < N} \operatorname{dis}_r(N; x_h) \le 400 + 4\lfloor \sqrt{N} \rfloor + 4, \qquad D^-(x_h; 4) = 1.
$$
Section G1 verifies all three modes through $N = 4096$: $1000\,a_h(4096; x_h)$ is `45, 49, 62` while the other two modes sit at $\ge 976$; $\max_h 1000 \max_r \operatorname{dis}_r/N = 87$; $\max_h 1000\,W_N/N = 87$. **Consequence:** No proof using only `BA-294`'s reduced-denominator data—whether via $V_h(N, 1)$, lag disagreement, or the averaged identity—can rule out ANY single mode $h \in \{-1, 0, 1\}$ from having density $1$.
2. **Why simultaneous unrelaxed Taylor + $\operatorname{atanh}(1/3)$ rounding still leaves $D^-(\ln 2; 4) < 1$ Open.** Retaining both unmodified series before any relaxation **does** reject every fixed substitute $x_h \ne \ln 2$ (rigidity of the origin, B2 §1–2). However, the identity $H_n^{\mathrm{Tay}} + \tau_n^{\mathrm{Tay}} = 4^n A_m + \sigma_{n,m}$ constrains only the real value $\ln 2$ itself, whose head denominator satisfies the clearing-denominator upper bound $D_n^{\mathrm{Tay}} \mid \operatorname{lcm}(1, \dots, 2n) = e^{(2 + o(1))n}$, without providing an arithmetic repulsion of $\{3 H_n^{\mathrm{Tay}}\}$ away from $0 \pmod 1$ across rows. The proved information barrier (`BA-294`) applies to the reduced-denominator / projected-congruence invariants of Phase 63 B2; the full literal average-gap problem for unmodified Taylor + $\operatorname{atanh}(1/3)$ remains **Open**.
3. **Per-position run-cap barrier (Section G2).** Even a per-position run-length cap $\operatorname{run}_h(n) \le \log_2 n + O(1)$ at **every** position $n$—a stronger bound on these particular mode runs than the $o(n)$ cap supplied by `SmoothBound` / `LogSmoothBound` ($\mu_* = 1$)—still fails to force $D^-(x; 4) < 1$. Explicitly, start at $p_0 = 3$, set $p_{j+1} := p_j + \operatorname{bitlen}(p_j)$ ($\operatorname{bitlen}(p) := \lfloor \log_2 p \rfloor + 1$), and for $h \in \{0, 1\}$ place digit $d_h + 1$ at positions $p_j$ and $d_h = h \bmod 3$ elsewhere. By the two-digit increment identity $\Delta_i = u_{i+1} + s_{i+1} - 4 s_i$ ($s_i = \mathbf{1}_{\{u_{i+1} \ge 2\}}$), each isolated perturbation at $p_j$ spoils only $\Delta_{p_j - 1}$ when $h = 0$ and only $\Delta_{p_j - 2}, \Delta_{p_j - 1}$ when $h = 1$, so every maximal run after $p_j$ has length at most $\operatorname{bitlen}(p_j) - 1 < \operatorname{bitlen}(i)$ (and the initial prefix costs $O(1)$). Since gaps lie in $[\frac{1}{2}\log_2 N, \log_2 N + 1]$ on $[\sqrt{N}, N]$ and are $\le \log_2 N + 1$ on $[3, N]$, the number of perturbations through $N$ is $\asymp N/\log_2 N$, giving $a_h(N) \asymp 1/\log_2 N \to 0$. Fixing any $K \ge 1$ in `(1.1)` gives $\limsup_{N \to \infty} W_N/N \le c_4 4^{-K}$, and letting $K \to \infty$ proves $W_N/N \to 0$, i.e. $D^-(x; 4) = D^+(x; 4) = 1$. In Section G2 (**Finite certificate**, finite measurements only), over the tested run starts $1 \le i < 4080$ the maximum **positive** excess $\max(0, \max_i(\operatorname{run}_h(i) - \operatorname{bitlen}(i)))$ is `0` for both $h \in \{0, 1\}$; across the **reported dyadic cuts** $N \in \{256, 512, 1024, 2048, 4096\}$, $\lfloor 1000\,W_N/(\log_2 N)^2 \rfloor$ rises from `859` to `4451` while $W_N/N$ decreases monotonically (`214 -> 196 -> 179 -> 166 -> 156` in thousandths; globally $W_N/N$ is not monotone on the exact infinite witnesses, where $W_3/3 > W_2/2$ in all four base-4 and base-16 cases).
4. **Exact remaining obstruction (Open).** By Theorem 1, $D^-(\ln 2; 4) < 1$ is equivalent to ruling out $a_h(N) \to 0$ separately for each $h \in \{-1, 0, 1\}$, i.e. ruling out weak convergence on the circle **$\mathbb{R}/\mathbb{Z}$** of $\frac{1}{N}\sum_{i < N} \delta_{4^i(\ln 2 - h/3) + \mathbb{Z}}$ to $\delta_{0 + \mathbb{Z}}$. *(Working on $\mathbb{R}/\mathbb{Z}$ rather than with ordinary fractional parts in $[0, 1)$ is essential: concatenating $0^j 3^j$ in base $4$ for $j = 1, 2, \dots$ yields $a_0(N) \to 0$ and weak concentration at $0 + \mathbb{Z}$ on $\mathbb{R}/\mathbb{Z}$, whereas the ordinary fractional parts $\{4^i x\} \in [0, 1)$ split evenly between $0^+$ and $1^-$ with empirical mean tending to $1/2$.)* Overcoming both `BA-294` and the per-position barrier requires a **collective average-gap** lower bound—using the unadjusted literal $\operatorname{atanh}(1/3)$ / Taylor values jointly across a positive fraction of rows—rather than reduced denominators or per-position approximation exponents. **`D^-(ln 2; 4) < 1` remains Open.**

---

## 3. Literal-Constant Report: $\pi$ (`BC-08`, $b = 16$)

### 3.1 Exact signed increments from unmodified BBP and Machin

We use the two unmodified series aligned with base $16$:

1. **Unmodified BBP:** $\pi = \sum_{j=0}^\infty 16^{-j} c_j$ with $c_j = \frac{4}{8j+1} - \frac{2}{8j+4} - \frac{1}{8j+5} - \frac{1}{8j+6}$ (verified equal to the positive combined form $\frac{120 j^2 + 151 j + 47}{(2j+1)(4j+3)(8j+1)(8j+5)}$ for all $j < 1100$, Section F0). At row $n$, $16^n \pi = H_n^{\mathrm{BBP}} + \tau_n^{\mathrm{BBP}}$ with $H_0^{\mathrm{BBP}} = c_0 = 47/15$, $H_n^{\mathrm{BBP}} = 16 H_{n-1}^{\mathrm{BBP}} + c_n$, and $\frac{1}{512(n+1)^2} < \tau_n^{\mathrm{BBP}} < \frac{1}{64(n+1)^2}$.
2. **Unmodified Machin:** $\pi = 16 \arctan(1/5) - 4 \arctan(1/239) = 16 \sum_{k=0}^\infty \frac{(-1)^k}{(2k+1) 5^{2k+1}} - 4 \sum_{k=0}^\infty \frac{(-1)^k}{(2k+1) 239^{2k+1}}$. Taking an even number $k_5$ of $\arctan(1/5)$ terms (lower bound) and an odd number $k_{239}$ of $\arctan(1/239)$ terms (upper bound) yields a strict unadjusted lower companion $T_n^{\mathrm{Machin}} < 16^n \pi$ with Leibniz tail $0 < 16^n \pi - T_n^{\mathrm{Machin}} < 16^n \bigl(\frac{16}{(2k_5+1) 5^{2k_5+1}} + \frac{4}{(2k_{239}+1) 239^{2k_{239}+1}}\bigr)$.

**Finite certificate (Sections F1–F6 for $\pi$, finite measurements only):**

- **Dual independent certification (rows $0 \dots 8256$):** At precision $G = 33208$, unmodified BBP (`width = 33213` units of $2^{-G}$) and unmodified Machin (`width = 245688` units of $2^{-G}$) overlap and **each independently certifies** every nearest integer $R_n = \lfloor 16^n \pi + 1/2 \rfloor$ for $0 \le n \le 8256$ ($R_0 = 3$, minimum clearance $\ge 2^{-13}$ to $\mathbb{Z} + 1/2$), producing identical signed increments $\Delta_0, \dots, \Delta_{8255} \in \{-8, \dots, 8\}$. Joint clearance exponents by dyadic row block $[2^{k-1}, 2^k)$: `2, 3, 2, 5, 6, 5, 7, 7, 12, 9, 11, 13, 13, 13`.
- **First 64 increments ($\Delta_0 \dots \Delta_{63}$):**
  `2 4 4 -1 7 -5 -7 -7 -8 6 -6 3 1 -7 -3 3 1 3 2 -6 -7 -6 3 -2 0 3 7 0 7 3 4 5 -6 4 1 -7 4 -8 2 2 3 -6 -6 -1 3 2 -3 0 1 -8 3 -1 0 -5 -6 -7 -1 -4 5 -2 7 -3 -7 -7`.
- **Literal BBP head restoration (rows $\le 1024$):** Exact rational heads $H_n^{\mathrm{BBP}}$ plus certified tail enclosures reproduce every anchor increment with **zero** head-rounding crossings (`[]`, 0 differing increments) and **zero** exact half-integer heads (`[]`).
- **Simultaneous unrelaxed dual-series rounding (Section F3b):** Exact rational $H_n^{\mathrm{BBP}}$ and exact rational lower Machin $T_n^{\mathrm{Machin}}$ (reaching $k_5 = 34, k_{239} = 11$ at row 32) verify $0 < T_n^{\mathrm{Machin}} - H_n^{\mathrm{BBP}} < 1/(64(n+1)^2)$, nonempty interval intersection, strict avoidance of $\mathbb{Z} + 1/2$ (minimum clearance $\ge 1/46$), and exact agreement with anchor $R_n$ at every row $0 \le n \le 32$ ($R_0, \dots, R_{32}$) and anchor $\Delta_n$ for every $0 \le n \le 31$ ($\Delta_0, \dots, \Delta_{31}$; certifying $\Delta_{32}$ requires $R_{33}$ and is covered by Sections F1 and F3, not F3b).
- **Prefix statistics ($N = 256 \dots 8192$, finite measurements only):**

| $N$ | Boundary counts $(-8, +8)$ | $\min / \max V_h(N, 1)$ over $\lvert h\rvert \le 7$ | $\lfloor 1000\,m(N) \rfloor$ ($h^*$) | $W_N$ enclosure | $\lfloor 1000\,W_N/N \rfloor$ | $\max_r \operatorname{dis}_r$ ($r^*$) | $\min_{r \le 32} \lfloor \frac{1000\,\operatorname{dis}_r}{N - r} \rfloor$ |
|---:|---|---|---:|---|---:|---|---:|
| 256 | 8, 10 | 232 / 245 | 906 ($-7$) | [236, 237] | [922, 923] | 245 ($r=1$) | 912 ($r=28$) |
| 512 | 16, 17 | 467 / 488 | 912 ($-7$) | [483, 484] | [944, 945] | 487 ($r=1$) | 915 ($r=29$) |
| 1024 | 40, 25 | 949 / 983 | 926 ($-6$) | [979, 980] | [956, 957] | 973 ($r=1$) | 919 ($r=21$) |
| 2048 | 63, 51 | 1907 / 1939 | 931 ($0$) | [2012, 2013] | [982, 983] | 1942 ($r=1$) | 922 ($r=28$) |
| 4096 | 131, 107 | 3823 / 3877 | 933 ($-6$) | [4026, 4027] | [983, 984] | 3873 ($r=10$) | 926 ($r=28$) |
| 8192 | 249, 235 | 7660 / 7713 | 935 ($2$) | [8086, 8087] | [987, 988] | 7738 ($r=1$) | 932 ($r=28$) |

At the **six dyadic cuts** $N \in \{256, 512, 1024, 2048, 4096, 8192\}$ (Section F4), all inequalities `(1.1)` ($K \le 12$), `(1.2)`, `(1.2')` (floor $58/1000 = \lfloor 1000/17 \rfloor/1000$), `(1.2'')` ($512 W_{\mathrm{lo}} \ge N$), the exact lag identity, and the lag/mode bounds pass (with brute-vs-convolution lag cross-check at $N = 256$). Across **all prefixes** $1 \le N \le 8192$ (Section F5), the verifier computes $m(N)$ and `argm(N)` (breaking ties to the smallest mode $h \in H_{16}$), verifies the finite quantifier-swap inequality on all **13 dyadic windows** $[2^{k-1}, 2^k]$ ($1 \le k \le 13$), and records $\min_{N \in [4096, 8192]} \lfloor 1000\,m(N) \rfloor = 932$, 118 argmin switches—every switch between $N$ and $N + 1$ satisfies $\max(m(N), m(N + 1)) \ge 1/2$ (at least one endpoint $\ge 1/2$, matching Lemma 1.1(2); explicitly, $\pi$'s first switch moves from $h = 2$ at $N = 2$ with $m(2) = 1/2$ to $h = 4$ at $N = 3$ with $m(3) = 1/3 < 1/2$, from the leading increments $2, 4, 4$ and the smallest-mode tie rule)—longest runs per mode $\le 4$ (`-7: 4@1664`, `-3: 4@7978`; all other modes $\le 3$), and stream SHA-256 `d331508f24787dd5a16d195ec4f9737a6b3d32df73ac7710fd39d207cc312372`. **These are finite measurements only; they establish no asymptotic bound.**

### 3.2 Rates for $\pi$ ($b = 16$) from checked inputs (Zeilberger–Zudilin, Yu)

Applying Proposition 2.1 to the specific inputs checked for $\pi$ (`BC-08`, $b = 16$; certified rational rate floors in Section F7 — newer unreviewed preprints claim sharper exponents for $\pi$ and are **not** audited here, so no global-best claim is made):

| Checked Input (Premise & Label) | Conclusion Label | $V_h(N, 1)$ ($\forall \lvert h\rvert \le 7$) | $\max_{1 \le r < N} \operatorname{dis}_r(N)$ | $W_N(\pi; 16)$ |
|---|---|---|---|---|
| Zeilberger–Zudilin (2020) ($\mu(\pi) \le 7.103206$) — **External input** (published, refereed) | **Paper proof** ($V_h, \operatorname{dis}_r$) / **Lean-supported paper proof** ($W_N$) + **External input** | $\ge (0.510 - o(1)) \ln N$ | $\ge (0.255 - o(1)) \ln N$ | $\ge (0.183 - o(1)) (\ln N)^2$ |
| Yu `SmoothBound π` ($\mu_* = 1$) — **External input** (unrefereed) | **Conditional** (on Yu `SmoothBound π`) | $\omega(\ln N)$ | $\omega(\ln N)$ | $\omega((\ln N)^2)$ |

### 3.3 Ruthless barrier audit (`BA-294`, `BA-298`, per-position barrier) and exact obstruction

1. **Mode-uniform `BA-294` obstruction (all 15 modes).** In [Phase 63 B × D](../phase63/w2-ex-ln2-pi-bd-sol.md) §3, any $x$ within $|\Delta| < 16^{-63}/(1024 \cdot 64^3)$ of $\pi$ admits a modified positive-coefficient BBP series preserving every reduced scaled BBP denominator, every raw numerator mod $16$ (in fact mod $16 E_n/G_n$ outside ten primes), and the positive tail bound $0 < 16^n x - H'_n < 1/(64(n+1)^2)$. For **each** of the 15 admissible modes $h \in \{-7, \dots, 7\}$, put $d_h := h \bmod 15 \in \{0, \dots, 14\}$, $a = \lfloor 16^{80} \pi \rfloor$, and
$$
x_h := \frac{a - 1}{16^{80}} + \sum_{j > 80} \frac{d_h}{16^j} + \sum_{k \ge 9} 16^{-(k^2 + 1)}.
$$
Then $0 < \pi - x_h < 2 \cdot 16^{-80} < 16^{-63}/(1024 \cdot 64^3)$ (checked exactly in Section G1), $d_h + 1 \le 15$ gives zero carries, and $V_h(N, 1; x_h) \le 80 + 2\lfloor \sqrt{N} \rfloor + 2$, $\max_r \operatorname{dis}_r(N; x_h) \le 160 + 4\lfloor \sqrt{N} \rfloor + 4$, $D^-(x_h; 16) = 1$. Section G1 verifies all 15 modes through $N = 2048$: $1000\,a_h(2048; x_h) \in [51, 72]$ while all other 14 modes sit at $\ge 976$; $\max_h 1000 \max_r \operatorname{dis}_r/N = 109$; $\max_h 1000\,W_N/N = 61$. **Consequence:** Neither mode mismatch counting nor lag disagreement nor the averaged identity can prove $D^-(\pi; 16) < 1$ from `BA-294`'s reduced BBP denominator and mod-16 numerator data.
2. **Simultaneous unrelaxed BBP + Machin rounding and the base-16 per-position barrier.** Unadjusted Machin clearance $0 < T_n^{\mathrm{Machin}} - H_n^{\mathrm{BBP}} < 1/(64(n+1)^2)$ rejects all 15 substitutes $x_h \ne \pi$, pinning $x = \pi$ uniquely. The reduced denominator $D_n^{\mathrm{BBP}}$ of $H_n^{\mathrm{BBP}}$ divides the odd coefficient lcm $E_n := \operatorname{lcm}\{2j + 1, 4j + 3, 8j + 1, 8j + 5 : 0 \le j \le n\}$. Notice that every prime $p \equiv 3, 7 \pmod 8$ in $(4n + 3, 8n + 5]$ is omitted from $E_n$: $2j + 1, 4j + 3 \le 4n + 3 < p$, while $8j + 1, 8j + 5 \equiv 1, 5 \pmod 8$ cannot equal $p$ and any odd multiple $\ge 3p > 12n + 9 > 8n + 5$ exceeds the range. By the prime number theorem in arithmetic progressions, primes $\le 4n + 3$ contribute $(4 + o(1))n$ and primes $p \equiv 1, 5 \pmod 8$ in $(4n + 3, 8n + 5]$ contribute $(2 + o(1))n$ (with higher prime powers $O(\sqrt{n}\log n)$), giving $\log D_n^{\mathrm{BBP}} \le \log E_n = (6 + o(1))n$ (not $8n$). As for $\ln 2$, simultaneous unrelaxed rounding pins the real origin without forbidding density-1 proximity of $\{16^n \pi\}$ to $h/15$; the proved information barrier (`BA-294`) applies to the reduced-denominator / projected-congruence invariants of Phase 63 B × D, while the full literal average-gap problem stays **Open**. Moreover, Section G2 extends the per-position run-cap barrier to $b = 16$ ($h \in \{0, 1\}$, $+8$ jumps at gaps $\operatorname{bitlen}(p)$ from $p_0 = 3$ — a stronger run cap on these particular runs than `SmoothBound` supplies): as in §2.3(3), each isolated perturbation spoils two increments ($p_j - 2, p_j - 1$), yielding $\operatorname{run}_h(i) \le \operatorname{bitlen}(i)$ after $p_0$, $a_h(N) \asymp 1/\log_2 N \to 0$, and $W_N/N \to 0$ via `(1.1)`, so $D^-(x; 16) = D^+(x; 16) = 1$. On the tested finite ranges (**Finite certificate**, finite measurements only), over run starts $1 \le i < 2032$ the maximum **positive** excess over $\operatorname{bitlen}(i)$ is `0` for both $h \in \{0, 1\}$, and across the **reported dyadic cuts** $N \in \{256, 512, 1024, 2048\}$, $\lfloor 1000\,W_N/(\log_2 N)^2 \rfloor$ rises from `719` to `2274` while $a_h(N)$ (`300 -> 261 -> 230 -> 206` in thousandths) and $W_N/N$ (`179 -> 162 -> 146 -> 134` in thousandths) both decrease strictly (again, $W_3/3 > W_2/2$ on the exact infinite witnesses).
3. **Exact remaining obstruction (Open).** By Theorem 1, $D^-(\pi; 16) < 1$ is equivalent to ruling out $a_h(N) \to 0$ separately for each of the 15 modes $h \in \{-7, \dots, 7\}$, i.e. ruling out weak convergence on the circle **$\mathbb{R}/\mathbb{Z}$** of $\frac{1}{N}\sum_{i < N} \delta_{16^i(\pi - h/15) + \mathbb{Z}}$ to $\delta_{0 + \mathbb{Z}}$ (again on $\mathbb{R}/\mathbb{Z}$ rather than ordinary fractional parts in $[0, 1)$, cf. §2.3(4)). Closing the gap from $\Omega(\log N)$ (or conditional $\omega(\log N)$) to $\Omega(N)$ requires a collective average-gap bound using unadjusted Machin clearance across a positive fraction of rows. **`D^-(pi; 16) < 1` remains Open.**

---

## 4. Baker Replacement in the External All-Lag Argument (Phase 64 A2)

In [notes/phase64/add2-curve-periods-astra.md](../phase64/add2-curve-periods-astra.md) (§§2–3, lines 21–53), the two-string all-lag repetition theorem for $(\pi, \ln 2)$ and the mixed single-string applications ($\pi + \ln 2$, $\pi \ln 2$) invoked OpenAI's unrefereed `MixedTate.NumericalPeriods.algebraicIndependent_pi_primeLogs` alongside OpenAI's unrefereed `CurvePeriods.integer_subspace`. For every **linear** slope and linear combination, `MixedTate.NumericalPeriods` is rigorously replaced by **Baker's theorem** (**External input**, classical published theorem).

### 4.1 Proof of $\overline{\mathbb{Q}}$-linear independence of $1, \pi, \ln 2$

**External input (Baker's theorem, inhomogeneous form).** A. Baker, *Linear forms in the logarithms of algebraic numbers I–II*, *Mathematika* **13** (1966), 204–216 and **14** (1967), 102–107 (also A. Baker, *Transcendental Number Theory*, Cambridge Univ. Press, 1975, Theorem 2.1; M. Waldschmidt, *Diophantine Approximation on Linear Algebraic Groups*, Grundlehren **326**, Springer, 2000, **Theorem 1.6**, p. 3, cross-referenced from §11.1, p. 377): if $\lambda_1, \dots, \lambda_m \in \mathbb{C}$ satisfy $e^{\lambda_k} \in \overline{\mathbb{Q}}^\times$ and are $\mathbb{Q}$-linearly independent, then $1, \lambda_1, \dots, \lambda_m$ are $\overline{\mathbb{Q}}$-linearly independent.

**Proposition 4.1.** **Paper proof + External input (Baker).** The numbers $1, \pi, \ln 2$ are $\overline{\mathbb{Q}}$-linearly independent. Consequently, for every $(\alpha_1, \alpha_2) \in \overline{\mathbb{Q}}^2 \setminus \{(0, 0)\}$ and every $\alpha_0 \in \overline{\mathbb{Q}}$, the number $\alpha_0 + \alpha_1 \pi + \alpha_2 \ln 2$ is **transcendental** (in particular irrational).

*Proof.* Set $\lambda_1 := i\pi$ and $\lambda_2 := \ln 2$. Then $e^{\lambda_1} = -1 \in \overline{\mathbb{Q}}^\times$ and $e^{\lambda_2} = 2 \in \overline{\mathbb{Q}}^\times$, so both are logarithms of nonzero algebraic numbers. Suppose $q_1 \lambda_1 + q_2 \lambda_2 = 0$ with $q_1, q_2 \in \mathbb{Q}$. Separating real and imaginary parts yields $q_2 \ln 2 = 0$ and $q_1 \pi = 0$ (the $2 \times 2$ real matrix $\bigl(\begin{smallmatrix} 0 & \ln 2 \\ \pi & 0 \end{smallmatrix}\bigr)$ has determinant $-\pi \ln 2 < 0$). Since $\pi > 0$ and $\ln 2 > 0$, we obtain $q_1 = q_2 = 0$, so $i\pi$ and $\ln 2$ are $\mathbb{Q}$-linearly independent. By Baker's theorem (Waldschmidt 2000, Theorem 1.6), $1, i\pi, \ln 2$ are $\overline{\mathbb{Q}}$-linearly independent. Now suppose $\alpha_0 + \alpha_1 \pi + \alpha_2 \ln 2 = 0$ with $\alpha_0, \alpha_1, \alpha_2 \in \overline{\mathbb{Q}}$. Writing this as $\alpha_0 + (-i \alpha_1)(i\pi) + \alpha_2 \ln 2 = 0$ and noting $-i \in \overline{\mathbb{Q}}^\times$, we get $\alpha_0 = 0$, $-i\alpha_1 = 0 \implies \alpha_1 = 0$, and $\alpha_2 = 0$. Finally, if $\alpha_0 + \alpha_1 \pi + \alpha_2 \ln 2 = \gamma \in \overline{\mathbb{Q}}$ with $(\alpha_1, \alpha_2) \ne (0, 0)$, then $(\alpha_0 - \gamma) + \alpha_1 \pi + \alpha_2 \ln 2 = 0$, contradiction. $\square$

### 4.2 Exact verification of every A2 linear-slope slot and surgical dependency split

In [add2-curve-periods-astra.md](../phase64/add2-curve-periods-astra.md) §2 (line 46), the two-string argument for $(x, y) \in \{(\pi, \ln 2), (\ln 2, \pi)\}$ at integer base $b \ge 2$ uses:

1. **Finite-pair exclusion:** $b^i(b^h x - y) = P \in \mathbb{Z}$ ($i \ge 0, h \ge 0$) $\Longrightarrow b^h x - y = P/b^i \in b^{-i}\mathbb{Z} \subset \mathbb{Q}$ (one-way implication: the converse fails for general rational slopes—for example, with $b = 2$ and slope $1/3 \in \mathbb{Q}$, $2^i / 3 \notin \mathbb{Z}$ for every $i \ge 0$). Since Proposition 4.1 proves $b^h x - y \notin \mathbb{Q}$ for both orders and all $h \ge 0$ (including tied starts $h = 0$: $\pi - \ln 2 \notin \mathbb{Q}$ and $\ln 2 - \pi \notin \mathbb{Q}$), every fixed pair $(i, j)$ is excluded.
2. **Unbounded lag ($h = j - i \to \infty$):** limiting relation $A + D x = 0$ needs only $x \notin \mathbb{Q}$ (classical: Lambert 1761 for $\pi$, Lindemann 1882 for $\ln 2$).
3. **Bounded lag (fixed $h \ge 0$, including $h = 0$):** limiting slope $P/b^i \to b^h x - y$ needs $b^h x - y \notin \mathbb{Q}$. Both $(b^h, -1)$ (order $(\pi, \ln 2)$) and $(-1, b^h)$ (order $(\ln 2, \pi)$) lie in $\mathbb{Q}^2 \setminus \{(0, 0)\}$ for every $h \ge 0$, so Proposition 4.1 proves every slope transcendental (hence irrational), regardless of sign changes (e.g. $2^0 \ln 2 - \pi < 0 < 2^3 \ln 2 - \pi$).
4. **Mixed linear single-string constant $\pi + \ln 2$:** $(\alpha_1, \alpha_2) = (1, 1) \ne (0, 0)$, so $\pi + \ln 2$ is transcendental (hence irrational) by Proposition 4.1.

*(Finite consistency check, Section H: verifies all 72 slope vectors across $b \in \{2, 4, 10, 16\} \times \{(\pi, \ln 2), (\ln 2, \pi)\} \times \{h = 0 \dots 8\}$, sign flip of $2^h \ln 2 - \pi$, $\pi + \ln 2 \in (3.83, 3.84)$, $-\pi \ln 2 < 0$, and 16,640 pairs $a_1 \pi + a_2 \ln 2 \notin \mathbb{Z}$ for $0 < \max(|a_1|, |a_2|) \le 64$.)*

| Claim in [add2-curve-periods-astra.md](../phase64/add2-curve-periods-astra.md) | Discharged by Baker (classical published **External input**)? | Remaining unrefereed dependency | Status |
|---|---|---|---|
| $b^h \pi - \ln 2 \notin \mathbb{Q}$ and $b^h \ln 2 - \pi \notin \mathbb{Q}$ for all $h \ge 0$ (both orders, incl. $h = 0$) | **Yes** (Proposition 4.1) | None | **Paper proof** + **External input** (Baker) |
| $\pi + \ln 2$ transcendental (hence irrational) | **Yes** (Proposition 4.1) | None | **Paper proof** + **External input** (Baker) |
| Two-string common block $L_{\mathrm{common}}(N) = o(N)$ for $(\pi, \ln 2)$ (all lags $h \ge 0$) | Linear slopes only (**Yes**); Subspace step (**No**) | `CurvePeriods.integer_subspace` (`C`) | **Conditional** on `C` (unrefereed `MixedTate` eliminated!) |
| Single-string all-lag / `SmoothBound` / $(\log N)^2$ discrepancy for $\pi + \ln 2$ | Irrationality (**Yes**); Subspace step (**No**) | `CurvePeriods.integer_subspace` (`C`) | **Conditional** on `C` (unrefereed `MixedTate` eliminated!) |
| Algebraic independence of $\pi$ and $\ln 2$ over $\mathbb{Q}$ or $\overline{\mathbb{Q}}$ | **No** (Baker gives only linear independence over $\overline{\mathbb{Q}}$) | `MixedTate.NumericalPeriods` (classically **Open**, Schanuel) | **Open** classically / **External input** (unrefereed) |
| Irrationality/transcendence and all-lag bounds for the **product** $\pi \ln 2$ | **No** ($\pi \ln 2$ is quadratic, outside Baker's theorem / Waldschmidt Theorem 1.6) | `MixedTate.NumericalPeriods` + `CurvePeriods.integer_subspace` | Irrationality classically **Open**; A2 claim **Conditional** on both unrefereed inputs |

---

## 5. Lean 4 Blueprint for `NormalityChecker` (Wave III Target)

*(Proposal with unfilled theorem bodies; no new Lean kernel verification is claimed here.)* Because Theorem 1 eliminates `runLength`, $V_h(N, K)$ for $K \ge 2$, and the group-shift Finset partition, formalizing the mode-by-mode $D^- < 1$ equivalence (and its $D^+$ dual) directly on top of [BinaryDiscrepancy.lean](../../NormalityChecker/BinaryDiscrepancy.lean), [ConvergenceDynamics.lean](../../NormalityChecker/ConvergenceDynamics.lean), and [Phase63DoublingWindowDiscrepancy.lean](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean) splits cleanly into two stages:

- **Stage 1 (explicit declarations below, ~280–400 lines):** restricts to **even $b \ge 2$ and half-up rounding ($\beta = 1/2$)**, providing the direct floor-prefix bridge `roundInt_eq_intPrefix_add_floor_shift` to `ConvergenceDynamics.intPrefix`, `admissibleModes_nonempty`, the finite bounds `(1.1)`, `(1.2)`, `(1.2')`, `(1.2'')`, and both asymptotic equivalences.
- **Stage 2 (full paper scope: arbitrary tie-breaking and shifted odd bases):** generalizes the Stage 1 statements by parameterizing over an admissible rounded-head sequence `R : ℕ → ℤ` satisfying the closed error-interval predicate `IsRoundedHeads b β x R := ∀ i, -β ≤ (b : ℝ) ^ i * x - (R i : ℝ) ∧ (b : ℝ) ^ i * x - (R i : ℝ) ≤ 1 - β` (with `roundInt b β x` as the canonical half-up instance) together with a finite admissible mode set `H : Finset ℤ` that is nonempty, forms a complete residue system modulo `b - 1`, and satisfies clearance `≥ 1 / (2 * (b - 1))` from both endpoints of $[-\beta, 1 - \beta]$. Instantiating Stage 2 at even `b ≥ 2, β = 1/2` recovers arbitrary tie-breaking, and instantiating at odd `b ≥ 3, β = b / (2 * (b - 1))` with `H_b^(β) = {-(b-1)/2, ..., (b-3)/2}` yields the shifted odd-base theorem verbatim. (The odd-base pooled $K = 2$ criterion at $\beta = 1/2$ can be added on top by applying the same `one_step_no_leader_jump` / `limsup_min_share_ge` lemmas to the single good-start sequence $(\widetilde{\Delta}_i)$ of §1.4(2)(ii).)

Proposed Stage 1 module: `NormalityChecker/Phase65ModeDiscrepancyCriterion.lean`, importing `NormalityChecker.Phase63DoublingWindowDiscrepancy` and `NormalityChecker.ConvergenceDynamics`.

```lean
namespace NormalityChecker.Phase65ModeDiscrepancyCriterion

open Finset Filter
open NormalityChecker.Phase63DoublingWindowDiscrepancy

/-- Stage 1 (even `b`, half-up): nearest-integer prefix with offset `β` (`β = 1/2`). -/
noncomputable def roundInt (b : ℕ) (β x : ℝ) (i : ℕ) : ℤ :=
  ⌊(b : ℝ) ^ i * x + β⌋

/-- Floor-prefix bridge linking `roundInt` to the unrounded `ConvergenceDynamics.intPrefix`. -/
theorem roundInt_eq_intPrefix_add_floor_shift (b : ℕ) (β x : ℝ) (i : ℕ) :
    roundInt b β x i = ConvergenceDynamics.intPrefix b x i + ⌊shift b x i + β⌋

/-- Signed base-`b` nearest-integer increment `Δ_i = R_{i+1} - b R_i`. -/
noncomputable def roundInc (b : ℕ) (β x : ℝ) (i : ℕ) : ℤ :=
  roundInt b β x (i + 1) - (b : ℤ) * roundInt b β x i

/-- Admissible modes `|h| ≤ (b - 2)/2` for even `b ≥ 2`. -/
def admissibleModes (b : ℕ) : Finset ℤ :=
  Finset.Icc (-(((b : ℤ) - 2) / 2)) (((b : ℤ) - 2) / 2)

/-- Nonemptiness of `admissibleModes b` (witnessed by `0 ∈ admissibleModes b`). -/
theorem admissibleModes_nonempty {b : ℕ} (hb : 2 ≤ b) (heven : Even b) :
    (admissibleModes b).Nonempty

/-- `K = 1` mismatch count `V_h(N, 1)` (zero lookahead) and share `a_h(N)`. -/
noncomputable def modeMismatchCount (b : ℕ) (β x : ℝ) (h : ℤ) (N : ℕ) : ℕ :=
  ((Finset.range N).filter (fun i => roundInc b β x i ≠ h)).card

noncomputable def modeMismatchShare (b : ℕ) (β x : ℝ) (h : ℤ) (N : ℕ) : ℝ :=
  (modeMismatchCount b β x h N : ℝ) / (N : ℝ)

noncomputable def minModeMismatchShare (b : ℕ) (hb : 2 ≤ b) (heven : Even b)
    (x : ℝ) (N : ℕ) : ℝ :=
  (admissibleModes b).inf' (admissibleModes_nonempty hb heven)
    (fun h => modeMismatchShare b (1 / 2) x h N)

/-- Lemma 1.1(2): sharp one-step jump threshold `1/2` for any sequence `seq : ℕ → ℤ`. -/
theorem one_step_no_leader_jump (seq : ℕ → ℤ) {h₁ h₂ : ℤ} {N : ℕ} (hN : 1 ≤ N)
    (h1 : ((((Finset.range N).filter (fun i => seq i ≠ h₁)).card : ℝ) / N) < 1 / 2)
    (h2 : ((((Finset.range (N + 1)).filter (fun i => seq i ≠ h₂)).card : ℝ) / (N + 1)) < 1 / 2) :
    h₁ = h₂

/-- Lemma 1.1(4): sharp asymptotic quantifier swap for any finite mode set `H`. -/
theorem limsup_min_share_ge (seq : ℕ → ℤ) (H : Finset ℤ) (hH : H.Nonempty) :
    min (1 / 2 : ℝ) (H.inf' hH (fun h => limsup (fun N =>
      (((Finset.range N).filter (fun i => seq i ≠ h)).card : ℝ) / N) atTop))
      ≤ limsup (fun N => H.inf' hH (fun h =>
      (((Finset.range N).filter (fun i => seq i ≠ h)).card : ℝ) / N)) atTop

/-- Theorem 1(1): `(1.1)` via direct `biUnion` union bound + `windowDeficit_le_closedArcCost`. -/
theorem one_sub_radixDiscrepancy_le_modeMismatch {b N K : ℕ} (hb : 2 ≤ b) (heven : Even b)
    (hN : 1 ≤ N) (hK : 1 ≤ K) (x : ℝ) {h : ℤ} (hh : h ∈ admissibleModes b) :
    1 - radixDiscrepancy b x N ≤
      (K : ℝ) * modeMismatchShare b (1 / 2) x h N + ((K : ℝ) - 1) / N +
        ((2 * (b : ℝ) - 3) / ((b : ℝ) - 1)) * ((b : ℝ) ^ K)⁻¹

/-- Theorem 1(2): `(1.2)` via `exists_minimizingClosedArc` and good pairs. -/
theorem one_sub_radixDiscrepancy_ge_goodPairs {b N : ℕ} (hb : 2 ≤ b) (heven : Even b)
    (hN : 1 ≤ N) (x : ℝ) :
    min (1 / (2 * (b : ℝ)))
      ((minModeMismatchShare b hb heven x N - 1 / (N : ℝ)) / 2)
      ≤ 1 - radixDiscrepancy b x N

/-- Theorem 1(3)–(4): `(1.2')` (three-hit edges, sharp cutoff `1/(b+1)`) and `(1.2'')` (per-hit). -/
theorem one_sub_radixDiscrepancy_ge_threeHits {b N : ℕ} (hb : 2 ≤ b) (heven : Even b)
    (hN : 1 ≤ N) (x : ℝ) :
    min (1 / ((b : ℝ) + 1))
      ((minModeMismatchShare b hb heven x N - 2 / (N : ℝ)) / 2)
      ≤ 1 - radixDiscrepancy b x N

theorem one_sub_radixDiscrepancy_ge_perHit {b N : ℕ} (hb : 2 ≤ b) (heven : Even b)
    (hN : 2 ≤ N) (x : ℝ) :
    min (1 / (2 * (b : ℝ) ^ 2)) (minModeMismatchShare b hb heven x N)
      ≤ 1 - radixDiscrepancy b x N

/-- Main equivalence (Stage 1: even `b`, half-up): mode-by-mode `D⁻(x; b) < 1` criterion. -/
theorem liminf_radixDiscrepancy_lt_one_iff_mode_limsup_pos
    {b : ℕ} (hb : 2 ≤ b) (heven : Even b) (x : ℝ) :
    liminf (radixDiscrepancy b x) atTop < 1 ↔
      ∀ h ∈ admissibleModes b, 0 < limsup (modeMismatchShare b (1 / 2) x h) atTop

/-- Exact `D⁺` dual (Stage 1: even `b`, half-up): `D⁺(x; b) < 1` iff every mode has positive `liminf`. -/
theorem limsup_radixDiscrepancy_lt_one_iff_mode_liminf_pos
    {b : ℕ} (hb : 2 ≤ b) (heven : Even b) (x : ℝ) :
    limsup (radixDiscrepancy b x) atTop < 1 ↔
      ∀ h ∈ admissibleModes b, 0 < liminf (modeMismatchShare b (1 / 2) x h) atTop

end NormalityChecker.Phase65ModeDiscrepancyCriterion
```

**Stage 1 formalization path:** Prove `roundInt_eq_intPrefix_add_floor_shift` and `admissibleModes_nonempty` (~15 lines combined, deriving the signed two-head correction via `ConvergenceDynamics.wordAt_eq_prefix_sub`), `one_step_no_leader_jump` (~10 lines of `omega`), `limsup_min_share_ge` (~50 lines via `Filter.limsup`), `one_sub_radixDiscrepancy_le_modeMismatch` (~80 lines calling `windowDeficit_le_closedArcCost` and `windowDeficit_zero_start`), and `one_sub_radixDiscrepancy_ge_goodPairs` (~90 lines calling `exists_minimizingClosedArc` and `windowDeficit_zero_start`). Those lemmas already prove both Stage 1 equivalences; adding `threeHits` and `perHit` (~80 lines) upgrades the constants to the sharp $1/(b + 1)$ and factor-$1$ bounds, and lifting to Stage 2 replaces `roundInt b (1 / 2) x` with any `R` satisfying `IsRoundedHeads b β x R` and `admissibleModes b` with the parameterized admissible mode set `H`.

---

## 6. Verification Receipt

**Exact verifier:** [scripts/phase65_w1_lp_ln2_pi_opus.py](../../scripts/phase65_w1_lp_ln2_pi_opus.py). Pure integer and `fractions.Fraction` arithmetic; 5-module standard-library allowlist (`ast`, `hashlib`, `sys`, `fractions`, `collections`); explicit `require()` checks active under `-O`; pure-LF UTF-8 output via `sys.stdout.buffer.write`.

**Independent AST and byte audit (Windows x64, CPython 3.13.13):**

- `0` `ast.Div`, `0` augmented `Div`, `0` `ast.Assert`, `0` float/complex constants, `0` forbidden names/attributes (`float`, `complex`, `eval`, `exec`, `compile`, `__import__`).
- Self-audit rejects 18/18 negative fixtures, accepts 2/2 positive fixtures, and exercises the active `require(False)` failure path in both `-I -B` and `-I -B -O`.
- Both deliverables (`scripts/phase65_w1_lp_ln2_pi_opus.py` and `notes/phase65/w1-lp-ln2-pi-neon.md`) are pure LF (`0` CR bytes, no UTF-8 BOM).

**Dual-mode local commands (run from repository root):**

```sh
python -I -B scripts/phase65_w1_lp_ln2_pi_opus.py
python -I -B -O scripts/phase65_w1_lp_ln2_pi_opus.py
```

| Artifact / Run | Exit | Bytes | CR Bytes | Stderr | SHA-256 |
|---|---:|---:|---:|---:|---|
| `scripts/phase65_w1_lp_ln2_pi_opus.py` | — | 60,109 | 0 | — | `c829d6d0b3d30983852aaa25f84d156eb6422664c41f59a91c523b15ba6857ae` |
| Run 1 (`python -I -B`, CPython 3.13.13) | 0 | 14,590 | 0 | 0 B | `7023396dc08fbc86fb1e63c1f0803d77bf83baf0bcacc60a14a09b7a64a4d381` |
| Run 2 (`python -I -B -O`, CPython 3.13.13) | 0 | 14,590 | 0 | 0 B | `7023396dc08fbc86fb1e63c1f0803d77bf83baf0bcacc60a14a09b7a64a4d381` |
| Internal summary digest (lines 1–46) | — | — | — | — | `88e9a6f3bacf698670892adc36987898f9d0d098ba8c427b9bbfb65d3e65f2b7` |
| `ln2` increment stream ($\Delta_0 \dots \Delta_{8191}$) | — | — | — | — | `67c97883e608283314a7cfbd86c0ac572777da19e19fe199f666d4e19274c9dc` |
| `pi` increment stream ($\Delta_0 \dots \Delta_{8191}$) | — | — | — | — | `d331508f24787dd5a16d195ec4f9737a6b3d32df73ac7710fd39d207cc312372` |

Both runs exited `0` with empty stderr and byte-identical pure-LF stdout (~15 s per run). Exact check totals include 19,828 prefix-stability states, 23,600 integer jump-formula checks, 99,548 quantifier-swap windows, 498,936 `(1.1)`/run-arc/union instances across 2,996 exact orbits, 53,500 `(1.2)`/`(1.2')`/`(1.2'')` instances, 14,870 minimizing-arc mechanisms (6,358 per-hit, 11,364 good-pair, 510 three-hit), 19,530 exhaustive base-4 lag-identity sequences, 8,257 dual-certified rows each for $\ln 2$ and $\pi$ (with F4 checked at the 6 dyadic cuts $N \in \{256, 512, 1024, 2048, 4096, 8192\}$, F5 across all prefixes $1 \le N \le 8192$ and 13 dyadic windows, and F3b certifying $R_0 \dots R_{48}, \Delta_0 \dots \Delta_{47}$ for $\ln 2$ and $R_0 \dots R_{32}, \Delta_0 \dots \Delta_{31}$ for $\pi$), 18 mode-uniform `BA-294` substitutes, 4 per-position barrier witnesses, 72 Baker slope vectors, and 16,640 finite linear-form consistency pairs. The verifier script is kept byte-identical to preserve its audited SHA-256 above (note its H2 display string still mentions the unedited label `Theorem 11.1`, whereas §4 cites Waldschmidt 2000, Theorem 1.6). **Cross-provider AI review is internal review and is not independent human peer review.**

---

## 7. Repair Ledger (`W1-LP-Repair-Neon`)

Every finding from [r1-lp-ln2-pi-review-sol.md](r1-lp-ln2-pi-review-sol.md) (`R1-01`–`R1-11`: 3 Major, 6 Minor, 2 Nit) is closed in this note while keeping [scripts/phase65_w1_lp_ln2_pi_opus.py](../../scripts/phase65_w1_lp_ln2_pi_opus.py) byte-identical (`c829d6d0b3d30983852aaa25f84d156eb6422664c41f59a91c523b15ba6857ae`, stdout `7023396dc08fbc86fb1e63c1f0803d77bf83baf0bcacc60a14a09b7a64a4d381`). **Cross-provider AI review is internal review and is not independent human peer review.**

| Finding | Severity | Exact Line Locators in This File | Resolution Summary |
|---|---|---|---|
| `R1-01` | Major | `L13`, `L172–L198` | Supplied complete odd-base pooled $K = 2$ forward and converse proof under $\beta = 1/2$ and a constant tie-breaking rule (vacuous for irrational $x$): interior-class good pairs force $h^*$; boundary-class lift around $1/2$ gives three-hit deviations $(u, bu, b^2 u)$ with $|u_t| < 1$, forcing same-sign equal boundary increments $(\pm m, \pm m)$ for $u \ne 0$ and by constant tie-breaking for $u = 0$ (explicitly illustrating the $b = 3, x = 1/2$ alternating-tie counterexample $2, -2, 2, -2, \dots$); proved the $3M + 2$ small-arc failure bound, encoded interior + pooled good starts into one label sequence $(\widetilde{\Delta}_i)$ with auxiliary $\bot$ for prefix stability, and noted that pooled $K = 2$ requires $\Delta_N$ for the final start. |
| `R1-02` | Major | `L262–L289` | Stated Proposition 2.1 with explicit $\mu_0 > 1$ and the uniform integer-numerator approximation bound $|X - p/((b - 1)b^i)| \ge c\, b^{-\mu_0 i}$, and supplied the explicit nonhit-run (`RadixHitWait`) bridge ($z = (b - 1)X$, consecutive nonhits forcing $k_{t+1} = b k_t$, initial-position constant $C = \mu_0 i_0 + H + 1$) to `eventually_radix_gap_of_wait` (citing `exists_radix_approx_of_nonhits` and `RadixHitWait`), letting $\mu_0$ approach the upper exponent bound from above. |
| `R1-03` | Major | `L15–L16`, `L246`, `L258`, `L331`, `L343`, `L531` | Reported exact loop coverage: F4 runs at the 6 dyadic cuts $N \in \{256, 512, 1024, 2048, 4096, 8192\}$; F5 computes $m(N)$ across all prefixes $1 \le N \le 8192$ and checks 13 dyadic windows; F3b certifies $R_0 \dots R_{48}, \Delta_0 \dots \Delta_{47}$ for $\ln 2$ and $R_0 \dots R_{32}, \Delta_0 \dots \Delta_{31}$ for $\pi$. Fixed the switch statistic to $\max(m(N), m(N + 1)) \ge 1/2$, explicitly noting $\pi$'s first switch from $h = 2$ at $N = 2$ ($m = 1/2$) to $h = 4$ at $N = 3$ ($m = 1/3$). |
| `R1-04` | Minor | `L310`, `L361` | Deleted the unsupported exponential lower bound on permitted Taylor residue classes (keeping only $D_n^{\mathrm{Tay}} \mid \operatorname{lcm}(1, \dots, 2n) = e^{(2 + o(1))n}$); corrected BBP odd clearing denominator growth to $\log D_n^{\mathrm{BBP}} \le \log E_n = (6 + o(1))n$ via omission of primes $p \equiv 3, 7 \pmod 8$ in $(4n + 3, 8n + 5]$; clarified that `BA-294` covers the Phase 63 projected invariants while the full literal average-gap problem stays Open. |
| `R1-05` | Minor | `L312`, `L362` | Specified weak convergence on the circle $\mathbb{R}/\mathbb{Z}$ (rather than ordinary fractional parts in $[0, 1)$), with the explicit base-4 $0^j 3^j$ illustration showing why the circle topology is necessary. |
| `R1-06` | Minor | `L311`, `L361` | Qualified G2 monotonicity strictly to the reported dyadic cuts (noting $W_3/3 > W_2/2$ on the exact infinite witnesses), proved $a_h(N) \asymp 1/\log_2 N \to 0$ and $W_N/N \to 0$ separately from the sparse construction via `(1.1)`, clarified maximum positive excess over $\operatorname{bitlen}(i)$ at tested run starts, and qualified the `SmoothBound` comparison as stronger on these particular runs. |
| `R1-07` | Minor | `L382` | Replaced the false biconditional with the one-way implication $b^i(b^h x - y) = P \in \mathbb{Z} \implies b^h x - y = P/b^i \in b^{-i}\mathbb{Z} \subset \mathbb{Q}$, noting that $b = 2$ with rational slope $1/3$ refutes the converse. |
| `R1-08` | Minor | `L15–L16`, `L260`, `L291–L297`, `L345`, `L347–L352` | Retitled both rate sections by the specific inputs checked and acknowledged unaudited newer preprints; separated premise and conclusion evidence labels, marking Yu and Krisman premises as **External input** (unrefereed) and all three resulting $\omega$-rates as **Conditional**, distinct from in-repo `GF-72` and published Marcovecchio / Zeilberger–Zudilin deductions. |
| `R1-09` | Minor | `L18`, `L400–L501` | Explicitly scoped displayed declarations as Stage 1 (even $b$, half-up rounding, unfilled theorem bodies, no new Lean verification claimed), added `roundInt_eq_intPrefix_add_floor_shift` (`L420–L421`) and `admissibleModes_nonempty` (`L432–L433`), and explained Stage 2 parameterization by admissible heads `IsRoundedHeads` and error interval $[-\beta, 1 - \beta]$ covering arbitrary ties and shifted odd bases. |
| `R1-10` | Nit | `L14`, `L218` | Added the empty-lag convention $\max_{1 \le r < 1} \operatorname{dis}_r(1) := 0$ (and empty sum $0$) explicitly into the statement of Proposition 1.3. |
| `R1-11` | Nit | `L17`, `L372`, `L376`, `L396`, `L531` | Updated the Waldschmidt citation to Waldschmidt (2000), Theorem 1.6 (p. 3, cross-referenced from §11.1, p. 377) throughout the note. |
