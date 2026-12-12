# Phase 61 Cross-Provider Referee Audit (`R2-Ex-Ln2-Neon`) · `W2-Ex-Ln2-A1A2`

- **Audited deliverables:** `notes/phase61/w2-ex-ln2-a1a2-sol.md` (26,279 bytes, LF-only, SHA-256 `ac52940c5c0e601b94cf7b996a6c8c62b1a596a1899e8f73806e902efef2e0c7`) and `scripts/phase61_w2_ex_ln2_a1a2_sol.py` (18,867 bytes, LF-only, SHA-256 `5aabd6d07902db784f146691bde52a737dac64bc30d3e297ca4ebf40bc3d639f`)
- **Cross-checked Wave I & sealed inputs (read-only):** `notes/phase61/w1-a1-ln2-taylor-sol.md`, `notes/phase61/w1-a2-ln2-info-astra.md`, `notes/phase61/w1-hail-engine-sol.md`, `notes/phase61/search-runs.md`, `notes/phase61/manifests/p61-ln2-cells-results.json`, `notes/phase59/w2-ex-log-pie-astra.md`, `NormalityChecker/LogTwoLinearForms.lean`, `docs/benchmarks/occurrence-benchmarks.toml`
- **Referee:** `R2-Ex-Ln2-Neon` (cross-provider skeptical AI audit). **Cross-provider AI review is not independent human peer review.**
- **Verdict:** **Accept with minor fixes** (0 Critical, 0 Major, 2 Minor, 3 Nit)

---

## 1. Independent Mathematical Verification

### 1.1 Exact three-match count theorem on proportional windows and prefixes (§1)

Every step of the §1 argument was checked independently from first principles:

1. **Exact discrete rank/lift geometry and forced triple transitions (`Paper proof`).**
   - From $G = \lfloor 36g \rfloor$, $B = \lfloor 36r \rfloor$, $A = G \bmod 12$, $V = (G + B + 1) \bmod 36$, and $k = V \bmod 12$, the shifted pair formulas $L_j = \lfloor (A + 4h)/3 \rfloor \bmod 4$ and $C_j = \lfloor (B - 4h)/9 \rfloor \bmod 4$ (with $h = 4^n j \bmod 9$) hold unconditionally including left/right grid endpoints. Writing $B - 4h \equiv 9 C_j + t \pmod{36}$ with $0 \le t < 9$ yields $L_j - C_j \equiv \lfloor (k - 1 - t)/3 \rfloor \pmod 4$, matching precisely when $t \in \{k-3, k-2, k-1\} \bmod 12$. As $j$ runs over $\{0,\ldots,8\}$, $t$ runs once through $\{0,\ldots,8\}$, giving exact match count $\min(k, 12-k, 3)$ and count $3 \iff k \in \{3,\ldots,9\}$.
   - Whenever $k \in \{3,\ldots,9\}$, the three matching residues $t = k-3, k-2, k-1$ are consecutive and hence distinct modulo $3$. Since $t \equiv B - 4h \equiv B - h \pmod 3$ and $h \equiv 4^n j \equiv j \pmod 3$, the three matching physical shifts hit $\{0, 1, 2\} \bmod 3$ once each. Independent exhaustive check over all $36 \times 36 \times 3 = 3{,}888$ triples $(G, B, 4^n \bmod 9)$ confirms both the count formula and that all $3^3 = 27$ residue-class triples occur.
   - Because $36 \cdot 4 g_n = 36 \lfloor 4 g_n \rfloor + G_{n+1} + \{36 g_{n+1}\} = 4 G_n + 4 \{36 g_n\}$, reducing modulo $36$ yields $G_{n+1} \equiv 4 G_n + a_n \pmod{36}$ and $B_{n+1} \equiv 4 B_n + b_n \pmod{36}$ with $a_n = \lfloor 4 \{36 g_n\} \rfloor, b_n = \lfloor 4 \{36 r_n\} \rfloor \in \{0,1,2,3\}$. Hence Eq. (1), $V_{n+1} \equiv 4 V_n + a_n + b_n - 3 \pmod{36}$, is exact with zero approximation error, even at rational endpoints.
   - Importantly, the proof works directly in the discrete state $k_n \in \mathbb{Z}/12\mathbb{Z}$ and forces $k \in \{3,\ldots,9\}$ cleanly without needing $\|3u\| \ge 1/4$:
     - Quiet states are $k \in \{0, 1, 2, 10, 11\}$. For $k \in \{1, 2, 10, 11\}$, $4k \bmod 12 \in \{4, 8\}$ while $a_n + b_n - 3 \in [-3, 3]$, so $k_{n+1} \ne 0$. Thus a non-modal orbit cannot return to $k = 0$ without first hitting a three-match row.
     - For $k \in \{1, 2, 10, 11\}$ and $a_n = 1$, $a_n + b_n - 3 \in \{-2, -1, 0, 1\}$ gives $k_{n+1} \in \{2, 3, 4, 5\}$ (from $k = 1, 10$) or $\{6, 7, 8, 9\}$ (from $k = 2, 11$), so the unique quiet successor is $k_{n+1} = 2$.
     - From $k_{n+1} = 2$ with $a_{n+1} = 0$, $k_{n+2} = 8 + b_{n+1} - 3 \in \{5, 6, 7, 8\} \subset \{3,\ldots,9\}$ for every remainder digit $b_{n+1} \in \{0,1,2,3\}$.
     - Therefore any non-modal row $m_0$ followed by a clock word $(a_n, a_{n+1}) = (1, 0)$ ($n \ge m_0$) forces at least one three-match row in $[m_0, n + 2]$.

2. **Modal-run bound, clock frequency, prefix count, and proportional-window divergence (`Paper proof using External input`).**
   - Consecutive modal rows have $V_n, V_{n+1} \in \{0, 12, 24\}$. Since $4 V_n \equiv V_n \pmod{36}$ and $|a_n + b_n - 3| \le 3 < 12$, consecutive modal rows keep the same $V = 36c$, $c \in \{0, 1/3, 2/3\}$.
   - Since $36u - V \equiv \{36g\} + \{36r\} - 1 \in [-1, 1) \pmod{36}$, the centered lift $e_m = \langle u_m - c \rangle$ satisfies $|e_m| \le 1/36$. Along a modal run of length $L$ starting at $p$, $4 e_m - e_{m+1} \in \mathbb{Z}$ with $|4 e_m - e_{m+1}| \le 5/36 < 1$, forcing $e_{m+1} = 4 e_m$ and $|e_p| \le 4^{-(L-1)}/36$. Writing $4^p X - (k + c) = e_p$ gives $|X - P/(3 \cdot 4^p)| \le 4^{-(p+L-1)}/36$ with $P = 3k + 3c \in \mathbb{Z}$.
   - Any bound $|X - P/Q| \gg Q^{-\nu}$ on $Q = 3 \cdot 4^p$ (plus irrationality of $\ln 2$ for bounded $p$ below the asymptotic threshold) forces $p + L - 1 \le \nu p + O(1)$. Checked all three claimed $\nu$ sources:
     - Elementary integral (`NormalityChecker/LogTwoLinearForms.lean` + Phase 59 deduction): kernel-verified $(1/6) 18^{-m} \le I_m \le 4^{-m}$, $|A_m| \le 10^m$, and $D_m \le 3^m$ eventually (via `WeakPNT` in Mathlib) yield $|X - u/Q| \ge (1/6) 180^{-\lceil \log_{4/3}(2Q) \rceil} \gg Q^{-\log(180)/\log(4/3)}$, giving exact $\nu = \log(180)/\log(4/3)$ without Krisman.
     - Repository restricted-denominator estimate (GF-72, Phase 59 §2): any $\nu > 3.377684$ with its stated prime-number inputs.
     - Krisman Theorem 1.1 / pinned `StatementB` (`External input`, $D = \{2, 3\}$): $|X - P/Q| > Q^{-1-\epsilon}$ for $\{2, 3\}$-smooth $Q$, permitting every $\nu > 1$ and bounding every modal run intersecting $[0, N]$ by length $\le (\nu - 1) N + O_\nu(1) = o(N)$.
   - Since $a_{n+r} = \lfloor 4 \{4^r \{36 g_n\}\} \rfloor$, the clock word $(a_n, a_{n+1}) = (1, 0)$ is the event $\{36 g_n\} \in [4/16, 5/16)$. Base-2 normality of $S$ (Bailey–Borwein Theorem 1, `External input`) gives base-4 equidistribution of $g_n = \{4^n S\}$, hence equidistribution of $\{36 g_n\}$ on $\mathbb{T}$ (since multiplication by $36$ preserves Haar measure), yielding frequency $1/16$ on prefixes and on proportional intervals by differencing.
   - Iteration from $t_r + 1$ through the next non-modal row $s \le \nu t_r + O(1)$ and next `10` word in $[s, (1+\eta)s]$ gives $t_{r+1} \le (1+\eta)\nu t_r + O_{\eta,\nu}(1)$, hence $\liminf_{N \to \infty} T([0, N)) / \log N \ge 1/\log((1+\eta)\nu) \to 1/\log \nu$ as $\eta \downarrow 0$, and $T([0, N)) / \log N \to \infty$ as $\nu \downarrow 1$ under Krisman.
   - Dividing any proportional interval $I$ into $K$ contiguous blocks and splitting each into two halves guarantees a non-modal row in every first half (via $o(N)$ max modal-run length) and a clock word `10` with both successor rows inside every second half (via uniform $o(N)$ clock-word discrepancy), proving $T(I) \ge K$ eventually and hence $T(I) \to \infty$ on every proportional family (including $B_q$ and $W_q$). Pigeonhole over the $27$ possible triples produces a fixed triple with unbounded simultaneous counts along a subsequence.
   - **Equation (2):** $\theta_I \le \gamma_I \le (2J + 1)\theta_I + (15/16)^J + o(1)$. Verified: excluding the last $2J$ starts of $I$ ($O(J/M)$), a non-modal start $n$ with no triple in $\{n, \ldots, n + 2J\}$ must avoid `10` in all $J$ disjoint pairs $(a_{n+2r}, a_{n+2r+1})$ ($0 \le r < J$), a cylinder union of Haar measure $(15/16)^J$; conversely, each triple $m \in I$ covers at most $2J + 1$ starts $n \in \{m - 2J, \ldots, m\}$.

### 1.2 Absolute Taylor origin, one pending term per ray, and uniform clearance (§2)

- **Exact finite clock (`Paper proof`):** For $q = 3^a \ge 27$, $2^{q - 3^b} \equiv 1 \pmod{3^b}$ for all $1 \le b \le a$ gives $2^{q+1} s_q \equiv -1/q \pmod 1$ and $2^{q+1+2v} s_q \equiv p_i / q \pmod 1$ with $p_i = (-4^v \bmod q)$ coprime to $3$. Because $\gcd(36, q) = 9$ and $q/9 \ge 3$, $36 p_i / q = 4 p_i / (q/9)$ is at distance at least $9/q$ from the next integer (and from the previous integer). On all of $B_q$ ($i \le 3q - 1$), $36 \cdot 2^i (S - s_q) \le 36(1/(6q) + 2^{-6q}/(9q)) = 6/q + 4 \cdot 2^{-6q}/q < 9/q$ (and $2^i(S - s_q) < 1/q$, preventing wrap past $1$), certifying $G = \lfloor 36 p_i / q \rfloor$ on every packet row.
- **Unconditional origin anchor Eq. (3) (`Paper proof`):** The atanh tail $3/(4(2m_0+1)9^{m_0})$ with $m_0 = \lfloor(T+3)/3\rfloor$ is strictly below $2^{-(T+1)}/(T+1) < X - C_T < U_T = 2^{-T}/(T+1)$, giving $0 < f - C_T < U_T$. Since $E_i 2^i \le E^* 2^e < 2^{e + \lfloor \log_2 E^* \rfloor + 1} \le 2^{T-4}$, the residual $E_i 2^i (f - C_T)$ lies strictly in $(0, 1/(16(T+1)))$, and single rounding at $e = 3q - 1$ plus backward Taylor recurrence (with every $k \in (q+1, 3q-1]$ noncore) recovers all absolute $J_i$ unconditionally.
- **Strengthened peeling error Eq. (4) (`Paper proof`):** Reusing the same $f$ with $Z = f - H_T - U_T$ yields strictly positive error $2^i R - \widetilde R_i > 0$ (since $U_T - (f - C_T) > 0$ and all omitted terms are positive) and upper bound $2^{i+1} U_T + 2^{i - m'_i + 1} / m'_i$. Because any first pending $m$ satisfies $m > i - \log_2 i$ and the second pending slot on its ray satisfies $m' \ge 2m > 2i - 2\log_2 i$, we obtain $2^{i - m' + 1}/m' < \frac{i^2 2^{-i}}{i - \log_2 i} = O(i 2^{-i}) = O(q 2^{-q})$ uniformly in $i \in [q+1, 3q-1]$ and in the ray set $\mathcal D$, genuinely tightening A2's $O(q 2^{-q} + 2^{-q/2})$ estimate. (If $m'_i = T + 1$, the bound is $O(q^{-5} 2^{-q})$.) The dyadic flooring variant in `peeled_rows` was also checked line by line and maintains strict open containment `preview < 2^i R < preview + residual`.
- **Uniform clearance Eq. (5) (`Paper proof using External input`):** Splitting at $(3 - \lambda/3)q$ with $\lambda \le 1/2$ and $\epsilon = \lambda/30$ uses $Q = c b q 2^i$ before the cut (lower bound $\gg q^{-1-\epsilon} 2^{-\lambda q/10}$ vs tail $O(q^{-1} 2^{-\lambda q/3})$) and $Q' = 3 c b q 2^{3q}$ after the cut (lower bound $\gg q^{-1-\epsilon} 2^{-13\lambda q/30}$ vs tail $O(q^{-1} 2^{-6q})$), both exceeding $2^{-\lambda q}$ eventually with fixed prime support. This rigorously implies $\mu_2(X-S) = \mu_2(X-4S) = 1$ and full-packet certification of $B$, all nine comparisons, and $V$ on every sufficiently late packet row.

### 1.3 Reconciliation of A1 and A2 discrepancy transfer constants and successor sharpening (§3)

- **Reconciliation verified:**
  - **A1 single directed cell:** Hull of $\{c\} \cup [a, a+\ell]$ has length $\lambda_- + \lambda_+ \le 4\ell/3$; for a single cell $(\alpha, \beta)$, the two directed sweep arcs for a gain (or for a loss) have lengths summing to $\lambda_- + \lambda_+ \le 4\ell/3$. With clock error $E$ (one arc for the reference cell, two for the directed sweeps; and three $1/12$-arcs for label $\alpha$ in the no-good-pair case where $Nv \ge \lfloor N/2 \rfloor \ge M/4$), the finite-$N$ bound $|F - M u_{\alpha\beta}| \le \max(4M/3, N)(1 - D_N) + 3E$ gives asymptotic coefficient $\max(4/3, 1/\rho)$, which equals $1/\rho$ whenever $\rho \le 3/4$ (specifically gap $\delta/5$ on $W_q$ where $\rho \to 1/5$, and $2\delta/3$ on $B_q$ where $\rho \to 2/3$).
  - **A2 whole 16-cell table TV and rank TV / lift $\sigma_V$:** Taking the union over all $4$ quarter boundaries or all $36$ rank boundaries multiplies $4\ell/3$ by $4$ and $36$, giving baseline coefficients $\max(16/3, 1/\rho)$ and $\max(48, 1/\rho)$ (with the trivial unit bound handling the no-good-pair case since $\ell + v \ge 1/2 - O(1/N)$).
- **Successor sharpening Eqs. (6)–(7) verified:**
  - When $\ell + v < 1/5$, both $\ell < 1/5$ and $v < 1/5$ hold. For large $N$, $Nv < \lfloor N/2 \rfloor$ guarantees a good pair exists, and because $4x - y \in [3a - \ell, 3a + 4\ell]$ has length $5\ell < 1$ (sharp at $\ell = 1/5$, e.g., $a = 1/15$ admits both $c = 0$ and $c = 1/3$), every good pair determines the exact same lifted fixed point $c = K/3$ and obeys $x_{n+1} - c = 4(x_n - c)$.
  - If $u_n, \ldots, u_{n+r} \in J$, then $x_n - c = 4^{-r}(x_{n+r} - c)$ lies in a hull with $c$ of length at most $4\ell/(3 \cdot 4^r)$ (giving $\ell/3$ for $r = 1$ and $\ell/12$ for $r = 2$). Starts failing this condition either have $n + r \ge N$ (at most $r$ starts) or have a bad $u_{n+j}$ for some $0 \le j \le r$ (at most $(r+1) N v$ starts), giving exceptional fraction $(r+1)v/\rho + o(1)$.
  - Whenever $\ell + v \ge 1/5$, the trivial bound $\sigma \le 1 \le 5(\ell + v)$ is covered by any coefficient $\ge 5$. Taking $r \in \{0, 1, 2\}$ for ranks/lift yields Eq. (6): $\min(\max(48, 1/\rho), \max(12, 2/\rho), \max(5, 3/\rho))$ (which is $12$ on $W_q$ and $5$ on $B_q$; $r \ge 3$ cannot improve further since the cutoff $5$ already exceeds $48/4^r$ while $(r+1)/\rho$ increases). Taking $r \in \{0, 1\}$ for the 16-cell table yields Eq. (7): $\min(\max(16/3, 1/\rho), \max(5, 2/\rho))$ ($16/3$ on $W_q$, $5$ on $B_q$). For a single cell, $r = 0$ ($\max(4/3, 1/\rho)$) strictly dominates $r \ge 1$ ($\max(5, 2/\rho)$) for all $\rho \in (0, 1]$.
- **Graph law, prefix criterion, and $X_*$:** The $64$-invariant Radon–Nikodym Fourier-coefficient argument recovering $Q_*$, the exact prefix criterion via $V \in \{0, 12, 24\}$, the eventual locking of the maximizing modal state once $\max_t \Pr(V = t) > 3/4$ (since consecutive steps change frequencies by at most $1/(N+1)$), and $D_N(X_*; 4) \to 2/3$ for $X_* = 0.01\,0011\,000111\cdots_4$ (even mid-block, where the zero-fraction error is $O(1/\sqrt N)$) are all mathematically sound.

### 1.4 Arbitrary-lag repetitions, barrier scope, and origin separation (§4)

- **Equation (8) (`Paper proof using External input`):** For any $1 \le h < q$, $v_3(4^h - 1) = 1 + v_3(h) \le \log_3 q$ gives $b = q / \gcd(q, 4^h - 1)$ and $s_{\{2,3\}}(Q) = 2^i q$ for $Q = b A_h = b \cdot 2^i (4^h - 1)$, $r_Q = b(4^h - 1)/q$. Multiplying $|X - P/Q| < 4^{-m}/A_h + (S - s_q)$ by $Q r_Q$ reproduces Eq. (8) identically. Since $b \le q/3$, $b^2/q \le q/9$ is polynomial, while both words fitting inside $B_q$ ($i + 2h + 2m \le 3q + 1$) forces $3q - i - 4h \ge 2(m - h) - 1$, excluding $m \ge h + \eta q$ under Krisman Theorem 1.1 with $0 < \epsilon < 2\eta/3$.
- **Repeated $V$-words at any lag $h \ge 1$ (`Paper proof using External input`):** Matching $V$ implies $|e_j| = |\langle u_{n+h+j} - u_{n+j} \rangle| < 2/36 = 1/18$; then $|4 e_j - e_{j+1}| < 5/18 < 1$ forces $e_{j+1} = 4 e_j$ and $\|A_h X\| < 4^{-(m-1)}/18$. Combined with Krisman's $\|A_h X\| > A_h^{-\epsilon} / r_{A_h}$ (with $r_{A_h} < 4^h$ and $A_h \asymp 2^{i+2h}$), this excludes $m \ge h + \eta(i + 2h)$ for every fixed $\eta > 0$ once $i + 2h$ is sufficiently large.
- **Barrier scope & separation:** The $2^{2h - O(\log q)}$ word term, the tail-corrected critical-unit lower bound $b h r_Q / ((i+d+1)(i+2h+d+1))$, the gcd factor $\gamma^{2+\epsilon}/s_D(\gamma)$, the applicability of the §1 three-match theorem to A1's Cantor totals (which share $S$ and satisfy the full denominator-form inequality almost surely), the absolute displacement margins ($> 1/20$, $> 1/6$, $> 1/2$, and integer lattice lift $\ge 1$ for nontrivial BA-268), and the modular $V$-word bound $\|4^n \Delta\| < 4^{-(m-1)}/36$ all check out. (See Minor 1 and Minor 2 below for two small precision points in §4 lines 99 and 101.)

### 1.5 Held-out falsification of all 37 carry/lag statistics and five-control separation (§5)

- **Algebraic lag/carry identities (`Paper proof`):** Checked $y_{i+2} = 4 y_i + a_i^*$, $K_{i+2} - 4 K_i = \lfloor 4\{b y_i + \vartheta\} + b a_i^* - 3\vartheta \rfloor$, and $K_{i+2}^{\text{true}} - 4 K_i^{\text{true}} = (K_{i+2} - 4 K_i) + \chi_{i+2} - 4\chi_i$.
- **Independent manifest & replay check (`Finite certificate`):**
  - Cross-checked `notes/phase61/manifests/p61-ln2-cells-results.json` directly against both the note and the standalone replay:
    - Early windows ($W_q$): 22 discovery rules on $q = 81, 243$, comprising 2 surviving diagonals (`j0.diagonal`, `j6.diagonal`) and 20 carry/lag rules — 18 failing both holdouts `(False, False)` and 2 passing only $q = 729$ `(True, False)` (including `j7.b1.half_up_carry.positive` with diffs `['1/91', '1/91', '1/91', '1/91']` at 729 and `['0', '0', '0', '0']` at 2187).
    - Full packets ($B_q$): 20 discovery rules on $q = 81, 243$, comprising 3 surviving diagonals (`j0.diagonal`, `j3.diagonal`, `j4.diagonal`) and 17 carry/lag rules — 13 failing both holdouts `(False, False)` and 4 passing only $q = 2187$ `(False, True)` (including `j0.b1.raw_signed_lag.nonzero` with discovery signs `[1, 1, -1, 1]`, 729 diffs `['-19/728', '-11/364', '-153/728', '-3/364']` reversing 3 of 4 signs, and 2187 diffs `['15/2186', '12/1093', '-399/2186', '19/2186']` recovering all 4).
    - Total carry/lag rules falsified: $20 + 17 = 37$, zero survivors across both holdouts.
    - Independently extracted sorted Hail screen digest: `240bfa813a55426cb37621877afaf98f09613761a18eaa2a481a83116f8522b3` (exact match with both the note and the standalone script).
  - **First peeled `V` separation on held-out packets:** Across all $27 + 81 + 243 + 729 + 2{,}187 = 3{,}267$ rows for both ray sets `{1, 3, 5, 7}` and `{1, 3, ..., <= isqrt(q)}`, `peeled_rows` certifies exact equality with the independent Taylor-bracket `B` (and hence literal `V`). On both held-out packets, the very first peeled `V` separates literal $\ln 2$ from all five controls (`one-third`, `fair-Cantor`, `B2-coupled`, `BA-268`, `X-star`):
    - $q = 729$, entry $i = 730$: literal $V = 25$ vs `(11, 23, 23, 0, 12)`.
    - $q = 2187$, entry $i = 2188$: literal $V = 1$ vs `(11, 23, 23, 0, 12)`.
  - All printed native hit counts (`26/91`, `68/273` early; `192/729`, `558/2187` full; BA-268 `0, 0` early and `134, 454` full) and triple counts (`54, 166` early; `446, 1295` full) match both the replay and the sealed manifest.

---

## 2. Independent Dual-Mode Replay and AST Audit

### 2.1 Dual-mode replay receipts (Windows CPython 3.13.13)

Executed from `C:\Users\chaos\MathematicsResearch`:

```sh
python -I -B scripts/phase61_w2_ex_ln2_a1a2_sol.py
python -I -B -O scripts/phase61_w2_ex_ln2_a1a2_sol.py
```

| Check | Result | Parity with Note |
|---|---|---|
| Source `scripts/phase61_w2_ex_ln2_a1a2_sol.py` | 18,867 bytes, pure LF, SHA-256 `5aabd6d07902db784f146691bde52a737dac64bc30d3e297ca4ebf40bc3d639f` | Exact match |
| Plain run (`-I -B`) | exit `0`, stdout `1,902` ASCII/LF bytes, stderr `0` bytes | Exact match |
| Optimized run (`-I -B -O`) | exit `0`, stdout `1,902` ASCII/LF bytes, stderr `0` bytes | Exact match |
| Byte-identical stdout (`-I -B` vs `-I -B -O`) | `True` | Exact match |
| Stdout SHA-256 (both modes) | `26ff9480fa54f6a6506b49279269296b0708c882b295ad3155ae02fb90f13420` | Exact match |
| Stderr SHA-256 (both modes) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact match |
| Hail screen digest (independent JSON extraction vs script) | `240bfa813a55426cb37621877afaf98f09613761a18eaa2a481a83116f8522b3` | Exact match |

### 2.2 Independent AST audit of `scripts/phase61_w2_ex_ln2_a1a2_sol.py`

Parsed the full source independently with Python `ast`:

- **Imports (stdlib only):** `ast`, `collections` (`Counter`, `deque`), `fractions` (`Fraction`), `hashlib` (`sha256`, `shake_256`), `math` (`gcd`, `isqrt`, `lcm`, `prod`), `pathlib` (`Path`), `sys`. Zero non-stdlib imports.
- **Forbidden nodes/types:** Zero `ast.Div` (no `/` or `/=`), zero `ast.Assert`, zero `float`/`complex` constants, names, attributes, or aliases.
- **Exponents (`ast.Pow` and `pow()`):**
  - Five `**` operations, all with positive integer exponents: `3 ** m` (line 99, `m >= 1`), `9 ** length` (line 100, `length >= 1`), `4 ** h` (line 387, `h >= 1`), and `3 ** v3` (line 389, twice, `v3 >= 1`).
  - Three `pow()` calls: `pow(4, (i - first) // 2, q)` (line 338, nonnegative integer exponent), `pow(4, n, 9)` (line 349, positive integer exponent), and `pow(fresh, -1, grid)` (line 195). The last is 3-argument modular inversion returning an exact Python `int` (never `float`); $\gcd(\text{fresh}, \text{grid}) = 1$ holds unconditionally because `grid` is supported on primes $11 \le p \le q/3 + 1$ while `fresh` is supported on $\{3\}$ and primes $q + 1 < p < 3q$.
- **Exact interval arithmetic audit:** Checked every call to `cut`/`cert_floor` and `inherited`: every boxed real target lies strictly inside its open rational enclosure, and exact zero-width displacements (`literal`, `BA-268`) branch explicitly via `exact = moved[0] == moved[1]` in `transport`.

---

## 3. Evidence-Label Discipline and Open-Status Verification

- Every major label (`Paper proof`, `Paper proof using External input`, `External input`, `Finite certificate`, `Conditional`, `Open`) is properly separated at the global level.
- Finite digit statistics, holdout screen counts, and peeled `V` witnesses are explicitly scoped as `Finite certificate` ("These are finite comparisons", "The actual failures are finite claims", and stdout ends with `"Finite certificate only; native recurrence and the literal discrepancy gap are open."`).
- `D^-(\ln 2; 4) < 1` and infinitely many native hits are explicitly recorded as **`Open`** in both the abstract (line 3) and the closing section (line 127), and no claim updates `OB-12` (which remains `Open`, consistent with `docs/benchmarks/occurrence-benchmarks.toml`).
- The note explicitly states (line 127): `"Cross-model review is not independent human peer review."`

---

## 4. Severity-Classified Findings

### Critical
None.

### Major
None.

### Minor

1. **Local evidence-label reminders on two sentences in §4 (`notes/phase61/w2-ex-ln2-a1a2-sol.md`, lines 99 and 101).**
   - Line 99 is headed `**Paper proof, scope of the barrier.**` and states: *"A1's Cantor construction gives normal totals with the same core and the full denominator-form inequality that miss natively on every row. The three-match count theorem applies to those totals as well."* While the denominator-form Cantor construction itself is pure `Paper proof`, both *normality* of $Z = 4S + Y$ and the §1 three-match count theorem on $Z$ rely on Bailey–Borwein Stoneham normality (`External input`, explicitly separated in `w1-a1-ln2-taylor-sol.md` §5).
   - Line 101 is headed `**Paper proof, absolute and modular separation.**` and states: *"On the early BA-268 windows $V=0$ eventually, while the paper count above supplies arbitrarily many literal rows with three matches."* The §1 unbounded count on $W_q$ relies on both Stoneham normality and Krisman's smooth-denominator theorem (`External input`).
   - **Suggested fix:** Add brief inline `(External input)` attributions when referencing the normality of A1's Cantor totals and the §1 unbounded three-match counts inside these two `Paper proof` paragraphs.

2. **Elliptical upper bound in the prefix-row-zero clearance for $X_*$ (`notes/phase61/w2-ex-ln2-a1a2-sol.md`, line 101).**
   - Line 101 argues: *"The first three digits of $X_*$ give $X_*\in[1/16,1/16+1/64]$, hence its displacement exceeds $1/2$ in magnitude. The same lower bounds, after reducing $X_*-X$ modulo one, give clearance beyond $1/36$ at prefix row zero for these four fixed origins."*
   - After reducing modulo $1$, $|X - X_*| > 1/2$ alone does not rule out $X - X_* \in (35/36, 1)$; clearance $\|X_* - X\| > 1/36$ also uses an upper bound on $X - X_*$ (e.g., $X < 7/10$ and $X_* \ge 1/16 \implies X - X_* < 51/80$, giving $\|X_* - X\| > 29/80 > 1/36$, while for the Cantor and one-third controls $X - 4S \in (1/2, 8/15)$ already keeps $|\Delta| < 1/5 < 1/2$). The statement itself is true and independently certified on row zero in `scripts/phase61_w2_ex_ln2_a1a2_sol.py:379-381`.
   - **Suggested fix:** State the trivial upper bound $X < 7/10$ (yielding $X - X_* \in (1/2, 51/80)$ and $\|X_* - X\| > 29/80 > 1/36$) explicitly in that sentence.

### Nit

1. **Explicit `OB-12` identifier in the `Open` summary (`notes/phase61/w2-ex-ln2-a1a2-sol.md`, line 127).** Both $D^-(\ln 2; 4) < 1$ and infinitely many native hits are clearly marked `Open`; naming `OB-12` explicitly alongside them (matching `w1-a1-ln2-taylor-sol.md` and Phase 59) would strengthen benchmark-tracking consistency.
2. **Minor notation & phrasing polish (`notes/phase61/w2-ex-ln2-a1a2-sol.md`, lines 3, 25, 38–40).**
   - Lines 38 and 40 reuse the symbol $a$ as both the fixed exponent in $q = 3^a$ and the summation/exclusion index in $s_q = \sum_{3^a \le q} 2^{-3^a}/3^a$ and $m \ne 3^a$.
   - Line 3's phrasing *"On every sufficiently late proportional interval ... tends to infinity"* is slightly compressed compared to line 27's precise statement (*"$T(I) \to \infty$ throughout any proportional family of windows"*).
   - Line 25 could optionally note in passing that bounded starting indices $p$ below the asymptotic threshold $Q_0$ are absorbed into the $O(1)$ term of $p + L - 1 \le \nu p + O(1)$ by irrationality of $\ln 2$.
3. **Embedded AST audit coverage (`scripts/phase61_w2_ex_ln2_a1a2_sol.py`, lines 22–34).** While our independent AST audit confirms the script has zero negative 2-argument exponents, the embedded `forbidden()` check does not inspect negative 2-argument `ast.Pow` or 2-argument `pow(x, -k)` (which silently produce floats in Python). Adding that check (while still allowing 3-argument modular `pow(a, -1, m)`) would harden future self-audits.

---

## 5. Verdict

**Verdict: Accept with minor fixes.**

The new exact three-match count theorem (§1), the strengthened $O(q 2^{-q})$ peeling error and uniform full-packet rank certification (§2), the A1/A2 discrepancy transfer reconciliation and $r$-successor sharpenings Eqs. (6)–(7) (§3), the arbitrary-lag remainder and $V$-word exclusion bounds (§4), and the held-out falsification of all 37 carry/lag rules plus five-control first-peeled-$V$ separation (§5) are mathematically sound and independently verified with exact dual-mode replay and digest parity. Addressing the two minor local wording/label items in §4 (lines 99 and 101) will make the manuscript completely airtight.

*Note: Cross-provider AI review is not independent human peer review.*
