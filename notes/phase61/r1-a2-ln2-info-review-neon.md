# Phase 61 Cross-Provider Skeptical Referee Report (`R1-A2-Ln2Info-Neon`)

**Target audited:** Track A, Route 2 (`W1-A2-Ln2InfoPeeling`)
- Note: `notes/phase61/w1-a2-ln2-info-astra.md` (28,922 bytes, pure LF, baseline `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`)
- Verifier: `scripts/phase61_w1_a2_ln2_astra.py` (15,311 bytes, pure LF, SHA-256 `d25b4e6ee671ace40a76bfedc86c9bd9539406fda2b579b531a178b1b012f2e1`)

**Verdict:** **Accept with minor fixes**

**Summary:** Every core mathematical derivation, counterexample, asymptotic deduction, and exact finite computation in `W1-A2-Ln2InfoPeeling` checks out under independent re-derivation and exact dual-mode replay. Zero `Critical` and zero `Major` defects were found. Three `Minor` precision issues (quantifier wording for "unbounded windows" in line 84, inline `External input` tags on four paragraphs whose dependencies are declared globally in line 211, and an explicit statement of the $\mu_2(\ln 2 - 4S) = 1$ corollary plus self-audit exponent coverage) and four `Nit` polish items are listed below.

> **Review-status disclaimer:** Cross-provider AI review is an adversarial verification pass and **does not constitute independent human peer review**. No benchmark status updates follow from this note or this review.

---

## 1. Independent Mathematical Verification

### 1.1 Rank Encoding `(G, A, B, V, k)`, Eq. (1), and Boundary Behavior — PASS

- **Shift-order identities (`w1-a2-ln2-info-astra.md`, lines 9–23):** Writing $36g = G + \alpha$ and $36r = B + \beta$ with $\alpha, \beta \in [0, 1)$, Euclidean division by $3$ and $9$ absorbs $\alpha$ and $\beta$ identically for all $\alpha, \beta \in [0, 1)$, including left endpoints $\alpha = 0$ or $\beta = 0$ and negative $B - 4h$:
  - $L_h = \lfloor (36g + 4h)/3 \rfloor \bmod 4 = \lfloor (G + 4h)/3 \rfloor \bmod 4 = \lfloor (A + 4h)/3 \rfloor \bmod 4$ since $G = 12\lfloor G/12\rfloor + A$.
  - $C_h = \lfloor (36r - 4h)/9 \rfloor \bmod 4 = \lfloor (B - 4h)/9 \rfloor \bmod 4$.
  - Bijection with $(A, B)$: $(L_0, L_1 - L_0, L_2 - L_0) \bmod 4$ distinguishes $A = 3q_A + r_A$ across all $q_A \in \{0..3\}$ and $r_A \in \{0, 1, 2\}$ (increments $(1, 2), (1, 3), (2, 3)$ respectively). $C_0 = \lfloor B/9 \rfloor$ fixes the block of nine, and as $h$ runs over $0..8$, $4h \bmod 9$ visits every residue $0..8$ once, locating $B \bmod 9$ uniquely. Knowing $4^n \bmod 9$ is required to normalize physical order $j$ to shift order $h$.
- **Exact match-count formula eq. (1) (lines 25–30):** Writing $B - 4h = 36M + 9c + t$ ($c \in \{0..3\}, 0 \le t < 9$) and $A + B + 1 = 12Q + k$ ($0 \le k < 12$), we obtain
  $$A + 4h = 12(Q - 3M) - 9c + (k - 1 - t) \implies \left\lfloor \frac{A + 4h}{3} \right\rfloor \equiv -3c + \left\lfloor \frac{k - 1 - t}{3} \right\rfloor \equiv c + \left\lfloor \frac{k - 1 - t}{3} \right\rfloor \pmod 4.$$
  Hence $L_h = C_h \iff \lfloor (k - 1 - t)/3 \rfloor \equiv 0 \pmod 4 \iff t \equiv k - 3, k - 2, k - 1 \pmod{12}$. Since $t$ traverses $\{0..8\}$ bijectively as $h$ runs over $\{0..8\}$, intersecting $\{k-3, k-2, k-1\} \bmod 12$ with $\{0..8\}$ gives $\#\{j : L_{n,j} = C_{n,j}\} = \min(k, 12 - k, 3)$ for all $k \in \{0..11\}$. Independently confirmed on all $12 \times 36 \times 3 = 1{,}296$ combinations.
- **Total-phase error and separation thresholds (lines 31–33):** $36u \equiv V + (\alpha + \beta - 1) \pmod{36}$ with $\alpha + \beta - 1 \in [-1, 1)$. For the irrational clock $S$, $\alpha > 0$, so $|\alpha + \beta - 1| < 1$ strictly. Independently checked that this strict inequality is sharp and necessary: on a rational boundary ($g = 0, r = 35/36$ giving $\|3u\| = 1/12$, or $g = 0, r = 11/12$ giving $\|3u\| = 1/4$), one gets $k = 0$ (0 hits) and $k = 10$ (2 hits) respectively, whereas any irrational clock forces $\ge 1$ hit for $\|3u\| \ge 1/12$, $\ge 2$ hits for $\|3u\| \ge 1/6$ (hence for $4/17$-separated rows), and $3$ hits for $\|3u\| \ge 1/4$.
- **BA-268 $V = 0$ on $W_q$ (line 33):** For $q = 3^a > 9$, $2^i s_q = N/q$ has $N \equiv -1 \pmod 3$, so $|N/q - t/36| = |4N - (q/9)t|/(4q) \ge 1/(4q) > 1/(36q)$ (see Nit N1). Writing $36g = G + \alpha$, the distance of $\alpha$ from $\{0, 1\}$ is $\ge 9/q - o(1/q)$, so the exponentially small perturbations $36\epsilon_S$ and $36\eta$ (of either sign) keep $1 - \alpha + 36\eta \in (0, 1)$, forcing $B' = 35 - G$ and $V' = 0$ on every row of every sufficiently late $W_q$.

### 1.2 Four-Way Equivalence, $X_*$ Counterexample, Eq. (2), and Local Bounds — PASS

- **4-way equivalence on proportional intervals (lines 45–54):**
  - $(1) \Leftrightarrow (2)$: $\mathbf{1}_{k_n \ne 0} \le \sum_{j=0}^8 \mathbf{1}_{L_{n,j} = C_{n,j}} \le 3\,\mathbf{1}_{k_n \ne 0}$ by eq. (1). Also confirms $\max_j p_I(j) \ge \Pr_I(k \ne 0)/9$ (line 56).
  - $(3) \Rightarrow (4) \Rightarrow (2)$: Immediate by projection on each $n \bmod 3$ residue class (where $h = 4^n j \bmod 9$ is fixed and the pushforward of $Q_*$ is $U_{\rm off}$) and by taking the diagonal trace.
  - $(1) \Rightarrow (3)$: Weak limits $\mu$ of empirical laws of $(g_n, u_n, n \bmod 3)$ on $\mathbb{T}^2 \times (\mathbb{Z}/3\mathbb{Z})$ are invariant under $T(g, u, t) = (4g, 4u, t+1)$ with $O(1/M)$ endpoint error. Condition (1) and Portmanteau on the closed set $\|3u\| \le 1/12$ put $\mu$-support inside $\bigcap_{r \ge 0} T^{-r}\{\|3u\| \le 1/12\}$. Centered lifts satisfy $|4y_r - y_{r+1}| \le 5/12 < 1$, forcing $y_{r+1} = 4y_r$ and hence $y_0 = 0$, i.e. $u \in \{0, 1/3, 2/3\}$. Base-64 normality of $S$ (Bailey & Borwein 2012, Theorem 1 with $b=2, c=3$, plus standard base-$b \Rightarrow$ base-$b^6$ equivalence, **External input**) and prefix differencing on proportional intervals make the $g$-marginal on each time class $\frac{1}{3}\lambda$. Because $64u \equiv u \pmod 1$ acts as the identity on the support $\{0, 1/3, 2/3\}$, $T^3$-invariance restricts to $\times 64$-invariance of each slice $\nu_{c, t}(\cdot) = \mu(\cdot \times \{c\} \times \{t\}) \le \frac{1}{3}\lambda$. Its $L^\infty$ Radon–Nikodym density has Fourier coefficients $\widehat{\phi}(m) = \widehat{\phi}(64^k m) \to 0$ for $m \ne 0$, so $\nu_{c,t} = w_{c,t}\lambda$. Rank boundaries $36g \in \mathbb{Z}$ have $\lambda$-measure zero, so Portmanteau yields $(A, B) \to Q_*$ separately on each $n \bmod 3$ class. Completely airtight.
- **Information lost by all nine comparisons — $X_*$ ($0^t 1^t$) counterexample (line 58):**
  - Block lengths $2t$ sum to $T(T+1)$, so $N$ lies in block $T = \Theta(\sqrt{N})$. Both digit proportions equal $1/2 + O(N^{-1/2})$ on prefixes and on proportional intervals.
  - For fixed lookahead $h$, at most $O(h\sqrt{N})$ starts in $[0, N)$ lie within $h$ positions of a transition; all other starts have $\{4^n X_*\} \in [0, 4^{-h})$ (for $0^h$) or $[1/3 - \frac{1}{3} 4^{-h}, 1/3]$ (for $1^h$). Hence empirical total phases converge weakly to $(\delta_0 + \delta_{1/3})/2$ on prefixes and proportional intervals.
  - The invariant-submeasure theorem (using Stoneham normality of $S$) forces limiting rank law $Q_*$ and all nine $U_{\rm off}$ limits — identical to $X = 0$ ($D_N = 1$).
  - Discrepancy: $[0, 1/3 + \epsilon)$ has length $1/3 + \epsilon$ and captures mass $1 - o(1)$, giving $\liminf D_N(X_*; 4) \ge 2/3$. Conversely, for any circular arc $J$ (covering both $[0, 1)$ intervals and their complements): if $J$ meets both small neighborhoods $U_0, U_1$, then $|J| \ge 1/3 - 2\delta$ so $\mu_N(J) - |J| \le 2/3 + 2\delta$; if $J$ meets at most one, $\mu_N(J) \le 1/2 + o(1) < 2/3$. Taking complements handles both signs, proving $D_N(X_*; 4) \to 2/3$. Airtight.
- **Complete prefix test eq. (2) retaining $\lfloor G/12 \rfloor$ (lines 60–67):**
  - Since $0 \le D_N \le 1$, $D^-(X; 4) = 1 \iff D_N(X; 4) \to 1$.
  - ($D_N \to 1 \Rightarrow \max_{t \in \{0,12,24\}} f_{[0, N)}(t) \to 1$): Near-extremizing arcs (taking complements for negative discrepancy) have $\ell_j + v_j \to 0$, forcing any subsequential weak limit $\mu^u$ to be $\delta_c$, which $4\times$-invariance forces into $c \in \{0, 1/3, 2/3\}$. With $\mu^g = \lambda$ (Stoneham normality), $\mu = \lambda \times \delta_c$. Every $(g, c)$ with $36g \notin \mathbb{Z}$ lies in the open interior of $\{V = 36c\}$, so Portmanteau gives $f_{[0, N_j)}(36c) \to 1$.
  - ($\max_{t \in \{0,12,24\}} f_{[0, N)}(t) \to 1 \Rightarrow D_N \to 1$): Along a convergent subsequence with constant maximizing $t = 36c$, $V = t$ confines $u$ to the closed tube $\operatorname{dist}(u, c) \le 1/36$. Invariance and expansion ($|4y_r - y_{r+1}| \le 5/36 < 1$) force $\mu^u = \delta_c$. Short neighborhoods $(c - \epsilon, c + \epsilon)$ (or the complement $[\epsilon, 1 - \epsilon) \subset [0, 1)$ when $c = 0$) force $D_N \to 1$. Notice necessity is specific to prefixes; sufficiency extends to proportional intervals.
- **Quantitative local bounds (line 69):**
  - At cost $\ell + v < 1/4$, for $N > 2$ the arc $[a, a+\ell]$ contains a consecutive pair $(x, y)$, giving fixed lift $\tilde{c} = (4x - y)/3 \in [a - \ell/3, a + 4\ell/3]$, whose convex hull $H$ with $[a, a+\ell]$ has length $|H| = \ell_- + \ell_+ \le 4\ell/3$.
  - Comparing $B(u_n - g_n)$ to $B(c - g_n)$ on good starts sweeps an interval of width $\ell_+ + \ell_- \le 4\ell/3$ around each of the 36 boundaries $k/36$, total Lebesgue measure $\le 36 \cdot (4\ell/3) = 48\ell$. Uniform discrepancy $D_N(S; 4) \to 0$ (Stoneham normality) gives count error $o(1)$ uniformly in the arc. Adding exceptional starts $Nv/M$ yields coupling disagreement $\le 48\ell + (N/M)v + o(1) \le \max(48, N/M)(\ell + v) + o(1)$, giving $D^- \le 1 - \sigma / \max(48, 1/\rho)$ for persistent rank-TV or $1 - \max_{t \in \{0,12,24\}} f_I(t)$ margin $\sigma$.
  - For a single 16-cell table at fixed physical shift $j$, four quarter boundaries per $n \bmod 3$ class sweep total measure $\le 4 \cdot (4\ell/3) = 16\ell/3$, giving $D^- \le 1 - \sigma / \max(16/3, 1/\rho)$.
  - For costs $1 - D_N \ge 1/4$, both $\sigma/\max(48, 1/\rho) \le 1/48 < 1/4$ and $\sigma/\max(16/3, 1/\rho) \le 3/16 < 1/4$ hold automatically. Verified.

### 1.3 Entropy, Collision Index $K$, $T_{\rm TV}$, Singular $D_{\rm KL}$, JS Bounds, and Controls — PASS (with Minor M1)

- **Eq. (3) (lines 73–80):** Chain rule on match flag $E = \mathbf{1}_{C=L}$ gives $H(C \mid L) \le h_2(p) + (1 - p)\log_2 3$. Cauchy–Schwarz on the 3 off-diagonal cells per occupied row plus Jensen on the convex function $x \mapsto x^2 + (1-x)^2/3$ gives $K \ge p^2 + (1-p)^2/3$. Solving $4p^2 - 2p + (1 - 3K) \le 0$ for $K < 1/3$ yields $p \ge (1 - \sqrt{12K - 3})/4 > 0$ (and $K \ge 1/4$ always ensures $12K - 3 \ge 0$). Both bounds are simultaneously sharp.
- **Continuity and mutual-information direction (lines 82–84):** At $U_{\rm off}$, $H(C \mid L) = H(L \mid C) = \log_2 3$, $I(C; L) = 2 - \log_2 3$, $H(L, C) = \log_2 12$, $K = 1/3$, $H(A, B) = \log_2 36$. For $K$, row contribution $w_l \sum_c P(c \mid l)^2 \le w_l \to 0$ as $w_l \to 0$, so $K$ is continuous on the full simplex. Using $H(L \mid C) = H(L) - I(C; L)$ together with $H(L) \to 2$ on proportional windows converts $I(C; L) \le 2 - \log_2 3 - \eta$ into $H(L \mid C) \ge \log_2 3 + \eta/2$, forcing hits at that shift without assuming $H(C) \to 2$. Cyclic shift $C' = (C+1) \bmod 4$ on $U_{\rm off}$ preserves all entropies and mutual information while raising diagonal mass to $1/3$. *(See Minor M1 regarding "unbounded windows" in line 84.)*
- **Eq. (4), singular KL, and Jensen–Shannon bounds (lines 86–100):**
  - $T_{\rm TV} \ge p$ from testing the diagonal. Expanding $\sum (P_{lc} - U_{lc})^2 = J - 2(1-p)/12 + 12/144 = J - 1/12 + p/6$. Cauchy–Schwarz on 16 cells gives $(2 T_{\rm TV})^2 \le 16 \sum (P_{lc} - U_{lc})^2$, i.e. $T_{\rm TV}^2/4 \le \sum (P_{lc} - U_{lc})^2$; splitting $d = d^+ - d^-$ with $\sum d^+ = \sum d^- = T_{\rm TV}$ gives $\sum d^2 \le T_{\rm TV}^2 + T_{\rm TV}^2 = 2 T_{\rm TV}^2$.
  - Forward $D_{\rm KL}(P \| U) = +\infty$ at a single diagonal hit, while shifting mass $1/M$ from an off-diagonal cell to the diagonal gives $T_{\rm TV} = 1/M$.
  - For $M_0 = (P+U)/2$, $\operatorname{TV}(P, M_0) = \operatorname{TV}(U, M_0) = T_{\rm TV}/2$. Pinsker ($D_{\rm KL} \ge 2\operatorname{TV}^2$, proved cleanly via log-sum reduction to binary KL with second derivative $1/(x(1-x)) \ge 4$) applied to both halves yields $\mathrm{JS} \ge \frac{1}{2}(2(T_{\rm TV}/2)^2) + \frac{1}{2}(2(T_{\rm TV}/2)^2) = T_{\rm TV}^2/2$. Splitting $P, U$ into common mass $1 - T_{\rm TV}$ and residuals of mass $T_{\rm TV}$ and conditioning on the independent component flag yields $\mathrm{JS} = I(B; Z) \le I(B; Z \mid W) \le (\ln 2) T_{\rm TV}$.
- **Control laws (lines 102–109):** All four controls verified by exact rational calculation:
  - Fair Cantor $4S + Y$: weights $(0, 1, 2, 1)/4 \implies H(C \mid L) = 3/2$, $K = 3/8$, $T_{\rm TV} = 1/6$, $D^- = 0$ a.s.
  - $4S + 1/3$: weights $(0, 2, 1, 0)/3 \implies H(C \mid L) = \log_2 3 - 2/3$, $K = 5/9$, $T_{\rm TV} = 1/3$, $D^- = 0$.
  - Digit-coupled $4S + F(\{3S\})$: equiprobable $F_l, F_l + 1 \implies H(C \mid L) = 1$, $K = 1/2$, $T_{\rm TV} = 1/3$, remainder marginal $(1/8, 3/8, 3/8, 1/8)$ nonuniform.
  - BA-268: $p = T_{\rm TV} = 0$, $K = 1/3$, complete normalized rank law $\to Q_*$ on $W_q$.
  - Couplings $R = -S$ ($X = 0$) and $R = 3S$ ($X = 4S$) indeed give both components normal with uniform marginals and identically $0$ / $1$ native match rate respectively.

### 1.4 Odd-Part Periodic-Ray Peeling, Smooth Clearance, and Base-2 Irrationality Exponent — PASS (with Minors M2, M3)

- **Periodic rays and eq. (5) (lines 113–135):**
  - Writing noncore $m = d 2^v$ with odd $d \in \mathcal{D}$, $2^{i-m}/m = 2^{i - b(m)}/d$ with $b(m) = m + v$. For $T > e \ge i$, any slot with $b(m) \le i$ has $m \le i < T$, so $P_i$ captures all activated selected terms exactly.
  - Complementary terms through $T$ lose $< T \cdot 2^{i-T}$ to flooring; all noncore terms $m > T$ contribute $< 2^{i-T}/(T+1) < 2^{i-T}$; unactivated selected terms through $T$ start at $m_i$ (capped at $T+1$) and contribute $< 2^{i - m_i + 1}/m_i$. Summing proves eq. (5): $0 \le 2^i R - \widehat{R}_i < (T+1)2^{i-T} + 2^{i - m_i + 1}/m_i$.
  - Guard deletions ($m - h \le i < b(m)$ with $T \ge e + h$): surviving rows satisfy $m_i \ge i + h + 1$, giving second term $\le 2^{-h}/(i + h + 1)$. Contributing $m$ satisfy $s - \lfloor\log_2(e+h)\rfloor < m \le e + h$; for $h = o(q)$ or $h = \lfloor \beta q \rfloor$ ($\beta < 1/4$), the endpoint ratio tends to $3 + \beta < 4$, yielding at most $2$ (a fortiori $\le 3$, see Nit N2) contributing slots per ray, each deleting $h + v_2(m) \le h + \lfloor\log_2(e+h)\rfloor + 1$ binary shifts. For $h = \lfloor\log_2 q\rfloor + 1, |\mathcal{D}| \le \sqrt{q}, T = e + 4h + 96$, deleted proportion is $O(q^{-1/2}\log q)$ (summable over $q = 3^a$) and surviving error is $O(q^{-3}) + O(q^{-2}) = O(q^{-2})$.
- **Clearance through packet endpoint eq. (6) and $\mu_2 = 1$ (lines 137–162):**
  - **External theorem check:** Explicitly invokes Krisman's `MuBLog.theoremB` (`StatementB`, pinned commit `7c531763a45e8d40ad13b902afd3579614e035c6`, replayed on Hail in Phase 60) with $(s, u, v) = (2, 1, 0)$, fixed prime support $\{p \mid 6b\}$, and fixed $\epsilon = \lambda/30$ (after reducing $\lambda \le 1/2$, $\kappa = \lambda/3$). Cross-checked verbatim against the archived Lean type of `MuBLog.StatementB` in `notes/phase60/w1-a-allradix-logpi-sol.md` lines 211–216: unreduced integer numerators $p \in \mathbb{Z}$ and arbitrary large $S$-smooth denominators $q \ge Q_0(S, \epsilon)$ are directly permitted.
  - **Case 1 ($q \le i \le (3-\kappa)q$):** $r_1 = s_q + b_0/(b 2^i)$ has denominator dividing $D = bq 2^i$ (prime factors dividing $6b$). Bound: $(bq)^{-1-\epsilon} 2^{-3\epsilon q} - 2^{1-\kappa q}/(3q) > 2^{-\lambda q}$ eventually since $3\epsilon = \lambda/10 < \lambda/3 = \kappa$.
  - **Case 2 ($(3-\kappa)q < i < 3q$):** Switching to $s_{3q}$ puts $r_2 = s_{3q} + b_0/(b 2^i)$ over $D' = 3bq 2^{3q}$ (still supported on $\{p \mid 6b\}$!). Bound: $2^i(D')^{-1-\epsilon} - 2^i(S - s_{3q}) > (3bq)^{-1-\epsilon} 2^{-(\kappa + 3\epsilon)q} - 2^{1-6q}/(9q) > 2^{-\lambda q}$ eventually since $\kappa + 3\epsilon = 13\lambda/30 < \lambda \le 1/2 < 6$.
  - **Irrationality and $\mu_2(\ln 2 - S) = 1$:** Rational $R = u/v$ would contradict (6) at $b = v$, so $R \notin \mathbb{Q}$. Taking $b = 1$, intervals $[3^a, 3^{a+1})$ tile all large $i$, and $q \le i \implies \|2^i R\| > 2^{-\lambda q} \ge 2^{-\lambda i}$ for every $\lambda > 0$ and all large $i$, so $\mu_2(R) \le 1$. Nearest-integer rounding of irrational $R$ gives $0 < |R - p_i/2^i| \le 2^{-i-1}$ for infinitely many distinct dyadic rationals, so $\mu_2(R) = 1$.
  - **Extension to $X - aS - t$ and $\ln 2 - 4S$ (line 160):** Replacing $s_\ell$ by $a s_\ell + t$, multiplying $D, D'$ by a common denominator $d_0$ of $a, t$ (fixed prime support $\{p \mid 6bd_0\}$), and scaling the core tail by $|a|$ preserves (6) verbatim for all fixed rationals $a, t$, including $R - j/9$ and $R - 3S = \ln 2 - 4S$. This immediately gives irrationality (excluding rational native displacement) and $\mu_2(\ln 2 - 4S) = 1$ (see Minor M3).
  - **Adaptive $o(q)$ certification (line 162):** Discarding terminal $\lceil \beta q \rceil$ shifts and $h' = \lfloor \beta q \rfloor$ guard intervals gives $T > i + h'$ and $m_i \ge i + h' + 1$ on survivors, with budget $O(q 2^{-\beta q}) < 2^{-(\beta/2)q}$ eventually. Sending $\beta \downarrow 0$ certifies all but $o(q)$ rows using the fixed predictor. Verified.
- **One pending term per ray — eq. (7) and full-packet certification (lines 164–176):**
  - With $T = 4q + 4h + 96$, adding the exact first unactivated slot $2^{i-m}/m$ per selected ray leaves only second-or-later unactivated slots $m \le T$.
  - Since the first unactivated slot in a ray has $m + v_2(m) > i$, we have $m > i - \log_2 i$ (for both $m \le i$ and $m > i$). The second unactivated slot in the same odd-part ray is at least $2m > 2(i - \log_2 i) \ge 3i/2$ for all $i \ge 16$ (independently checked: $2(i - \lfloor\log_2 i\rfloor) \ge \lceil 3i/2 \rceil$ holds for all $i \ge 12$). Disjointness across rays gives $0 \le 2^i R - \widetilde{R}_i < (T+1)2^{i-T} + 2^{i - m'_i + 1}/m'_i$.
  - Checked BOTH branches of $m'_i \ge \min(T+1, \lceil 3i/2 \rceil)$: when $i > 8q/3$ hits the cap $m'_i = T+1$, the second term is $2^{i-T}/(T+1) = O(q^{-5} 2^{-q})$; when $m'_i \ge 3i/2$, it is $\le \frac{4}{3q} 2^{-q/2}$. Meanwhile $(T+1)2^{i-T} = O(q^{-3} 2^{-q})$. Thus eq. (7) holds uniformly as $O(q 2^{-q} + 2^{-q/2}) = O(2^{-q/2})$ with an absolute implied constant independent of the row $i$, ray set $\mathcal{D}$ (even packet-dependent $\mathcal{D}_q$), and $Q = \mathrm{lcm}(\mathcal{D})$.
  - Applying eq. (6) with $b = 36, \lambda = 1/4$ guarantees $\operatorname{dist}(2^i R, \frac{1}{36}\mathbb{Z}) > 2^{-q/4} > O(2^{-q/2})$ on every row of every sufficiently late $B_q$, certifying all nine comparisons with zero exceptions (ineffective threshold, depending on Krisman's theorem as **External input**).
  - "Where the attack stops" (line 176) accurately diagnoses why BA-268 survives periodicity/clearance/local increments while unadjusted $Z$ rejects the lift, leaving the literal distribution of $\lfloor 36\widetilde{R}_i \rfloor \bmod 36$ relative to $G$ open.

---

## 2. Independent Dual-Mode Replay, AST Audit, and Script Verification — PASS

### 2.1 Exact Dual-Mode Replays on Windows

Executed on Windows AMD64 (`Python 3.13.13 | packaged by Anaconda, Inc. | [MSC v.1942 64 bit (AMD64)]`) from `C:\Users\chaos\MathematicsResearch`:

| Check | Command / Artifact | Observed Result | Note Claim (`w1-a2-ln2-info-astra.md`) | Parity |
|---|---|---|---|---|
| Source file | `scripts/phase61_w1_a2_ln2_astra.py` | 15,311 bytes, 0 CRLF, SHA-256 `d25b4e6ee671ace40a76bfedc86c9bd9539406fda2b579b531a178b1b012f2e1` | 15,311 bytes, SHA-256 `d25b4e6e...2e1` | Exact match |
| Normal replay | `python -I -B scripts/phase61_w1_a2_ln2_astra.py` | exit `0`, stderr `0` bytes (`e3b0c442...`), stdout `14,655` bytes ASCII/LF, SHA-256 `c2141ddc71fc435553a6337759bf381435dfcc9270dc8a1fe4bda0ef590dad13` | exit `0`, empty stderr, 14,655 bytes, SHA-256 `c2141ddc...d13` | Exact match |
| Optimized replay | `python -I -B -O scripts/phase61_w1_a2_ln2_astra.py` | exit `0`, stderr `0` bytes (`e3b0c442...`), stdout `14,655` bytes ASCII/LF, SHA-256 `c2141ddc71fc435553a6337759bf381435dfcc9270dc8a1fe4bda0ef590dad13` | Byte-identical across modes | Exact match |
| Sealed Phase 60 JSON cross-check | Independent hash of `notes/phase60/manifests/p60-ln2-same-rows-results.json` (3,276 rows, 108 tables) | SHA-256 `174ce9fedeaaa7f4777e8ddaa268c1b533da0fc322e15ec733490ea598cc6b12` | `174ce9fe...6b12` | Exact match |

All numerical figures reported in `notes/phase61/w1-a2-ln2-info-astra.md` (lines 182–204) were cross-checked directly against both the replayed stdout and the sealed Phase 60 JSON:
- $W_{2187}$: 273 rows, multiplicities `[18, 47, 42, 166]`, fixed lifts `[5, 10, 3]` at $V = 0, 12, 24$, native table `[[16,17,20,14],[12,24,17,13],[20,14,16,16],[22,18,22,12]]`, $p = T_{\rm TV} = 68/273$, $K = 1938052/7444437$, $H(C \mid L) > \log_2 3$, $I(C; L) < 2 - \log_2 3$. Exact match.
- $B_{2187}$ peeling: $\{1, 5, 7\}$ gives 13 adaptive ambiguities / 556 certified native hits / 45 fixed-guard excluded / 0 remaining ambiguous; 23 odd parts $\le \lfloor\sqrt{2187}\rfloor = 46$ give 56 adaptive ambiguities / 545 certified native hits / 374 fixed-guard excluded / 0 remaining ambiguous; one-pending-term eq. (7) gives 0 ambiguities on all 3,276 rows across all 6 packets for both ray choices, with native counts `2, 12, 24, 56, 192, 558`. Exact match.

### 2.2 Independent AST and Algorithmic Audit of `scripts/phase61_w1_a2_ln2_astra.py`

- **Imports:** `['ast', 'collections', 'fractions', 'hashlib', 'math', 'pathlib', 'sys']` — 100% Python standard library.
- **Forbidden constructs:** Zero `ast.Div` (both `/` and `/=`), zero `ast.Assert`, zero `float`/`complex` literals or constructor/attribute references (`Decimal`, `eval`, `exec`, `compile` also absent).
- **Exponentiation audit:**
  - All twelve `**` operations use nonnegative integer exponents (`2`, nonnegative counts `v` with `0**0 = 1`, or positive sample size `m`).
  - Line 288 `pow(4, i // 2, 9)`: 3-arg modular exponentiation with nonnegative integer exponent `i // 2 >= 5`.
  - Line 214 `pow(multiple, -1, grid)`: 3-arg modular inverse returning exact `int` (never `float`; invertibility holds because `multiple` has only prime factors $3$ and $p > q+1$, whereas `grid` has prime factors $\le \lceil(q+1)/3\rceil$ outside $\{2, 3, 5, 7\}$).
- **Algorithmic soundness checks:**
  - `atanh_bracket(bits)`: stops when $3^{2k+1} > 4 \cdot 2^{\text{bits}}$, so the geometric tail is $< \frac{9}{16(2k+1)} < 1$, rigorously proving `head < scale * ln(2) < head + k + 1`.
  - `log_bounds(x)`: exact dyadic reduction to $[1, 2]$ and 12-term positive `atanh` Taylor sum with rigorous geometric tail $\frac{2 t^{25}}{25(1 - t^2)}$, handling negative exponents via `min`/`max`.
  - `peeling(q, bits, rays)`: verified loop invariant on `pending` pointer (even though $b(m) = m + v_2(m)$ is non-monotone in $m$, `selected` is strictly increasing in $m$, so advancing `pending` while `selected[pending][1] <= i` always stops at the exact minimum unactivated noncore $m \le T$); verified `future[d]` monotonicity within each ray $d$, `anchor - t >= 1`, `anchor - i >= 1`, odd-shift activation accounting, and genuine two-independent-series cross-check (`atanh` minus sparse $S$ vs binary Taylor peeling).

---

## 3. Evidence-Label Discipline

Overall evidence separation in `notes/phase61/w1-a2-ln2-info-astra.md` is strong and disciplined:
- `Open` status of $D^-(\ln 2; 4) < 1$, native recurrence on unbounded packets, and literal rank distribution is stated upfront (line 3) and reiterated at close (line 211).
- `Finite certificate` results are explicitly fenced off from asymptotic or benchmark updates (line 209: *"Finite counts, entropy signs, or a nonzero KL flag supply no benchmark update"*).
- `External input` (Bailey–Borwein Stoneham normality and Krisman's pinned `MuBLog.theoremB`) and `Conditional` deductions are clearly summarized in line 211, and line 211 explicitly states that cross-model review is not independent human peer review.
- Inline paragraph headers have minor omissions of `using External input` on four blocks (detailed in Finding M2 below).

---

## 4. Severity-Classified Findings

### Critical
*None.*

### Major
*None.*

### Minor

1. **[M1] Ambiguous "unbounded windows" quantifier for entropy-surplus recurrence (`notes/phase61/w1-a2-ln2-info-astra.md`, line 84):**
   Line 84 states: *"A strict surplus on unbounded windows suffices for recurrence even if the surplus tends to zero."*
   - If "unbounded windows" means intervals $I_k$ whose **starting indices** tend to $\infty$ ($\min I_k \to \infty$, such as packet windows $W_q$ or $B_q$ as in line 208), the claim is true because each strict surplus forces at least one match in $I_k$.
   - If read to allow **prefixes** $[0, N)$ of unbounded length, the claim is false: for $N = 12k + 1$ ($k \ge 1$), a single match at $n = 0$ with row-$0$ counts $(1, k, k, k)$ and rows $1, 2, 3$ having counts $(0, k, k, k)$ satisfies $H_{[0, N)}(C \mid L) > \log_2 3$ strictly for every $k \ge 1$ while having only one match ever (independently verified in exact integer arithmetic for $k = 1, 10, 100$).
   - **Suggested fix:** Replace *"on unbounded windows"* with *"on windows with unbounded starting indices (such as disjoint packet windows $W_q$ or $B_q$)"*.

2. **[M2] Inline `External input` qualifiers omitted on four paragraph headings (`notes/phase61/w1-a2-ln2-info-astra.md`, lines 33, 58, 60/69, 82–84, 164/174):**
   Although line 211 cleanly declares both external leaves globally, four local headings labeled `**Paper proof**` include deductions that rely on those external leaves:
   - Line 33 (under line 16's `**Paper proof.**`) uses the Phase 60 smooth-denominator deduction (Krisman, **External input**) for diverging $4/17$-separated counts on $W_q$.
   - Line 58 (`**Paper proof, information lost by all nine comparisons.**`) invokes the invariant-submeasure theorem (Stoneham normality, **External input**) to deduce $Q_*$ and $U_{\rm off}$ for $X_*$ (while $D_N(X_*; 4) \to 2/3$ is pure Paper proof).
   - Line 60 (`**Paper proof, a complete prefix test retaining the clock lift.**`, eq. (2) and line 69 quantitative bounds) relies on Stoneham normality (**External input**) for the Haar clock marginal in the $(\Leftarrow)$ direction of (2) and for uniform clock sweep bounds on general proportional intervals in line 69 (likewise asymptotic label uniformity on general proportional windows in lines 82–84).
   - Line 164 (`**Paper proof, one pending term per ray removes all exceptional rows.**`) pairs pure-paper eq. (7) with the full-packet equality deduction in line 174, which invokes eq. (6) (Krisman, **External input**).
   - **Suggested fix:** Add brief inline qualifiers (`using External input` or parenthetical attribution at the exact step invoking Stoneham normality or eq. (6)) so local headings match line 211 verbatim.

3. **[M3] Explicit statement of $\mu_2(\ln 2 - 4S) = 1$ and verifier self-audit exponent check (`w1-a2-ln2-info-astra.md`, line 160; `scripts/phase61_w1_a2_ln2_astra.py`, lines 17–26):**
   - Line 160 proves eq. (6) for all $X - aS - t$ ($a, t \in \mathbb{Q}$), specifically naming $R - 3S = X - 4S = \ln 2 - 4S$, which by the exact $b = 1$ specialization of line 158 establishes base-2 restricted irrationality exponent $1$ for $\ln 2 - 4S$ as well as $\ln 2 - S$; stating that corollary explicitly in line 160 (or line 3) would make the conclusion immediately discoverable.
   - In `scripts/phase61_w1_a2_ln2_astra.py`, `audit()` does not check for negative exponents in `ast.Pow` or 2-argument `pow()` (which return `float`). Our independent AST scan confirmed the script itself has zero negative exponents in `**` or 2-arg `pow()`, so this affects only the defensive scope of the self-audit.

### Nit

1. **[N1] Conservative BA-268 rank-boundary clearance (`w1-a2-ln2-info-astra.md`, line 33):** For $q = 3^a > 9$, $\gcd(36, q) = 9$, so the distance of $2^i s_q = N/q$ ($\gcd(N, 3) = 1$) to $\frac{1}{36}\mathbb{Z}$ is $\ge 1/(4q)$ rather than merely $1/(36q)$. (Valid as stated.)
2. **[N2] Conservative contributing-slot count (`w1-a2-ln2-info-astra.md`, line 135; `scripts/phase61_w1_a2_ln2_astra.py`, line 358):** Once the endpoint ratio $U/L < 4$ (which holds for all $q \ge 27$), each odd-part ray has at most **2** contributing slots (three slots $d 2^v, d 2^{v+1}, d 2^{v+2}$ force $U/L \ge 4$), and direct check shows the maximum is $2$ even at $q = 9$. ("At most three" is valid and conservative.)
3. **[N3] Symbol reuse of $t$ (`w1-a2-ln2-info-astra.md`, lines 52–54):** $t$ denotes the time residue mod 3 in line 52 and the iteration exponent in $64^t m$ in line 54.
4. **[N4] Unreduced first argument to `rank_pairs` (`scripts/phase61_w1_a2_ln2_astra.py`, line 299):** Passes `g` ($\in \{0..35\}$) rather than `g % 12` (cf. line 289). Mathematically identical since $\lfloor (12m + a + 4k)/3 \rfloor \equiv \lfloor (a + 4k)/3 \rfloor \pmod 4$.
