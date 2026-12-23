# Phase 82 · Package C · Stronger concentration for block-permutation partitions

*Wave 1 builder note, Package C (`notes/phase82/Costs/`), repaired in Wave 3 against [`reviews/phase82/C-review.md`](../../../reviews/phase82/C-review.md) on base commit `84a089fbf043feb2388976ac2b8f3c14a70bd2b2` (tree `7bb53185db79dffc1166efbb9b4ca5b946d13470`; Wave 1 base `464dd94ba8af0211262d246bb9f5babe14c28a72`). Proves the linear partition concentration transfer under the slower-width schedule $(\mathrm{S}')$ of [LS-28 §5](../../phase81/Selector/README.md#5-a-stronger-concentration-bound-for-slower-widths) for the exact [LS-29](../../phase81/Partitions/README.md) block-permutation law, **with zero premise from Package B**. Cross-model review is not independent human peer review. Finite computations verify finite instances only and establish no asymptotic limit, almost-sure event or normality claim. No benchmark status changes. Nothing here bears on the normality of $\ln 2$ (the all-ones diagonal remains excluded), and the original all-thin $\log^* X$ partition target $\mathcal{T}$ remains **Open**.*

[Dispatch](../../../docs/phase82-dispatch.md#c--stronger-concentration-for-partitions) · [B and C packet](../../../docs/phase82-nonlinear.md#c--transfer-the-improved-concentration-bound) · [C-review](../../../reviews/phase82/C-review.md) · [LS-28 Selector](../../phase81/Selector/README.md) · [LS-29 Partitions](../../phase81/Partitions/README.md) · [Phase 80 Costs](../../phase80/Costs/README.md) · [Checker](checker.py) · [Inputs](inputs.json) · [Expected output](expected_output.txt)

---

## 0. Summary of claims and evidence

Let $\mathcal{O} = \{1, 3, 5, \dots\}$, $a_m = 2/(m 3^m)$, $U(D) = \sum_{m \in D} a_m$, $d_D(X) = \#(D \cap [1, X])$ for real $X \ge 1$, $\ell = \ln 2 = U(\mathcal{O})$, and $e(t) = \exp(2\pi i t)$. Fix a nonempty compact background $C \subset \mathbb{R}$ of upper box dimension zero, put $C_0 = C \cup \{0\}$, and let $H_r = \ln N_{\mathrm{net}}(C_0, 3^{-4N})$ at $N = 3^r$. Under the [LS-29 §1](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order) product law of independent uniform label permutations on full blocks of $w_r = \max(1, \lfloor K_r / 3 \rfloor)$ odd slots (with deterministic ordered remainders and $\lambda(1) = 0$), replace the Azuma–Hoeffding schedule $(\mathrm{S})$ by the slower-width schedule $(\mathrm{S}')$ of [LS-28 §5](../../phase81/Selector/README.md#5-a-stronger-concentration-bound-for-slower-widths):

$$
K_r \longrightarrow \infty,\qquad K_r = o(r),\qquad \frac{K_r (H_r + \ln N + 1)}{N \ln K_r} \longrightarrow 0. \tag{$\mathrm{S}'$}
$$

| # | Claim | Verdict | Evidence | § |
| --- | --- | --- | --- | --- |
| **C1** | **Two-observation conditional moment & sharp constant.** On shell $r \ge r_0(u, v)$, chunk consecutive safe retained starts into runs $P = \{p, \dots, p + K_r - 1\}$ of **unchanged full length $K_r$** in every integer base $b \ge 2$, and condition once at $\mathcal{F}_{l_p}$. For $n, n+j \in P$ ($1 \le j < K_r$) and any $\bar{c} \in [-H, H]^{w_r} \cap \mathbb{Z}^{w_r}$ with $\bar{c}_u \ne \bar{c}_v$, $\bigl|\mathbb{E}[Z_n^{\mathrm{tr}} \overline{Z_{n+j}^{\mathrm{tr}}} \mid \mathcal{F}_{l_p}]\bigr| \le \max_{1 \le d \le 2H} \bigl|M_n(h d (1 - b^j))\bigr| + \sqrt{\gamma_{w_r, H}}$, where the uniform stratum envelope $\gamma_{w, H} = \frac{w - (\lceil w/(2H+1)\rceil + 1)}{(\lceil w/(2H+1)\rceil + 1)(w - 1)} \le \frac{2H(w-1)-1}{(w-1)(w+2H+1)} < \frac{2H}{w} < \frac{2H+1}{w}$ bounds the pattern-specific sampling coefficient $\gamma(\bar{c}) = \frac{w_r - s(\bar{c})}{s(\bar{c})(w_r - 1)}$ in $(2.1)$ (for a single exceptional label, $s(\bar{c}) = w_r$ so the actual loss $\gamma(\bar{c}) = 0$, whereas $\gamma_{w, H}$ depends only on $w, H$, e.g. $\gamma_{6, 1} = 1/5$). | **Proved** | `Paper proof` (finite sampling core `Lean-supported paper proof` via `Phase81BlockPartitions`); `Finite certificate` (checker §A) | [§2](#2-c1-two-observation-conditional-moment-and-overlap-audit) |
| **C1a** | **Base-overlap audit (`J_n` vs `l_{n+j}`).** Naive two-window containment $J_n \subseteq [l_{n+j}, u_{n+j}]$ fails existentially inside length-$K_r$ safe chunks in every integer base $b \ge 2$ for large $K_r$ (in base $2$, $J_n$ straddles $l_{n+K_r-1}$ on chunk $1$ for $K_r \ge 93$, while $\max J_n < l_{n+j}$ is impossible for $K_r \ge 102$; in every base $b \ge 3$, including $4 \le b \le 9$, $l_{n+K_r-1} > \min J_n$ in every complete safe chunk for $K_r \ge 4$, with $\max J_n < l_{n+K_r-1}$ on chunk $1$ in base $3$; complete active-window separation $(l_n, B_n] \cap [l_{n+j}, u_{n+j}] = \varnothing$ is impossible for $b \le 9$ and $j < K_r$, and holds universally at $j = K_r - 1$ for $b > 9$ once $\alpha(K_r - 1) > 2K_r + 2$, i.e. $K_r \ge 43$ at $b = 10$ and $K_r \ge 6$ at $b = 27$). Nevertheless $J_n \subseteq (l_p, u_n] \subseteq (l_p, u_{n+j}]$ holds for **all** $1 \le j < K_r$ and **all** $b \ge 2$: $Z_m^{\mathrm{tr}}$ has no lower truncation at $l_m$ and conditioning is at $\mathcal{F}_{l_p}$, so full chunk length $K_r$ needs no base-dependent shrinking. | **Refuted** (naive `[l_{n+j}, u_{n+j}]`); **Proved** (`(l_p, u_n]` sufficiency for chunk length $K_r$) | `Paper proof`; `Finite certificate` across $b \in \{2, 3, 10, 27\}$ on full shells, $r = 184, K = 46$, and $r = 480$ witnesses (checker §B.1–B.3) | [§2.2](#22-audit-a-why-full-chunk-length-k-works-in-every-base-despite-l_nj-passing-j_n) |
| **C2** | **Lag-wise summation, exponential-moment iteration & `w_r ln(2H+1)` slack.** For fixed $(b, h, H)$, $2H|h| b^{K_r} 9^{K_r} \le \sqrt{N}$ holds for all $r \ge r_1(b, h, H, u, v)$ under $K_r = o(r)$. Summing lag-by-lag and $d$-by-$d$ via [LS-28 §3](../../phase81/Selector/README.md#3-common-moving-block-lemma) gives deterministic $V_P$ with $\sum_P V_P = O_{b, H}((N/K_r) K_r^{-1/8})$ and $\sum_P \sqrt{V_P} = O_{b, H}((N/K_r) K_r^{-1/16})$. Iterating along $9$ chunk progressions at $\lambda = (\ln K_r)/32$ gives $\Pr(E_r') \le 9\exp\bigl(H_r + w_r \ln(2H+1) - \frac{\varepsilon N \ln K_r}{288 K_r} + O_{b, H}(\frac{N}{K_r} K_r^{-1/32})\bigr)$. Because $w_r \ln(2H+1) = O_H(K_r) = o_H(\ln N)$, the pattern-restriction cost adds **zero tightening** to $(\mathrm{S}')$. Nonnegativity $Y_P \ge 0$ controls every partial prefix and the final incomplete chunk simultaneously up to $+(K_r - 1)$, transferring all of LS-29 (bounded nonconstant patterns, proper unions, joint tuples) to $(\mathrm{S}')$. | **Proved** | `Lean-supported paper proof` (combining `Phase80SelectorWindow`, `Phase81BlockPartitions`, `Correlations.normal_of_fourier`, LS-28 §3, and `External input` Kuipers–Niederreiter 1974 Ch. 1 §6 Thm 6.2 for joint tuples); `Finite certificate` (checker §§B–C) | [§3](#3-c2-lag-wise-summation-exponential-moments-and-all-prefix-reduction) |
| **C3a** | **Sub-$X/L(X)$ partition costs on $\Psi$, carry-over $\Psi^{\mathrm{co}}$, and their union.** On $C \in \{\Psi,\; \Psi^{\mathrm{co}},\; \Psi \cup \Psi^{\mathrm{co}}\}$ ($H_r(C_0) = (2\ln 2 + o(1)) N / L(N)$), widths $K_r = \max(3, \lfloor L(N)(\ln L(N))^\theta \rfloor)$ ($0 < \theta < 1$) give $\sup_{i \ge 0} d_{D_i}(X) = O\bigl(X / (L(\ln L)^\theta)\bigr)$ and $d_{D_i}(X) = \Theta_i\bigl(X / (L(\ln L)^\theta)\bigr) = o(X / L)$ for each fixed class $i$ (unborn labels $i \ge w_r$ have $d_{D_i}(X) = 0$). More generally, for nondecreasing $\psi(t) \to \infty$ with $\psi(t) \le \ln t$ eventually and $t\ln t/\psi(t)$ eventually nondecreasing, $K_r = \max(3, \lfloor L(N)\ln L(N) / \psi(L(N)) \rfloor)$ satisfies $(\mathrm{S}')$ with count $\Theta_i\bigl(X \psi(L) / (L \ln L)\bigr)$, which is **strictly sub-$X/L(X)$ ($o(X/L)$) if and only if $\psi(t) = o(\ln t)$** (at $\psi(t) = \ln t$ it gives $\Theta_i(X/L)$). Overturns the $(\mathrm{S})$-only $\omega(X/L)$ partition floor of LS-29 §2.4 and matches LS-28 §5 ($\theta = 1/2$). | **Proved** | `Lean-supported paper proof` (counts via `Phase81BlockPartitions.shell_sum_le`, normality via Theorem 3.2); `Finite certificate` (checker §D.1–D.3) | [§4.1](#41-the-fixed-grouped-images-psi-psico-and-their-union) |
| **C3b** | **Endpoint $\theta = 1$ and $C_\gamma$ limits; all-thin $\mathcal{T}$ separate.** At $\theta = 1$ ($K_r = \lfloor c \, t_r \ln t_r \rfloor$, $c > 0$), $\frac{K_r H_r}{N \ln K_r} \to (2\ln 2)c > 0$ violates $(\mathrm{S}')$ and the C2 union-bound exponent $(3.6)$ diverges to $+\infty$ for all $\varepsilon \in (0, (576\ln 2)c)$, leaving an $(\mathrm{S}')$ method floor $\omega(X / (L \ln L))$. On $C_\gamma$, $(\mathrm{S})$ already achieves $\Theta_i(X / \ln X)$, whereas $(\mathrm{S}')$'s $K_r = o(r)$ forces $\omega(X / \ln X)$; improving $\Theta(X / \ln X)$ under block permutations requires $w_r / r \to \infty$ (superlinear $K_r / r \to \infty$), defeating LS-28 §3's error bounds (stated under the sufficient cap $D_0 9^K \le \sqrt{N}$) and $(3.3)$ (while upper-cut crossing past $3N$ at the last start once $K_r - r > \alpha + 2$ is simply dropped by the safe rule and proves no impossibility). Whether another estimate or construction beats $\Theta(X / \ln X)$ on $C_\gamma$, `Q79` on $\Psi, \Psi^{\mathrm{co}}$, and the all-thin $\log^* X$ partition problem $\mathcal{T}$ remain **Open**. | **Proved** (method limitations); **Open** ($\theta = 1$ attainment, sub-$X/\ln X$ on $C_\gamma$, `Q79`, $\mathcal{T}$) | `Paper proof`; `Finite certificate` (checker §D.3–D.4) | [§4.2](#42-separate-audit-of-the-endpoint-theta--1), [§4.3](#43-the-rapid-decay-set-c_gamma-and-why-k_r--or-cannot-improve-thetax--ln-x), [§4.4](#44-construction-specific-floors-versus-universal-lower-bounds) |
| **C4** | **Finite Lean 4 candidate signatures for G3.** Nine finite declarations in `NormalityChecker.Phase82PartitionCosts` covering outside-injection fibers, two-observation common-slot phase and fiber sum, the `< 2H/w` sampling bound, chunk lag decomposition, 9-chunk progression cut nesting, convexity chord bound, and all-prefix incomplete-chunk control. | **Proposed** (unproved candidates) | `Open` | [§5](#5-c4-lean-4-candidate-theorem-signatures-for-g3) |
| **C §4** | **Wave 3 nonlinear interface specification.** Conditional regular-stratum interface only: exact $\mathcal{G}_{-J_n}$ subtraction algebra, later-observation $O_{P, d, H, h}(3^{-N} b^K 9^K)$ phase Taylor remainder, $\mathcal{F}_{N-1}$-conditioned shell iteration on frozen $\eta/2$-regular atoms, and the exact growing real-frequency premise $(\mathrm{H}_B^{\mathrm{grow}})$ required from Package B3 once B stabilizes. Not assumed anywhere in §§1–5. | **Interface recorded** | `Open` / `Conditional` on Package B | [§6](#6-wave-3-interface-record-for-the-combined-nonlinear-stretch-c-4) |
| **Replay** | Exact zero-assert, zero-float Python checker (`445` `require` checks) replayed on Hail (`Linux 7.0.0-43-generic x86_64`, Python 3.14.4) under `python3 -I -B` and `python3 -I -B -O`, byte-identical to LF `expected_output.txt`. | **Passed** | `Finite certificate` | [§7](#7-exact-replay-hail-receipt-strongest-objection-and-next-test) |

---

## 1. Exact law, schedule $(\mathrm{S}')$, safe cuts, and frequency dictionary

### 1.1 Product law, remainders, and quantifier order

We keep the exact probability space $(\Omega, \mathbb{P})$ and index conventions of [LS-29 §1](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order):

1. **Background and nets.** Fix a nonempty compact $C \subset \mathbb{R}$ of upper box dimension zero and put $C_0 = C \cup \{0\}$. For each shell index $r \ge 1$, put $N = 3^r$ and choose a deterministic finite internal net $\mathcal{Y}_r \subseteq C_0$ of closed radius $\varepsilon_r = 3^{-4N}$ of minimal cardinality $N_{\mathrm{net}}(C_0, \varepsilon_r) = e^{H_r}$. Adjoining $\{0\}$ to a minimal internal $\varepsilon_r$-net of $C$ gives $N_{\mathrm{net}}(C_0, \varepsilon_r) \le N_{\mathrm{net}}(C, \varepsilon_r) + 1$. Conversely (internal net counts need not be monotone under inclusion, e.g. $\{-\varepsilon_r, \varepsilon_r\} \subset \{-\varepsilon_r, 0, \varepsilon_r\}$), replacing center $0$ — if present in a minimal internal $\varepsilon_r$-net of $C_0$ — by at most two points of $C$, one in $C \cap [-\varepsilon_r, 0]$ and one in $C \cap [0, \varepsilon_r]$ when nonempty, covers $C \cap [-\varepsilon_r, \varepsilon_r]$ from inside $C$ and gives $N_{\mathrm{net}}(C, \varepsilon_r) \le N_{\mathrm{net}}(C_0, \varepsilon_r) + 1$. Since $C \ne \varnothing$, both counts are $\ge 1$, so $|H_r(C_0) - H_r(C)| \le \ln 2$; hence $(\mathrm{S}')$ holds for $C_0$ if and only if it holds for $C$.
2. **Schedule $(\mathrm{S}')$.** Choose nondecreasing integers $K_r \ge 3$ satisfying $(\mathrm{S}')$: $K_r \to \infty$, $K_r = o(r)$ (so $K_r \le r/4$ eventually), and $K_r (H_r + \ln N + 1) / (N \ln K_r) \to 0$. As recorded in [LS-28 §5](../../phase81/Selector/README.md#5-a-stronger-concentration-bound-for-slower-widths), $(\mathrm{S}')$ is **incomparable** with $(\mathrm{S})$: $(\mathrm{S}')$ affords an extra factor $\ln K_r$ in net entropy $H_r$ while requiring $K_r = o(r)$ rather than $K_r \le r/4$. Put $w_r = \max(1, \lfloor K_r / 3 \rfloor)$, nondecreasing and diverging to $\infty$.
3. **Shells, blocks, and permutations.** Shell $0$ is $\{1\}$ with $\lambda(1) = 0$. Shell $r \ge 1$ consists of the $N = 3^r$ odd integers $m = N + 2k$ ($0 \le k < N$) in $[N, 3N)$, split into $q_r = \lfloor N / w_r \rfloor$ full blocks
   $$\beta_{r, q} = \{N + 2k : q w_r \le k < (q + 1) w_r\} \qquad (0 \le q < q_r)$$
   followed by a remainder of $s_r = N - q_r w_r < w_r$ odd integers starting at $E_r := N + 2 q_r w_r = 3N - 2 s_r$. On $\Omega = \prod_{r \ge 1} \prod_{0 \le q < q_r} \mathrm{Bij}(\{0, \dots, w_r - 1\}, \beta_{r, q})$ equipped with the uniform product probability $\mathbb{P}$, assign $\lambda(m) = \pi_{r, q}^{-1}(m)$ for $m \in \beta_{r, q}$ and deterministic label $\lambda(N + 2(q_r w_r + k)) = k$ ($0 \le k < s_r$) on the remainder. Put $D_i = \lambda^{-1}(i)$ ($i \ge 0$). Every deterministic structural statement of [LS-29 Theorem 2.1](../../phase81/Partitions/README.md#2-b1-partition-structure-and-the-common-count) holds verbatim for every $\omega \in \Omega$, because Theorem 2.1 uses only nondecreasing $w_r \to \infty$ and eventual $w_r \le 3^r$.
4. **Patterns and quantifier order.** For integer $H \ge 1$ and distinct labels $u \ne v$, let $P(H, u, v) = \{c : \mathbb{N} \to \mathbb{Z} : \sup_i |c_i| \le H,\; c_u \ne c_v\}$. First fix $C$, the schedule $(\mathrm{S}')$, and the law $\mathbb{P}$; next obtain a single probability-one event $\Omega^{*\prime} \subseteq \Omega$ (a countable intersection over integers $b \ge 2$, $h \ne 0$, $H \ge 1$, distinct $u \ne v$, and rationals $\varepsilon > 0$); **only after** fixing $\omega \in \Omega^{*\prime}$ choose any pattern $c \in \bigcup_{H, u \ne v} P(H, u, v)$ (possibly depending on $\omega$), any $y \in C_0$, any integer base $b \ge 2$, and any nonzero integer frequency $h$.

### 1.2 Safe retained cuts, filtration, and the $M_n(\xi)$ notation

Fix an integer base $b \ge 2$, put $\alpha = \log_3 b \ge \log_3 2 > 1/2$, and on shell $r \ge 1$ let $\mathcal{N}_r(b) = \{n \in \mathbb{N} : N \le x_n = \alpha n < 3N\}$ (at most $2N/\alpha + 1 \le 4N + 1$ observations). Writing $K = K_r$, $w = w_r$, and $E = E_r$, define

$$
B_n = 2\left\lfloor \frac{x_n - r}{2} \right\rfloor,\qquad l_n = B_n - 2K,\qquad u_n = B_n + K,\qquad W_n = \mathcal{O} \cap (l_n, B_n] = \{B_n - (2i + 1) : 0 \le i < K\}.
$$

Following the [Phase 82 common notation](../../../docs/phase82-nonlinear.md#common-notation) and [LS-28 §2](../../phase81/Selector/README.md#2-law-schedule-and-cuts), define the **safe retained observation set**

$$
\mathcal{R}_r^{\mathrm{safe}}(b) := \bigl\{n \in \mathcal{N}_r(b) : l_n \ge N \text{ and } u_n < E\bigr\}.
$$

Since $B_n$, $l_n$, and $u_n$ are nondecreasing in $n$, $\mathcal{R}_r^{\mathrm{safe}}(b)$ is an **interval of consecutive integers** (whenever nonempty), and by [LS-28 §2](../../phase81/Selector/README.md#2-law-schedule-and-cuts) at most $2(r + 3K + 2 + 2w) + 2$ starts in $\mathcal{N}_r(b)$ fall outside $\mathcal{R}_r^{\mathrm{safe}}(b)$, each charged $1$ on every partial prefix. (Compared with LS-29 §4's set $\{l_n + 1 \ge N\}$, once $K \le r/4$ we automatically have $u_n < 3N - r + K < 3N - 2w \le E$, so the two sets differ by at most $\lceil 2/\alpha \rceil \le 4$ starts with $l_n = N - 1$.)

For each $n \in \mathcal{R}_r^{\mathrm{safe}}(b)$, the $K$ odd integers of $W_n$ lie in $[N, E)$ and contain at least one aligned full block of shell $r$ (`Phase81BlockPartitions.complete_block_retained`, since $2w \le K + 1$; in fact at least two once $K \ge 3w$). Let $J_n \subseteq W_n$ be the **least-first-index** full block of shell $r$ contained in $W_n$:

$$
\min J_n = N + 2w \left\lceil \frac{l_n + 1 - N}{2w} \right\rceil,\qquad \max J_n = \min J_n + 2w - 2 \le B_n - 1 < u_n < E.
$$

Let $\mathcal{F}_t = \sigma\bigl(\pi_{r', q} : \min \beta_{r', q} \le t\bigr)$ be the whole-block filtration revealing the entire permutation of every full block whose first odd slot is at most $t$.

**Frequency dictionary and conjugate symmetry.** Following [Phase 82 §B3](../../../docs/phase82-nonlinear.md#b3--real-frequencies-and-vector-labels), for any real $\xi$ put

$$
M_n(\xi) := \frac{1}{w} \sum_{m \in J_n} e(\xi b^n a_m) = \frac{1}{w} \sum_{m \in J_n} e\!\left(\frac{2\xi b^n}{m 3^m}\right).
$$

For nonzero integer $k$, this equals $M_n^{(k)}$ of [LS-29 §4](../../phase81/Partitions/README.md#4-the-imported-hypothesis-h_a), whereas [LS-28 §3](../../phase81/Selector/README.md#3-common-moving-block-lemma) absorbs the outer Weyl multiplier $h$ into its notation $M_n^{\mathrm{LS28}}(q) = M_n(h q)$. In particular, at lag $j \ge 1$ and integer coefficient difference $d$, the outer frequency $h$ enters **once** as $\xi = h d (1 - b^j)$. Because $J_n$ depends only on $n$ (never on the sign of $\xi$) and $b^n a_m \in \mathbb{R}$, we have exact conjugate symmetry for all $\xi \in \mathbb{R}$:

$$
M_n(-\xi) = \overline{M_n(\xi)},\qquad \bigl|M_n(-\xi)\bigr| = \bigl|M_n(\xi)\bigr|. \tag{1.1}
$$

---

## 2. C1: Two-observation conditional moment and overlap audit

### 2.1 The two-observation bound and its sharpest sampling constant

Fix $(b, h, H, u, v)$ with $b \ge 2$, $h \in \mathbb{Z} \setminus \{0\}$, $H \ge 1$, and distinct labels $u \ne v$. Notice that $u \ne v$ forces $\max(u, v) \ge 1$. Let $r_0 = r_0(u, v)$ be the least shell index such that every $r \ge r_0$ satisfies

$$
K_r \ge 3,\qquad K_r \le r / 4,\qquad w_r > \max(u, v) \ge 1.
$$

In particular **$w_r \ge 2$** (and $K_r \ge 6$) holds automatically for every $r \ge r_0(u, v)$, ruling out zero denominators in $(w_r - 1)^{-1}$.

On shell $r \ge r_0(u, v)$, every odd $m \le u_n < E_r \le 3N$ (with equality $E_r = 3N$ whenever $w_r \mid N$, e.g. $w_r = 3$) is either $1$ (with $\lambda(1) = 0$) or belongs to a shell $1 \le t \le r$, where $\lambda(m) < \min(w_t, 3^t) \le w_r$ by monotonicity of $w_t$ ([LS-29 Theorem 2.1(2)](../../phase81/Partitions/README.md#2-b1-partition-structure-and-the-common-count)). Hence for any $c \in P(H, u, v)$, the truncated exponential at $n \in \mathcal{R}_r^{\mathrm{safe}}(b)$ depends only on the finite restriction $\bar{c} = c|_{[0, w_r)} \in [-H, H]^{w_r} \cap \mathbb{Z}^{w_r}$ (which satisfies $\bar{c}_u \ne \bar{c}_v$, so $\bar{c}$ is nonconstant on $\{0, \dots, w_r - 1\}$):

$$
Z_n^{\mathrm{tr}}(y; \bar{c}) := e\!\left(h b^n \left(y + \sum_{m \in \mathcal{O},\; m \le u_n} \bar{c}_{\lambda(m)} a_m\right)\right).
$$

Partition the consecutive interval $\mathcal{R}_r^{\mathrm{safe}}(b)$ in increasing order into $M_{\mathrm{ch}} = \lfloor |\mathcal{R}_r^{\mathrm{safe}}(b)| / K_r \rfloor$ disjoint complete chunks $P_c = \{p_c, p_c + 1, \dots, p_c + K_r - 1\}$ ($0 \le c < M_{\mathrm{ch}}$) of **full length $K_r$**, followed by at most one final incomplete chunk $P_{\mathrm{rem}}$ of length $< K_r$.

**Theorem 2.1** (*Paper proof; finite sampling core Lean-supported via `Phase81BlockPartitions`; checker §A*). Let $r \ge r_0(u, v)$, let $P = \{p, p+1, \dots, p + K_r - 1\} \subseteq \mathcal{R}_r^{\mathrm{safe}}(b)$ be a complete chunk with initial lower cut $l_{\mathrm{first}} := l_p$, and let $n, n + j \in P$ with $1 \le j < K_r$. For every $y \in \mathbb{R}$, every $\bar{c} \in [-H, H]^{w_r} \cap \mathbb{Z}^{w_r}$ with $\bar{c}_u \ne \bar{c}_v$, and **every** history atom of $\mathcal{F}_{l_{\mathrm{first}}}$,

$$
\left|\mathbb{E}\bigl[Z_n^{\mathrm{tr}}(y; \bar{c}) \overline{Z_{n+j}^{\mathrm{tr}}(y; \bar{c})} \;\big|\; \mathcal{F}_{l_{\mathrm{first}}}\bigr]\right|
\le \left(\bigl|M_n\bigl(h d(\bar{c})(1 - b^j)\bigr)\bigr|^2 + \frac{w_r - s(\bar{c})}{s(\bar{c})(w_r - 1)}\Bigl(1 - \bigl|M_n\bigl(h d(\bar{c})(1 - b^j)\bigr)\bigr|^2\Bigr)\right)^{1/2}, \tag{2.1}
$$

where $a(\bar{c})$ is the least modal value of $\bar{c}$ of multiplicity $f(\bar{c}) \in [\lceil w_r / (2H+1) \rceil, w_r - 1]$, $\ell^*(\bar{c}) = \min\{\ell < w_r : \bar{c}_\ell \ne a(\bar{c})\}$, $d(\bar{c}) = \bar{c}_{\ell^*(\bar{c})} - a(\bar{c}) \in [-2H, 2H] \setminus \{0\}$, and $s(\bar{c}) = f(\bar{c}) + 1$. Consequently, putting $s_{\min}(w, H) := \lceil w / (2H+1) \rceil + 1$ and

$$
\gamma_{w, H} := \frac{w - s_{\min}(w, H)}{s_{\min}(w, H)(w - 1)}, \tag{2.2}
$$

we have for every $w \ge 2$ and $H \ge 1$ the strict hierarchy

$$
0 \le \gamma_{w, H} \le \frac{2H(w - 1) - 1}{(w - 1)(w + 2H + 1)} < \frac{2H}{w + 2H + 1} < \frac{2H}{w} < \frac{2H + 1}{w} \tag{2.3}
$$

(with equality $\gamma_{w, H} = \frac{2H(w-1)-1}{(w-1)(w+2H+1)}$ whenever $(2H + 1) \mid w$), and hence on every atom of $\mathcal{F}_{l_{\mathrm{first}}}$:

$$
\left|\mathbb{E}\bigl[Z_n^{\mathrm{tr}}(y; \bar{c}) \overline{Z_{n+j}^{\mathrm{tr}}(y; \bar{c})} \;\big|\; \mathcal{F}_{l_{\mathrm{first}}}\bigr]\right|
\le \max_{1 \le d \le 2H} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr| + \sqrt{\gamma_{w_r, H}}
< \max_{1 \le |d| \le 2H} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr| + \sqrt{\frac{2H}{w_r}}
< \max_{1 \le |d| \le 2H} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr| + \sqrt{\frac{2H + 1}{w_r}}. \tag{2.4}
$$

When $\bar{c}$ has a **single exceptional label** ($f(\bar{c}) = w_r - 1$, so $s(\bar{c}) = w_r$), the **actual** pattern sampling coefficient $\gamma(\bar{c}) := \frac{w_r - s(\bar{c})}{s(\bar{c})(w_r - 1)}$ in $(2.1)$ vanishes identically and $(2.1)$ reduces to $\bigl|M_n(h d(\bar{c})(1 - b^j))\bigr|$ (whereas the uniform stratum envelope $\gamma_{w_r, H}$ in $(2.2)$–$(2.4)$ depends only on $(w_r, H)$ and remains positive for $w_r \ge 3$, e.g. $\gamma_{6, 1} = 1/5$).

*Proof.* Since $p \le n < n + j$ and $B_\bullet$ is nondecreasing, we have $l_{\mathrm{first}} = l_p \le l_n$ and $u_n = B_n + K_r \le B_{n+j} + K_r = u_{n+j} < E_r$. Expand the product of the two truncated exponentials over all odd $m \le u_{n+j}$:

$$
Z_n^{\mathrm{tr}}(y; \bar{c}) \overline{Z_{n+j}^{\mathrm{tr}}(y; \bar{c})}
= e\bigl(h(b^n - b^{n+j}) y\bigr) \cdot e\!\left(\sum_{m \in \mathcal{O},\; m \le u_{n+j}} \bar{c}_{\lambda(m)} \psi_{n, n+j}(m)\right),
\qquad
\psi_{n, n+j}(m) := h a_m \bigl(b^n \mathbf{1}_{m \le u_n} - b^{n+j} \mathbf{1}_{m \le u_{n+j}}\bigr). \tag{2.5}
$$

Partition the odd integers $m \in \mathcal{O} \cap [1, u_{n+j}]$ according to the block decomposition of shells $t \le r$:

1. *Deterministic indices $\mathcal{D}_{\mathrm{det}}$:* $m = 1$ and every remainder slot of shells $1 \le t < r$ (note $u_{n+j} < E_r$, so shell $r$'s own remainder $[E_r, 3N)$ does not meet $[1, u_{n+j}]$). On $\mathcal{D}_{\mathrm{det}}$, $\lambda(m)$ is deterministic.
2. *Old full blocks:* full blocks $\beta_{t, q}$ ($1 \le t \le r$) with $\min \beta_{t, q} \le l_{\mathrm{first}}$. By definition of $\mathcal{F}_{l_{\mathrm{first}}}$, the entire permutation $\pi_{\beta_{t, q}}$ is $\mathcal{F}_{l_{\mathrm{first}}}$-measurable, including any slots of a straddling block that exceed $l_{\mathrm{first}}$.
3. *Fresh full blocks:* full blocks $\beta$ with $\min \beta \in (l_{\mathrm{first}}, u_{n+j}]$. Since $l_{\mathrm{first}} = l_p \ge N$, every fresh full block lies in shell $r$ and has width $w_r$.

Under the product measure $\mathbb{P}$, the permutations $\{\pi_\beta : \min \beta \in (l_{\mathrm{first}}, u_{n+j}]\}$ are mutually independent and independent of $\mathcal{F}_{l_{\mathrm{first}}}$. Factoring out the $\mathcal{F}_{l_{\mathrm{first}}}$-measurable unit-modulus phase $\Theta_{\mathrm{known}}$ contributed by $y$, $\mathcal{D}_{\mathrm{det}}$, and all old full blocks gives, on every atom of $\mathcal{F}_{l_{\mathrm{first}}}$,

$$
\mathbb{E}\bigl[Z_n^{\mathrm{tr}}(y; \bar{c}) \overline{Z_{n+j}^{\mathrm{tr}}(y; \bar{c})} \;\big|\; \mathcal{F}_{l_{\mathrm{first}}}\bigr]
= \Theta_{\mathrm{known}} \prod_{\substack{\beta \text{ full block} \\ \min \beta \in (l_{\mathrm{first}}, u_{n+j}]}} \mathbb{E}_{\pi_\beta}\!\left[e\!\left(\sum_{m \in \beta} \bar{c}_{\pi_\beta^{-1}(m)} \psi_{n, n+j}(m)\right)\right],\qquad |\Theta_{\mathrm{known}}| = 1. \tag{2.6}
$$

For every fresh block $\beta \ne J_n$, each realization of $\sum_{m \in \beta} \bar{c}_{\pi_\beta^{-1}(m)} \psi_{n, n+j}(m)$ is real, so $e(\cdots)$ has modulus $1$ and $\bigl|\mathbb{E}_{\pi_\beta}[e(\cdots)]\bigr| \le 1$.

Now consider the distinguished block $\beta = J_n$. Because $J_n \subseteq W_n = \mathcal{O} \cap (l_n, B_n]$ and $p \le n$,

$$
l_{\mathrm{first}} = l_p \le l_n < \min J_n \le \max J_n \le B_n - 1 < u_n \le u_{n+j}. \tag{2.7}
$$

Hence $\min J_n \in (l_{\mathrm{first}}, u_{n+j}]$ ($J_n$ is one of the fresh factors in $(2.6)$), and **every** slot $m \in J_n$ satisfies both $m \le u_n$ and $m \le u_{n+j}$. Thus on $J_n$, $(2.5)$ simplifies identically to

$$
\psi_{n, n+j}(m) = h (1 - b^j) b^n a_m \qquad (\forall m \in J_n). \tag{2.8}
$$

Applying [LS-29 Proposition 3.3](../../phase81/Partitions/README.md#3-b4a-the-finite-sampling-lemma) (`Phase81BlockPartitions.exists_frequent_value` and `avg_normSq_powersetCard`) to $\pi_{J_n}$ with unit complex numbers $\zeta_m = e\bigl(h(1 - b^j) b^n a_m\bigr)$ — exposing the outside injection $G = (\pi_{J_n}(\ell))_{\ell \notin T}$ for $T = \{\ell < w_r : \bar{c}_\ell = a(\bar{c})\} \cup \{\ell^*(\bar{c})\}$, averaging over the uniform position of $\pi_{J_n}(\ell^*(\bar{c})) \in S_G$ first, and **then** averaging back over the uniform $s(\bar{c})$-subset $S_G$ via Cauchy–Schwarz — yields $(2.1)$ with $\mu_{d(\bar{c})} = w_r^{-1} \sum_{m \in J_n} \zeta_m^{d(\bar{c})} = M_n\bigl(h d(\bar{c})(1 - b^j)\bigr)$.

To prove $(2.3)$, note that $x \mapsto \frac{w - (x + 1)}{(x + 1)(w - 1)} = \frac{1}{w - 1}\bigl(\frac{w}{x + 1} - 1\bigr)$ is strictly decreasing on $x > -1$. By pigeonhole, $f(\bar{c}) \ge \lceil w / (2H+1) \rceil \ge \frac{w}{2H+1}$. Evaluating at $x = \frac{w}{2H+1}$ gives

$$
\gamma_{w, H} \le \frac{1}{w - 1}\left(\frac{w}{\frac{w}{2H+1} + 1} - 1\right)
= \frac{2H w - 2H - 1}{(w - 1)(w + 2H + 1)}
= \frac{2H(w - 1) - 1}{(w - 1)(w + 2H + 1)}
< \frac{2H}{w + 2H + 1} < \frac{2H}{w} < \frac{2H + 1}{w},
$$

with equality at the first step if and only if $\lceil w / (2H+1) \rceil = \frac{w}{2H+1}$, i.e., $(2H + 1) \mid w$. Finally $\sqrt{|\mu|^2 + \gamma(1 - |\mu|^2)} \le \sqrt{|\mu|^2 + \gamma} \le |\mu| + \sqrt{\gamma}$, and $(1.1)$ equates $\max_{1 \le |d| \le 2H} |M_n(h d (1 - b^j))|$ with $\max_{1 \le d \le 2H} |M_n(h d (1 - b^j))|$, giving $(2.4)$. $\square$

### 2.2 Audit (a): Why full chunk length $K$ works in every base despite $l_{n+j}$ passing $J_n$

A critical geometric check is whether two observations $n, n + j$ ($1 \le j < K$) in a length-$K$ chunk satisfy $J_n \subseteq [l_{n+j}, u_{n+j}]$, especially when $b > 3$ so $\alpha = \log_3 b > 1$.

**Proposition 2.2** (*Paper proof; Finite certificate in checker §B.1–B.3*). Write $D := l_{n+j} - l_n = B_{n+j} - B_n \in (\alpha j - 2, \alpha j + 2)$ (an even integer) and $a := \min J_n - l_n \in \{1, 3, \dots, 2w - 1\}$ (odd), so the odd slots of $J_n - l_n$ occupy $[a, a + 2w - 2]$ and naive two-window inclusion $J_n \subseteq [l_{n+j}, u_{n+j}]$ fails if and only if $D > a$.
1. *Existential refutation of naive two-window containment and exact overlap regimes.* Inside complete length-$K$ safe chunks (which exist on shell $r$ for every fixed integer base $b \ge 2$ once $r$ is sufficiently large relative to $K$):
   - **Base $b = 2$ ($\alpha = \log_3 2 \approx 0.63093 < 2/3$):** For **every** alignment $a \ge 1$, every $1 \le j < K$, and every $K \ge 102$,
     $$D < (\log_3 2)(K - 1) + 2 < 2\lfloor K / 3 \rfloor - 1 \le a + 2w - 2,$$
     so a wholly below-cut block ($\max J_n < l_{n+j}$, i.e. $D > a + 2w - 2$) is **impossible** for $K \ge 102$ (occurring only at small $K$ via the $+2$ floor jitter). Nor does every chunk straddle: at $r = 480, K = 120$, chunk $0$ starts with $a = 79$, last offset $157$, and $D = 74 < 79$ at $j = K - 1$. For a uniform existential straddling witness, because $\alpha < 1$ the even sequence $B_m$ skips no even value, so the first safe start $p_0 = \min \mathcal{R}_r^{\mathrm{safe}}(2)$ satisfies $l_{p_0} = N + 1$. On **chunk $1$** ($n = p_0 + K$, $j = K - 1$, whenever $|\mathcal{R}_r^{\mathrm{safe}}(2)| \ge 2K$), the even step $A := B_{p_0 + K} - B_{p_0} \in (\alpha K - 2, \alpha K + 2)$ satisfies $0 < A < 2w - 1$ for every $K \ge 93$, giving $\min J_n = N + 2w$, $a = 2w - 1 - A$, and $a < D < 2w - 1 \le a + 2w - 2$ ($J_n$ **strictly straddles** $l_{n + K - 1}$; at $r = 480, K = 120$, chunk $1$ has $a = 3$, last offset $81$, and $D = 74$).
   - **Every base $b \ge 3$ ($\alpha = \log_3 b \ge 1$, including $4 \le b \le 9$):** At $j = K - 1$ in **every** complete safe chunk, the even integer $D > \alpha(K - 1) - 2 \ge K - 3$ satisfies $D \ge K - 2 > 2\lfloor K / 3 \rfloor - 1 = 2w - 1 \ge a$ for all $K \ge 4$, so $J_n \subseteq [l_{n + K - 1}, u_{n + K - 1}]$ fails in every complete safe chunk once $K \ge 4$. In **base $b = 3$** ($\alpha = 1$), $J_n$ moreover lies **wholly below** $l_{n + K - 1}$ ($\max J_n < l_{n + K - 1} \le B_n$) whenever $a \le K - 2w - 1$ — both at any aligned start $a = 1$ ($K \ge 4$) and unconditionally at the first start $n = p_0 + K$ of chunk $1$ for every $K \ge 4$ once $|\mathcal{R}_r^{\mathrm{safe}}(3)| \ge 2K$ (where $p_0 = N + r + 2K + 1$ gives $l_n - N = 1 + K - (K \bmod 2)$ and $l_{n + K - 1} - N = 2K - 1$; at $r = 480, K = 120$, chunk $1$ has $a = 39$, last offset $117$, and $D = 118 > 117$ without requiring exact alignment).
   - **Complete active-window separation ($D > 2K$, i.e. $(l_n, B_n] \cap [l_{n+j}, u_{n+j}] = \varnothing$):** For **$2 \le b \le 9$** ($\alpha \le 2$) and $1 \le j < K$, $D < \alpha(K - 1) + 2 \le 2K$, so evenness forces $D \le 2K - 2 < 2K$: complete separation is **impossible** for $b \le 9$ inside length-$K$ chunks. For **$b > 9$** ($\alpha = \log_3 b > 2$), the universal sufficient inequality $\alpha(K - 1) > 2K + 2$ ($\Longleftrightarrow b^{K - 1} > 3^{2K + 2}$, forcing $D > \alpha(K - 1) - 2 > 2K$ at $j = K - 1$ for **every** start $n$) starts at **$K \ge 43$** for **$b = 10$** ($10^{41} < 3^{86}$, $10^{42} > 3^{88}$) and **$K \ge 6$** for **$b = 27$** ($27^4 = 3^{12}$, $27^5 > 3^{14}$). (At $K = 24$ for $b = 10$ and $K = 4$ for $b = 27$, chunk $0$ at $r = 480$ gives equality $D = 48 = 2K$ and $D = 8 = 2K$, failing strict separation $D > 2K$.)
2. *Sufficiency of $(2.7)$ for unchanged chunk length $K$.* Despite (1), Theorem 2.1 holds with **unchanged chunk length $K$** in every integer base $b \ge 2$. Indeed:
   - $Z_n^{\mathrm{tr}}$ and $Z_{n+j}^{\mathrm{tr}}$ are **one-sided prefix truncations** summing over $1 \le m \le u_n$ and $1 \le m \le u_{n+j}$; neither carries a lower truncation at $l_n$ or $l_{n+j}$ (dropping $m \le l_n$ would discard non-integer phases $b^n a_m \pmod 1$).
   - Conditioning in Theorem 2.1 is performed **once before the chunk at $\mathcal{F}_{l_p}$** (never at $\mathcal{F}_{l_{n+j}}$). Thus $l_{n+j}$ enters neither $(2.5)$ nor $\mathcal{F}_{l_p}$; only $(2.7)$ ($N \le l_p \le l_n < \min J_n$ and $\max J_n < u_n \le u_{n+j} < E_r$, with $u_{n+j} < E_r$ directly from membership of both starts in $\mathcal{R}_r^{\mathrm{safe}}(b)$) is used, and $(2.7)$ holds unconditionally by monotonicity of $B_\bullet$.

*Finite certificate (checker §B.1–B.3).*
- **§B.1 (full shells):** On $(r, K) \in \{(4, 9), (5, 12), (7, 24)\}$ across $b \in \{2, 3, 10, 27\}$ using exact integer powers $3^x \le b^n < 3^{x+1}$ (`177,204` pairs).
- **§B.2 (interior admissible slice):** On an interior slice of $10$ consecutive safe chunks starting near the shell midpoint (`460` starts, `10,350` pairs per base, without claiming alignment to the global first safe chunk) at $r = 184, K = 46 = r/4$ using outward 220-digit interval brackets for $\log_3 b$: base $2$ has $6{,}060$ pairs with $l_{n+j} < \min J_n$ and $4{,}290$ straddling pairs (`0` below-cut); base $3$ has $5{,}190$ above, $4{,}840$ straddling, and $320$ with $\max J_n < l_{n+j} \le B_n$; base $10$ has $2{,}721$ above, $4{,}301$ straddling, $3{,}315$ below inside $(l_n, B_n]$, and $13$ window-disjoint pairs ($B_n < l_{n+j}$).
- **§B.3 (strict sufficient thresholds and $r = 480$ global-chunk witnesses):** Certifies the $K = 10$ spot check for $b^{K-1} < 3^{2K+2}$ across $2 \le b \le 9$ (all-$K$ impossibility follows directly from $b \le 3^2$), $(\log_3 2)(K - 1) + 2 < 2\lfloor K/3 \rfloor - 1$ for all $K \ge 102$ (and failure at $K = 101$), exact thresholds $K \ge 43$ ($b = 10$) and $K \ge 6$ ($b = 27$) for the **strict sufficient inequality** $b^{K-1} > 3^{2K+2}$ (noting universal geometric separation at $b = 27$ already holds at $K = 5$, where $B_{n+4} - B_n = 12 > 10 = 2K$), and `7` exact global chunk-$0$/chunk-$1$ witnesses at $r = 480$ (320-digit certified brackets for $b \in \{2, 10\}$, exact integers for $b \in \{3, 27\}$): $(b, K, \text{chunk}, a, a+2w-2, D) = (2, 120, 0, 79, 157, 74)$, $(2, 120, 1, 3, 81, 74)$, $(3, 120, 1, 39, 117, 118)$, $(10, 24, 0, 15, 29, 48)$, $(10, 43, 0, 27, 53, 88)$, $(27, 4, 0, 1, 1, 8)$, and $(27, 6, 0, 1, 3, 14)$. Across every tested pair in §B.1–§B.3, $(2.7)$ holds without exception.

### 2.3 Audits (b), (c), and (d): Straddling cuts, exposure order, signs, and controls

- **(b) Blocks cut differently in $n$ vs $n+j$.** In $(2.6)$, a fresh block $\beta \ne J_n$ with $\min \beta \le u_n < \max \beta$ is cut differently by the two observations: slots $m \in \beta$ with $m \le u_n$ receive phase multiplier $h(b^n - b^{n+j}) a_m$, slots with $u_n < m \le u_{n+j}$ receive $-h b^{n+j} a_m$, and slots with $m > u_{n+j}$ (when $\beta$ straddles both $u_n$ and $u_{n+j}$, e.g. if $u_n = u_{n+j}$) receive $0$. Likewise a block starting in $(u_n, u_{n+j}]$ and straddling $u_{n+j}$ assigns $-h b^{n+j} a_m$ up to $u_{n+j}$ and $0$ above $u_{n+j}$, even though $\mathcal{F}_{u_{n+j}}$ reveals all of $\pi_\beta$. Because $\bar{c}$ and $\psi_{n, n+j}$ are real on every slot, every permutation $\pi_\beta$ still produces a unit complex number, so $\bigl|\mathbb{E}_{\pi_\beta}[e(\cdots)]\bigr| \le 1$ in all cases (verified across $2{,}250$ exact $\mathbb{Q}(i)$ multi-block history atoms in checker §A.2 and $30$ formal $\mathbb{Q}/\mathbb{Z}$ chunk atoms of $900$ ordered terms each in §A.3).
- **(c) Exact order of averaging internal exposures.** The conditioning order is strictly two-stage: first condition on $\mathcal{F}_{l_p}$ and factor across independent fresh blocks to isolate $\bigl|\mathbb{E}_{\pi_{J_n}}[\Phi_{J_n}]\bigr|$; second, inside $J_n$ alone, apply the tower property over the auxiliary outside-label injection $G = (\pi_{J_n}(\ell))_{\ell \notin T}$, averaging back over $G$ **before** Cauchy–Schwarz on the uniform $s(\bar{c})$-subset. Reversing that order fails in the abstract sampling step: for the six-slot unit-sign fixture $w = 6, H = 1$, $\zeta = (1, 1, 1, -1, -1, -1)$, and $\bar{c} = (-1, -1, 0, 0, 1, 1)$ (testing $d(\bar{c}) = 1$, where $\mu_1 = \frac{1}{6}\sum_m \zeta_m = 0$, with no claim that these signs realize arithmetic slot phases or that $\max_{1 \le d \le 2} |\mu_d|$ vanishes, since $d = 2$ gives $\mu_2 = 1$), an adversarial exposure $G$ leaving $S_G = \{0, 1, 2\}$ gives $\bigl|\mathbb{E}[\Phi_{J_n} \mid G]\bigr| = 1 > \sqrt{(2H+1)/w} = \sqrt{1/2}$, whereas the $G$-averaged second moment is $\frac{1}{5} = \gamma_{6, 1} < \frac{1}{3} < \frac{1}{2}$ (checker §A.2).
- **(d) Negative signs, single exceptional label, early remainders, and review controls.**
  - *Negative signs:* $1 - b^j < 0$ holds for every $b \ge 2, j \ge 1$, while $h$, $a(\bar{c})$, and $d(\bar{c}) = \bar{c}_{\ell^*} - a(\bar{c})$ may each have either sign. Lemma 3.1(iii) of LS-29 holds for every $d \in \mathbb{Z} \setminus \{0\}$, and $(1.1)$ folds negative frequencies onto positive $1 \le d \le 2H$ ($90$ negative-$d$ cases in $w = 3$ and exhaustive $w = 4$ sweep in checker §A.2).
  - *Single exceptional label:* When $f(\bar{c}) = w_r - 1$ (e.g. singleton $\mathbf{1}_{\{u\}}$, complement $\mathbf{1}_{\mathbb{N}\setminus\{u\}}$, or signed $(-2, 1, 1, 1)$), $T = \{0, \dots, w_r - 1\}$, $S_G = J_n$, the pattern-specific sampling coefficient $\gamma(\bar{c}) = \frac{w_r - s(\bar{c})}{s(\bar{c})(w_r - 1)}$ in $(2.1)$ is $0$, and $\bigl|\mathbb{E}_{\pi_{J_n}}[\Phi_{J_n}]\bigr| = \bigl|M_n(h d(1 - b^j))\bigr|$ with zero actual sampling loss — distinct from the uniform stratum envelope $\gamma_{w_r, H}$ of $(2.2)$, which remains positive for $w_r \ge 3$ (e.g. $\gamma_{6, 1} = 1/5$ even for a singleton pattern; $180$ multi-block cases plus $w = 4$ sweep in checker §A.2).
  - *Early deterministic remainders:* Index $1$ and all remainder slots of shells $1 \le t < r$ (including any early shell with $w_t > 3^t$ and $q_t = 0$) carry deterministic labels $< \min(w_t, 3^t) \le w_r$; they enter $\Theta_{\mathrm{known}}$ as a deterministic unit phase without enlarging the active label range $[0, w_r)$ or altering the conditional modulus.
  - *Diagonal, complementary, and inactive-disagreement controls:* Constant $\bar{c}$ on $[0, w_r)$ gives $\bigl|\mathbb{E}[Z_n^{\mathrm{tr}} \overline{Z_{n+j}^{\mathrm{tr}}} \mid \mathcal{F}_{l_p}]\bigr| = 1$ on every atom; in particular a pattern such as $c = (1, 1, 1, -2, \dots)$ disagreeing just outside $[0, w_r)$ at $w_r = 3$ experiences zero cancellation on shell $r$, confirming why $r \ge r_0(u, v)$ ($w_r > \max(u, v)$) is necessary. For complementary binary indicators $\bar{c} + \bar{c}' = \mathbf{1}$, multiplying their truncated exponentials gives the deterministic **truncated** all-ones phase (with background $y$ counted twice as $2y$ if present; checker §A.2 verifies the unshifted block-wise product, whereas only the full unshifted series $U(E_S) + U(\mathcal{O} \setminus E_S)$ sum to $U(\mathcal{O}) = \ln 2$).

---

## 3. C2: Lag-wise summation, exponential moments, and all-prefix reduction

### 3.1 Growing-frequency onset and lag-by-lag chunk variance summation

For a complete chunk $P = \{p, \dots, p + K_r - 1\} \subseteq \mathcal{R}_r^{\mathrm{safe}}(b)$, put

$$
Y_P(y; \bar{c}) := \frac{1}{K_r} \left|\sum_{n \in P} Z_n^{\mathrm{tr}}(y; \bar{c})\right| \in [0, 1], \tag{3.1}
$$

and define the **deterministic** quantity (independent of $\omega \in \Omega$, $y \in \mathbb{R}$, and $\bar{c}$)

$$
V_P := \frac{1}{K_r} + \frac{K_r - 1}{K_r}\sqrt{\frac{2H + 1}{w_r}} + \frac{2}{K_r^2} \sum_{j=1}^{K_r - 1} \sum_{\substack{n \in P \\ n + j \in P}} \max_{1 \le d \le 2H} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr|. \tag{3.2}
$$

(Replacing $\sqrt{(2H+1)/w_r}$ by $\sqrt{\gamma_{w_r, H}} < \sqrt{2H / w_r}$ from Theorem 2.1 sharpens the middle term further; either choice is $O_H(K_r^{-1/2}) = o(K_r^{-1/8})$.)

**Lemma 3.1** (*Paper proof; checker §C*). Assume $(\mathrm{S}')$ and fix $(b, h, H, u, v)$.
1. *Conditional second moment.* For every $r \ge r_0(u, v)$, every complete chunk $P \subseteq \mathcal{R}_r^{\mathrm{safe}}(b)$, every $y \in \mathbb{R}$, every $\bar{c} \in [-H, H]^{w_r} \cap \mathbb{Z}^{w_r}$ with $\bar{c}_u \ne \bar{c}_v$, and every atom of $\mathcal{F}_{l_p}$,
   $$\mathbb{E}\bigl[Y_P(y; \bar{c})^2 \mid \mathcal{F}_{l_p}\bigr] \le V_P.$$
2. *Growing-frequency onset.* Let $r_1 = r_1(b, h, H, u, v) \ge r_0(u, v)$ be the least shell index such that every $r \ge r_1$ satisfies
   $$2H |h| b^{K_r} 9^{K_r} \le \sqrt{N} = 3^{r/2} \quad \Longleftrightarrow \quad r \ge 4 K_r + 2 K_r \log_3 b + 2 \log_3(2H |h|). \tag{3.3}$$
   Such a finite $r_1$ exists because $K_r = o(r)$ makes $(4 + 2 \log_3 b) K_r / r + 2 \log_3(2H|h|) / r \to 0 < 1$. (By contrast, no linear schedule $K_r \ge c r$ satisfies $(3.3)$ for bases with $4 + 2 \log_3 b > 1/c$; in particular $K_r = \lfloor r/4 \rfloor$ violates $|b^{K_r - 1} 9^{K_r}| \le \sqrt{N}$ in every base $b \ge 2$, checker §C.2.)
3. *Lag-wise summation.* For all $r \ge r_1(b, h, H, u, v)$, summing over the $M_{\mathrm{ch}} \le 5N / K_r$ disjoint complete chunks $P \subseteq \mathcal{R}_r^{\mathrm{safe}}(b)$ gives
   $$\sum_P V_P = O_{b, H}\!\left(\frac{N}{K_r} K_r^{-1/8}\right),\qquad \sum_P \sqrt{V_P} = O_{b, H}\!\left(\frac{N}{K_r} K_r^{-1/16}\right), \tag{3.4}$$
   where the implied constants depend **only on $b$ and $H$** (never on $h, u, v$, or $r$).

*Proof.* (1) Expanding $|z_{p} + \dots + z_{p + K_r - 1}|^2 = \sum_{n \in P} |z_n|^2 + 2\,\mathrm{Re}\sum_{j=1}^{K_r - 1} \sum_{n, n+j \in P} z_n \overline{z_{n+j}}$ uses $K_r$ unit diagonal terms and $\sum_{j=1}^{K_r - 1}(K_r - j) = K_r(K_r - 1)/2$ off-diagonal pairs. Applying Theorem 2.1 to each off-diagonal pair and dividing by $K_r^2$ gives $\mathbb{E}[Y_P^2 \mid \mathcal{F}_{l_p}] \le V_P$.

(2) Immediate from taking $\log_3$ of $(2H|h| b^{K_r} 9^{K_r})^2 \le 3^r$ and applying $K_r / r \to 0$.

(3) Write $K = K_r$ and $w = w_r \ge K/5$ (valid for $K \ge 3$). First, $|\mathcal{R}_r^{\mathrm{safe}}(b)| \le |\mathcal{N}_r(b)| \le 4N + 1 \le 5N$, so $M_{\mathrm{ch}} \le 5N / K$. Hence the diagonal terms sum to $M_{\mathrm{ch}} / K \le 5N / K^2$, and the sampling-error terms sum to at most $M_{\mathrm{ch}} \sqrt{5(2H+1)/K} \le 5\sqrt{5(2H+1)} (N/K) K^{-1/2}$.

For the moving-block correlation sum, bound the finite maximum over the **fixed** range $1 \le d \le 2H$ by $\sum_{d=1}^{2H}$, and **interchange the chunk sum with the lag and $d$ sums** (never bounding a growing maximum over $1 \le j < K$ by a single-frequency estimate):

$$
\sum_P \sum_{j=1}^{K-1} \sum_{\substack{n \in P \\ n+j \in P}} \max_{1 \le d \le 2H} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr|
\le \sum_{j=1}^{K-1} \sum_{d=1}^{2H} \sum_P \sum_{\substack{n \in P \\ n+j \in P}} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr|
\le \sum_{j=1}^{K-1} \sum_{d=1}^{2H} \sum_{n \in \mathcal{R}_r^{\mathrm{safe}}(b)} \bigl|M_n\bigl(h d (1 - b^j)\bigr)\bigr|,
$$

because the chunks $P$ are pairwise disjoint, so for each fixed lag $j$ each start $n \in \mathcal{R}_r^{\mathrm{safe}}(b)$ occurs as the earlier index of $(n, n+j) \in P \times P$ in at most one chunk $P$. For every $1 \le j < K$ and $1 \le d \le 2H$, the integer frequency $k_{d, j} := h d (1 - b^j)$ is nonzero and satisfies

$$
1 \le |k_{d, j}| 9^K = |h| d (b^j - 1) 9^K < 2H |h| b^K 9^K \le \sqrt{N}
$$

since $r \ge r_1$. By the single-frequency quantitative moving-block estimate of [LS-28 §3 eq. (1)](../../phase81/Selector/README.md#3-common-moving-block-lemma) at $J = \lceil K^{1/8} \rceil$, there is a constant $C_b > 0$ depending **only on $b$** such that $\sum_{n \in \mathcal{R}_r^{\mathrm{safe}}(b)} |M_n(k_{d, j})| \le C_b N K^{-1/8}$ uniformly across all such $(d, j)$. Summing over the $2H$ values of $d$ and $K - 1$ values of $j$ and multiplying by $2 / K^2$ gives at most $4 H C_b (N / K) K^{-1/8}$. Since $K^{-1} \ll K^{-1/2} \ll K^{-1/8}$, we obtain the first bound of $(3.4)$, and Cauchy–Schwarz across $M_{\mathrm{ch}} \le 5N / K$ chunks gives $\sum_P \sqrt{V_P} \le \sqrt{M_{\mathrm{ch}} \sum_P V_P} = O_{b, H}((N/K) K^{-1/16})$. $\square$

### 3.2 Progression iteration, `w_r ln(2H+1)` cost check, and all-prefix normality under $(\mathrm{S}')$

**Theorem 3.2** (*Lean-supported paper proof; finite cut/prefix/sampling steps in `Phase80SelectorWindow` and `Phase81BlockPartitions`, moving-block bound from LS-28 §3, word frequencies from `Correlations.normal_of_fourier`, joint tuples via External input Kuipers–Niederreiter 1974 Ch. 1 §6 Thm 6.2*). Let $C \subset \mathbb{R}$ be nonempty, compact, and of upper box dimension zero, put $C_0 = C \cup \{0\}$, and let $(K_r)_{r \ge 1}$ be nondecreasing integers with $K_r \ge 3$ satisfying $(\mathrm{S}')$. Then on a single probability-one event $\Omega^{*\prime} \subseteq \Omega$:

1. For every integer base $b \ge 2$, every nonzero integer $h$, and every stratum $(H, u, v)$ ($H \ge 1$, $u \ne v$),
   $$\lim_{M \to \infty}\ \sup_{c \in P(H, u, v)}\ \sup_{y \in C_0}\ \left|\frac{1}{M} \sum_{0 \le n < M} e\!\left(h b^n \Bigl(y + \sum_{i \ge 0} c_i U(D_i)\Bigr)\right)\right| = 0.$$
2. Consequently, for **every** bounded nonconstant integer pattern $c : \mathbb{N} \to \mathbb{Z}$ (chosen after drawing $\omega \in \Omega^{*\prime}$) and every $y \in C_0$, the number $y + \sum_{i \ge 0} c_i U(D_i)$ is absolutely normal, with word-frequency convergence uniform over $y \in C_0$ and $c \in P(H, u, v)$ for each fixed base and word. In particular, $y + U(E_S)$ is absolutely normal for every nonempty proper $S \subset \mathbb{N}$ and $y \in C_0$, and every fixed finite tuple of distinct class sums (or pairwise disjoint nonempty unions not exhausting $\mathbb{N}$) is jointly normal in every integer base $b \ge 2$.

*Proof.* Fix $(b, h, H, u, v)$ and rational $\varepsilon > 0$, and take $r \ge r_1(b, h, H, u, v)$ from Lemma 3.1(2). Write $K = K_r$ and $w = w_r$.

*Step 1: Modulo-9 chunk progressions and filtration nesting.* Split the complete chunks $P_0, \dots, P_{M_{\mathrm{ch}}-1}$ of $\mathcal{R}_r^{\mathrm{safe}}(b)$ into nine progressions $\Pi_a = \{P_c : 0 \le c < M_{\mathrm{ch}},\; c \equiv a \pmod 9\}$ ($0 \le a < 9$). Because $\mathcal{R}_r^{\mathrm{safe}}(b)$ is an interval of consecutive integers, consecutive chunks $P_c$ and $P_{c+9}$ in $\Pi_a$ satisfy $p_{c+9} = p_c + 9K = (p_c + K - 1) + 8K + 1$, where $p_c + K - 1$ is the last observation of $P_c$. Since $\alpha = \log_3 b > 1/2$, [`Phase80SelectorWindow.windowBase_cut_nesting`](../../../NormalityChecker/Phase80SelectorWindow.lean#L441) and monotonicity of $B_\bullet$ give

$$
u_{p_c + K - 1} = B_{p_c + K - 1} + K \le B_{p_c + 9K - 1} - 2K = l_{p_c + 9K - 1} \le l_{p_c + 9K} = l_{p_{c+9}},
$$

so $\mathcal{F}_{u_{p_c + K - 1}} \subseteq \mathcal{F}_{l_{p_{c+9}}}$. Moreover, for every $n \in P_c$, $u_n \le u_{p_c + K - 1}$, so every full block meeting $[1, u_n]$ has first slot $\le u_{p_c + K - 1}$; hence $Y_{P_c}(y'; \bar{c})$ is $\mathcal{F}_{u_{p_c + K - 1}}$-measurable.

*Step 2: Exponential-moment iteration.* Fix a net center $y' \in \mathcal{Y}_r$ and a restriction $\bar{c} \in [-H, H]^w \cap \mathbb{Z}^w$ with $\bar{c}_u \ne \bar{c}_v$. For $\lambda > 0$ and any $t \in [0, 1]$, convexity of $t \mapsto e^{\lambda t}$ yields the chord inequality $e^{\lambda t} \le 1 + (e^\lambda - 1) t$. Since $Y_P(y'; \bar{c}) \in [0, 1]$ and $\mathbb{E}[Y_P \mid \mathcal{F}_{l_p}] \le (\mathbb{E}[Y_P^2 \mid \mathcal{F}_{l_p}])^{1/2} \le \sqrt{V_P}$ by Lemma 3.1(1),

$$
\mathbb{E}\bigl[e^{\lambda Y_P(y'; \bar{c})} \;\big|\; \mathcal{F}_{l_p}\bigr]
\le 1 + (e^\lambda - 1)\sqrt{V_P}
\le \exp\bigl(e^\lambda \sqrt{V_P}\bigr). \tag{3.5}
$$

Because **$V_P$ is deterministic**, iterating conditional expectations backward along $\Pi_a$ via $\mathcal{F}_{u_{\mathrm{last}}(P_c)} \subseteq \mathcal{F}_{l_{\mathrm{first}}(P_{c+9})}$ pulls out the constant factor $\exp(e^\lambda \sqrt{V_P})$ at every step (even conditional on any earlier shell history):

$$
\mathbb{E}\!\left[\exp\!\left(\lambda \sum_{P \in \Pi_a} Y_P(y'; \bar{c})\right)\right]
\le \exp\!\left(e^\lambda \sum_{P \in \Pi_a} \sqrt{V_P}\right)
\le \exp\!\left(e^\lambda \sum_P \sqrt{V_P}\right).
$$

Choose $\lambda = (\ln K)/32 > 0$ ($K \ge 3$), so $e^\lambda = K^{1/32}$ and $e^\lambda \sum_P \sqrt{V_P} = O_{b, H}((N/K) K^{-1/32})$ by $(3.4)$. If $K \sum_P Y_P(y'; \bar{c}) > \varepsilon N$, then $\sum_{P \in \Pi_a} Y_P(y'; \bar{c}) > \varepsilon N / (9K)$ for at least one $a \in \{0, \dots, 8\}$. Since $9 \times 32 = 288$, Markov's inequality and a union bound over $9$ progressions, $e^{H_r}$ net centers $y' \in \mathcal{Y}_r$, and at most $(2H + 1)^w = \exp(w \ln(2H + 1))$ restrictions $\bar{c}$ bound the shell failure event $E_r' = E_r'(b, h, H, u, v, \varepsilon) := \{\exists y' \in \mathcal{Y}_r,\; \exists \bar{c} \in [-H, H]^w \text{ with } \bar{c}_u \ne \bar{c}_v : K \sum_P Y_P(y'; \bar{c}) > \varepsilon N\}$ (putting $E_r' = \varnothing$ for $r < r_1$) by

$$
\mathbb{P}(E_r') \le 9 \exp\!\left(H_r + w_r \ln(2H + 1) - \frac{\varepsilon N \ln K_r}{288 K_r} + O_{b, H}\!\left(\frac{N}{K_r} K_r^{-1/32}\right)\right). \tag{3.6}
$$

*Step 3: Summability and the `w_r ln(2H+1)` restriction cost.* Divide the exponent of $(3.6)$ by $\frac{N \ln K_r}{K_r}$:
- $\frac{K_r H_r}{N \ln K_r} \to 0$ directly by $(\mathrm{S}')$;
- $K_r^{-1/32} / \ln K_r \to 0$ since $K_r \to \infty$;
- For the pattern-restriction cost $w_r \ln(2H + 1)$, recall $w_r \le K_r / 3$ and $K_r = o(r)$ under $(\mathrm{S}')$, while $\ln N = r \ln 3$. Thus for fixed $H$,
  $$w_r \ln(2H + 1) \le \frac{\ln(2H + 1)}{3} K_r = o_H(r) = o_H(\ln N), \qquad \frac{K_r \, w_r \ln(2H + 1)}{N \ln K_r} = o_H\!\left(\frac{r^2}{3^r \ln K_r}\right) \longrightarrow 0. \tag{3.7}$$
  Hence **$w_r \ln(2H + 1)$ forces zero tightening of $(\mathrm{S}')$**: it is already $o_H(\ln N)$, strictly smaller than the $\ln N$ term retained in $(\mathrm{S}')$ (and would vanish under $K_r = o(\sqrt{N \ln N})$, exponentially weaker than $K_r = o(r)$). *(Contrast [LS-29 §2.1](../../phase81/Partitions/README.md#21-comparison-of-births-with-ls-21-ls-18-and-phase-76-prop-12): a hypothetical union bound charging all $\ge (3N-1)/(2 L(3N))$ labels born below $3N$ in an all-thin partition would carry entropy at least of order $N / L(3N)$, forcing $K_r \ll L(3N) \ln L(3N)$ even with the $\ln K_r$ gain — where the B-law itself has class counts $\gg X / (L \ln L) \ggg L(X)$. In the actual B-law only $w_r = o(r)$ labels are active in shell $r$.)*

Consequently, for all sufficiently large $r$, $\mathbb{P}(E_r') \le 9 \exp\bigl(-\frac{\varepsilon N \ln K_r}{576 K_r}\bigr) \le 9 \exp\bigl(-\frac{\varepsilon 3^r}{576 r}\bigr)$, which is summable over $r \ge 1$. By the first Borel–Cantelli lemma, $\Omega^{*\prime} := \bigcap_{b, h, H, u \ne v, \varepsilon \in \mathbb{Q}_{>0}} \liminf_{r \to \infty} (E_r')^c$ has $\mathbb{P}(\Omega^{*\prime}) = 1$.

*Step 4: All prefixes, the last incomplete chunk, and restoration.* Fix $\omega \in \Omega^{*\prime}$, $(b, h, H, u, v)$, and rational $\varepsilon > 0$. For $r \ge r_2(\omega, b, h, H, u, v, \varepsilon)$ where $(E_r')^c$ holds, consider **any** prefix cutoff $t \in \mathbb{N}$ of shell $r$. The intersection $\mathcal{R}_r^{\mathrm{safe}}(b) \cap [0, t)$ is an initial segment of $\mathcal{R}_r^{\mathrm{safe}}(b)$ and therefore decomposes into $m(t) \in \{0, \dots, M_{\mathrm{ch}}\}$ complete chunks $P_0, \dots, P_{m(t)-1}$ plus **at most one** trailing incomplete piece $R(t)$ of cardinality $|R(t)| \le K_r - 1$ (either a strict prefix of $P_{m(t)}$ when $m(t) < M_{\mathrm{ch}}$, or a prefix of the final incomplete chunk $P_{\mathrm{rem}}$ when $m(t) = M_{\mathrm{ch}}$). Because $Y_P \ge 0$ is **nonnegative** and bounds the **uncentered** chunk modulus directly, the triangle inequality gives simultaneously for every $t \in \mathbb{N}$, $y' \in \mathcal{Y}_r$, and $\bar{c}$:

$$
\left|\sum_{n \in \mathcal{R}_r^{\mathrm{safe}}(b),\; n < t} Z_n^{\mathrm{tr}}(y'; \bar{c})\right|
\le \sum_{c=0}^{m(t)-1} K_r Y_{P_c}(y'; \bar{c}) + |R(t)|
\le K_r \sum_{c=0}^{M_{\mathrm{ch}}-1} Y_{P_c}(y'; \bar{c}) + (K_r - 1)
\le \varepsilon N + K_r - 1, \tag{3.8}
$$

requiring **neither** a union bound over $4N + 1$ prefix endpoints **nor** restoration of conditional means $\sum |A_n|$. For arbitrary $c \in P(H, u, v)$ and $y \in C_0$ within $3^{-4N}$ of $y' \in \mathcal{Y}_r$, restoring:
- net Lipschitz error: $|Z_n^{\mathrm{tr}}(y; \bar{c}) - Z_n^{\mathrm{tr}}(y'; \bar{c})| \le 2\pi |h| 3^{3N} 3^{-4N} = 2\pi |h| 3^{-N}$ (`Phase80SelectorWindow.norm_phase_net_le_of_scale`),
- series tail above $u_n$: $|Z_n(y; c) - Z_n^{\mathrm{tr}}(y; \bar{c})| \le 36\pi |h| H 3^{-K_r}$ ([LS-29 §5](../../phase81/Partitions/README.md#5-b4b-the-reduction-theorem), since $u_n + 1 > N$), and
- dropped starts in $\mathcal{N}_r(b) \setminus \mathcal{R}_r^{\mathrm{safe}}(b)$: at most $2(r + 3K_r + 2 + 2w_r) + 2$,

bounds every shell-$r$ partial sum $\bigl|\sum_{n \in \mathcal{N}_r(b),\, n < t} Z_n(y; c)\bigr|$ by

$$
\varepsilon N + (K_r - 1) + 2(r + 3K_r + 2 + 2w_r) + 2 + (4N + 1)\bigl(36\pi |h| H 3^{-K_r} + 2\pi |h| 3^{-N}\bigr) = (\varepsilon + o(1)) N,
$$

uniformly over $c \in P(H, u, v)$, $y \in C_0$, and $t$. Summing shells $r \le R$ ($3^R \le \alpha M < 3^{R+1}$) and letting $\varepsilon \downarrow 0$ exactly as in [LS-29 Theorem 5.1](../../phase81/Partitions/README.md#5-b4b-the-reduction-theorem) proves (1). Item (2) follows from (1) by the exact arguments of [LS-29 Corollary 5.2, §6, and Proposition 7.1](../../phase81/Partitions/README.md#71-joint-normality). $\square$

---

## 4. C3: Worked costs on $\Psi$, carry-over $\Psi^{\mathrm{co}}$, their union, $\theta = 1$, and $C_\gamma$

### 4.1 The fixed grouped images $\Psi$, $\Psi^{\mathrm{co}}$, and their union

Let $T_0 = 1$, $T_{k+1} = 2^{T_k}$, and $L(X) = \min\{k \in \mathbb{N} : X \le T_k\}$ be binary $\log^*$. Let $\Psi$ be the fixed [LS-22 grouped residual image](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out) (groups $g_k$ of residual odds closing at $\min(\max(1, L(m)), k + 1)$ and at tower-range boundaries) and let $\Psi^{\mathrm{co}}$ be its fixed [carry-over variant](../../phase80/Costs/README.md#55-a-carry-over-grouping-removes-the-oscillating-witness) (omitting range-end closures so every closed group $g_k$ with $k \ge 2$ fills to its exact range threshold $L(\max g_k)$; $g_0 = \{1\}$, $g_1 = \{3, 5\}$ is the unique capped group with $k \ge 1$, checker §D.1). Both sets are fixed **before** choosing the schedule and drawing $\omega$.

**Lemma 4.0** (*Paper proof; checker §D.2*). For each of the three fixed compact inputs $C \in \{\Psi,\; \Psi^{\mathrm{co}},\; \Psi \cup \Psi^{\mathrm{co}}\}$ and $C_0 = C \cup \{0\}$,

$$
H_r(C_0) = \ln N_{\mathrm{net}}(C_0, 3^{-4N}) = \bigl(2 \ln 2 + o(1)\bigr) \frac{N}{L(N)} \qquad (N = 3^r,\ r \to \infty). \tag{4.1}
$$

*Proof.* For the **lower bound**, use packing directly inside $\Psi \subseteq C_0$ (or inside $\Psi^{\mathrm{co}} \subseteq C_0$, without assuming monotonicity of internal covering numbers): by [Phase 80 Prop. 3.3 and Prop. 5.6](../../phase80/Costs/README.md#33-the-actual-ls-22-grouped-image-psi), varying the $K_{\Psi}(X')$ group bits started at or below $X' = 4N - c_{4N}$ ($c_{4N} = r + 2$, with later group bits $0$) yields $2^{K_{\Psi}(X')}$ points inside $\Psi \subseteq C_0$ whose first differing group start $m \le X'$ separates every distinct pair by at least $\frac{7}{8} a_m > 2 \cdot 3^{-4N}$. Because no closed ball of radius $3^{-4N}$ centered anywhere in $\mathbb{R}$ (even at external centers in $\Psi^{\mathrm{co}} \cup \{0\}$) can contain two points more than $2 \cdot 3^{-4N}$ apart, $N_{\mathrm{net}}(C_0, 3^{-4N}) \ge 2^{K_{\Psi}(X')}$ (and similarly $\ge 2^{K_{\Psi^{\mathrm{co}}}(X')}$ when $C = \Psi^{\mathrm{co}}$). Missing marks below $X'$ cost $O(L(4N)^2)$ slots and groups cover at most $L(4N)$ slots each, giving $H_r(C_0) \ge \bigl(2 \ln 2 - o(1)\bigr) N / L(4N)$. For the **upper bound**, both rules have at most $\frac{4N + 1}{2(L(4N) - 1)} + O(\ln N + L(4N))$ group starts through $4N$ ([Phase 80 §3.3 and §5.5](../../phase80/Costs/README.md#55-a-carry-over-grouping-removes-the-oscillating-witness)), so $H_r(\Psi), H_r(\Psi^{\mathrm{co}}) \le \bigl(2 \ln 2 + o(1)\bigr) N / L(4N)$. Combining minimal internal $3^{-4N}$-nets of $\Psi$ and $\Psi^{\mathrm{co}}$ with $\{0\}$ covers $\Psi \cup \Psi^{\mathrm{co}} \cup \{0\}$ from inside using at most

$$
N_{\mathrm{net}}(\Psi, 3^{-4N}) + N_{\mathrm{net}}(\Psi^{\mathrm{co}}, 3^{-4N}) + 1 \le 3 \max\bigl(N_{\mathrm{net}}(\Psi, 3^{-4N}), N_{\mathrm{net}}(\Psi^{\mathrm{co}}, 3^{-4N})\bigr)
$$

centers, adding at most $\ln 3 = o(N / L(N))$ to the larger log count. Since $L(N) \le L(4N) \le L(N) + 1$ makes $1 / L(4N) \sim 1 / L(N)$, $(4.1)$ holds with the same leading constant $2 \ln 2$ in all three cases. $\square$

**Theorem 4.1** (*Lean-supported paper proof; checker §D.3*). Fix $C \in \{\Psi,\; \Psi^{\mathrm{co}},\; \Psi \cup \Psi^{\mathrm{co}}\}$ and $C_0 = C \cup \{0\}$.
1. *Power-of-log family ($0 < \theta < 1$).* Fix $0 < \theta < 1$. Put $t_r = L(3^r)$ and
   $$K_r := \max\bigl(3,\; \bigl\lfloor f_\theta(t_r) \bigr\rfloor\bigr),\qquad f_\theta(t) := \begin{cases} 3, & 1 \le t < 3, \\ t (\ln t)^\theta, & t \ge 3. \end{cases} \tag{4.2}$$
   Then $(K_r)_{r \ge 1}$ satisfies $(\mathrm{S}')$, Theorem 3.2 holds on a single probability-one event $\Omega^{*\prime}$ for all of $C_0$, and **deterministically for every $\omega \in \Omega$**:
   - **Uniform upper bound across all classes:**
     $$\sup_{i \ge 0} d_{D_i}(X) \le \bigl(\tfrac{9}{2} + o(1)\bigr) \frac{X}{L(X)\bigl(\ln L(X)\bigr)^\theta} = O\!\left(\frac{X}{L(X)\bigl(\ln L(X)\bigr)^\theta}\right) \qquad (X \to \infty)$$
     (and in fact $\sup_{i \ge 0} d_{D_i}(X) \le (\tfrac{3}{2} + o(1)) \frac{X}{L(X)(\ln L(X))^\theta}$ when the current shell $r$ is counted only through $X$);
   - **Matching order for each fixed class $i \ge 0$ (after its birth):** with $t_i^* = \min\{t \ge 1 : \min(w_t, 3^t) > i\}$ ($t_0^* = 0$), for every fixed $i \ge 0$ and all $X \ge 3^{t_i^* + 1}$,
     $$d_{D_i}(X) \ge \bigl(\tfrac{1}{3} - o(1)\bigr) \frac{X}{L(X)\bigl(\ln L(X)\bigr)^\theta},\qquad \text{so } d_{D_i}(X) = \Theta_i\!\left(\frac{X}{L(X)\bigl(\ln L(X)\bigr)^\theta}\right) = o\!\left(\frac{X}{L(X)}\right);$$
   - **Unborn labels have zero count:** for $3^r \le X < 3^{r+1}$, every label $i \ge w_r$ satisfies $d_{D_i}(X) = 0$, so $\inf_{i \ge 0} d_{D_i}(X) = 0$ at every finite $X \ge 1$ (no common positive lower bound exists across unborn labels).
2. *General $\psi$ family and exact $\psi(t) = o(\ln t)$ criterion for the sub-$X / L(X)$ gain.* More generally, let $\psi : \mathbb{Z}_{\ge 3} \to (0, \infty)$ be any nondecreasing function with $\psi(t) \to \infty$, $\psi(t) \le \ln t$ eventually, and $f_\psi(t) := t \ln t / \psi(t)$ nondecreasing for $t \ge t_0$. Then $K_r := \max(3, \lfloor f_\psi(t_r) \rfloor)$ for $t_r \ge t_0$ (and $K_r := 3$ for $t_r < t_0$) satisfies $(\mathrm{S}')$ and achieves
   $$\sup_{i \ge 0} d_{D_i}(X) = O\!\left(\frac{X \, \psi(L(X))}{L(X) \ln L(X)}\right),\qquad d_{D_i}(X) = \Theta_i\!\left(\frac{X \, \psi(L(X))}{L(X) \ln L(X)}\right) \quad (\text{each fixed } i \ge 0). \tag{4.3}$$
   **Within this family, $(4.3)$ achieves the strictly sub-$X / L(X)$ partition gain $o\bigl(X / L(X)\bigr)$ if and only if $\psi(t) = o(\ln t)$** (for instance $\psi(t) = (\ln t)^{1 - \theta}$ for any $0 < \theta < 1$, recovering (1), or $\psi(t) = \ln \ln t$ for $t \ge 16$, giving $\Theta_i\bigl(X \ln \ln L / (L \ln L)\bigr) = o(X / L)$; by contrast, the boundary choice $\psi(t) = \ln t$ satisfies all hypotheses of $(4.3)$ with $f_\psi(t) = t$ and $K_r = t_r$ eventually, giving $\Theta_i\bigl(X / L(X)\bigr)$).

*Proof.* We prove (2), which includes (1) via $\psi(t) = (\ln t)^{1 - \theta}$ ($\ln 3 > 1 \implies (\ln t)^{1-\theta} \le \ln t$, $\psi(t) / \ln t = (\ln t)^{-\theta} \to 0$, and $f_\theta(t) = t(\ln t)^\theta$ is strictly increasing on $t \ge 3$). Increase $t_0 \ge 3$ if necessary so that $\psi(t) \le \ln t$ and $f_\psi(t) \ge t \ge 3$ also hold for all $t \ge t_0$. Since $t_r = L(3^r)$ is nondecreasing and unbounded with $t_r = O(\ln r)$, $K_r$ is nondecreasing (jumping from $3$ to $\max(3, \lfloor f_\psi(t_0) \rfloor) \ge 3$ at $t_r = t_0$), diverges to $\infty$, and satisfies $K_r \le t_r \ln t_r = O(\ln r \ln \ln r) = o(r)$. Because $t_r \le f_\psi(t_r) \le t_r \ln t_r$ eventually, $\ln K_r = \ln t_r + O(\ln \ln t_r) \sim \ln t_r$. By $(4.1)$,

$$
\frac{K_r (H_r(C_0) + \ln N + 1)}{N \ln K_r}
= \frac{\bigl(t_r \ln t_r / \psi(t_r) + O(1)\bigr) \cdot (2 \ln 2 + o(1))(N / t_r)}{N (\ln t_r + o(\ln t_r))}
= \frac{2 \ln 2 + o(1)}{\psi(t_r)} \longrightarrow 0,
$$

verifying $(\mathrm{S}')$. Next, monotonicity of both $\psi$ and $f_\psi$ forces

$$
1 \le \frac{\psi(t)}{\psi(t - 1)} \le \frac{t \ln t}{(t - 1)\ln(t - 1)} \longrightarrow 1 \qquad (t \to \infty),
$$

whence $f_\psi(t - 1) / f_\psi(t) \to 1$. For $3^r \le X < 3^{r+1}$ with $r$ sufficiently large ($r \ge 4$, so $X \ge 81 > 16$ and $r_* + 1 \le r - 1$ for $r_* := \lfloor r/2 \rfloor$), we have $3^{r_* + 1} \ge \sqrt{3^{r+1}} > \sqrt{X} \ge \log_2 X$ (with equality $3^{r_* + 1} = \sqrt{3^{r+1}}$ when $r$ is odd), so $L(X) - 1 = L(\log_2 X) \le L(3^{r_* + 1}) \le L(3^{r-1}) \le L(3^r) \le L(X)$. Thus $w_{r_* + 1} \sim \frac{1}{3} f_\psi(L(X) - 1) \sim \frac{1}{3} f_\psi(L(X))$ and $w_{r-1} \sim w_r \sim \frac{1}{3} f_\psi(L(X))$. Substituting into [LS-29 Theorem 2.1(3)–(5)](../../phase81/Partitions/README.md#2-b1-partition-structure-and-the-common-count) (`Phase81BlockPartitions.shell_sum_le`: $\sup_i d_{D_i}(X) \le \frac{3}{2}\sqrt{X} + \frac{3X}{2 w_{r_* + 1}} + r + 1$, $d_{D_i}(X) \ge \lfloor 3^{r-1} / w_{r-1} \rfloor > \frac{X}{9 w_{r-1}} - 1$ for $r > t_i^*$, and $d_{D_i}(X) = 0$ for $i \ge w_r$) gives $(4.3)$ and all three count assertions of (1). (Counting shell $r$ only through $j_X = 1 + \lfloor (X - 3^r)/2 \rfloor$ odd slots sharpens $\frac{3X}{2 w_{r_* + 1}}$ to $\frac{X}{2 w_{r_* + 1}} + O(r) \sim \frac{3}{2} X / f_\psi(L(X))$.) Finally, $\frac{X \psi(L(X))}{L(X) \ln L(X)} = \frac{X}{L(X)} \cdot \frac{\psi(L(X))}{\ln L(X)}$ is $o(X / L(X))$ if and only if $\psi(t) / \ln t \to 0$. $\square$

### 4.2 Separate audit of the endpoint $\theta = 1$

**Proposition 4.2** (*Paper proof; checker §D.3*). Let $C \in \{\Psi,\; \Psi^{\mathrm{co}},\; \Psi \cup \Psi^{\mathrm{co}}\}$ and test any endpoint schedule of order $t_r \ln t_r$, say $K_r = \max(3, \lfloor c \, t_r \ln t_r \rfloor)$ with fixed $c > 0$ ($t_r = L(3^r)$).
1. *Violation of $(\mathrm{S}')$.* Since $\ln K_r = \ln t_r + \ln \ln t_r + \ln c + o(1) \sim \ln t_r$, Lemma 4.0 gives
   $$\lim_{r \to \infty} \frac{K_r (H_r(C_0) + \ln N + 1)}{N \ln K_r} = (2 \ln 2) \, c > 0,$$
   so $(\mathrm{S}')$ fails for every $c > 0$.
2. *Failure of the C2 Borel–Cantelli union bound for small $\varepsilon$.* In Theorem 3.2, a single schedule $(K_r)$ must make $(3.6)$ summable for **every** rational tolerance $\varepsilon > 0$. Under $K_r \sim c \, t_r \ln t_r$, the exponent in $(3.6)$ satisfies
   $$H_r(C_0) + w_r \ln(2H + 1) - \frac{\varepsilon N \ln K_r}{288 K_r} + O_{b, H}\!\left(\frac{N}{K_r} K_r^{-1/32}\right)
   = \left(2 \ln 2 - \frac{\varepsilon}{288 c} + o(1)\right) \frac{N}{t_r},$$
   which diverges to $+\infty$ for every $\varepsilon \in \bigl(0, (576 \ln 2) c\bigr)$.
3. *Method floor under $(\mathrm{S}')$.* For **every** compact background with $H_r \ge c_0 N / L(4N)$ ($c_0 > 0$) — including $\Psi$, $\Psi^{\mathrm{co}}$, their union, and the class-sum image of every thin partition layout ([Phase 80 Prop. 5.6](../../phase80/Costs/README.md#56-an-entropy-floor-for-every-thin-layout)) — $(\mathrm{S}')$ forces $K_r = o\bigl(L(N) \ln L(N)\bigr)$, hence $d_{D_i}(X) = \omega\bigl(X / (L(X) \ln L(X))\bigr)$ for every fixed class $i$. Whether $O\bigl(X / (L \ln L)\bigr)$ can be reached or beaten remains **Open**.

### 4.3 The rapid-decay set $C_\gamma$ and why $K_r = o(r)$ cannot improve $\Theta(X / \ln X)$

**Proposition 4.3** (*Paper proof; checker §D.4*). Let $C_\gamma$ be the rapid-decay set of [LS-23](../../phase79/Selection/README.md#3-b2-the-rapid-decay-counterexample), for which $H_r(C_\gamma \cup \{0\}) = (2 \ln 2 + o(1)) \sqrt{N}$ ([Phase 80 Prop. 3.1](../../phase80/Costs/README.md#32-the-rapid-decay-set-c_gamma)).
1. *Why $(\mathrm{S}')$ strictly worsens $C_\gamma$.* Under the original schedule $(\mathrm{S})$ at $K_r = \max(3, \lfloor r / 4 \rfloor)$, [LS-29 §2.2](../../phase81/Partitions/README.md#22-the-rapid-decay-set-c_gamma) already achieves $\sup_i d_{D_i}(X) = O(X / \ln X)$ and $d_{D_i}(X) = \Theta_i(X / \ln X)$ (certified on $3^{40} \le X < 3^{401}$ with $2.221 X/\ln X \le d_{D_0}(X)$ and $\sup_i d_{D_i}(X) \le 25.818 X/\ln X$). By contrast, every $(\mathrm{S}')$ schedule has $w_r \le K_r / 3 = o(r)$, so Theorem 2.1(4) gives $d_{D_i}(X) \ge \lfloor 3^{r-1} / w_{r-1} \rfloor = \omega(X / r) = \omega(X / \ln X)$: $(\mathrm{S}')$ **cannot** improve $\Theta(X / \ln X)$ on $C_\gamma$ because $C_\gamma$ is capped by the deterministic window limit $K_r \le r/4$, not by net entropy $H_r$.
2. *Sufficient caps versus superlinear $K_r / r \to \infty$ barriers under block permutations.* Counting full blocks through the end of shell $r$ ($X = 3^{r+1} - 1$) gives $d_{D_0}(3^{r+1} - 1) \ge \lfloor 3^r / w_r \rfloor$, so achieving $d_{D_0}(X) = o(X / \ln X)$ under the block-permutation law forces $w_r / r \to \infty$, hence **superlinear** $K_r / r \to \infty$. Keeping sufficient hypotheses distinct from proven barriers:
   - *Sufficient cap vs superlinear blow-up in LS-28 §3:* In [LS-28 §3 eq. (1)](../../phase81/Selector/README.md#3-common-moving-block-lemma), the inequality $D_0 9^K \le \sqrt{N} = 3^{r/2}$ (reducing to $K_r \le r / 4$ at $D_0 = 1$) is a **sufficient hypothesis** of the quoted quantitative bound, not a sharp necessary threshold — for instance at $K_r = \lfloor r / 4 \rfloor + 1$ and fixed $D_0 = |hd|$, $9^{K_r} / \sqrt{N} \le 9$, so at $J = \lceil K_r^{1/8} \rceil$ both the denominator-linearization error $\frac{D_0 (r + 2K_r + 2) 9^{K_r}}{w_r N}$ and the mesh-variation term $(J + 1)\sqrt{D_0 9^{K_r} / (K_r \sqrt{N})}$ still vanish. However, **superlinear** $K_r / r \to \infty$ makes $9^{K_r} / N = 3^{2K_r - r} \to \infty$, defeating both error estimates in LS-28 §3.
   - *Growing-lag onset $(3.3)$:* In the C2 two-observation lag estimate, $(3.3)$ requires $r \ge (4 + 2 \log_3 b) K_r + 2 \log_3(2H|h|)$ eventually, which directly excludes $K_r / r \to \infty$ (and any linear ratio $> (4 + 2\log_3 b)^{-1}$).
   - *Upper-cut crossing threshold and safe dropping:* Because $B_n \le x_n - r$ and $x_n < 3N$ for every $n \in \mathcal{N}_r(b)$, the upper bound $u_n < 3N - r + K_r$ is **strict**; at $K_r = r$ one always has $u_n \le x_n < 3N$. For fixed $b$ ($\alpha = \log_3 b$), the last observation $n_{\max} = \max \mathcal{N}_r(b)$ satisfies $x_{n_{\max}} \ge 3N - \alpha$ and $u_{n_{\max}} > 3N - \alpha - r - 2 + K_r$, so **$K_r - r > \alpha + 2$** suffices for crossing $3N$ there. Under the safe rule $\mathcal{R}_r^{\mathrm{safe}}(b)$, crossing starts are simply **dropped** (costing $O(r + K_r + w_r)$ starts per shell, which is $o(N)$ whenever $K_r = o(N)$), so shell-boundary crossing alone proves no impossibility.
   - *Scope:* $\Omega(X / \ln X)$ under $(\mathrm{S})$ and $\omega(X / \ln X)$ under $(\mathrm{S}')$ are **construction- and proof-specific floors** of the LS-28/LS-29/C2 block-permutation method. Whether a new exponential-sum estimate for $K_r \gg r$ or a non-block-permutation partition achieves $o(X / \ln X)$ on $C_\gamma$ remains **Open**.

### 4.4 Construction-specific floors versus universal lower bounds

| Target / Background | LS-27 (Phase 80 indep. bits) | LS-28 (Phase 81 one-per-block selector) | LS-29 (Phase 81 partition under $(\mathrm{S})$) | **This note (Phase 82 partition under $(\mathrm{S}')$)** | Universal lower bound (any valid construction) |
| --- | --- | --- | --- | --- | --- |
| $C_\gamma$ ($H_r \asymp \sqrt{N}$) | $\Theta(X(\ln \ln X)^\theta / \ln X)$ | $\Theta(X / \ln X)$ under $(\mathrm{S})$ | $\Theta_i(X / \ln X)$, uniform $O(X / \ln X)$ | $\omega(X / \ln X)$ ($(\mathrm{S}')$ slower; use LS-29 $(\mathrm{S})$) | Selector, and **each class $D_i$** of any partition serving signed patterns on $C_\gamma$ ($c = -\mathbf{1}_{\{i\}}$): $\log_3(\log_2 X / 4) - O_{D_i}(1)$ ([`LS-23` Thm 3.4](../../phase79/Selection/README.md#36-the-cost-of-any-selector-that-works)) |
| $\Psi$, $\Psi^{\mathrm{co}}$, or $\Psi \cup \Psi^{\mathrm{co}}$ ($H_r \asymp N / L(N)$) | $\Theta(X(\ln L)^{3/4} / L)$; floor $\omega(X / L)$ (`BA-315`) | $\Theta(X / (L(\ln L)^\theta))$ ($0 < \theta < 1$, §6) | $\Theta_i(X g(L) / L) = \omega(X / L)$ | **$\Theta_i\bigl(X / (L(\ln L)^\theta)\bigr)$** ($0 < \theta < 1$) and **$\Theta_i\bigl(X\psi(L)/(L\ln L)\bigr)$** ($\psi \to \infty$, $\psi(t) \le \ln t$), uniform upper $O(\cdot)$; **$= o(X/L)$ iff $\psi(t) = o(\ln t)$** ($\Theta_i(X/L)$ at $\psi(t) = \ln t$) | Selector: $d_D(X) \to \infty$ (plus no finite group-union mod, Phase 79 §5.3 / Phase 80 Prop. 5.5). `Q79` ($d_D \le L$) **Open** |
| Method floor on $\Psi, \Psi^{\mathrm{co}}$ | $\omega(X / L)$ under $(\mathrm{S})$ | $\omega(X / (L \ln L))$ under $(\mathrm{S}')$ | $\omega(X / L)$ under $(\mathrm{S})$ | **$\omega(X / (L \ln L))$** ($\theta = 1$ saturates $(\mathrm{S}')$) | None beyond unboundedness (`Q79` **Open**) |
| Method floor on **every** $C$ | $\omega(X / \ln X)$ | $\Omega(X / \ln X)$ ($K \le r/4$) | $\Omega(X / \ln X)$ (`BA-320`) | $\omega(X / \ln X)$ ($K = o(r)$) | Selector on $\{0\}$ in base $3$: any unbounded budget (`LS-27` §2). All-thin $\log^* X$ partition $\mathcal{T}$: **Open** |

**Explicit separation from $\mathcal{T}$.** Theorem 4.1 transfers the full sub-$X/L(X)$ gain of LS-28 §5 from a single selector to an entire infinite-class partition covering all post-selected bounded nonconstant patterns simultaneously on $\Psi \cup \Psi^{\mathrm{co}} \cup \{0\}$. However, its classes have count $\Theta_i(X / (L(\ln L)^\theta)) \ggg L(X)$, they intersect $\mathrm{Res}$ infinitely often rather than staying inside the LS-22 mark set, and $\Psi, \Psi^{\mathrm{co}}$ must be fixed before the partition is drawn. Both admissible selection (`Q79`) on $\Psi, \Psi^{\mathrm{co}}$ and the original all-thin $\log^* X$ partition problem $\mathcal{T}$ remain **Open**.

---

## 5. C4: Lean 4 candidate theorem signatures for G3

The nine finite declarations below are **Open** candidate theorem signatures for Package G3 (`leanprover/lean4:v4.36.0`), designed for a dedicated module `NormalityChecker.Phase82PartitionCosts` importing `NormalityChecker.Phase80SelectorWindow` and `NormalityChecker.Phase81BlockPartitions`. No `.lean` file is committed in this Wave 1 package folder and no kernel verification is claimed here.

Every boundary condition has been audited against zero denominators and edge indices:
- `perm_exposure_fiber_card` and `perm_exposure_subset_card` hold for all `0 ≤ s ≤ w` (including `T = ∅` and `T = univ`);
- `two_obs_common_slot_phase` formalizes $(2.8)$ whenever `pos m ≤ u_n` and `u_n ≤ u_nj` (independent of `l_nj`);
- `perm_exposure_phase_sum` formalizes the exact fiber sum of Lemma 3.1(iii) over outside-label injections `g : {i : Fin w // i ∉ T} ↪ Fin w` for signed `c : Fin w → ℤ`, signed mode `a : ℤ`, and arbitrary `l_star ∈ T` (including `T.card = 1` and the single-exceptional-label case `T = univ`);
- `sampling_loss_sharp_le` requires `2 ≤ w` and `1 ≤ H` so `w - 1 > 0` and the sharp rational bound $(2.3)$ is nonnegative;
- `chunk_normSq_lag_sum` holds for all `p K : ℕ` (including `K = 0, 1`);
- `chunk_progression_cut_nesting` and `prefix_norm_le_complete_chunks` require `1 ≤ K` where natural-number subtraction `K - 1` or division `M / K` appears;
- `exp_chord_le_of_mem_Icc` takes no `K` parameter and holds for all reals `0 ≤ y ≤ 1`, `0 ≤ v` with `y ≤ v`, and `0 ≤ lam`.

```lean
namespace NormalityChecker.Phase82PartitionCosts

open Finset NormalityChecker.Phase80SelectorWindow

/-- Lemma 3.1(ii) fiber count: for any subset `T` of `Fin w` and any injection `g` of the
outside labels `{i // i ∉ T}` into `Fin w`, exactly `T.card !` permutations extend `g`. -/
theorem perm_exposure_fiber_card {w : ℕ} (T : Finset (Fin w))
    (g : {i : Fin w // i ∉ T} ↪ Fin w) :
    (univ.filter (fun σ : Equiv.Perm (Fin w) =>
      ∀ i : {i : Fin w // i ∉ T}, σ i.1 = g i)).card = T.card.factorial

/-- Lemma 3.1(i) image distribution: for `T, S ⊆ Fin w` both of cardinality `s`,
exactly `s! * (w - s)!` permutations map `T` onto `S`. -/
theorem perm_exposure_subset_card {w s : ℕ} (T S : Finset (Fin w))
    (hT : T.card = s) (hS : S.card = s) :
    (univ.filter (fun σ : Equiv.Perm (Fin w) => T.image σ = S)).card =
      s.factorial * (w - s).factorial

/-- C1 common-slot reduction (2.8): if slot `m` lies at or below `u_n` and `u_n ≤ u_nj`,
its two-observation truncated phase weight reduces to `h * (1 - b ^ j) * b ^ n * a_m`,
independently of any later lower cut `l_nj`. -/
theorem two_obs_common_slot_phase (h : ℤ) (b n j : ℕ) (a_m : ℝ) {pos u_n u_nj : ℤ}
    (h1 : pos ≤ u_n) (h2 : u_n ≤ u_nj) :
    (h : ℝ) * a_m *
        ((if pos ≤ u_n then (b : ℝ) ^ n else 0) -
          (if pos ≤ u_nj then (b : ℝ) ^ (n + j) else 0)) =
      (h : ℝ) * (1 - (b : ℝ) ^ j) * (b : ℝ) ^ n * a_m

/-- Lemma 3.1(iii) exact fiber character sum: on the fiber of permutations extending an
outside injection `g`, if every label in `T.erase l_star` carries integer weight `a`,
the sum of `phase (∑ i, c_i φ(σ i))` factors into `(T.card - 1)!` times a unit phase `Ξ`
times the slot sum of `phase ((c l_star - a) φ m)` over the unexposed slots `Sg`. -/
theorem perm_exposure_phase_sum {w : ℕ} (c : Fin w → ℤ) (φ : Fin w → ℝ)
    (T : Finset (Fin w)) (l_star : Fin w) (hl : l_star ∈ T) (a : ℤ)
    (ha : ∀ i ∈ T.erase l_star, c i = a)
    (g : {i : Fin w // i ∉ T} ↪ Fin w) :
    let Sg : Finset (Fin w) := univ \ univ.image (fun i => g i)
    let Ξ : ℂ := phase (∑ i : {i : Fin w // i ∉ T}, (c i.1 : ℝ) * φ (g i) +
      (a : ℝ) * ∑ k ∈ Sg, φ k)
    ∑ σ ∈ univ.filter (fun σ : Equiv.Perm (Fin w) =>
        ∀ i : {i : Fin w // i ∉ T}, σ i.1 = g i),
      phase (∑ i : Fin w, (c i : ℝ) * φ (σ i)) =
      ((T.card - 1).factorial : ℂ) * Ξ *
        ∑ m ∈ Sg, phase (((c l_star - a : ℤ) : ℝ) * φ m)

/-- Sharpened C1 sampling-loss hierarchy (2.3): improves `(2 H + 1) / w` of
`Phase81BlockPartitions.sampling_loss_lt` to the exact rational envelope and `< 2 H / w`. -/
theorem sampling_loss_sharp_le {w H f : ℕ} (hw : 2 ≤ w) (hH : 1 ≤ H)
    (hf : w ≤ (2 * H + 1) * f) :
    ((w : ℝ) - (f + 1)) / (((f : ℝ) + 1) * ((w : ℝ) - 1)) ≤
      (2 * (H : ℝ) * ((w : ℝ) - 1) - 1) / (((w : ℝ) - 1) * ((w : ℝ) + 2 * H + 1)) ∧
    (2 * (H : ℝ) * ((w : ℝ) - 1) - 1) / (((w : ℝ) - 1) * ((w : ℝ) + 2 * H + 1)) <
      (2 * H : ℝ) / w

/-- C2 chunk squared-norm lag decomposition over `Ico p (p + K)`. -/
theorem chunk_normSq_lag_sum (p K : ℕ) (z : ℕ → ℂ) :
    Complex.normSq (∑ n ∈ Ico p (p + K), z n) =
      ∑ n ∈ Ico p (p + K), Complex.normSq (z n) +
        2 * ∑ j ∈ Ico 1 K, ∑ n ∈ Ico p (p + K - j),
          (z n * starRingEnd ℂ (z (n + j))).re

/-- C2 modulo-9 chunk progression nesting: for `1 ≤ K` and `1 / 2 < α`, the upper cut
at the last start `p + K - 1` of chunk `c` lies at or below the lower cut at the first
start `p + 9 * K` of chunk `c + 9`. -/
theorem chunk_progression_cut_nesting {r p K : ℕ} {α : ℝ} (hK : 1 ≤ K) (hα : 1 / 2 < α) :
    windowBase r (((p + K - 1 : ℕ) : ℝ) * α) + K ≤
      windowBase r (((p + 9 * K : ℕ) : ℝ) * α) - 2 * K

/-- C2 exponential chord and upper-envelope inequality (3.5) on `[0, 1]`. -/
theorem exp_chord_le_of_mem_Icc {y v lam : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (hv : 0 ≤ v) (hyv : y ≤ v) (hlam : 0 ≤ lam) :
    Real.exp (lam * y) ≤ 1 + (Real.exp lam - 1) * v ∧
      1 + (Real.exp lam - 1) * v ≤ Real.exp (Real.exp lam * v)

/-- C2 all-prefix and incomplete-chunk bound (3.8): every prefix of length `t ≤ M`
of a unit-bounded sequence is bounded in norm by the sum of all `M / K` complete
length-`K` chunk norms plus at most `K - 1`. -/
theorem prefix_norm_le_complete_chunks {p₀ M K t : ℕ} (hK : 1 ≤ K) (ht : t ≤ M)
    (z : ℕ → ℂ) (hz : ∀ n, ‖z n‖ ≤ 1) :
    ‖∑ i ∈ range t, z (p₀ + i)‖ ≤
      ∑ c ∈ range (M / K), ‖∑ j ∈ range K, z (p₀ + c * K + j)‖ + ((K - 1 : ℕ) : ℝ)

end NormalityChecker.Phase82PartitionCosts
```

---

## 6. Wave 3 interface record for the combined nonlinear stretch (C §4)

*Status: **Open / Conditional interface specification only.** No statement in §§1–5 assumes Package B. This section records the exact algebraic mechanism and the single analytic premise required from Package B3 so Wave 3 can test the nonlinear slower-width stretch cleanly once B's regular proof stabilizes.*

1. **Why naive B2 linearization at $L_{n+j} = X_{l_{n+j}}$ can fail under $\mathcal{F}_{l_p}$.** By Proposition 2.2(1), for lags $j < K_r$ in every integer base $b \ge 2$, $J_n$ can straddle or (for $b \ge 3$) lie strictly below $l_{n+j}$. Consequently $X_{l_{n+j}}$ **can depend** on $\pi_{J_n}$, so $P(X_{l_{n+j}})$ need **not** be $\mathcal{F}_{l_p}$-measurable and cannot in general be factored out of $\mathbb{E}_{\pi_{J_n}}[\cdot]$ as a known intercept (a constant polynomial is trivially unaffected, whereas already for a scalar singleton $v_0 = 1, v_{i \ge 1} = 0$ and the identity polynomial $P(x) = x$ at a straddling cut $\min J_n < l_{n+j} \le \max J_n$, the exceptional slot can fall on either side of $l_{n+j}$ and change the intercept).
2. **Other-block conditioning and common $\Delta_{J_n}$ subtraction.** For a chunk $P = \{p, \dots, p + K_r - 1\} \subseteq \mathcal{R}_r^{\mathrm{safe}}(b)$ and $n, n + j \in P$ ($1 \le j < K_r$), condition inside $\mathbb{E}[\cdot \mid \mathcal{F}_{l_p}]$ on the $\sigma$-field $\mathcal{G}_{-J_n} := \sigma(\mathcal{F}_{l_p},\; \pi_\beta : \beta \ne J_n)$ revealing every full block other than $J_n$. By $(2.7)$, $J_n \subseteq (l_p, u_n] \subseteq (l_p, u_{n+j}]$, so $\pi_{J_n}$ is independent of $\mathcal{G}_{-J_n}$ and **the identical complete block increment** $\Delta_{J_n} := \sum_{m \in J_n} v_{\pi_{J_n}^{-1}(m)} a_m$ (for bounded integer columns $v_i \in [-H, H]^d$) appears in both truncated vector sums:
   $$X_{u_n} = X_{u_n}^{(-J_n)} + \Delta_{J_n},\qquad X_{u_{n+j}} = X_{u_{n+j}}^{(-J_n)} + \Delta_{J_n}.$$
   Now $P\bigl(X_{u_n}^{(-J_n)}\bigr)$ and $P\bigl(X_{u_{n+j}}^{(-J_n)}\bigr)$ are $\mathcal{G}_{-J_n}$-measurable real intercepts whose **scaled exponentials** $e\bigl(h b^n P(X_{u_n}^{(-J_n)})\bigr)$ and $e\bigl(-h b^{n+j} P(X_{u_{n+j}}^{(-J_n)})\bigr)$ are unit phases that pull out of $\mathbb{E}[\cdot \mid \mathcal{G}_{-J_n}]$ **before** linearizing in $\Delta_{J_n}$ alone.
3. **Later-observation scaled Taylor error with frozen shell slope $g_R = \nabla P(R)$.** Freeze $R = X_{N-1}$ (which is $\mathcal{F}_{N-1}$-measurable, hence known before every chunk in shell $r$). Since $\min J_n > l_n = B_n - 2K_r$, we have $b^n \|\Delta_{J_n}\| \ll_{d, H} 9^{K_r}$ alongside the uniform absolute tail $\|\Delta_{J_n}\| \le 3 H\sqrt{d}\,3^{-N}/N$ and $\|X_{u_{n+j}}^{(-J_n)} - R\| \le 3 H\sqrt{d}\,3^{-N}/N$. At the **later** observation $n + j$, scaling by $b^{n+j} = b^j b^n$ bounds the real argument discrepancy from $g_R \cdot \Delta_{J_n}$ by
   $$b^{n+j}\Bigl|P\bigl(X_{u_{n+j}}^{(-J_n)} + \Delta_{J_n}\bigr) - P\bigl(X_{u_{n+j}}^{(-J_n)}\bigr) - g_R \cdot \Delta_{J_n}\Bigr|
   \ll_{P, d, H} b^{n+j}\Bigl(\|X_{u_{n+j}}^{(-J_n)} - R\| + \tfrac{1}{2}\|\Delta_{J_n}\|\Bigr)\|\Delta_{J_n}\|
   \ll_{P, d, H} \frac{3^{-N}}{N} b^j 9^{K_r}
   \ll_{P, d, H} \frac{3^{-N}}{N} b^{K_r} 9^{K_r},$$
   and multiplying by $2\pi |h|$ gives complex phase error $O_{P, d, H, h}(3^{-N} b^{K_r} 9^{K_r} / N) = O_{P, d, H, h}(3^{-N/2}/N)$ whenever $b^{K_r} 9^{K_r} \le \sqrt{N}$ ($K_r = o(r)$). (Using the uniform absolute bound $\|\Delta_{J_n}\| \ll 3^{-N}/N$ on the second factor avoids an extraneous $9^{2K_r}$ term at early shell starts where $b^{-n} \approx 3^{-N}$.)
4. **$\mathcal{F}_{N-1}$-conditioned iteration on frozen $\eta/2$-regular atoms (keeping $\sup_\xi$ outside $\sum_n$).** For each deterministic restriction, restrict to shell-history atoms passing the **frozen** test $\{|g_R \cdot (v_u - v_v)| \ge \eta / 2\} \in \mathcal{F}_{N-1}$ (the true limit test $|\nabla P(X_\infty) \cdot (v_u - v_v)| \ge \eta$ implies the frozen $\eta/2$ test eventually by the $O_{d, H}(3^{-N})$ tail bound; one **never** conditions on the future limit test). On each such atom, vector pigeonhole on $J_n$ (multiplicity $\ge w_r / (2H + 1)^d$, sampling loss $O_{d, H}(w_r^{-1/2})$) picks a witness in $\{v_u, v_v\}$ differing from the modal column in $g_R$-projection by at least $\eta / 4$, producing retained differences $w' \in [-2H, 2H]^d \cap \mathbb{Z}^d$ with $|g_R \cdot w'| \ge \eta / 4$ and real frequencies $\xi_{w', j}(R) = h (g_R \cdot w')(1 - b^j)$ satisfying $|\xi_{w', j}(R)| \ge \eta / 4$ and $|\xi_{w', j}(R)| 9^{K_r} \le C_{P, d, H, h} b^{K_r} 9^{K_r} \le \sqrt{N}$ eventually. Crucially, one must **not** place $\sup_\xi$ inside the chunk bound: on each $\mathcal{F}_{N-1}$-atom, the slope $g_R$ is **constant across the shell**, while the individual chunk variance bounds $V_P^{\mathrm{nl}}(g_R)$ (which can vary with the chunk $P$) are $\mathcal{F}_{N-1}$-measurable ($\mathcal{F}_{N-1} \subseteq \mathcal{F}_{l_p}$) and pull out step-by-step along every progression $\Pi_a$ when $(3.5)$ is conditioned on $\mathcal{F}_{N-1}$.
5. **Exact analytic premise $(\mathrm{H}_B^{\mathrm{grow}})$ required from Package B3.** Summing over chunks $P$ **for each fixed lag $1 \le j < K_r$ and retained difference $w'$ before taking the supremum over real frequencies**, Wave 3 needs **one** quantitative real-frequency moving-block estimate from Package B3 with fixed lower cutoff $\delta_0 = \eta / 4 > 0$, growing upper range $|\xi| 9^{K_r} \le \sqrt{N}$, and **supremum outside the $n$-sum**:
   $$\sup_{\delta_0 \le |\xi| \le \sqrt{N} 9^{-K_r}} \ \sum_{n \in \mathcal{R}_r^{\mathrm{safe}}(b)} \bigl|M_n(\xi)\bigr| \le C_{b, \delta_0} \, N K_r^{-\kappa} \qquad (\text{for some fixed } \kappa > 0,\text{ e.g. } \kappa = 1/8). \tag{$\mathrm{H}_B^{\mathrm{grow}}$}$$
   If B3 establishes $(\mathrm{H}_B^{\mathrm{grow}})$ with exponent $\kappa > 0$ (whereas qualitative compact-range `o(N)` cancellation on $[\delta_0, D]$ alone gives **no** growing-lag estimate), then $\sum_P \sqrt{V_P^{\mathrm{nl}}(g_R)} = O_{b, \eta, d, H}((N/K_r) K_r^{-\min(\kappa/2,\, 1/4)})$ and $\lambda = \frac{1}{2}\min(\kappa/2, 1/4) \ln K_r$ transfers the $(\mathrm{S}')$ cost bound conditionally to B's regular nonlinear strata (with pattern-restriction cost $d w_r \ln(2H + 1) = o_{d, H}(\ln N)$ adding zero constraint to $(\mathrm{S}')$; full nonlinear conclusions remain conditional on $(\mathrm{H}_B^{\mathrm{grow}})$ and Package B's regular-stratum passage).

---

## 7. Exact replay, Hail receipt, strongest objection, and next test

### 7.1 Checker coverage and local/Hail replay commands

[`checker.py`](checker.py) reads [`inputs.json`](inputs.json) using the Python 3 standard library only (`fractions.Fraction`, `int`, `collections.Counter`, and outward-rounded `decimal.Decimal` brackets inside explicit 100-, 220-, 250-, and 320-digit `localcontext` blocks, with opposite rounding directions on positive denominators and subtrahends, upward evaluation of upper expressions prior to integer floor tests, and certified decrease comparisons of later upper endpoints against earlier lower endpoints). Its `ast_self_audit()` parses its own source file and verifies **zero `assert` statements, zero `float` literals, and zero `float()` calls**, so `-O` executes the exact same `445` `require(...)` calls (this counter counts successful `require` evaluations, including structural markers, rather than enumerated population sizes). All five files in `notes/phase82/Costs/` carry LF endings enforced by [`.gitattributes`](.gitattributes).

```sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
```

- **§A (`C1`):** `1,785` $(w, H)$ pairs verifying the sharp rational hierarchy $(2.3)$ (`159` exact divisibility equalities and single-exceptional-label zero pattern loss); `2,250` exact $\mathbb{Q}(i)$ multi-block history atoms across $4$ blocks (straddling $l_{\mathrm{first}}$, complete $J_n$, straddling $u_n$, straddling $u_{n+j}$) and $3$ early deterministic slots (`360` $= 3 \times 120$ $w=3$ nonconstant cases, `15` $= 3 \times 5$ constant cases, `180` single-exceptional-label cases, `90` negative-$d$ cases, `18` complementary binary truncated-product pairs), `620` exhaustive $w=4$ nonconstant patterns over $[-2, 2]^4$, inactive-disagreement control $(1, 1, 1, -2)$, the $w=6$ abstract unit-sign internal-exposure fixture ($\max_G |\cdot|^2 = 1 > 1/2$, $\mathbb{E}_G|\cdot|^2 = 1/5$ at $d = 1$), and `30` formal $\mathbb{Q}/\mathbb{Z}$ 5-observation chunk convolution atoms (`900` $= 25 \times 36$ ordered terms each; the Gaussian units and formal cut layouts are algebraic test fixtures).
- **§B (`C1a`, `C2`):** `177,204` exact-integer-power full-shell pairs across $b \in \{2, 3, 10, 27\}$ on $(r, K) \in \{(4, 9), (5, 12), (7, 24)\}$ (§B.1), `31,050` certified 220-digit interval pairs across $b \in \{2, 3, 10\}$ on an **interior slice** of $10$ consecutive safe chunks starting near the shell midpoint at $r = 184, K = 46 = r/4$ (without testing alignment to the global first chunk, §B.2), sampled boundary-prefix quotient/remainder checks (up to $7$ prefix lengths per list), 9-chunk progression cut nesting, and (§B.3) exact certification of the $K = 10$ spot check for $b^{K-1} < 3^{2K+2}$ across $2 \le b \le 9$, $(\log_3 2)(K - 1) + 2 < 2\lfloor K/3 \rfloor - 1$ for all $K \ge 102$ (and failure at $K = 101$), thresholds $K \ge 43$ ($b = 10$) and $K \ge 6$ ($b = 27$) for the strict sufficient inequality $b^{K-1} > 3^{2K+2}$ (universal geometric separation in base $27$ already holds at $K = 5$), and `7` global chunk-$0$/chunk-$1$ overlap witnesses at $r = 480$ (320-digit outward brackets for $b \in \{2, 10\}$, exact integers for $b \in \{3, 27\}$).
- **§C (`C2`):** `90` exact minimal shell onsets for $2H|h| b^K 9^K \le \sqrt{3^r}$ across $b \in \{2, 3, 10\}$, `3` linear-cap $K = \lfloor r/4 \rfloor$ failure witnesses, and `9` $(\mathrm{S}')$ slack checks verifying $w_r \ln(2H+1) < \ln N$ and comparing the leading $-\varepsilon N \ln K_r / (288 K_r)$ drift at $\varepsilon = 1/10$ against an explicit $3 \cdot 3^{\lfloor r/2 \rfloor + 1}$ entropy proxy plus $w_r \ln(2H+1)$ (excluding the unspecified $O_{b, H}((N/K_r)K_r^{-1/32})$ moment constant in $(3.6)$).
- **§D (`C3`):** Exact residual stream simulations on all odds through $100{,}001$ (valid because $100{,}001 < 4 \cdot 3^{160} < 2^{256}$ lies below the first possible stage mark $2^{256}$) for LS-22 $\Psi$ (`11,641` groups) and carry-over $\Psi^{\mathrm{co}}$ (`11,640` groups, `1` early capped group $g_1 = \{3, 5\}$, `11,638` full late closed groups, `3` boundary straddles, §D.1); analytic packing/covering union net-entropy brackets for $1 \le r \le 160$ (§D.2); leading $(2\ln 2) K / (t \ln K)$ proxy evaluations (excluding finite entropy corrections) for $\theta \in \{1/4, 1/2, 3/4\}$ on $3 \le t \le 600$, $\psi(t) = \ln \ln t$ on $16 \le t \le 600$, the LS-29 $(\mathrm{S})$ width comparison at $t = 600$, and endpoint $\theta = 1$ saturation/drift controls (§D.3); and $C_\gamma$ $(\mathrm{S})$ envelope bounds plus unborn-label zero-count checks across $40 \le r \le 400$, with the $(\mathrm{S}')$ square-root schedule sampled at $r \in \{49, 100, 225, 400\}$ (§D.4).

### 7.2 Hail replay receipt (`Finite certificate`)

Replayed on 21 December 2026 (`2026-12-21T09:11:30Z`) on the remote Linux verification server **Hail** (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) over `ssh -o BatchMode=yes hail` (never WSL; `~/wave3b-timing` untouched). The exact LF blobs from `notes/phase82/Costs/` were streamed via base64 into an isolated directory created with `set -eu; umask 077; T=$(mktemp -d /tmp/p82c-w3replay.XXXXXXXX); trap cleanup EXIT`, executed under both `python3 -I -B` and `python3 -I -B -O` with empty `stderr`, zero `__pycache__` directories, and exit status `0`, verified byte-for-byte across all three outputs (`cmp plain expected_output.txt`, `cmp opt expected_output.txt`, `cmp plain opt`), and cleaned on exit (verified zero leftover `/tmp/p82c-w3replay.*` directories).

| File (LF blob) | Lines / Bytes | SHA-256 |
| --- | --- | --- |
| `.gitattributes` | `1` line, `14` bytes | `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9` |
| `inputs.json` | `105` lines, `2,923` bytes | `b1cdbe3268a50388fd52f2716c0e06569a001bc01bbbca66215798d1cc1ee142` |
| `checker.py` | `1,424` lines, `59,758` bytes | `72555d5580286b2663c5418d5d357a3e2347120bdcfc2f62d1a4f5b2da29b96a` |
| `expected_output.txt` (`= plain = opt`) | `29` lines, `2,406` bytes | `3fdf87fa5cb2e3aa08fba5c00a3f5d4d3688b9887958e92f83cbd96cdf008bb7` |

### 7.3 Strongest adversarial objection and next decisive test

- **Strongest adversarial objection.** Every normality and $o(X/L(X))$ partition conclusion in Theorems 3.2 and 4.1 relies on applying the **uniform single-frequency quantitative moving-block bound** $\sum_{n \in \mathcal{R}_r^{\mathrm{safe}}(b)} |M_n(k)| \le C_b N K_r^{-1/8}$ of [LS-28 §3 eq. (1)](../../phase81/Selector/README.md#3-common-moving-block-lemma) across growing lag frequencies $k_{d, j} = h d (1 - b^j)$ up to $|k_{d, j}| 9^{K_r} < 2H |h| b^{K_r} 9^{K_r} \le \sqrt{N}$, with an implied constant $C_b$ independent of $k_{d, j}$. While LS-28 §3 was independently reconstructed and reviewed in Phase 81, its stationary-phase integral, residue-mesh total-variation error, and $J = \lceil K^{1/8} \rceil$ endpoint rounding remain prose paper proofs with cross-model review only (not kernel-verified in Lean 4 and without independent human peer review). On the cost side, $(\mathrm{S}')$ still leaves every fixed class of size $\omega(X / (L \ln L))$ on $\Psi$ and $\omega(X / \ln X)$ on every background, so block permutations cannot approach the all-thin $\log^* X$ regime $\mathcal{T}$.
- **Next decisive test.** (1) In Package G3, formalize the nine finite C4 signatures of [§5](#5-c4-lean-4-candidate-theorem-signatures-for-g3) in `NormalityChecker/Phase82PartitionCosts.lean` alongside the endpoint-rounding reduction of LS-28 §3 eq. (1) from the fixed-interval second moment. (2) Once Package B's Wave 2 review settles whether B3 achieves the quantitative growing real-frequency bound $(\mathrm{H}_B^{\mathrm{grow}})$ of [§6](#6-wave-3-interface-record-for-the-combined-nonlinear-stretch-c-4) with a power saving $K_r^{-\kappa}$ ($\kappa > 0$), test the $\mathcal{G}_{-J_n}$ common-$\Delta_{J_n}$ subtraction under $\mathcal{F}_{N-1}$-conditioned iteration in Wave 3 to determine whether polynomial observables inherit the $O(X / (L(\ln L)^\theta))$ partition cost on $\Psi \cup \Psi^{\mathrm{co}}$.

---

## 8. Wave 3 repair log

Repaired against [`reviews/phase82/C-review.md`](../../../reviews/phase82/C-review.md) with zero changes to the LS-29 partition law, full chunk length $K_r$, or concentration exponent:

1. **C1(a) overlap examples & thresholds (`REVISE`):** Replaced the invalid base-$2$ below-cut alignment claim in §0 and Proposition 2.2(1) with the proof that $D < (\log_3 2)(K - 1) + 2 < 2\lfloor K/3 \rfloor - 1 \le a + 2w - 2$ for all $K \ge 102$ (wholly below-cut impossible) together with the uniform existential chunk-$1$ straddling proof ($l_{p_0} = N + 1$, $a = 2w - 1 - A$, $K \ge 93$). Covered all $b \ge 3$ (including $4 \le b \le 9$) via $D \ge K - 2 > 2w - 1$ ($K \ge 4$) and base-$3$ chunk-$1$ wholly below-cut witnesses. Restricted complete window separation $D > 2K$ to $b > 9$ and corrected the universal sufficient thresholds $\alpha(K - 1) > 2K + 2$ from $24, 4$ to **$K \ge 43$** ($b = 10$) and **$K \ge 6$** ($b = 27$), adding finite certificate §B.3 (`checker.py`, `inputs.json`, `expected_output.txt`) including the seven $r = 480$ global chunk-$0$/chunk-$1$ witnesses.
2. **C3a general $\psi$ sub-$X/L$ criterion (`REVISE`):** Kept $(4.3)$ under $\psi(t) \le \ln t$ and added the exact necessary and sufficient hypothesis **$\psi(t) = o(\ln t)$** required for the sub-$X/L(X)$ partition gain $o(X / L(X))$ across §0, Theorem 4.1(2), and the §4.4 table (noting $\psi(t) = \ln t$ gives $K_r = t_r$ eventually and $\Theta_i(X / L(X))$).
3. **C3b deterministic caps, crossing threshold & universal comparison (`REVISE`):** Repaired §0 and Proposition 4.3(2) to distinguish the sufficient cap $D_0 9^K \le \sqrt{N}$ of LS-28 §3 eq. (1) (where $K = \lfloor r/4 \rfloor + 1$ still vanishes at fixed frequency) from the superlinear $K_r / r \to \infty$ required to beat $\Theta(X / \ln X)$ under block permutations (which defeats LS-28 §3's error bounds and $(3.3)$); fixed the upper-cut crossing note ($u_n \le x_n < 3N$ at $K_r = r$; $K_r - r > \alpha + 2$ crosses at $n_{\max}$, and crossing starts are merely dropped by the safe rule); and updated the §4.4 table to record that LS-23 Theorem 3.4 applies to **each** class $D_i$ of any partition serving signed patterns on $C_\gamma$ via $c = -\mathbf{1}_{\{i\}}$.
4. **C1, C2, C3a, C4, §6 & §7 minor revisions (`ACCEPT WITH MINOR REVISIONS`):** Distinguished the uniform stratum envelope $\gamma_{w, H}$ from the zero actual loss $\gamma(\bar{c}) = 0$ of a single exceptional label (§0, §2.1, §2.3); replaced $E_r < 3N$ by $E_r \le 3N$ (§2.1); clarified the $w = 6$ abstract sign fixture at $d = 1$ and the truncated vs full $\ln 2$ complementary product (§2.3); changed thin-partition birth entropy in §3.2 Step 3 to `"at least of order N / L(3N)"`; added the two-point internal-net reverse bound for $C$ vs $C_0$ (§1.1), the $2^{K(4N - c_{4N})}$ packing lower bound directly inside $\Psi \subseteq C_0$ (Lemma 4.0), and $3^{r_* + 1} \ge \sqrt{3^{r+1}}$ avoiding $t_0$ shadowing (Theorem 4.1); removed `exp_chord_le_of_mem_Icc` from the `1 ≤ K` list (§5); qualified §6 (`"can depend"` for the $l_{n+j}$ intercept, exponential unit phases, $|h|$ phase factor, frozen $\eta/2$-regular $\mathcal{F}_{N-1}$-atoms with chunk-dependent $V_P^{\mathrm{nl}}(g_R)$, lag/difference summation before $\sup_\xi$); and tightened outward rounding directions in `checker.py` (§B.2, §D.3, §D.4) and finite-scope descriptions in §7.1.
