# Phase 64 Wave I — Team M: Multibase GF-544 Audit, Shared-Prime Determinant-LCM Laws, and Structural Attack on BA-293 (`W1-M-MultiBase-Neon`)

- **Team / Lane:** Phase 64, Wave I, Team M (`W1-M-MultiBase-Neon`)
- **Worktree / Branch / Base Commit:** `C:\Users\chaos\MathematicsResearch-phase64`, branch `research/phase-64-classical-digit-laws`, base `eb07a77d`
- **Owned Disjoint Deliverables (Pure LF, Zero CR Bytes):**
  1. `notes/phase64/w1-m-multibase-neon.md` (this report)
  2. `scripts/phase64_w1_m_multibase_neon.py` (`41,830` bytes, `936` lines, SHA-256 `4dca7ff85bd120f61b27a28218c4b9a56c39cf1d7a23f1fb08e7803c6e52ec6a`, `13,843` exact zero-float checks, `0` failures under both `python -I -B` and `python -I -B -O`)
- **Primary Sources Audited (Read-Only):** `notes/phase63/w1-f-multibase-rate-astra.md`, `notes/phase63/r1-f-multibase-rate-review-neon.md`, `notes/phase63/w2-ex-multibase-fw-neon.md`, `notes/phase63/r2-ex-multibase-fw-review-astra.md`, `notes/phase63/r2-ex-fw-recheck-astra.md`, `docs/registry/GF.toml` (`GF-536`, `GF-544`), `docs/atlas/barriers.toml` (`BA-286`, `BA-293`), `NormalityChecker/Phase62MultiBaseDiscrepancy.lean`, `NormalityChecker/Phase62MultiBaseLimsup.lean`.
- **Priority, Benchmark, and Review Discipline:** No permanent benchmark status in `BC-01`–`BC-50` or `BF-01`–`BF-27` is changed; no shared files (`GF.toml`, `barriers.toml`, Lean modules) were edited. **Priority is strictly withheld** on all rate, orientation-repair, conditional Diophantine, and Evertse–Ferretti discrepancy overlaps with I. Yaroshevskaya's December 2026 preprints (`Y1`, `Y2`). Cross-model AI review is internal review, not independent human peer review.

---

## Executive Verdict and Result Summary

**Verdict on BA-293:** **No unconditional rate beyond $\Theta(\log\log N)$ is obtained**, and we prove **two sharp structural obstructions** explaining why neither pairwise determinant-LCM spacing nor adaptive Evertse–Ferretti profile discretization can break `BA-293`'s $\Theta(\log\log N)$ ceiling (Theorem M-3). Simultaneously, exploiting nonzero integer determinants $|\Delta| = |p_1 q_2 - p_2 q_1| \ge \gcd(q_1, q_2)$ and shared prime valuations yields **two genuinely new structural theorem families outside `BA-293`** (Theorems M-1 and M-2), a **clean Lean 4 formalization candidate** with zero external inputs, a **new pairwise-coprime alternating-orientation $(6, 12)$ irrational countermodel `x_alt`** tested alongside `x_deep` and `x_term`, and **two concrete metadata/summary audit corrections** to `GF-544` and `BA-293`.

| Result / Deliverable | Core Mathematical Content | Evidence Label |
| :--- | :--- | :--- |
| **§1. GF-544 & Yaroshevskaya Primary Audit** | Evertse–Ferretti (2013) Thm 1.2/2.3 + Lemma 15.3 translation passes; Yaroshevskaya `Y1`/`Y2` & Question 8.5 audited with strict priority withholding; common-horizon comparison of eventual $(2, 3)$ vs. cofinal $(6, 12)$ quantified; two non-mathematical registry/barrier errata logged (`Ann. of Math. 177` pagination `1–59` $\to$ `513–590` in `GF-544`; stale `2R - 1` $\to$ repaired exact `2R` shifted base-12 terminal count for `x_term` in `GF-544` & `BA-293`). Also documents LCM-admissible $D=2$ forward ($> 0.03599$, $> 2.00\times$ `FW-1(4)`) and $D=3$ reverse ($> 0.04934$) EF constant observations (without claiming to break `BA-293`). | Audit + `Paper proof` + `External input` (Evertse–Ferretti; priority withheld on `Y1`/`Y2` overlap) + `Finite certificate` (Audit 1) |
| **Theorem M-1 (§2)** | **Shared-Prime Determinant-LCM Generalized Golden-Ratio & Spanning-Tree Theorem (Lean 4 Formalizable):** Proves $\log\operatorname{lcm}(b^{n_b}, c^{n_c}) \le \max(S_b, S_c) + (\Lambda_{\mathrm{lcm}}(b, c) - 1)\min(S_b, S_c)$ where $\Lambda_{\mathrm{lcm}}(b, c) = 2 - \sum_{p \mid \gcd(b,c)} \min(w_b(p), w_c(p)) \in (1, 2]$ and $\lambda_{\mathrm{lcm}}(b, c) = \frac{1 + \sqrt{4\Lambda_{\mathrm{lcm}} - 3}}{2} \in (1, \varphi]$. Upgrades `GF-536` **`six_ten_fifteen_discrepancy`** by **`+37.54%`** (to $2.858298 > 1/\log\varphi$ via spanning tree $\{\{6, 15\}, \{10, 15\}\}$ — priority unassessed), upgrades `six_twelve_limsup_discrepancy`'s Lean formula directly by **`1.1877x`** (to $0.40066$ via $A: 2 \to \frac{\log 12}{2\log 2}$), and combined with Phase 63's paper-level single-base reverse argument + forward/reverse split reaches $\frac{1}{(\log 12)\log(\log 12/(2\log 2))} > 0.68956$ (`> 2.04x`, clarified per R1-M M1), plus `FW-2A` and `FW-3A` ($\nu = 1$: $(6, 12)$ $0.2265 \to 0.4893$ [`> 2.16x`]). Directly formalizable in Lean 4 via `Phase62MultiBaseDiscrepancy`'s existing 2-tier induction invariant. | `Paper proof` (zero external inputs; `FW-3A` upgrade `Conditional` on Diophantine hypothesis, zero external inputs) + `Finite certificate` (Audit 2) |
| **Theorem M-2 (§3)** | **Successive Equal-Cut Determinant-Valuation Coupling, Distinct-Trough Separation & $O(\log^* X)$ Deep-Trough Ceiling:** Proves exact common-grid denominator lock ($K_{6, 12} = 1 \implies$ every $(6, 12)$ equal cut is strictly $\{2, 3\}$-smooth with exact depths $n = \max(a, b)$, $m = \max(\lceil a/2 \rceil, b)$), exact valuation identity $v_p(u_1 q_2 - u_2 q_1) = \min(e_{1, p}, e_{2, p})$ for $e_{1, p} \ne e_{2, p}$, forced intervening peak bracket $\Omega(N_1^{1-\rho_1}) \le \tilde n_2 < C_1(\log N_2) N_2^{\rho_2}$ between any two distinct troughs, coupled separation law $\frac{\eta_2}{c_\delta}\log N_2 + \log\log N_2 \ge (1 - \rho_1)\log N_1 - O(1)$, **zero-external-input $O(\log^* X)$ ceiling on distinct deep-trough cuts** ($N_2 \ge \exp(N_1^{1-o(1)})$, exact order-sharp via `x_deep` and `x_alt`), and an Evertse–Ferretti $\log\log N_1$-upgraded shallow-trough separation law (with coefficient $1 - 2\theta - o(1)$ for $N_2 \le \exp(N_1^\theta)$ and $1 - o(1)$ for $N_2 \le \exp(N_1^{o(1)})$, clarified per R1-M M2). | Parts 1–2: `Paper proof` (zero external inputs) + `Finite certificate` (Audit 3). Part 3: `Paper proof` + `External input` (Evertse–Ferretti; priority withheld) |
| **Theorem M-3 (§4)** | **Refining BA-293 — Volumetric Profile Obstruction, Pairwise Determinant-LCM Ceiling & Coprime-Alternating Witness `x_alt`:** (1) Proves any adaptive non-uniform box covering of the $(J - 1)$-simplex obeying the negative-weight budget $\sum \eta_g \le r$ requires $\ge \frac{(J-1)^{J-1}}{(J-1)!}((D-1)/r)^{J-1} \ge \frac{1}{2}(2(D-1)/r)^{J-1} = \exp(\Omega(J))$ profiles, locking profile-discretized Subspace proofs to $\Theta(\log\log N)$ even under a 1-exception oracle. (2) Exhibits an alternating geometric cut-scale countermodel obeying EVERY pairwise determinant-LCM constraint at $\lambda < \lambda_{\mathrm{lcm}}(b, c)$ with $M_B(N) = O(1)$. (3) Stress-tests Theorems M-1 & M-2 against `x_deep` and `x_term`, and constructs the explicit pairwise-coprime alternating-orientation $(6, 12)$ irrational **`x_alt`** ($q_{2t-1} = 2^{e_{2t-1}}, q_{2t} = 3^{e_{2t}}$) proving $O(1)$ Bézout $\Delta = 1$ sharpness of the non-divisible determinant term, alternating base-6 / base-12 peak orientations, and simultaneous $(6, 12)$ buffered ultra-deep troughs + alternating $(2, 3)$ single-base collapse + maximal linear $G_d(N_j) = (1 - o(1))N_j$ explosion on common horizons $N_j$. | `Paper proof` (zero external inputs) + `Finite certificate` (Audit 4) |

---

## 1. Clean Audit of GF-544, Evertse–Ferretti (2013), Yaroshevskaya Question 8.5, and Common-Horizon Comparison

### 1.1 Verification of Evertse–Ferretti (2013) Translation and Registry Errata

1. **Mathematical soundness of the Evertse–Ferretti specialization (`External input`, verified in `w1-f`, `r1-f`, `r2-ex-multibase-fw`):**
   - Ground field $\mathbb{Q}$ with normalized places $|\cdot|_\infty$ and $|p|_p = p^{-1}$; dimension $2 \le m \le J$ (both Forward and Reverse exclude $m = 1$, and EF §18 covers $m = 2$).
   - Linear forms at every place $v \in M_{\mathbb{Q}}$ are linearly independent and belong to $\{X_0, \dots, X_{m-1}, \sum_{i=0}^{m-1} X_i\}$ (replacing $X_0$ by $\sum X_i$ only at $\infty$ in Forward and only at the advantaged prime $p$ in Reverse), yielding $\Delta_L = 1$, $H_L = 1$, $r = m + 1 \le R = 2m$, and $C_0 = m^{1/\delta}$.
   - Weights $c_{iv} = (b_{iv} - \mu_v)/C$ satisfy $\sum_{i=0}^{m-1} c_{iv} = 0$, $\sum_{v \in S} \max_i c_{iv} \le 1$, $\delta = 1/(2Cm) \in (0, 1]$, and $H_Q(z) \le Q^{-\delta}$ with $Q = e^{CT} > m^{1/\delta}$ (scale-invariant, no projective height lower bound required).
   - **Height-trap elimination:** Evertse–Ferretti Theorem 1.2 / 2.3 combined with Lemma 15.3 (p. 567 of the published 78-page Annals PDF, SHA-256 `d6caa03fa7a17e162a5843c1152b2dd7b65bf3f5510b8c5fa56cec6c57812937` verified in `r1-f` §4.1) forces the single exceptional subspace $E = T(L, c)$ to be defined by nonempty disjoint-support coordinate sums $\sum_{j \in I_r} z_j = 0$. Both Forward (unique maximal $p$-adic norm at the latest participating group) and Reverse (lowest base power modulo $d$) exclude every nonempty zero subsum, guaranteeing $z \notin E$ without any height bound on $E$.
   - **No $T_0$-dependence:** Because the rounded profile depends only on $(r'_i, d'_i)$ (never on $x, N, T_0, U, B_g$), along any geometric ladder $T_k = T_0(D + 1)^k$, the ratio $\log Q^{(k_{\max})} / \log Q^{(k_{\min})} = (D + 1)^{k_{\max} - k_{\min}}$ cancels $T_0$ identically.
   - **LCM-admissible $D$ observation for $(6, 12)$ (`Paper proof` + Evertse–Ferretti `External input`, priority withheld; audited in Audit 1):** In `w1-f` §6 line 182, the Forward finite-prime sum for row $0$ is $\frac{3}{2} \sum_q \max(w_b(q), w_c(q)) = \frac{3}{2}\Lambda_{\mathrm{lcm}}(b, c)$, which `w1-f` crudely bounded by $3$. Using the exact shared-prime value $\Lambda_{\mathrm{lcm}}(6, 12) = \frac{2\log 2}{\log 12} + \frac{\log 3}{\log 6} \in (1.1710, 1.1711)$ with $U \in [T, \frac{5}{4}T]$ makes **$D = 2$** admissible in Forward $(6, 12)$ (row-0 sum $\le -\frac{15}{8} + \frac{5}{4}\Lambda_{\mathrm{lcm}}(6, 12) < -\frac{3}{8}$, total sum $< -\frac{1}{4}$ with $\eta = 1/(16J)$), giving $b_{\mathrm{fwd}} = 32(2) - 30 = 34$, $4 e b_{\mathrm{fwd}} = 136 e$, and asymptotic Forward constant $\frac{1}{(1 + \log 136)(\log 3)(\log 72)} = 0.035997\ldots > 0.03599$ ($> 2.00\times$ `FW-1(4)`'s $D=5$ bound and $> 61.1\times$ `w1-f`). Likewise, in Reverse $(6, 12)$, since $3\min(w_6(3), w_{12}(2)) = 3 w_{12}(2) > 1.6736$, **$D = 3$** is admissible with $\eta = 1/(16J)$ (row-0 sum $\le \frac{5}{4} - 3 w_{12}(2) < -\frac{3}{8}$), giving $b_{\mathrm{rev}} = 16(3) - 15 = 33$, $4 e b_{\mathrm{rev}} = 132 e$, and Reverse constant $\frac{1}{(1 + \log 132)(\log 4)(\log 12)} = 0.049345\ldots > 0.04934$ ($> 1.44\times$ `FW-1(4)`). Per the Phase 64 brief and Theorem M-3(1), improving $D$ cannot break `BA-293`'s $\Theta(\log\log N)$ ceiling.

2. **Two concrete metadata/summary errata logged for integration (shared files left untouched):**
   - **Erratum 1 (`docs/registry/GF.toml`, line 8387, `GF-544` `inputs`):** Cites `J.-H. Evertse & R. G. Ferretti (2013), Ann. of Math. 177, 1–59`. The published pagination in *Annals of Mathematics* Vol. 177, No. 2 (2013) is **pp. 513–590** (correctly cited in `w1-f` line 110 and `r1-f` line 81).
   - **Erratum 2 (`docs/registry/GF.toml`, line 8383, `GF-544` `statement`, AND `docs/atlas/barriers.toml`, lines 4719–4720, `BA-293` `statement` & `witness_or_bound`):** Both still describe `x_term` as producing `2R − 1 base-12 changes`. In fact, `2R - 1` was the pre-repair unshifted count caught as Major 2 in `r2-ex-multibase-fw-review-astra.md`; the repaired final `w2-ex-multibase-fw-neon.md` (Theorem FW-2D(2), lines 150, 202, 284; verified closed in `r2-ex-fw-recheck-astra.md` line 14 and re-certified in Audit 1 here) shifts the $R$ terminal base-12 spikes by $+2$ to $N_j - L_j + 2 + 2t$, producing **exact `2R`** ordinary base-12 terminal changes inside $[N_j - L_j, N_j)$ in **both** 1-indexed and 0-indexed coordinates (retaining unshifted `2R - 1` only as a negative control).

### 1.2 Yaroshevskaya Primary Audit, Question 8.5 Status, and Strict Priority Withholding

- **Primary records (`External input for attribution`):**
  - **Y1:** I. Yaroshevskaya, *Digit Changes in Several Coprime Bases: Above and at the Critical Ratio*, ResearchGate DOI `10.13140/rg.2.2.14607.21924`, dated 3 December 2026 (DataCite registered 2026-12-03; OpenAlex `W7242512896`).
  - **Y2:** I. Yaroshevskaya, *Digit Changes at the Critical Ratio*, ResearchGate DOI `10.13140/rg.2.2.35110.15686`, text dated 5 December 2026 (DataCite registered 2026-12-11; OpenAlex `W7250369335`).
  - *Access boundary:* Direct automated HTTP requests to ResearchGate PDFs return HTTP 403; DataCite/OpenAlex metadata and web-search primary excerpts independently confirm the DOIs, dates, critical ratio $s/(s-1)$, Section 6 dropping pairwise coprimality to collective $\gcd = 1$ (Theorems 6.11, 6.19, 6.22, 6.25–6.27), and **Question 8.5 verbatim**:
    > *"For multiplicatively independent bases with a common factor, is $(\mathrm{DC}_p(n) + \mathrm{DC}_q(n))/\ln n$ unbounded for every irrational number?"*
- **Question 8.5 status and quantifier precision:**
  - Answered **affirmatively** as a `Paper proof` + `External input` (`GF-536` Schlickewei reverse lemma qualitatively; `GF-544` quantitatively with $\gg \log N \log\log N$ summed DC along cofinal winning horizons $N = \tilde n_j$, plus $\gg (\log\log q)\log\log\log q$ on common-grid rationals addressing Y2 Proposition 6.23).
  - Crucially, Question 8.5 asks for **unboundedness ($\limsup = +\infty$)**, not divergence ($\liminf = +\infty$): for $x = \sum_{j \ge 1} 2^{-h_j}$ with $h_{j+1} = 2^{2^{h_j}}$ (audited on a finite surrogate in Audit 1), at $N_j = \lfloor h_{j+1}/8 \rfloor$ all base-6 digits on $(h_j, N_j]$ and base-12 digits on $(\lceil h_j/2 \rceil, N_j]$ vanish, giving $\mathrm{DC}_6(N_j) + \mathrm{DC}_{12}(N_j) \le 2 h_j = O(\log\log N_j) = o(\log N_j)$, so $\liminf_{n \to \infty} (\mathrm{DC}_6(n) + \mathrm{DC}_{12}(n))/\ln n = 0$!
- **Strict priority withholding:** Because `Y2` (5 Dec 2026) already characterizes collective $\gcd = 1$ for bare digit-change counts, employs minimal true depths with orientation reversal (Theorems 6.19/6.22), and uses quantitative interval counting with rounded profiles (Theorems 6.25–6.27), **priority remains strictly withheld** on all rate bounds, orientation repairs, conditional Diophantine extensions, and Evertse–Ferretti discrepancy results (including the $D=2, 3$ observations in §1.1 and Theorem M-2(3)).

### 1.3 Eventual $(2, 3)$ vs. Cofinal $(6, 12)$ on Common Horizons

Fix an irrational $x \in \mathbb{R} \setminus \mathbb{Q}$ and examine **one common large horizon $N$**:

| Aspect at Common Horizon $N$ | Eventual $(2, 3)$ ($\gcd = 1$) | Cofinal $(6, 12)$ ($\gcd = 6$) |
| :--- | :--- | :--- |
| Equal rational cuts $P_b(U) = P_c(U)$ | **Permanently impossible** once $e^{-U} < \operatorname{dist}(x, \frac{1}{2}\mathbb{Z})$ | **Possible cofinally**; every common-grid cut is strictly $\{2, 3\}$-smooth ($K_{6, 12} = 1$, Theorem M-2(1)) |
| Zero-external-input floor at $N$ itself | **Eventual:** $M_{\{2, 3\}}(N) \ge \frac{1 - o(1)}{(\log 6)\log\varphi} \approx 1.1598$ (`Kernel-verified`, `GF-536`) | **Dichotomy at $N$:** if no equal cut on $[T_0, c_0 N]$, $M_{\{6, 12\}}(N) \ge \frac{1 - o(1)}{(\log 72)\log\lambda_{\mathrm{lcm}}(6,12)} \approx 1.6850$ (Theorem M-1, **larger** than $(2, 3)$!); otherwise $M_{\{6, 12\}}(N)$ can collapse to $O(1/\log N)$ while forcing a peak $M_{\{6, 12\}}(\tilde n) \ge 0.68956$ at an earlier desert left edge $\tilde n < C_1(\log N) N^\rho$ (with no universal lower bound $\tilde n \ge f(N)$ by `FW-2C(5)`) |
| Evertse–Ferretti floor (`External input`, priority withheld) | **Eventual at $N$:** $\ge 0.04294 \log\log N$ (`FW-1(4)`, $D=5$) | **Forward at $N$:** $\ge 0.01799 \log\log N$ ($D=5$) / $\ge 0.03599 \log\log N$ ($D=2$). **Reverse at $\tilde n$:** $\ge 0.03423 \log\log \tilde n$ ($D=5$) / $\ge 0.04934 \log\log \tilde n$ ($D=3$) |
| Simultaneous realization on `x_deep` vs. `x_alt` | On `x_deep` ($q_j = 12^{m_{j-1}} > N_j$), $(2, 3)$ avoids full periods yet still guarantees $M_{\{2, 3\}}(N_j) \gg \log\log N_j$. On **`x_alt`** ($q_j = 2^{e_j}$ or $3^{e_j} \ll N_j$, Theorem M-3(3)), $\min(R_2(N_j), R_3(N_j)) = O(1/\log N_j) \to 0$ (alternating base 2 / base 3 collapse), while the surviving base explodes linearly: **$G_d(N_j; x_{\mathrm{alt}}) = (1 - o(1))N_j$**! | On the **exact same horizons $N_j$** of **`x_alt`**, $M_{\{6, 12\}}(N_j; x_{\mathrm{alt}}) \le \frac{e_j + 1}{(\log N_j)^2} = O(1/\log N_j) \to 0$ (buffered ultra-deep trough), with alternating base-6 / base-12 peaks at $\tilde n_j = e_j$! |

---

## 2. Theorem M-1 — Shared-Prime Determinant-LCM Generalized Golden-Ratio & Spanning-Tree Theorem (`Paper proof`, Zero External Inputs, Lean 4 Formalizable)

### 2.1 Statement

For any multiplicatively independent pair of integer bases $2 \le b < c$ with prime weights $w_d(p) := \frac{v_p(d)\log p}{\log d}$, define the **shared-prime LCM exponent** and **generalized golden ratio**:
$$
\Lambda_{\mathrm{lcm}}(b, c) \;:=\; \sum_{p \mid bc} \max\bigl(w_b(p),\; w_c(p)\bigr) \;=\; 2 - \sum_{p \mid \gcd(b, c)} \min\bigl(w_b(p),\; w_c(p)\bigr) \;\in\; (1, 2],
$$
$$
\lambda_{\mathrm{lcm}}(b, c) \;:=\; \frac{1 + \sqrt{4\Lambda_{\mathrm{lcm}}(b, c) - 3}}{2} \;\in\; (1, \varphi],
$$
the unique positive root of $\lambda^2 - \lambda - (\Lambda_{\mathrm{lcm}}(b, c) - 1) = 0$. (When $\gcd(b, c) = 1$, $\Lambda_{\mathrm{lcm}} = 2$ and $\lambda_{\mathrm{lcm}} = \varphi$.)

> **Theorem M-1 (Shared-Prime Determinant-LCM Forward Law & Spanning-Tree Upgrade — `Paper proof`, zero external inputs, audited in Audit 2).**
> 1. *(Exact 2-Line Subadditivity & Determinant-LCM Separation.)* For all integers $n_b, n_c \ge 0$ with $S_b := n_b \log b$ and $S_c := n_c \log c$,
>    $$
>    \log\operatorname{lcm}(b^{n_b}, c^{n_c}) \;=\; \sum_{p \mid bc} \max\bigl(w_b(p) S_b,\; w_c(p) S_c\bigr) \;\le\; \max(S_b, S_c) + \bigl(\Lambda_{\mathrm{lcm}}(b, c) - 1\bigr)\min(S_b, S_c).
>    $$
>    Consequently, if rounded cuts $r_b(p_b)/((b-1)b^{p_b}) \ne r_c(p_c)/((c-1)c^{p_c})$ are distinct, their nonzero integer determinant $\Delta := r_b(p_b)(c-1)c^{p_c} - r_c(p_c)(b-1)b^{p_b} \in \mathbb{Z} \setminus \{0\}$ is divisible by $\gcd(b^{p_b}, c^{p_c})$ (with $v_p(\Delta) \ge \min(p_b v_p(b), p_c v_p(c))$ for all $p \mid \gcd(b, c)$), forcing a displacement hit in $\{b, c\}$ before log-scale $\max(S_b, S_c) + (\Lambda_{\mathrm{lcm}}(b, c) - 1)\min(S_b, S_c) + \log(2(b-1)(c-1))$.
> 2. *(Spanning-Tree Upgrade for Collective $\gcd(B) = 1$.)* Let $B$ be a finite family of integer bases $\ge 2$ with $\gcd(B) = 1$, and let $\mathcal{T}$ be any spanning tree on $B$ with bottleneck weight $\Lambda_{\mathcal{T}} := \max_{\{b, c\} \in \mathcal{T}} \Lambda_{\mathrm{lcm}}(b, c)$ and $\lambda_{\mathcal{T}} := \frac{1 + \sqrt{4\Lambda_{\mathcal{T}} - 3}}{2}$. For **every** irrational $x \in \mathbb{R} \setminus \mathbb{Q}$,
>    $$
>    \liminf_{N \to \infty} \sum_{d \in B} (\log d)\, R_d(x, N) \;\ge\; \frac{1}{\log \lambda_{\mathcal{T}}}.
>    $$
>    In particular, on **$B = \{6, 10, 15\}$** using the spanning tree $\{\{6, 15\}, \{10, 15\}\}$ (omitting the worst edge $\{6, 10\}$), $\Lambda_{\mathcal{T}} = 2 - \frac{\log 3}{\log 15} \approx 1.594316$, $\lambda_{\mathcal{T}} \approx 1.418867$, and
>    $$
>    \liminf_{N \to \infty} \sum_{d \in \{6, 10, 15\}} (\log d)\, R_d(x, N) \;\ge\; \frac{1}{\log \lambda_{\mathcal{T}}} \;=\; 2.858298\ldots \;>\; 1.3754 \cdot \frac{1}{\log \varphi}
>    $$
>    (**$+37.54\%$** over `GF-535` and `GF-536`'s `six_ten_fifteen_discrepancy`, with zero external inputs).
> 3. *(Unconditional Shared-Prime `limsup` Upgrade for `GF-536`.)* For every multiplicatively independent pair $(b, c)$ and every irrational $x \in \mathbb{R} \setminus \mathbb{Q}$,
>    $$
>    \limsup_{N \to \infty} M_{\{b, c\}}(x, N) \;\ge\; \min\!\left(\frac{1}{(\log(bc))\log\lambda_{\mathrm{lcm}}(b, c)},\;\; \frac{1}{C_{\mathrm{rev}}(b, c)}\right),
>    $$
>    where $C_{\mathrm{rev}}(b, c) = \max\bigl((\log b)\log(w^*(b, c)^{-1}),\; (\log c)\log(w^*(c, b)^{-1})\bigr)$. For **$(6, 12)$**, $\Lambda_{\mathrm{lcm}}(6, 12) = \frac{2\log 2}{\log 12} + \frac{\log 3}{\log 6} \approx 1.171033$, $\lambda_{\mathrm{lcm}}(6, 12) \approx 1.148871$, and the forward branch yields $\frac{1}{(\log 72)\log\lambda_{\mathrm{lcm}}(6, 12)} \approx 1.6849 > \frac{1}{C_{\mathrm{rev}}(6, 12)} \approx 0.68956$, upgrading `GF-536`'s `six_twelve_limsup_discrepancy` from $\frac{1}{(\log 72)\log 2} \approx 0.3373$ to
>    $$
>    \limsup_{N \to \infty} M_{\{6, 12\}}(x, N) \;\ge\; \frac{1}{(\log 12)\log\!\left(\frac{\log 12}{2\log 2}\right)} \;>\; 0.68956
>    $$
>    (**$> 2.04\times$** improvement with zero external inputs).
> 4. *(Direct Upgrades to `FW-2A` and `FW-3A`.)* Replacing $C_{\mathrm{fwd}}(b, c) = (\log(bc))\log 2$ by $C_{\mathrm{fwd}}^{\mathrm{lcm}}(b, c) := (\log(bc))\log\lambda_{\mathrm{lcm}}(b, c)$ upgrades:
>    - **`FW-2A` (Trough-Depth Desert):** $A$ drops from $\max(2, w^*(b,c)^{-1}, w^*(c,b)^{-1})$ to $A_{\mathrm{lcm}} := \max(\lambda_{\mathrm{lcm}}(b, c), w^*(b, c)^{-1}, w^*(c, b)^{-1})$ (for $(6, 12)$, $A$ drops from $2$ to $\frac{\log 12}{2\log 2} \approx 1.79248$, lifting $c_\delta(6, 12)$ by $1.1878\times$).
>    - **`FW-3A` (`Conditional` on $|x - u/q| \ge \exp(-M(\log q)^\nu)$, zero external inputs):** $\liminf M_{\{b, c\}}(N; x) \ge \bigl(C_{\mathrm{fwd}}^{\mathrm{lcm}}(b, c) + \nu C_{\mathrm{rev}}(b, c)\bigr)^{-1}$, upgrading $\nu = 1$ floors on **$(6, 12)$** from $0.22652$ to **$0.48931$** (**$> 2.16\times$**), on **$(6, 10)$** from $0.26922$ to **$0.40561$** (**$> 1.50\times$**), and on **$(4, 6)$** from $0.32474$ to **$0.49725$** (**$> 1.53\times$**).

### 2.2 Proof of Theorem M-1

**Part 1.** Since $b, c$ are multiplicatively independent, their prime-weight vectors $w_b \ne w_c$ both sum to $1$, so $\sum_{p \mid \gcd(b,c)} \min(w_b(p), w_c(p)) \in [0, 1)$ and $\Lambda_{\mathrm{lcm}}(b, c) \in (1, 2]$. Assume without loss of generality $S_b \ge S_c \ge 0$. For every prime $p \mid bc$:
- if $w_b(p) S_b \ge w_c(p) S_c$, then $\max(w_b(p) S_b, w_c(p) S_c) = w_b(p)(S_b - S_c) + w_b(p) S_c \le w_b(p)(S_b - S_c) + \max(w_b(p), w_c(p)) S_c$;
- if $w_b(p) S_b < w_c(p) S_c$, then $\max(w_b(p) S_b, w_c(p) S_c) = w_c(p) S_c \le w_b(p)(S_b - S_c) + \max(w_b(p), w_c(p)) S_c$ since $w_b(p)(S_b - S_c) \ge 0$.

Summing over $p \mid bc$ gives $\log\operatorname{lcm}(b^{n_b}, c^{n_c}) = \sum_p \max(w_b(p) S_b, w_c(p) S_c) \le (S_b - S_c) + \Lambda_{\mathrm{lcm}}(b, c) S_c = S_b + (\Lambda_{\mathrm{lcm}}(b, c) - 1) S_c$. If the rounded cuts at $(p_b, p_c)$ are distinct, then $\Delta = r_b(p_b)(c-1)c^{p_c} - r_c(p_c)(b-1)b^{p_b} \in \mathbb{Z} \setminus \{0\}$ is divisible by $\gcd(b^{p_b}, c^{p_c})$, so $|r_b(p_b)/((b-1)b^{p_b}) - r_c(p_c)/((c-1)c^{p_c})| = |\Delta|/((b-1)(c-1)b^{p_b} c^{p_c}) \ge ((b-1)(c-1)\operatorname{lcm}(b^{p_b}, c^{p_c}))^{-1}$. If no `displacementHit` occurs in base $b$ on $[p_b, k_b]$ ($k_b = \lfloor T/\log b \rfloor$) or base $c$ on $[p_c, k_c]$ ($k_c = \lfloor T/\log c \rfloor$), then no rounded jump occurs on $[p_b, k_b - 1]$ or $[p_c, k_c - 1]$, so the cuts persist through $k_b, k_c$ with distance $\le \frac{1}{2(b-1)b^{k_b}} + \frac{1}{2(c-1)c^{k_c}} < (\frac{b}{2(b-1)} + \frac{c}{2(c-1)}) e^{-T} \le 2 e^{-T}$, forcing $T < \log\operatorname{lcm}(b^{p_b}, c^{p_c}) + \log(2(b-1)(c-1))$.

**Parts 2–4 (2-Tier Induction Invariant).** Put $\lambda = \lambda_{\mathcal{T}}$ (in Part 2) or $\lambda = \lambda_{\mathrm{lcm}}(b, c)$ (in Parts 3–4), so $\lambda^2 = \lambda + (\Lambda - 1)$. Run the exact induction of `Phase62MultiBaseDiscrepancy.lean` lines 390–490 with $Q_j := D \lambda^j$, maintaining at step $j$:
- `hmax`: $z(H, d) \le \lambda Q_j$ for all $d \in B$, and
- `hmin`: $\min(z(H, b), z(H, c)) \le Q_j$ for all distinct $b, c \in B$.

Set $T := \lambda^2 Q_j - D = \lambda Q_j + (\Lambda - 1) Q_j - D$. For every edge $\{b, c\}$ of $\mathcal{T}$ (or the pair $\{b, c\}$ in Parts 3–4), `hmax` and `hmin` yield $\max(S_b, S_c) + (\Lambda - 1)\min(S_b, S_c) + \log(2(b-1)(c-1)) \le T$. In Part 2 ($\gcd(B) = 1$), since $x$ is irrational, for large $T$ all cuts in $B$ cannot coincide (their common reduced denominator would divide $\operatorname{lcm}_{d \in B}(d - 1)$); because $\mathcal{T}$ is connected, some edge $\{b, c\} \in \mathcal{T}$ has distinct cuts at $T$, forcing a new separated hit in $b$ or $c$ at scale $\le T$. Inserting that hit into $H_d$ sets $z(H', d) \le T + D = \lambda^2 Q_j = \lambda Q_{j+1}$ while leaving every $d' \ne d$ at $z(H', d') \le \lambda Q_j = Q_{j+1}$, preserving BOTH `hmax` and `hmin` identically! The remainder of the weighted discrepancy-sum transfer is verbatim `Phase62MultiBaseDiscrepancy.eventually_collective_gcd_weighted_gap` with $\lambda$ in place of $\varphi$. In Part 3, if cuts are eventually distinct on $(b, c)$ this gives the forward bound $(\log(bc)\log\lambda_{\mathrm{lcm}})^{-1}$; if cuts coincide cofinally, `FW-2C(3)`'s reverse valuation ladder at the winning depths $\tilde n_j$ gives $C_{\mathrm{rev}}(b, c)^{-1}$. In Part 4 (`FW-2A` and `FW-3A`), starting the 2-tier induction at $Q_0 = S_0 + D$ (where $z_b, z_c \le Q_0 \le \lambda Q_0$) replaces $\log 2$ by $\log\lambda_{\mathrm{lcm}}(b, c)$ in the forward branch with zero loss. $\square$

### 2.3 Lean 4 Formalizability Blueprint (`Zero External Inputs`)

Theorem M-1 is **directly formalizable in Lean 4** inside `NormalityChecker` with zero external dependencies and standard axioms `[propext, Classical.choice, Quot.sound]`:
1. In `Phase62MultiBaseDiscrepancy.lean`, generalize `Real.goldenRatio` in `exists_packed_hits` (lines 360–490) and `eventually_collective_gcd_weighted_gap` (lines 493–640) to a parameter $\lambda > 1$ satisfying $\lambda^2 = \lambda + (\Lambda - 1)$ (already verified in Audit 2 across 60 steps).
2. Add a 25-line elementary lemma `log_lcm_pow_le` using `Nat.factorization_lcm`, `Nat.factorization_pow`, and `Finset.sum_le_sum` proving Lemma M-1a from `max (a * x) (b * y) ≤ a * (x - y) + max a b * y` (for $y \le x$).
3. Replace the product denominator `(b - 1) * b ^ p * ((c - 1) * c ^ q)` in `common_cutoff_hit` by `(b - 1) * (c - 1) * Nat.lcm (b ^ p) (c ^ q)` using `Nat.gcd_dvd_left` / `Nat.gcd_dvd_right` on the integer determinant $\Delta$, and instantiate on `{6, 10, 15}` (spanning tree `{{6, 15}, {10, 15}}`) and in `Phase62MultiBaseLimsup.lean` on `{6, 12}`.

---

## 3. Theorem M-2 — Successive Equal-Cut Determinant-Valuation Coupling, Distinct-Trough Separation, and $O(\log^* X)$ Deep-Trough Ceiling

### 3.1 Statement

Let $(b, c)$ be a multiplicatively independent pair ($2 \le b < c$) with $\gcd(b, c) \ge 2$. Define the constant non-shared factor
$$
K_{b, c} \;:=\; \gcd(b - 1, c - 1) \cdot \prod_{p \mid (b - 1),\, p \mid c} p^{v_p(b - 1)} \cdot \prod_{p \mid (c - 1),\, p \mid b} p^{v_p(c - 1)}.
$$
(Explicitly: $K_{6, 12} = 1$, $K_{4, 6} = 3$, $K_{6, 10} = 45$.)

> **Theorem M-2 (Successive Equal-Cut Determinant-Valuation Coupling & Distinct-Trough Separation).**
> 1. *(Common-Grid Valuation Lock & Exact Determinant-LCM Coupling — `Paper proof`, zero external inputs, audited in Audit 3.)* Suppose $x \in (0, 1) \setminus \mathbb{Q}$ has two **distinct** equal-cut rational directions $P_b(U_i) = P_c(U_i) = u_i / q_i$ (reduced, $\gcd(u_i, q_i) = 1$) at scales $U_1 < U_2$, with true depths $(n_i, m_i)$ and winning log-depth $\tilde n_i \log d_i = \max(n_i \log b, m_i \log c)$. Then:
>    - Each denominator factors as $q_i = k_i \prod_{p \mid \gcd(b, c)} p^{e_{i, p}}$ with $k_i \mid K_{b, c}$. For **$(6, 12)$**, $K_{6, 12} = 1$, so **every** equal-cut denominator is strictly $\{2, 3\}$-smooth ($q_i = 2^{a_i} 3^{b_i}$) with exact true depths $n_i = \max(a_i, b_i)$ and $m_i = \max(\lceil a_i/2 \rceil, b_i)$.
>    - The nonzero integer determinant $\Delta_{1, 2} := u_1 q_2 - u_2 q_1 \in \mathbb{Z} \setminus \{0\}$ obeys $v_p(\Delta_{1, 2}) \ge \min(e_{1, p}, e_{2, p})$ for every $p \mid \gcd(b, c)$, with **exact equality $v_p(\Delta_{1, 2}) = \min(e_{1, p}, e_{2, p})$ whenever $e_{1, p} \ne e_{2, p}$**.
>    - Dividing $|\Delta_{1, 2}| \ge \gcd(q_1, q_2)$ by $q_1 q_2$ gives
>      $$
>      \log\operatorname{lcm}(q_1, q_2) \;>\; U_1 - \log 2, \qquad \tilde n_2 \log d_2 \;\ge\; \log q_2 - \log(b - 1) \;>\; U_1 - \log\!\left(\frac{q_1}{\gcd(q_1, q_2)}\right) - \log(2(b - 1)).
>      $$
>      Along any divisibility chain $q_1 \mid q_2$ (such as `x_deep`, `x_term`, and $\sum 2^{-h_j}$), the $\log(q_1/\gcd(q_1, q_2))$ loss vanishes identically; for coprime denominators $\gcd(q_1, q_2) = 1$, the loss equals $\log q_1$ and is sharp up to $O(1)$ via Bézout $\Delta = 1$ pairs (Theorem M-3(3)).
> 2. *(Forced Intervening Peak Localization, Coupled Trough-Separation Law & $O(\log^* X)$ Deep-Trough Ceiling — `Paper proof`, zero external inputs, audited in Audit 3.)* Let $N_1 < N_2$ be any two trough horizons of $x \in \mathbb{R} \setminus \mathbb{Q}$ ($\eta_i := M_{(b, c)}(N_i; x) \to 0$) whose desert equal cuts $u_1/q_1 \ne u_2/q_2$ are distinct (using Theorem FW-2A/2C with $\rho_i = (\eta_i + C_3/\log N_i)/c_\delta$, $L_i = C_1(\log N_i) N_i^{\rho_i}$, $R_i = C_2^{-1}\frac{\log b}{\log c} N_i^{1-\rho_i}$). Then for all sufficiently large $N_1 < N_2$:
>    - *(Intervening peak bracket)* The second desert left edge $\tilde n_2$ is trapped strictly between the two troughs:
>      $$
>      \frac{\log b}{\log c} R_1 - \frac{\log c}{\log b} L_1 - O_{b, c}(1) \;\le\; \tilde n_2 \;<\; C_1(\log N_2)\, N_2^{\rho_2},
>      $$
>      forcing a peak $M_{(b, c)}(\tilde n_2; x) \ge \frac{1 - o(1)}{C_{\mathrm{rev}}(b, c)} > 0$ (`Paper proof`, zero external inputs) and $M_{(b, c)}(\tilde n_2; x) \ge \frac{1 - o(1)}{K_{\mathrm{rev}}(b, c)}\log\log \tilde n_2$ (`External input` Evertse–Ferretti; priority withheld).
>    - *(Coupled trough-separation inequality)*
>      $$
>      \frac{\eta_2}{c_\delta(b, c)} \log N_2 + \log\log N_2 \;\ge\; (1 - \rho_1)\log N_1 - O_{b, c, \delta}(1).
>      $$
>    - *(Zero-external-input $O(\log^* X)$ distinct deep-trough ceiling — exact order-sharp!)* For deep troughs $\eta_i \le C_0 / \log N_i$, this forces $N_2 \ge \exp(N_1^{1 - o(1)})$; hence **every** irrational admits at most **$O_{b, c, C_0}(1 + \log^* X)$** distinct deep-trough desert cuts at horizons $N \le X$ (order-sharp via `x_deep` and `x_alt`, which achieve $\Theta(\log^* X)$).
>    - *(Shallow $\alpha$-trough separation)* For $\eta_i \le C_0 (\log N_i)^{-\alpha}$ ($0 < \alpha < 1$), $\log N_2 \ge c (\log N_1)^{\frac{1}{1-\alpha}}$ (at most $O_\alpha(\log\log\log X)$ distinct cuts up to $X$).
> 3. *(Evertse–Ferretti Upgraded Shallow-Trough Separation — `Paper proof` + Evertse–Ferretti `External input`, priority withheld.)* Whenever $\tilde n_2 \ge (\log N_2)^3$ (in particular for every non-super-exponentially spaced distinct trough pair $N_2 \le \exp(N_1^{1/4})$), applying reverse Evertse–Ferretti windows at horizon $N_2$ (spacing $s = \log N_2$) upgrades the separation law by a full $\log\log N_1$ factor:
>    $$
>    \eta_2 \log N_2 \;\ge\; \frac{1 - o(1)}{K_{\mathrm{rev}}(b, c)} (\log N_1)(\log\log N_1).
>    $$

### 3.2 Proof of Theorem M-2

**Part 1.** Since $P_b(U_i) = r_b / ((b-1) b^{n_i}) = P_c(U_i) = r_c / ((c-1) c^{m_i}) = u_i/q_i$ with $\gcd(u_i, q_i) = 1$, we have $q_i \mid \gcd((b-1)b^{n_i}, (c-1)c^{m_i})$. For any prime $p \nmid \gcd(b, c)$: if $p \mid (b-1)$ and $p \mid c$, then $p \nmid b$, so $v_p(q_i) \le v_p(b-1)$; symmetrically if $p \mid (c-1)$ and $p \mid b$, $v_p(q_i) \le v_p(c-1)$; if $p \nmid bc$, $v_p(q_i) \le \min(v_p(b-1), v_p(c-1))$. Hence the non-shared part $k_i$ divides $K_{b, c}$. For $(6, 12)$, $\gcd(5, 11) = \gcd(5, 12) = \gcd(11, 6) = 1$, so $K_{6, 12} = 1$ and $q_i = 2^{a_i} 3^{b_i}$; the minimal integers $n_i, m_i$ with $q_i \mid 6^{n_i}$ and $q_i \mid 12^{m_i}$ are $n_i = \max(a_i, b_i)$ and $m_i = \max(\lceil a_i/2 \rceil, b_i)$.

For $\Delta_{1, 2} = u_1 q_2 - u_2 q_1 \ne 0$, write $q_i = \gcd(q_1, q_2) q'_i$; then $\gcd(q_1, q_2) \mid \Delta_{1, 2}$ immediately gives $v_p(\Delta_{1, 2}) \ge \min(e_{1, p}, e_{2, p})$. If $e_{1, p} < e_{2, p}$, then $p \nmid u_2$ (since $e_{2, p} \ge 1$ and $\gcd(u_2, q_2) = 1$), so $v_p(u_2 q_1) = e_{1, p} < e_{2, p} \le v_p(u_1 q_2)$, yielding exact ultrametric equality $v_p(\Delta_{1, 2}) = e_{1, p}$ (and symmetrically if $e_{2, p} < e_{1, p}$). Finally, $|u_1/q_1 - u_2/q_2| = |\Delta_{1, 2}|/(q_1 q_2) \ge 1/\operatorname{lcm}(q_1, q_2)$, while $|x - u_i/q_i| < e^{-U_i}$ gives $|u_1/q_1 - u_2/q_2| < e^{-U_1} + e^{-U_2} < 2 e^{-U_1}$, hence $\log\operatorname{lcm}(q_1, q_2) > U_1 - \log 2$. Using $\operatorname{lcm}(q_1, q_2) = q_2 \cdot (q_1 / \gcd(q_1, q_2))$ and $q_2 \le (b-1)b^{n_2} \le (b-1)e^{\tilde n_2 \log d_2}$ gives the displayed bound on $\tilde n_2 \log d_2$.

**Part 2.** On Trough 1, `FW-2C(1)–(2)` supplies $U_1 = \lfloor R_1 \rfloor \log b$ and $\log(q_1/\gcd(q_1, q_2)) \le \log q_1 \le \tilde n_1 \log d_1 + \log(b-1) < L_1 \log c + \log(b-1)$. On Trough 2, `FW-2C(1)` gives $\tilde n_2 < L_2 = C_1(\log N_2) N_2^{\rho_2}$. Substituting into Part 1 gives $\tilde n_2 \log c \ge \tilde n_2 \log d_2 > R_1 \log b - L_1 \log c - O_{b,c}(1)$, yielding the intervening peak bracket (and `FW-2C(3)–(4)` supplies both forced peaks at $\tilde n_2$). Since $L_1 = N_1^{o(1)} \ll R_1 = c_2 N_1^{1-\rho_1}$, taking logarithms of $\Omega_{b,c}(N_1^{1-\rho_1}) \le C_1(\log N_2) N_2^{\rho_2}$ yields $\rho_2 \log N_2 + \log\log N_2 \ge (1 - \rho_1)\log N_1 - O_{b,c,\delta}(1)$, which is the coupled separation inequality upon substituting $\rho_2 = (\eta_2 + C_3/\log N_2)/c_\delta$.
- When $\eta_i \le C_0/\log N_i$, $\eta_2 \log N_2 = O(1)$ and $\rho_1 = O(1/\log N_1)$, leaving $\log\log N_2 \ge (1 - o(1))\log N_1$, i.e., $N_2 \ge \exp(N_1^{1-o(1)})$. Iterating $N_{j+1} \ge \exp(N_j^{1/2})$ from $N_1 \ge N_0$ requires at least one exponential tower step per distinct cut, capping the number of distinct deep-trough cuts up to $X$ by $O_{b, c, C_0}(1 + \log^* X)$.
- When $\eta_i \le C_0 (\log N_i)^{-\alpha}$ ($0 < \alpha < 1$), we get $(\log N_2)^{1-\alpha} \ge c (\log N_1)$, so $\log\log N_{j+1} \ge \frac{1}{1-\alpha}\log\log N_j - O(1)$, capping distinct cuts up to $X$ by $O_\alpha(\log\log\log X)$.

**Part 3.** At horizon $N_2$ with $\tilde n_2 \ge (\log N_2)^3$, the winning cut $P_b(U_2) = P_c(U_2)$ has $\tilde n_2 \le N_2$ and $v_p(r_{d_2}) \ge e \sigma \tilde n_2$ (ruling out prime-power $d_2$ for large $\tilde n_2$). Run `w1-f` §§5–7's reverse Evertse–Ferretti windows on $[(\log N_2)^2,\; \frac{\sigma}{2}\tilde n_2 \log d_2]$ with spacing $s = \log N_2$ (reverse performs no merging, needing only $T_0 = (\log N_2)^2 \ge 32 J \log N_2$, automatic for $J = O(\log\log \tilde n_2)$). There are $L_{\mathrm{rev}} = \frac{\log \tilde n_2 - 2\log\log N_2}{\log(D+1)} - O(1)$ geometric windows and at most $2^{H_{\mathrm{rev}} J}$ bad windows; choosing $J = \lfloor (\log_2(\log\tilde n_2 - 2\log\log N_2) - 2\log_2\log\log\tilde n_2)/H_{\mathrm{rev}} \rfloor$ supplies $(1 - o(1))\frac{(\log\tilde n_2 - 2\log\log N_2)\log\log\tilde n_2}{(1 + \log(4(16D-15)))\log(D+1)}$ marks separated by $s = \log N_2$ inside $[\tilde n_2/2, \tilde n_2] \subset [K_{d_2}(N_2), N_2]$. Multiplying by $K_{d_2}(N_2) \sim \frac{\log N_2}{\log d_2}$, dividing by $(\log N_2)^2$, and substituting $\log \tilde n_2 \ge (1 - o(1))\log N_1$ yields Part 3. $\square$

*Structural Remark (`Open`):* Every explicit series built from $\{2, 3\}$-smooth powers (`x_deep`, `x_term`, `x_alt`, $\sum 2^{-h_j}$) satisfies $G_6(N_2; u_1/q_1) = \Theta(N_1)$ empirically, which would force $\log N_2 \ge N_1^{\frac{1}{2-\alpha}}$ and $O(\log^* X)$ distinct cuts even for shallow $\alpha$-troughs. Closing the gap between our proved $O_\alpha(\log\log\log X)$ shallow-trough count and $O(\log^* X)$ is directly equivalent to ruling out $\{2, 3\}$-smooth rationals $u/(2^a 3^b)$ with polylogarithmic digit-change complexity in both base $6$ and base $12$ — an open Erdős–Mahler–Furstenberg-type problem.

---

## 4. Theorem M-3 — Sharpening BA-293: Volumetric Profile Obstruction, Pairwise Determinant-LCM Ceiling, and Countermodels `x_deep`, `x_term`, `x_alt`

### 4.1 Statement

> **Theorem M-3 (Two Structural Obstructions Extending BA-293 & Coprime-Alternating Countermodel `x_alt` — `Paper proof` + `Finite certificate`, zero external inputs, audited in Audit 4).**
> 1. *(Volumetric Simplex-vs-AM-GM-Box Profile-Discretization Obstruction.)* Fix any multiplicatively independent pair $(b, c)$ and window ratio $D > 1$ admissible for Forward ($r := D - \Lambda_{\mathrm{lcm}}(b, c) > 0$) or Reverse ($r := D w^*(d, d') - 1 > 0$). Let $\mathcal{C}$ be **any** finite covering of the ordered $(J - 1)$-simplex $\Delta_{J - 1}(D - 1) := \{1 \le t_1 \le \dots \le t_{J - 1} \le D\}$ by coordinate boxes $\prod_{g = 1}^{J - 1} [a_g, a_g + \eta_g]$ (allowing arbitrary adaptive non-uniform widths $\eta_g > 0$ per box) obeying the negative-weight budget $\sum_{g = 1}^{J - 1} \eta_g \le r$. Then for every $J \ge 2$,
>    $$
>    |\mathcal{C}| \;\ge\; \frac{(J - 1)^{J - 1}}{(J - 1)!} \left(\frac{D - 1}{r}\right)^{J - 1} \;\ge\; \frac{1}{2} \left(\frac{2(D - 1)}{r}\right)^{J - 1} \;=\; \exp\bigl(\Omega_{b, c, D}(J)\bigr)
>    $$
>    (with exact equality at $J = 2, 3$, and strict $> 2(D-1)/r > 2$ exponential base for every admissible $D$ since $\Lambda_{\mathrm{lcm}} > 1$ and $w^* < 1$). Consequently, **even if the Quantitative Subspace Theorem produced at most $1$ exceptional scale per profile AND arbitrary adaptive non-uniform rounding were used**, any profile-discretized geometric-window proof remains permanently locked at `BA-293`'s $\Theta(\log\log N)$ ceiling.
> 2. *(Pairwise Determinant-LCM Rate-Ceiling Countermodel.)* For every multiplicatively independent pair $(b, c)$ and every fixed $\lambda \in (1, \lambda_{\mathrm{lcm}}(b, c))$ (e.g., $\lambda = 3/2$ for $(2, 3)$, $\lambda = 11/10$ for $(6, 12)$), the alternating geometric cut-scale sequence $t_k := t_0 \lambda^k$ ($k \ge 0$) satisfies **every** pairwise determinant-LCM inequality $\log\operatorname{lcm}(b^{n_i}, c^{m_j}) > \min(t_{i+1}, t_{j+1}) - \log 2$ and every shared-prime valuation bound with exponential slack, while having only $\Theta(\log N)$ total marks up to $N$ ($M_{(b, c)}(N) = O(1)$). Thus pairwise determinant-LCM spacing + shared-prime valuations alone cannot force even $\omega(1)$, let alone beat $\Theta(\log\log N)$.
> 3. *(Stress-Tests on `x_deep`, `x_term`, and Explicit Pairwise-Coprime Alternating-Orientation Witness `x_alt`.)*
>    - Both `x_deep` and `x_term` obey divisibility chains $q_j \mid q_{j+1}$ with base $6$ winning every desert left edge; `x_deep` saturates Theorem M-2's $N_2 \ge \exp(N_1^{1-o(1)})$ and $O(\log^* X)$ deep-trough ceiling, while `x_term` obeys Theorem M-2(2)–(3) with exact `2R` shifted base-12 terminal changes.
>    - Define exponents $e_1 := 6$, $e_{j + 1} := 2^{4 e_j}$, pairwise-coprime denominators $q_j := 2^{e_j}$ (odd $j$) and $q_j := 3^{e_j}$ (even $j$), $S_1 := 1 / 2^{e_1}$, and inductively $S_{j + 1} := u_{j + 1} / q_{j + 1}$ where $u_{j + 1}$ is the least integer in $\{\lfloor q_{j+1} S_j \rfloor + 1,\; \lfloor q_{j+1} S_j \rfloor + 2\}$ coprime to $q_{j+1}$. Then $x_{\mathrm{alt}} := \lim_{j \to \infty} S_j \in (0, 1)$ is **irrational**, and along $N_j := 2^{4 e_j - 4} = e_{j+1} / 16$:
>      1. **Pairwise-coprime cuts & sharp determinant bracket:** $\gcd(q_j, q_{j+1}) = 1$ and $1 \le \Delta_{j, j+1} = u_{j+1} q_j - u_j q_{j+1} \le 2 q_j - 1$ (and choosing $e_{j+1}$ in $[E, E + \varphi(q_j)]$ at even $j$ via primitive root $2 \bmod 3^{e_j}$ achieves **exact Bézout $\Delta = 1$**, proving $O(1)$ sharpness of the non-divisible $\log(q_1/\gcd(q_1, q_2))$ term in Theorem M-2(1)).
>      2. **Alternating winning orientations & $\Theta(\log^* X)$ deep troughs:** At every sufficiently large $j$, the desert left edge is $\tilde n_j = e_j$, with **base $6$ winning on odd $j$** ($v_3(r_6) = e_j$) and **base $12$ winning on even $j$** ($v_2(r_{12}) = 2 e_j$), realizing $\Theta(\log^* X)$ distinct buffered ultra-deep $(6, 12)$ troughs ($G_6(N_j), G_{12}(N_j) \le e_j + 1 < 0.90 \log_{12} N_j$ for $j \ge 2$).
>      3. **Exact common-horizon $(2, 3)$ vs. $(6, 12)$ split:** On the **exact same** horizons $N_j$: $M_{(6, 12)}(N_j; x_{\mathrm{alt}}) = O(1/\log N_j) \to 0$; base $2$ collapses on odd $j$ ($G_2(N_j) \le e_j + 1$) and base $3$ collapses on even $j$ ($G_3(N_j) \le e_j + 1$), giving $\liminf R_2 = \liminf R_3 = 0$; yet the surviving base in $(2, 3)$ achieves **maximal linear discrepancy gap** $G_3(N_j; x_{\mathrm{alt}}) = (1 - o(1))N_j$ (odd $j$) and $G_2(N_j; x_{\mathrm{alt}}) = (1 - o(1))N_j$ (even $j$).

### 4.2 Proof of Theorem M-3

**Part 1 (Volumetric Obstruction).** Write $k := J - 1 \ge 1$. The ordered simplex $\Delta_k(D - 1) = \{1 \le t_1 \le \dots \le t_k \le D\}$ has $k$-dimensional Lebesgue volume $\operatorname{Vol}_k(\Delta_k(D - 1)) = \frac{(D - 1)^k}{k!}$. By AM–GM, any coordinate box $B = \prod_{g = 1}^k [a_g, a_g + \eta_g]$ with $\sum_{g = 1}^k \eta_g \le r$ has volume $\operatorname{Vol}_k(B) = \prod_{g = 1}^k \eta_g \le (r/k)^k$. Since $\Delta_k(D - 1) \subseteq \bigcup_{B \in \mathcal{C}} B$, subadditivity of volume gives
$$
|\mathcal{C}| \;\ge\; \frac{(D - 1)^k / k!}{(r / k)^k} \;=\; \frac{k^k}{k!} \left(\frac{D - 1}{r}\right)^k.
$$
By one-line induction, $\frac{1^1}{1!} = 1 = 2^0$ and $\frac{(k+1)^{k+1}}{(k+1)!} / \frac{k^k}{k!} = (1 + 1/k)^k \ge 2$ for all $k \ge 1$, giving $\frac{k^k}{k!} \ge 2^{k - 1}$ (exact equality at $k = 1, 2$). Since $r = D - \Lambda_{\mathrm{lcm}} < D - 1$ (Forward, as $\Lambda_{\mathrm{lcm}} > 1$) and $r = D w^* - 1 < D - 1$ (Reverse, as $w^* < 1$), $\frac{2(D - 1)}{r} > 2$ universally. Thus $|\mathcal{C}| \ge \frac{1}{2} (2(D - 1)/r)^{J - 1} = \exp(\Omega_{b,c,D}(J))$, so even with a $1$-exception-per-profile Subspace oracle, enforcing $|\mathcal{C}| < L = O_B(\log N)$ still forces $J = O_{b,c,D}(\log\log N)$.

**Part 2 (Pairwise Determinant-LCM Ceiling).** Since $1 < \lambda < \lambda_{\mathrm{lcm}}(b, c)$, we have $\lambda^2 < \lambda + (\Lambda_{\mathrm{lcm}}(b, c) - 1)$. Setting $t_k = t_0 \lambda^k$ and alternating bases ($b$ on even $k$, $c$ on odd $k$), at every step $k \ge 1$ the latest two scales are $t_k$ and $t_{k-1}$, and $t_{k+1} = \lambda^2 t_{k-1} < \lambda t_{k-1} + (\Lambda_{\mathrm{lcm}} - 1) t_{k-1} = t_k + (\Lambda_{\mathrm{lcm}} - 1) t_{k-1}$. For any earlier pair $(i, j)$ with $i < j \le k$, $\max(t_i, t_j) = t_j \ge t_{i+1} = \min(t_{i+1}, t_{j+1})$. Thus every pairwise determinant-LCM bound holds with exponential slack, while the number of marks up to scale $N \log c$ is $O(\log N)$, giving $\Phi_{d, \tau_d} = O((\log N)^2)$ and $M_{(b, c)}(N) = O(1)$ by `FW-1(3)`.

**Part 3 (Construction and Proof for `x_alt`).** Because $q_{j+1}$ is a power of $2$ or $3$, at least one of $\{\lfloor q_{j+1} S_j \rfloor + 1, \lfloor q_{j+1} S_j \rfloor + 2\}$ is coprime to $q_{j+1}$, and $q_{j+1} S_j \notin \mathbb{Z}$ since $\gcd(u_j, q_j) = \gcd(q_j, q_{j+1}) = 1$. Hence $0 < S_{j+1} - S_j = \frac{\Delta_{j, j+1}}{q_j q_{j+1}} < \frac{2}{q_{j+1}}$ with $1 \le \Delta_{j, j+1} \le 2 q_j - 1$, making $S_j$ strictly increasing and $x_{\mathrm{alt}} = \lim S_j \in (2^{-6}, 2^{-5}) \subset (0, 1)$ irrational with tail $0 < x_{\mathrm{alt}} - S_j < \frac{3}{q_{j+1}}$. At $N_j = 2^{4 e_j - 4} = e_{j+1}/16$, for every $d \in \{2, 3, 6, 12\}$ and $0 \le k < N_j$, $d^k(x_{\mathrm{alt}} - S_j) < 12^{N_j} \cdot 3 \cdot 2^{-e_{j+1}} < 3 \cdot 2^{-\frac{3}{4} e_{j+1}} =: \varepsilon_j$.
- *In $(6, 12)$:* For $e_j \le k < N_j$, $q_j \mid d^k$, so $\{d^k x_{\mathrm{alt}}\} = d^k(x_{\mathrm{alt}} - S_j) \in (0, \varepsilon_j)$. Arc $[0, \varepsilon_j]$ gives $G_d(N_j; x_{\mathrm{alt}}) \le e_j + N_j \varepsilon_j < e_j + 1$. Since $\log_{12} N_j = \frac{(4 e_j - 4)\log 2}{\log 12} > 1.115 e_j - 1.12 > e_j + 1$ for all $j \ge 2$, this is a buffered ultra-deep trough ($M_{(6, 12)}(N_j) = O(1/\log N_j) \to 0$). Exact true depths of $S_j$ are $(e_j, \lceil e_j/2 \rceil)$ (odd $j$, base 6 wins with $v_3(r_6) = e_j$) and $(e_j, e_j)$ (even $j$, base 12 wins with $v_2(r_{12}) = 2 e_j$). Because $N_{j+1} = 2^{64 N_j - 4}$, `x_alt` realizes $\Theta(\log^* X)$ distinct deep troughs up to $X$.
- *In $(2, 3)$ on the same $N_j$:* On odd $j$ ($q_j = 2^{e_j}$), base 2 has $G_2(N_j) \le e_j + 1$. In base 3, $S_j = u_j / 2^{e_j}$ has exact period $T_j = \operatorname{ord}_{2^{e_j}}(3) = 2^{e_j - 2}$; over one full period, $\{3^k S_j\}$ hits exactly $2$ residues in every block of $8$ consecutive integers modulo $2^{e_j}$ (those $\equiv u_j, 3 u_j \pmod 8$), so one full period has discrepancy $\le 2 / T_j = 8 \cdot 2^{-e_j}$. Since $\varepsilon_j < \frac{1}{2 q_j}$ and $\{3^k S_j\} \in [\frac{1}{q_j}, 1 - \frac{1}{q_j}]$ never wraps around $1$, the tail perturbation shifts $D_{N_j}$ by at most $\frac{2}{T_j} + \frac{2}{N_j}$ (each $\varepsilon_j$-interval holds at most one residue class mod $q_j$). With $T_j / N_j = 4 \cdot 2^{-3 e_j} \to 0$, we obtain $D_{N_j}(x_{\mathrm{alt}}; 3) \le \frac{4}{T_j} + \frac{2 T_j}{N_j} \to 0$, hence $G_3(N_j; x_{\mathrm{alt}}) = (1 - o(1))N_j$. On even $j$ ($q_j = 3^{e_j}$), base 3 collapses ($G_3(N_j) \le e_j + 1$), while $2$ is a primitive root modulo $3^{e_j}$ of order $T_j = 2 \cdot 3^{e_j - 1} < 2^{2 e_j}$ hitting exactly $2$ of every $3$ consecutive residues mod $3^{e_j}$, giving $T_j/N_j < 16 \cdot 2^{-2 e_j} \to 0$, $D_{N_j}(x_{\mathrm{alt}}; 2) \le \frac{4}{T_j} + \frac{2 T_j}{N_j} \to 0$, and $G_2(N_j; x_{\mathrm{alt}}) = (1 - o(1))N_j$.
- *Bézout $\Delta = 1$ saturation:* At even $j$ ($q_j = 3^{e_j}$), because $2$ is a primitive root modulo $3^{e_j}$, any interval $[E, E + \varphi(q_j))$ contains an exponent $a$ with $u_j \cdot 2^a \equiv -1 \pmod{3^{e_j}}$; setting $q_{j+1} = 2^a$ and $u_{j+1} = (u_j q_{j+1} + 1)/q_j$ gives exact $\Delta = u_{j+1} q_j - u_j q_{j+1} = 1$, automatically $\gcd(u_{j+1}, q_{j+1}) = 1$, and $S_{j+1} - S_j = 1/(q_j q_{j+1})$ (audited in Audit 3 for $b = 2, \dots, 6$). $\square$

---

## 5. Exact Zero-Float Verifier Receipt & Evidence Summary (`Finite certificate`)

The standalone zero-float verifier `scripts/phase64_w1_m_multibase_neon.py` uses strictly Python standard-library `{ast, fractions, pathlib, sys}` with exact `int` / `Fraction` arithmetic (zero `math`, zero `float`, zero `complex`, zero `/`, zero `**`, zero `pow()`, zero `assert`, zero dynamic execution). Finite checks certify only the finite instances executed, never the universal infinite-horizon analytic statements.

- **Audit 0 (Self-AST & Controls):** Pure LF (`cr=0`, ends LF), `8,053`-node self-AST scan (`0` violations), `16` negative AST fixtures rejected, in-process & CLI `--fail` controls active under both `-I -B` and `-I -B -O`.
- **Audit 1 (`GF-544`/EF/Y8.5/`2R` — `6` structured cases):** Exact rational brackets for $\Lambda_{\mathrm{lcm}}(6, 12) \in (1.1710, 1.1711)$, LCM-admissible EF Forward $D=2$ ($> 0.03599$, $> 2.00\times$ `FW-1(4)`, $> 61.1\times$ `W1-F`) and Reverse $D=3$ ($> 0.04934$, $> 1.44\times$ `FW-1(4)`), exact `x_term` base-12 terminal count (`2R = 16` shifted in both conventions vs. `2R - 1 = 15` unshifted negative control), and sparse dyadic Q8.5 desert check.
- **Audit 2 (Theorem M-1 — `1,350` grid checks + `60` Lean-4 invariant steps):** Exact Lemma M-1a checks across $(n, m) \in \{0, \dots, 14\}^2$ for all 6 pairs `(2,3), (6,12), (6,10), (4,6), (6,15), (10,15)`; exact rational verifications of `six_ten_fifteen_discrepancy` spanning-tree upgrade ($> 2.858$, $> 1.375\times$ golden ratio), `six_twelve_limsup_discrepancy` upgrade ($> 0.6895$, $> 2.04\times$ `GF-536`), `FW-3A` $\nu = 1$ upgrades (`(6,12) > 0.489`, `(6,10) > 0.405`, `(4,6) > 0.497`), and 30-step 2-tier induction invariant checks for both `(6,12)` and `(6,10,15)`.
- **Audit 3 (Theorem M-2 — `48` smooth depth checks, `1,128` determinant-valuation pairs, `5` exact Bézout $\Delta = 1$ checks, `x_deep` & `x_term` stress tests):** Exact $K_{6,12}=1, K_{4,6}=3, K_{6,10}=45$; all $48$ nontrivial $(a, b) \in \{0,\dots,6\}^2$ exact true depths and $1,128$ distinct pairs verifying $v_p(\Delta) = \min(e_{1,p}, e_{2,p})$ when unequal; `x_deep` ($q_1 \mid q_2 \mid q_3$, $\Delta = q_1$, exact `N=160` gaps cross-checked against `O(N^2)` cyclic-arc scan) and `x_term` ($q_1 \mid q_2$, exact $v_2(\Delta) = 16, v_3(\Delta) = 8$) stress tests; and exact primitive-root Bézout $\Delta = 1$ pairs for $(3^b, 2^a)$, $b = 2..6$.
- **Audit 4 (Theorem M-3 — `76` volumetric checks, `58` pairwise-ceiling checks, `10` `x_alt` common-horizon checks):** Exact $\frac{k^k}{k!} \ge 2^{k-1}$ ($k = 1..50$) and volumetric exponential base $> 2$ across $D = 2..10$; 30-step pairwise determinant-LCM ceiling countermodels at $\lambda = 3/2$ for $(2,3)$ and $\lambda = 11/10$ for $(6,12)$; and exact `Fraction` orbit discrepancy verification on concrete `x_alt` stages — odd horizon $N_1 = 256$ ($q_1 = 2^6, q_2 = 3^{600}$: $G_6 < 7, G_{12} < 4, G_2 < 7$, yet $G_3(256) > 220$) and even horizon $N_2 = 540$ ($q_2 = 3^4, q_3 = 2^{2000}$: $G_6 < 5, G_{12} < 5, G_3 < 5$, yet $G_2(540) > 515$) — cross-checked against `O(N^2)` cyclic-arc scan and exact full-period discrepancy bounds.

### Dual-Mode Replay Provenance Receipt

Executed on Windows (CPython 3.13.13) under both `python -I -B` and `python -I -B -O`:

| Field | Value |
| :--- | :--- |
| Script path | `scripts/phase64_w1_m_multibase_neon.py` |
| Script size / lines / endings | `41,830` bytes / `936` lines / UTF-8 without BOM, pure LF (`cr=0`, ends LF) |
| Script SHA-256 | `4dca7ff85bd120f61b27a28218c4b9a56c39cf1d7a23f1fb08e7803c6e52ec6a` |
| `python -I -B` exit / stderr | `0` / `0` bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) |
| `python -I -B -O` exit / stderr | `0` / `0` bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) |
| `--fail` control (`-I -B` & `-I -B -O`) | exit `1`, stdout `0` bytes, stderr `609` bytes (SHA-256 `834db88c73d0700341ad804410eca5d04c5b4d356563e2d12525516017208596`) |
| Dual-mode stdout identity | `True` (`381` bytes, pure ASCII LF, `cr=0`) |
| Stdout SHA-256 | `bc340bd0e693e843756673bcfb26fe88c4f5ad17f00461a7d506e8dd30e1ea6d` |
| Total exact zero-float checks | `13,843` passed, `0` failed |

Verbatim stdout (`381` bytes, byte-identical under `-I -B` and `-I -B -O`):

```text
PHASE 64 W1-M MULTIBASE NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED
Audit 0 (AST): nodes=8053 negatives_rejected=16 violations=0
Audit 1 (GF-544/EF/Y8.5/2R): cases=6
Audit 2 (M-1 LCM/Tree/Invariant): grid=1350 inv_steps=60
Audit 3 (M-2 Det/Val/Deep/Bezout): smooth=48 det_pairs=1128 bezout=5
Audit 4 (M-3 Vol/Ceil/x_alt): vol=76 ceil=58 xalt=10
TOTAL_EXACT_CHECKS=13843 FAILURES=0
```

### Strict 7-Label Evidence Separation & Open Problems

- **`Kernel-verified`:** Applies strictly to existing Phase 62 Lean 4 theorems in `Phase62MultiBaseDiscrepancy` and `Phase62MultiBaseLimsup`; Theorem M-1's Lean 4 formalization is proposed as a Wave II/III target, not yet kernel-verified.
- **`Paper proof` (zero external inputs):** Theorems M-1(1–3), M-1(4) (`FW-2A` upgrade), M-2(1–2), and M-3(1–3).
- **`Conditional` (`Paper proof`, zero external inputs):** Theorem M-1(4) (`FW-3A` Diophantine upgrade, conditional on $|x - u/q| \ge \exp(-M(\log q)^\nu)$).
- **`Paper proof` + `External input` (Evertse–Ferretti 2013; priority withheld on `Y1`/`Y2` overlap):** §1.1 LCM-admissible $D=2, 3$ observations and Theorem M-2(3).
- **`Finite certificate`:** Section 5 (`scripts/phase64_w1_m_multibase_neon.py`, `13,843` exact checks).
- **`Open`:** (1) Breaking `BA-293`'s $\Theta(\log\log N)$ rate ceiling by a non-profile-discretized / non-window-counting geometric method; (2) closing the gap between our proved $O_\alpha(\log\log\log X)$ shallow-trough count and the $O(\log^* X)$ behavior of $\{2, 3\}$-smooth series (equivalent to ruling out polylogarithmic base-6 digit-change complexity for $\{2, 3\}$-smooth rationals); (3) global historical priority relative to unrefereed preprints `Y1`/`Y2`.
