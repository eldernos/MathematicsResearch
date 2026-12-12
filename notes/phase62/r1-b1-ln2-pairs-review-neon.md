# Phase 62 Cross-Provider Skeptical Referee Audit · R1-B1-Ln2Pairs-Neon

- **Audit ID:** `R1-B1-Ln2Pairs-Neon`
- **Audited work:** `W1-B1-Ln2DisjointPairs` (authored by Sol xhigh)
- **Branch:** `research/phase-62-classical-digit-distribution`
- **Audited targets:**
  - `notes/phase62/w1-b1-ln2-pairs-sol.md` (122 lines, 19,939 bytes, SHA-256 `35179df24c686a8f3259af61e9369bb525be1bd8ee173d0d24ba7b179b3bde6f`, pure LF)
  - `scripts/phase62_w1_b1_ln2_pairs_sol.py` (371 lines, 14,940 bytes, SHA-256 `cf0af7eca2753f7e69293913c2397bb8d72bc89b7f24c7b2f531919fe133a326`, pure LF)
- **Verdict:** **Accept**
- **Finding counts:** `0 Critical`, `0 Major`, `2 Minor`, `4 Nit`
- **Provenance notice:** Cross-provider AI review is not independent human peer review.

---

## 1. Executive Summary

Independent mathematical re-derivation of every theorem, bound, constant, and sign in `notes/phase62/w1-b1-ln2-pairs-sol.md`, paired with independent Windows replay (`python -I -B` and `python -I -B -O`), AST inspection, and full table/prose cross-checking of `scripts/phase62_w1_b1_ln2_pairs_sol.py`, confirms all stated results and finite certificates. No blocking mathematical, logical, evidence-labeling, or computational defects were found. Two minor expository/alignment points and four nits are recorded below for optional polish before Wave II handoff.

---

## 2. Independent Mathematical Re-derivation

### 2.1 Exact column-0 native gate, ordinary base-4 digits, and the same-label triple alternative (§1, lines 9–35)

1. **Native gate (1) vs. columns 3 and 6 (lines 9–15).**
   Write $G = \lfloor 36g \rfloor = 3k + a$ ($0 \le k < 12$, $0 \le a < 3$), $B = \lfloor 36r \rfloor$, $V = (G + B + 1) \bmod 36 = 12v + b$ ($0 \le v < 3$, $0 \le b < 12$). Then $\lfloor 12g \rfloor = k$ so $d(3g) = k \bmod 4$, and $d(r) = \lfloor 4r \rfloor = \lfloor B/9 \rfloor$. Writing $k = 4m + c$ ($m \in \{0,1,2\}$, $c = k \bmod 4$) and $B = 9c + r'$ ($0 \le r' \le 8$) gives
   \[
   G + B + 1 = 3k + 9c + (a + r' + 1) = 12(m + c) + (a + r' + 1).
   \]
   Since $m + c \equiv k \pmod 3$ and $1 \le a + 1 \le a + r' + 1 \le a + 9 \le 11 < 12$ (zero carry modulo 12), the native comparison $d(3g) = d(r)$ holds if and only if $v = k \bmod 3$ and $a + 1 \le b \le a + 9$, matching eq. (1) exactly. For physical column $j = 3t$ ($t \in \{0,1,2\}$), $4^n j \bmod 9 = 3t$ gives $g_j = \{g + t/3\}$ and $r_j = \{r - t/3\}$, shifting $G \mapsto (G + 12t) \bmod 36$ and $B \mapsto (B - 12t) \bmod 36$ without boundary error (since $12t \in \mathbb{Z}$). Thus $V$ and $a$ are invariant, while $k_j = (k + 4t) \bmod 12 \equiv k + t \pmod 3$. Solving $k + t \equiv v \pmod 3$ gives the unique matching column $j = 3((v - k) \bmod 3)$ whenever $a + 1 \le b \le a + 9$, and no match in $\{0,3,6\}$ otherwise. On three-match rows ($3 \le b \le 9$), $a + 1 \le 3 \le b \le 9 \le a + 9$ holds for all $a \in \{0,1,2\}$, confirming that sector equality $v = k \bmod 3$ alone separates column 0 from columns 3 and 6.

2. **Ordinary base-4 digit implication (lines 17–23).**
   Writing $g = k/12 + \xi$ ($0 \le \xi < 1/12$), $r \in [(k \bmod 4)/4, (k \bmod 4 + 1)/4)$ shifts $g + r$ onto $[ (k + 3(k \bmod 4))/12 + \xi,\ (k + 3(k \bmod 4))/12 + \xi + 1/4 )$. Since $(k + 3(k \bmod 4))/12 = (m + c)/3 \equiv (k \bmod 3)/3 \pmod 1$ and $0 \le (k \bmod 3)/3 + \xi < (k \bmod 3)/3 + \xi + 1/4 < ((k \bmod 3) + 1)/3 \le 1$, the interval never wraps past $1$. Under a native hit, $v = k \bmod 3$, so $u = \{g + r\} \in [v/3, (v+1)/3)$, forcing $d(u) = \lfloor 4u \rfloor \in \{v, v+1\}$. The worked examples $n = 41$ ($G = 35, V = 29, k = 11, v = 2$, matched digit $3$, ordinary digit $3$) and $n = 126$ ($G = 34, V = 27, k = 11, v = 2$, matched digit $3$, ordinary digit $2$) check out identically in the replay.

3. **Exact finite clock and clearance (line 25).**
   For $q = 3^A \ge 27$, $B_q = \{n : q < 2n < 3q\}$ has $|B_q| = q$ even binary indices $i = 2n = s + 2j$ ($s = q+1$, $e = 3q-1$, $0 \le j < q$). Because $\varphi(3^a) = 2 \cdot 3^{a-1} \mid 3^a(3^{A-a} - 1) = q - 3^a$ (as $3^{A-a} - 1$ is even), $2^{q - 3^a} \equiv 1 \pmod{3^a}$, so $2^i s_q \equiv (4^j/q) \cdot 2 \sum_{a=1}^A q/3^a = 4^j (q-1)/q \equiv p_j/q \pmod 1$ with $p_j = (-4^j) \bmod q \equiv 2 \pmod 3$. Since $\gcd(4 p_j, q/9) = 1$, $\{36 p_j/q\}$ is a nonzero multiple of $9/q$, giving distance $\ge 9/q$ to both adjacent integers. The omitted core correction at $i \le 3q-1$ is bounded by
   \[
   36 \cdot 2^{3q-1}\left(\frac{2^{-3q}}{3q} + \sum_{k \ge 2}\frac{2^{-3^k q}}{3^k q}\right) < \frac{6}{q} + \frac{3 \cdot 2^{-6q}}{q} < \frac{7}{q}.
   \]
   Hence $G = \lfloor 36 p_j / q \rfloor$ is exact, and $\operatorname{dist}(g, 36^{-1}\mathbb{Z}) > (9/q - 7/q)/36 = 1/(18q)$ on every packet row.

4. **Same-label triple alternative $T_q \le E_q \le 3(H_q + J_q)$ (lines 27–35).**
   Induction on $A \ge 2$ confirms $4^{q/9} \equiv 1 + q/3 \pmod q$ and $\operatorname{ord}_q(4) = q/3 = 3p$ ($p = q/9$). Since $p_j \equiv 2 \pmod 3$, $p_{j+p}/q \equiv p_j/q + 2/3 \pmod 1$, so $G_{j+p} = (G_j + 24) \bmod 36$ and $G_{j+2p} = (G_j + 12) \bmod 36$. Thus each triple $\Gamma_{t,j} = \{j + 3tp, j + (3t+1)p, j + (3t+2)p\}$ ($0 \le j < p$, $0 \le t < 3$) preserves $a$ and $k \bmod 4$ while sweeping all three values of $k \bmod 3$. The $3p = q/3$ triples are pairwise disjoint and partition $B_q$.
   - **Well-definedness and disjointness check:** For a triple $\Gamma$ with $e(\Gamma)$ eligible starts ($a+1 \le b \le a+9$), $h(\Gamma)$ native hits, and $j(\Gamma) = \mathbf{1}_{|\{V(x): x \in \Gamma\}| > 1}$: if $j(\Gamma) = 0$, either $e(\Gamma) = 0$ or $e(\Gamma) = 3$ with $h(\Gamma) = 1$ by (1), so $e(\Gamma) = 3 h(\Gamma)$; if $j(\Gamma) = 1$, $e(\Gamma) \le 3 \le 3(h(\Gamma) + 1)$. Summing over the partition yields $T_q \le E_q \le 3(H_q + J_q)$, hence $H_q + J_q \ge \lceil T_q/3 \rceil$. Note that native hits counted in $H_q$ can occur inside unequal triples counted in $J_q$; this does not weaken (2) (the stronger bound $E_q \le 3(H_q^{\mathrm{eq}} + J_q)$ holds a fortiori), and the $J_q$ pairs extracted one per unequal triple are strictly endpoint-disjoint because the triples partition $B_q$.
   - **Truncated windows and $W_q$ (line 33):** A triple $(t, j)$ fits in $\{0, \dots, M-1\}$ iff $j < M - (3t+2)p$, confirming the exact complete-group count $\sum_{t=0}^2 \max(0, \min(p, M - (3t+2)p))$. On $W_q$, $M = \lfloor 5q/8 \rfloor - (q-1)/2 \le q/8 + 1/2 < 2q/9 = 2p$ for all $q \ge 27$, so $W_q$ has zero complete groups and no periodic group average is applied to $W_q$.
   - **External dependency (line 35):** $T_q \to \infty \implies H_q + J_q \to \infty$ correctly inherits both Bailey–Borwein Stoneham normality and Krisman's smooth-denominator bound via Phase 61's three-match theorem.

### 2.2 Absolute Taylor anchor, activation segments, and exact peeled floors (§2, lines 39–64)

1. **Absolute anchor (3) and unwrapped signs (lines 39–52).**
   With $L = \lfloor (T+3)/3 \rfloor$ we have $T+1 \le 3L$ and $3(T+1) 2^{T+1} \le 9L \cdot 8^L < 4(2L+1) 9^L$ (since $(9/8)^L \ge 9/8$ for $L \ge 1$), so the positive $\operatorname{atanh}(1/3)$ tail is $< 3/(4(2L+1)9^L) < 2^{-(T+1)}/(T+1) < X - C_T$, yielding $0 < f - C_T < U_T = 2^{-T}/(T+1)$. For every $i \in [q+1, 3q-1]$, the powers $3^a \le i$ are precisely $3^a \le q$, so $2^i s_q + Y_i + \sum_{i < m \le T} 2^{i-m}/m = 2^i C_T$, confirming the identity in (3). Since $E_i \mid E^* = \operatorname{lcm}(1, \dots, e) < 2^{\ell(E^*)}$ and $T \ge e + \ell(E^*) + 4$, $E_i 2^i (f - C_T) < E^* 2^{e - T}/(T+1) < 1/(16(T+1))$. Backward recovery $Y_{i-1} = (Y_i - 1/i)/2$ holds from $e$ down to $s$ because $(q, 3q)$ contains no power of $3$. From $2^i(X - s_q) = Y_i + \Omega_i$, both $Y_{i'} - Y_i - A(f - s_q) = A(X - f) + \Omega_i - \Omega_{i'} > 0$ and the normalized anchor-residual difference $A(f - C_T) > 0$ are exact.

2. **Odd-part activation cuts and period 6 (line 54).**
   For $\mathcal{D} = \{1,3,5,7\}$, $\operatorname{lcm}(\mathcal{D}) = 105$, and $\operatorname{ord}_{105}(4) = \operatorname{lcm}(1,2,3) = 6$. A retained slot $m = d 2^r$ ($m \ne 3$) activates when $i \ge m + r$, contributing $2^{i-m-r}/d \in 105^{-1}\mathbb{Z}$. Between cuts, $105 P_i$ multiplies by $4$ per base-4 step, so lag $6$ multiplies $105 P_i$ by $4^6 = 4096 \equiv 1 \pmod{105}$, enforcing $\{P_{i+12}\} = \{P_i\}$. A slot with $m + r \in [q+1, 3q-1]$ satisfies $r \le \lfloor \log_2(3q-1) \rfloor$ and $q+1 - \lfloor \log_2(3q-1) \rfloor \le m \le 3q-1$. Independent check confirms the endpoint ratio is already $< 4$ for all $q = 3^A \ge 27$ (ratio $80/22 \approx 3.636$ at $q = 27$, decreasing to $3$), so each of the 4 rays has at most 2 slots activating inside the packet, giving at most 8 cuts and at most 9 segments (empirically 6 or 7 cuts across $A = 3 \dots 24$). Each segment of length $M_j$ supplies $\max(0, M_j - 6)$ lag-6 edges (properly handling segments of length $< 6$, which occur at $q = 81$).

3. **Peeled lower bound $\widetilde{R}_i$ and clearance (lines 56–64).**
   Decomposing $2^i R - \widetilde{R}_i = 2^i(U_T - (f - C_T)) + 2^i \sum_{m \in \mathcal{Q}_i} 2^{-m}/m + 2^i \sum_{m > T, m \ne 3^a} 2^{-m}/m$ confirms strict positivity ($> 0$) and the upper bound $< 2^{i+1} U_T + 2^{i - m'_i + 1}/m'_i$ (since rays are disjoint, all $m \in \mathcal{Q}_i$ are distinct integers $\ge m'_i$; if $\mathcal{Q}_i = \varnothing$ then $m'_i = T+1$ still dominates $0$). Any first pending slot satisfies $m > i - \log_2 i$ (immediate if $m \ge i$, else $r < \log_2 i$ gives $m > i - \log_2 i$), and consecutive retained slots on ray $d$ double ($m_2 = 2 m_1$), yielding $2^{i - m'_i + 1}/m'_i = O(i 2^{-i}) = O(q 2^{-q})$ uniformly on $[s, e]$, while $T \ge 4q + 4\ell(q) + 96$ makes $2^{i+1} U_T \ll q 2^{-q}$. Against Phase 61 eq. (5) at $a = 1, t = 0, b = 36, \lambda = 1/4$ (which uses Krisman's smooth case $D = \{2,3\}$ and covers $q \le i < 3q$ including $e = 3q-1$), $36(2^i R - \widetilde{R}_i) = O(q 2^{-q}) \ll 36 \cdot 2^{-q/4}$, certifying $B = \lfloor 36 \widetilde{R}_i \rfloor \bmod 36$, the exact peeled lag-6 difference modulo 36 with shared $z_i = \{P_i\} = \{P_{i'}\}$, and the rank-$B$ native interval $\{\widetilde{R}_i\} \in [(k \bmod 4)/4, (k \bmod 4 + 1)/4)$.

### 2.3 Disjoint lag-6 pair divergence, superlogarithmic growth, and conditional discrepancy transfer (§3, lines 68–88)

1. **Repeated-$V$ bound at fixed lag $h$ (lines 68–76).**
   From $36u - V \equiv \{36g\} + \{36r\} - 1 \pmod{36}$ and irrationality of $S$ (so $\{36g\} > 0$), $u - V/36 \equiv \eta_n \pmod 1$ with $|\eta_n| < 1/36$. If $V_{n+j} = V_{n+h+j}$ for $0 \le j < m$, then the centered differences $\delta_j \equiv 4^{n+j}(4^h - 1)X \pmod 1$ satisfy $|\delta_j| < 1/18$. Because $|\delta_{j+1} - 4\delta_j| < 5/18 < 1$ is integral, $\delta_{j+1} = 4\delta_j$ in $\mathbb{R}$, giving $\|Q X\| = |\delta_0| < 4^{-(m-1)}/18$ with $Q = 4^n(4^h - 1)$. For fixed $h$, $Q$ is $D$-smooth for the fixed prime set $D = \{p : p \mid 2(4^h - 1)\}$ (for $h = 6$, $D = \{2,3,5,7,13\}$), so Krisman Theorem 1.1 yields $\|Q X\| > Q^{-\alpha}$ for all $n \ge n_0(\alpha, h)$. When $n < N$, $Q < 4^{N+h}$ and $m = \lfloor \alpha(N+h) \rfloor + 2$ gives $m - 1 > \alpha(N+h)$, hence $4^{-(m-1)}/18 < 4^{-\alpha(N+h)} < Q^{-\alpha}$, contradiction.

2. **Zero-reuse block matching, $K_I \to \infty$, and superlogarithmic sum (lines 78–84).**
   Partitioning each of the at most 9 activation segments of length $M_j$ into $\lfloor M_j/(m+6) \rfloor$ disjoint blocks of $m + 6$ consecutive starts ensures that every block $\{n, \dots, n+m+5\}$ contains both endpoints of $(n+r, n+r+6)$ for every $0 \le r < m$ inside the same activation segment. For $I \subset B_q$ with $q$ large enough that $(q+1)/2 \ge n_0(\alpha, 6)$, the repeated-$V$ exclusion guarantees an unequal-$V$ pair $(n+r, n+r+6)$ inside every complete block. Disjointness of blocks implies strict zero endpoint reuse. Summing over at most 9 segments gives
   \[
   K_I \ge \sum_j \left\lfloor \frac{M_j}{m+6} \right\rfloor \ge \frac{M}{m+6} - 9.
   \]
   If $M/N \ge c > 0$, fixing $\alpha < c/(2(L+9))$ and taking $q$ sufficiently large gives $m + 6 \le 2\alpha N$ and $K_I > L$, proving $K_I \to \infty$ on both $B_q$ ($M/N \to 2/3$) and $W_q$ ($M/N \to 1/5$) using Krisman alone (no Stoneham normality needed for literal $V$). Because $B_{3^A}$ ($A \ge 3$) are pairwise disjoint and contiguous, the number completed in $[0, N)$ is $\lfloor \log_3(2N-1) \rfloor - 3 = \log N / \log 3 + O(1)$, and Cesàro divergence of $K_{B_q} \to \infty$ implies $\bigl(\sum_{B_q \subset [0,N)} K_{B_q}\bigr)/\log N \to \infty$.

3. **Arbitrary-lag matching (line 86).**
   Both upper bounds ($\lfloor M/2 \rfloor$ and $M - M_*$) and the two-case realization (majority matched to minority; or discard one vertex if $M$ is odd so every class has size $\le (M-1)/2$, then pair index $i$ with $i + \lfloor M/2 \rfloor$ in sorted order) are exact. Each disjoint unequal pair contributes $\ge 1$ start with $V \ne t$ for any fixed $t \in \{0,12,24\}$.

4. **Conditional fixed-gap transfer (line 88).**
   Re-deriving directly for $B_q$ ($|B_q| = q$, $N = (3q+1)/2$): if $\ell + v \ge 1/5$, then since $K \le q/2$ implies $\eta \le 1/2$, we have $\ell + v \ge 1/5 > \eta/5$. If $\ell + v < 1/5$, then $\ell < 1/5$, so every good consecutive pair in the arc $A$ determines the same $c \in \{0,1/3,2/3\}$ (since $4x - y$ varies over length $5\ell < 1$), and two good successors shrink the hull $[a, a+\ell] \cup \{\tilde{c}\}$ (length $\le 4\ell/3$) by $1/16$ to length $\le \ell/12$. At most $3Nv + 2$ starts in $B_q$ fail to have $n, n+1, n+2 \in [0, N)$ all good; on the remaining starts, $V_n \ne 36c$ restricts $g_n$ to $36$ arcs of total length $\le 36(\ell/12) = 3\ell$. Because the finite clock $p_j/q$ traverses the $3/q$-spaced grid $\{p/q : p \equiv 2 \pmod 3\}$ exactly 3 times with $0 < g_j - p_j/q < 7/(36q) < 1/q$, each clock arc of length $L_m$ captures at most $q L_m + 4$ starts, giving total swept count $\le 3\ell q + 144$ without even invoking Stoneham normality. Hence
   \[
   \eta q \le K \le 3 N v + 2 + 3\ell q + 144 \implies \eta \le \left(\frac{9}{2} + \frac{3}{2q}\right)v + 3\ell + \frac{146}{q} \le 5(\ell + v) + \frac{146}{q}
   \]
   for all $q \ge 3$. Taking the infimum over arcs yields $D_N(X; 4) \le 1 - \eta/5 + 146/(5q)$, proving $D^-(X; 4) \le 1 - \eta/5$ and $D_N(X; 4) \le 1 - \eta/10$ for all sufficiently late selected $N = (3q+1)/2$. For a degree-$\le \Delta$ graph of unequal edges, $|E| \le \Delta |\{u : V_u \ne t\}|$ gives $|S| \ge |E|/\Delta$. Every constant and sign is exact.

### 2.4 Packet-dependent rational-translate obstruction and $X_*$ (§5, lines 108–112)

1. **Rational-translate freeze (line 108).**
   For $n_0 = (q+1)/2$, $n_1 = (3q-1)/2$, $c \in \{0,1/3,2/3\}$, and $X_0 = (k+c)4^{-n_0}$, every $n \in [n_0, n_1]$ has $\{4^n X_0\} = c$. For $|X' - X_0| < 4^{-n_1}/(18q)$, $\varepsilon_n = 4^n(X' - X_0)$ satisfies $|36\varepsilon_n| < 2/q$. Since $36 g_n = G_n + \theta_n$ satisfies $2/q < \theta_n < 1 - 2/q$ (indeed $\theta_n > 9/q$ and $1 - \theta_n > (3 - 3 \cdot 2^{-6q})/q$), $36(c + \varepsilon_n - g_n) = (36c - G_n - 1) + (1 - \theta_n + 36\varepsilon_n)$ has fractional term strictly in $(0, 1)$, locking $B'_n = (36c - G_n - 1) \bmod 36$ and $V'_n = 36c$ across the entire packet. Thus all nine shifts miss and all unequal-pair counts vanish. Because centers are spaced by $4^{-n_0}$, there always exists $X_0$ with $4^{-n_0}/2 \le |X - X_0| \le 2 \cdot 4^{-n_0}$; any rational $\Delta$ with $X + \Delta \in (X_0 - \rho, X_0 + \rho)$ has $|\Delta| > 4^{-n_0}/4$, shifting the residual in (3) by $-E_i 2^i \Delta$ of magnitude $> E_s/4 \ge 1/4 > 1/(16(T+1))$, unconditionally rejecting the translated origin while preserving the Taylor recurrence, tail, peeled error, and periodic residues.

2. **$X_*$ lag-6 vs. arbitrary-lag separation (line 110).**
   For $X_* = 0.01\,0011\,000111\cdots_4$, run index $k$ satisfies $k \in [\sqrt{q/2}, \sqrt{3q/2}] + O(1)$ on $B_q$, giving $O(\sqrt{q})$ runs. Whenever a start $n$ is at least $m = \lceil \log_4(6q) \rceil + 1 = O(\log q)$ steps before the end of its run, $u_n$ lies within $\frac{1}{3} 4^{-m} < 1/(18q)$ of $0$ or $1/3$, locking $V_n \in \{0, 12\}$ by the exact clock clearance. Hence at most $O(\sqrt{q}\log q)$ starts are exceptional; every unequal lag-6 pair must touch an exceptional start (for large $q$, $m > 6$), capping lag-6 pairs at $O(\sqrt{q}\log q)$ while arbitrary lags pair the two $\sim q/2$ modal populations.

### 2.5 Evidence Labels Audit

Every major claim carries an accurate, strictly separated label (`Paper proof`, `Paper proof using External input`, `External input`, `Conditional`, `Finite certificate`, `Open`). Line 5 explicitly states that no new result carries `Kernel-verified` or `Lean-supported paper proof`, line 104 explicitly qualifies the discovery/holdout table as finite measurements, and line 112 explicitly states that both main literal estimates remain `Open` and that cross-model review is not independent human peer review. Zero overclaiming was detected.

---

## 3. Independent Verifier Replay & AST Audit

### 3.1 Replay Parity (Windows CPython 3.13.13)

Both required commands were executed independently from the repository root (`C:\Users\chaos\MathematicsResearch`):

| Check | `python -I -B` | `python -I -B -O` | Note receipt (lines 118–122) | Parity |
|---|---|---|---|---|
| Exit code | `0` | `0` | `0` | Match |
| Source length / CR bytes | `14940` / `0` (trailing LF) | `14940` / `0` (trailing LF) | `14940` / LF only | Match |
| Source SHA-256 | `cf0af7eca2753f7e69293913c2397bb8d72bc89b7f24c7b2f531919fe133a326` | same | `cf0af7eca2753f7e69293913c2397bb8d72bc89b7f24c7b2f531919fe133a326` | Match |
| Stdout length / CR bytes | `5460` / `0` | `5460` / `0` | `5460` / LF only | Match |
| Stdout SHA-256 | `40d7421cfb962a0f27f8938cf59100fb2b3746b3157ca43de531244ec9e84595` | `40d7421cfb962a0f27f8938cf59100fb2b3746b3157ca43de531244ec9e84595` | `40d7421cfb962a0f27f8938cf59100fb2b3746b3157ca43de531244ec9e84595` | Byte-identical |
| Stderr length / SHA-256 | `0` / `e3b0c442...7852b855` | `0` / `e3b0c442...7852b855` | `0` / `e3b0c442...7852b855` | Match |

Line-ending check on `notes/phase62/w1-b1-ln2-pairs-sol.md`: `19939` bytes, `0` CR bytes, trailing LF. Automated parsing of all 56 cells in the §4 table (lines 94–102) and every numerical claim in lines 5, 23, and 104 produced **0 mismatches** against replay stdout.

### 3.2 Independent AST & Algorithmic Audit

Independent AST inspection of `scripts/phase62_w1_b1_ln2_pairs_sol.py` confirmed:

- **Imports:** `ast`, `collections.Counter`, `fractions.Fraction`, `hashlib.shake_256`, `math.{gcd, isqrt, lcm, prod}`, `pathlib.Path`, `sys`. Zero floating-point math imports (`math.log`, `exp`, `sqrt`, `Decimal` absent).
- **Forbidden constructs:** Zero `ast.Assert` nodes (all checks use `require()` and survive `-O`), zero `try/except` blocks (no silent exception swallowing), zero `float`/`complex`/`bool` constants, zero references to `float`, `complex`, `eval`, `exec`, `compile`, or `__import__`. The identifier `log` occurs solely as a local variable holding the exact rational enclosure `(taylor[0], taylor[1] + u)` of $\ln 2$. The single `/` operator (line 349, `(head - F(1, i)) / 2`) divides a `Fraction` by `int`, returning an exact `Fraction`.
- **Hardcoded fixture check:** `NATIVE` (line 15) defines the four tested packets and serves strictly as a regression cross-check against live computed `len(matched)` (line 289); all reported values are computed live via exact outward-rounded `Fraction` arithmetic and certified open-interval floors (`cert_floor`, lines 51–55, verifying `lo < hi` and `floor(lo) == ceil(hi) - 1`).
- **Greedy lag-6 matching optimality:** Because admissible lag-6 edges decompose by residue class modulo 6 into vertex-disjoint paths, processing `left` in increasing order in `period_pairs` (lines 220–235) never encounters an already-used `right`, attains the exact maximum matching size $\sum \lceil k/2 \rceil$, verifies identical residue mod 105 on every admissible edge (line 229), and asserts zero vertex reuse (`len(used) == 2 * len(pairs)`, line 234).

---

## 4. Classified Findings

### Critical (0)

None.

### Major (0)

None.

### Minor (2)

1. **[Minor] Freeze-center choice differs between the unconditional proof and the replay script** (`notes/phase62/w1-b1-ln2-pairs-sol.md:108`; `scripts/phase62_w1_b1_ln2_pairs_sol.py:178, 313-315`).
   - *Detail:* Line 108 of the note proves unconditional anchor rejection by choosing a center $X_0 = (k+c)4^{-n_0}$ with $4^{-n_0}/2 \le |X - X_0| \le 2 \cdot 4^{-n_0}$, guaranteeing $|\Delta| > 4^{-n_0}/4$ without invoking irrationality of $\ln 2$ at dyadics. In `controls()` (line 178), `center = F(cert_floor(log, 1 << s, F(1, 2)), 1 << s)` selects the *nearest* dyadic center ($|X - X_0| < 4^{-n_0}/2$). Because line 315 explicitly certifies $|E_s 2^s \Delta| > 3/4$ on all four tested packets and line 108 accurately describes the replay as using "a dyadic translation into the interval for $c=0$ and verifies the displacement against the literal anchor at entry", no claim is falsified. Still, either shifting `center` in the script to lie in $[4^{-n_0}/2, 2 \cdot 4^{-n_0}]$ or noting "nearest dyadic center" in line 108 would align theory and implementation exactly.

2. **[Minor] Implicit lower-endpoint threshold in the repeated-$V$ window statement** (`notes/phase62/w1-b1-ln2-pairs-sol.md:76`).
   - *Detail:* Line 76 states "On a window ending before $N$, take $m = \lfloor \alpha(N+h) \rfloor + 2$. Its repeated words at lag $h$ are excluded because $Q < 4^{N+h}$." Applying Krisman uniformly across the window also requires every start $n$ in the window to exceed $n_0(\alpha, h)$. This is satisfied in the paper's context ($I \subset B_q$ with $\min I \ge (q+1)/2 \to \infty$ as $q \to \infty$, stated on line 84, and preceded by "uniformly for all sufficiently large $n$" on line 76), but writing "On a window of sufficiently large starts ending before $N$" would make the sentence self-contained.

### Nit (4)

1. **[Nit] Endpoint inclusivity in opening summary wording** (`notes/phase62/w1-b1-ln2-pairs-sol.md:3`).
   - Line 3 writes "with no selected odd-part activation between the endpoints", whereas an activation at the right endpoint $i' = i + 12$ (or $i'-1$) is excluded while activation at $i$ is included (precisely stated on line 54 via cuts before each even row with a new activation since the preceding row). Phrasing this as "no new selected odd-part activation in $(2n, 2n+12]$" removes any ambiguity.

2. **[Nit] Explicit $\eta > 0$ and the $+2$ right-boundary starts in the conditional transfer** (`notes/phase62/w1-b1-ln2-pairs-sol.md:88`).
   - Line 88 leaves $\eta > 0$ implicit (note $K \le q/2$ forces $\eta \le 1/2$) and writes "pays $3Nv$ exceptional starts", omitting the $+2$ terminal starts $n = N-2, N-1$ of $B_q$ whose second successor lies outside $[0, N)$; those contribute $2/q = O(1/q) = o(1)$ in density and do not change the constant $5$ or any inequality.

3. **[Nit] Non-disjointness remark on $H_q + J_q$ and pure lag-$p$ option** (`notes/phase62/w1-b1-ln2-pairs-sol.md:27-31`).
   - Native hits counted in $H_q$ may occur inside unequal triples counted in $J_q$, which is harmless for (2) since $e(\Gamma) \le 3 \le 3(h(\Gamma) + 1)$ holds on every unequal triple. Also, selecting $(x_0, x_1)$ when $V_0 \ne V_1$ and $(x_1, x_2)$ otherwise yields all $J_q$ disjoint unequal pairs at pure lag $p$, avoiding lag $2p$ if desired.

4. **[Nit] Scope of built-in `audit_source()` blacklist** (`scripts/phase62_w1_b1_ln2_pairs_sol.py:28-32`).
   - `audit_source()` checks `isinstance(node.value, (int, str, bytes, type(None)))` (which would admit `bool` as an `int` subclass) and blacklists `{"float", "complex", "eval", "exec"}` without checking for `compile`, `__import__`, or floating-point `math` functions. Independent AST audit confirmed none of these appear in the script.

---

## 5. Verdict

**Accept.** All mathematical proofs, bounds, constants, signs, edge cases, evidence labels, and finite replay certificates in `notes/phase62/w1-b1-ln2-pairs-sol.md` and `scripts/phase62_w1_b1_ln2_pairs_sol.py` are verified. No required fixes block acceptance; the two minor clarifications above are optional polish.
