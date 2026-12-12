# Phase 61 W1-A1 · Cross-Provider Skeptical Audit (`R1-A1-Ln2Taylor-Neon`)

- **Audited files (strictly read-only):**
  1. [w1-a1-ln2-taylor-sol.md](w1-a1-ln2-taylor-sol.md) (195 lines, 24,354 bytes, pure LF, SHA-256 `283d0b65c5778e7dc3963eed120054eb6eeb922d881b5cc7f7420475896f05ef`)
  2. [phase61_w1_a1_ln2_sol.py](../../scripts/phase61_w1_a1_ln2_sol.py) (390 lines, 17,756 bytes, pure LF, SHA-256 `ba5b8d9a9533612cd38273de4831b2cfc8264452affe59acb63fd99cb8d59e2c`)
- **Reviewer:** `R1-A1-Ln2Taylor-Neon` (`gemini-4-neon`, `xhigh`)
- **Verdict:** **`Accept with minor fixes`** (0 Critical, 0 Major, 2 Minor, 4 Nits)
- **Peer-review caveat:** Cross-provider AI review is not independent human peer review. Finite certificates establish finite sample facts only and change no benchmark status.

---

## 1. Executive Summary

Both `notes/phase61/w1-a1-ln2-taylor-sol.md` and `scripts/phase61_w1_a1_ln2_sol.py` survive ruthless, line-by-line mathematical re-derivation, independent numerical cross-checking, and exact dual-mode replay.

- **Single-cell discrepancy constant (Checklist 1 — VERIFIED, genuine $4\times$ improvement over Phase 60's TV constant):** Sol genuinely lowers the Phase 60 whole-table total-variation sweep factor $16/3$ ([w2-ex-log-ab-astra.md](../phase60/w2-ex-log-ab-astra.md#L86-L90)) by a factor of $4$ to **$4/3$** for a single cell $(\alpha, \beta)$ at any fixed shift $j \in \{0, \dots, 8\}$ via a **directed** gain/loss sweep: a single digit $\beta$ has two boundaries $(r, l]$ instead of four, and separating gains from losses bounds each direction by $\lambda_- + \lambda_+ \le 4\ell/3$ rather than $2(\lambda_- + \lambda_+)$. Because every consecutive window $I \subset B_q$ satisfies $M/N \le 2(q-1)/(3q+1) < 2/3 < 3/4$, we have $\max(4M/3, N) = N$ throughout $B_q$. Therefore $D^-(X; 4) \le 1 - \rho\delta$ ($\delta/5$ on $W_q$ and $2\delta/3$ on $B_q$, strictly improving $3\delta/16$ on both windows) is completely airtight.
- **Unadjusted `atanh(1/3)` signed origin recovery, carry/offset identities, and 4-control rejection (Checklist 2 — VERIFIED):** The new proof that the rounding residual $\mathcal{R}_i(Y_i) = E_i 2^i (f - C_t)$ lies strictly in $(0, 1/(16(t+1)))$ (positive for every $q = 3^a \ge 9$, tightening Phase 60's two-sided $(-1/16, 1/(16(t+1)))$) is exact; all identities in (2)–(5), repeated shifted labels at $h \in \{q/9, q/3\}$ ($q \ge 27$), exact carry transfers, and the unadjusted rejection of $4S + 1/3$, fair Cantor $4S + Y$, digit-coupled Cantor, and BA-268's protected lift re-derive cleanly.
- **Krisman `2612.00577v1` Theorem 1.1, repeated-word exclusion, guard shortfall, and fair Cantor full denominator-form control (Checklist 3 — VERIFIED):** The external statement of Theorem 1.1 matches the primary preprint verbatim (including unreduced fractions and ineffective threshold). The exact $\{2,3\}$-smooth factorization $s_D(Q) = 2^i q$, $r = b(4^h - 1)/q$, bounded valuation of every extra prime $\ell \notin \{2,3\}$, conditional repeated-word exclusion at $m \ge h + \eta q$ ($0 < \epsilon < \eta/2$), logarithmic-guard exponent shortfall $2h - O(\log q)$, tail-correction barrier $bhr/((i+d+1)(i'+d+1))$, and the almost-sure fair Cantor full denominator-form bound (shell spacing $d_0 = 1/(4sR^2)$, bad mass $< 96(sR)^{-\epsilon/2}$, zero native matches) are all rigorously proved.
- **Exact replay, SHA-256 parity, and independent AST & Machin-series cross-check (Checklist 4 — VERIFIED):** Both `python -I -B` and `python -I -B -O` exit `0` with empty stderr, byte-identical 1,924-byte ASCII/LF stdout, and exact SHA-256 matches to the note. An independent AST walk confirms zero `float`/`complex`, zero `ast.Div`, zero `ast.Assert`, zero negative powers, and stdlib-only exact imports. An independent Machin-formula (`2 atanh(1/17) + 4 atanh(1/26) + 8 atanh(1/19)`) recomputation confirms all five sample packets $q \in \{9, 27, 81, 243, 729\}$, all nine shifted hit vectors, all `12F - M` cell values, and the $q = 729$ guarded blocks at $738, 900$.
- **Evidence-label discipline (Checklist 5 — VERIFIED, with one minor abstract-compression note `M1`):** `OB-12` ([occurrence-benchmarks.toml](../../docs/benchmarks/occurrence-benchmarks.toml#L244-L263)), unbounded native recurrence $H_{B_q}(0) \ge 1$, and $D^-(\ln 2; 4) < 1$ remain explicitly `Open`, and no finite count is overclaimed.

No `Critical` or `Major` issues were found. Two `Minor` findings (`M1` lead-paragraph compression of $\rho \le 3/4$ and `Conditional`/`External input` labels; `M2` circular-looking seed expression at script line 113 before the genuinely independent verification at lines 121–141) and four `Nits` (`N1`–`N4`) are itemized in §5.

---

## 2. Detailed Mathematical Audit

### 2.1 Section 1 — Single-Cell Directed Sweep & Discrepancy Transfer (Checklist 1)
([w1-a1-ln2-taylor-sol.md:9-35](w1-a1-ln2-taylor-sol.md#L9-L35))

**Core constant audit (`4/3` vs. Phase 60's `16/3`, and `rho*delta` vs. `3*delta/16`):**
In Phase 60 ([w2-ex-log-ab-astra.md:86-90](../phase60/w2-ex-log-ab-astra.md#L86-L90)), bounding the total variation distance of the entire 16-cell table required tracking digit changes across all **4** quarter boundaries simultaneously on good starts, giving sweep measure $4 \cdot (4\ell/3) = 16\ell/3$ and limiting gap $\sigma / \max(16/3, 1/\rho)$. On $W_q$ ($1/\rho = 5 < 16/3$) and $B_q$ ($1/\rho = 3/2 < 16/3$), that yielded $3\sigma/16$.

We independently re-derive Sol's inequality (1) for a **single cell** $(\alpha, \beta)$ at any fixed shift $j \in \{0, \dots, 8\}$ on consecutive $I \subset B_q$ with $M = |I| - 1 > 0$, $I^\circ = I \setminus \{\max I\}$, and $N = 1 + \max I$:

1. **Arc-cost identity:** For extreme interval discrepancy $D_N(X; 4)$ of $x_n = \{4^n X\}$ ($0 \le n < N$), any circular arc $A \subset \mathbb{T}$ of length $\ell \in [0, 1]$ missing $Nv$ prefix phases satisfies $\ell + v \ge 1 - D_N(X; 4)$ (taking the complementary interval on $\mathbb{T}$ when $A$ wraps around $0$), and conversely taking near-extremizing intervals or their complements gives $\inf_A (\ell + v) = 1 - D_N(X; 4)$. **Verified.**
2. **Consecutive-pair hull:** If $A$ lifted to $[a, a + \ell]$ contains a consecutive pair $x, y \in [a, a + \ell]$ ($x \equiv 4^n X$, $y \equiv 4^{n+1} X \pmod 1$), then $4x - y \in \mathbb{Z}$, so $c = (4x - y)/3 \in \frac{1}{3}\mathbb{Z}$. Since $c = x + (x - y)/3 \in [a - \ell/3, a + 4\ell/3]$, the convex hull $[c - \lambda_-, c + \lambda_+]$ of $\{c\} \cup [a, a + \ell]$ satisfies $\lambda_-, \lambda_+ \ge 0$ and $\lambda_- + \lambda_+ \le 4\ell/3$ in all three relative positions of $c$ and $[a, a + \ell]$. Every good start $n \in I^\circ$ has a lift $\tilde{x}_n = c + s_n$ with $s_n \in [-\lambda_-, \lambda_+]$. **Verified.**
3. **Reference cell count:** For $g = \{4^n S_j\}$, $3c \in \mathbb{Z}$ fixes $d(3g) = d(3(g - c))$. Irrationality of $S_j$ keeps $t = \{g - c\}$ off $\frac{1}{12}\mathbb{Z}$. On $t \in (k/12, (k+1)/12)$ ($0 \le k \le 11$), $(d(3g), d(c - g)) = (k \bmod 4,\, 3 - \lfloor k/3 \rfloor)$, hitting each of the 12 off-diagonal pairs once on a single open arc of length $1/12$ and hitting no diagonal pair. Thus $|F_{\mathrm{ref}} - M u_{\alpha\beta}| \le E$ (exact $0$ if $\alpha = \beta$, single-arc clock error $\le E$ if $\alpha \ne \beta$). **Verified.**
4. **Directed one-cell sweep (holds for ALL $\lambda_-, \lambda_+ \ge 0$, including $> 1/4, > 3/4, \ge 1$):** Set $l = c - \beta/4$, $r = c - (\beta+1)/4$, so $d(c - g) = \beta \iff g \in \pi((r, l])$ and $d(c + s - g) = \beta \iff g \in \pi((r + s, l + s])$, where $\pi: \mathbb{R} \to \mathbb{T}$ is reduction mod $1$.
   - *Gain* ($g \notin \pi((r, l])$ and $g \in \pi((r+s, l+s])$ for $s \in [-\lambda_-, \lambda_+]$): take a lift $\tilde{g} \in (r+s, l+s]$. If $s \ge 0$, then $\tilde{g} \le l$ would give $r \le r+s < \tilde{g} \le l$, contradicting $g \notin \pi((r, l])$; hence $\tilde{g} \in (l, l + s] \subset (l, l + \lambda_+]$. If $s < 0$, then $\tilde{g} > r$ would give $r < \tilde{g} \le l+s < l$, contradiction; hence $\tilde{g} \in (r + s, r] \subset (r - \lambda_-, r]$.
   - *Loss* ($g \in \pi((r, l])$ and $g \notin \pi((r+s, l+s])$): take $\tilde{g} \in (r, l]$. If $s \ge 0$, $\tilde{g} > r+s$ would give $\tilde{g} \in (r+s, l+s]$, contradiction; hence $\tilde{g} \in (r, r + \lambda_+]$. If $s < 0$, $\tilde{g} \le l+s$ would give $\tilde{g} \in (r+s, l+s]$, contradiction; hence $\tilde{g} \in (l - \lambda_-, l]$.
   - Note that no wrap-around restriction on $\lambda_\pm$ is needed: if $\lambda_\pm \ge 1$, the projection is the full circle $\mathbb{T}$ of length $1 \le \lambda_\pm$ with count $M \le M\lambda_\pm + E$. Restricting further to $L_{n,j} = \alpha$ only lowers the gain and loss counts. Hence:
     $$F - F_{\mathrm{ref}} \le \#\{\text{good gains}\} + Nv \le (M\lambda_- + E) + (M\lambda_+ + E) + Nv \le \frac{4}{3}M\ell + Nv + 2E,$$
     and identically $F_{\mathrm{ref}} - F \le \frac{4}{3}M\ell + Nv + 2E$. Adding $|F_{\mathrm{ref}} - M u_{\alpha\beta}| \le E$ yields $|F - M u_{\alpha\beta}| \le \frac{4}{3}M\ell + Nv + 3E \le \max(4M/3, N)(\ell + v) + 3E$. **Verified.**
5. **No-consecutive-pair fallback:** If good prefix phases contain no consecutive pair in $\{0, \dots, N-1\}$, then $Nv \ge \lfloor N/2 \rfloor$. Since $I \subset B_q$ and $M = |I| - 1 \ge 1$, we have $N \ge M + 1 \ge 2$, so $\lfloor N/2 \rfloor \ge M/2 > M/4$. Because $\{g : d(3g) = \alpha\}$ is a union of three $1/12$-arcs, $0 \le F \le M_\alpha \le M/4 + 3E$, and since $u_{\alpha\beta} \in \{0, 1/12\}$, $|F - M u_{\alpha\beta}| \le M/4 + 3E \le Nv + 3E \le \max(4M/3, N)(\ell + v) + 3E$. Taking the infimum over arcs yields (1). **Verified.** (We also stress-tested both large directed sweeps up to $\lambda_\pm = 4/3$ and exact inequality (1) across 960 concrete test instances with exact $D_N$ and $E$; zero violations.)
6. **Window ratios and limiting gaps (lines 25–34):**
   - By Bailey–Borwein Theorem 1 (External input, verified at `nonnormality.pdf#page=4`: $\alpha_{b,c}$ is $b$-normal for coprime $b, c \ge 2$), $S = \alpha_{2,3}$ is normal in base $2$, hence in base $4^3 = 64$. On each $n \bmod 3$ class, $4^n j/9 \bmod 1$ is constant, so $\{4^n S_j\}$ is equidistributed; differencing prefixes on proportional windows gives $E = o(M)$ uniformly over arcs.
   - For **every** consecutive $I \subset B_q$: $M/N \le \frac{q-1}{(3q+1)/2} = \frac{2(q-1)}{3q+1} < \frac{2}{3} < \frac{3}{4}$, so $\max(4M/3, N) = N$ identically!
   - For $B_q$: $M/N = 2(q-1)/(3q+1) \to 2/3 \implies D^-(X; 4) \le 1 - 2\delta/3$.
   - For $W_q$ ($q \ge 27$, $w = 2\lfloor 5q/8 \rfloor$): $M = (w - q - 1)/2$, $N = (w + 2)/2$, so $M/N = (w - q - 1)/(w + 2) \to 1/5 \implies D^-(X; 4) \le 1 - \delta/5$.
   - Using all starts $I$ gives $|I|/N \le 2q/(3q+1) < 2/3 < 3/4$ (and $\lfloor N/2 \rfloor \ge |I|/4$ for all nonempty $I \subset B_q$), yielding the identical limiting constants.
   - *Subtlety noted in `M1`:* Only windows with $\rho \le 3/4$ (in particular all $I \subset B_q$) have $\max(4/3, 1/\rho) = 1/\rho$; the lead sentence on line 3 omits this domain restriction and bundles the conditional gap under `**Paper proof.**`.

---

### 2.2 Section 2 & Section 3 — Unadjusted `atanh(1/3)` Recovery, Signed Identities, Carries, and Four Control Rejections (Checklist 2)
([w1-a1-ln2-taylor-sol.md:36-110](w1-a1-ln2-taylor-sol.md#L36-L110))

- **Strict positivity of the unadjusted recovery residual (2) (lines 46–62):**
  With $E^* = \operatorname{lcm}(1, \dots, e)$, $t = e + \lfloor \log_2 E^* \rfloor + 5$ (script: `end + e_full.bit_length() + 4`, identically equal since `bit_length(n) = floor(log2(n)) + 1`), and $m_0 = \lfloor (t+3)/3 \rfloor$:
  - $t + 1 \le 3 m_0$ holds for every $t \ge 0$ (equality when $t \equiv 2 \pmod 3$).
  - Positive $\operatorname{atanh}(1/3)$ tail: $0 < X - f < \frac{2}{(2m_0+1)3^{2m_0+1}}\cdot \frac{9}{8} = \frac{3}{4(2m_0+1)9^{m_0}}$.
  - First omitted dyadic Taylor term: $X - C_t > \frac{2^{-(t+1)}}{t+1}$.
  - Comparison: $3(t+1)2^{t+1} \le 9 m_0 \cdot 8^{m_0} < (9m_0 + 9/2)8^{m_0} \le 4(2m_0 + 1)9^{m_0}$ for every $m_0 \ge 1$ (using $(9/8)^{m_0} \ge 9/8$).
  - Hence $0 < f - C_t < X - C_t < \frac{2^{-t}}{t+1}$.
  - Since no power of 3 lies in $(q, i]$ for $i \in B_q$, $2^i s_q + V_{i,t} + Y_i = 2^i C_t$, giving $\mathcal{R}_i(Y_i) = E_i 2^i (f - C_t)$. Because $2^t = 32 \cdot 2^e \cdot 2^{\lfloor \log_2 E^* \rfloor} > 16 \cdot 2^e E^* \ge 16 \cdot 2^i E_i$, we get $\mathcal{R}_i(Y_i) \in \left(0, \frac{1}{16(t+1)}\right)$ strictly. Rounding $\lfloor z + 1/2 \rfloor$ at $e$ recovers $J_e$, and since all $k \in (q+1, e]$ are retained, backward iteration $Y_{k-1} = (Y_k - 1/k)/2$ recovers every $J_i$ exactly without Krisman. **Verified.**
- **Core congruence, repeated shifted labels, and label exactness (line 64):**
  - For $q = 3^a$ ($a \ge 3$), $\varphi(3^b) = 2 \cdot 3^{b-1} \mid (q - 3^b)$ for $1 \le b \le a$, so $2^{q - 3^b} \equiv 1 \pmod{3^b}$ and $2\sum_{b=1}^a q/3^b = q - 1 \equiv -1 \pmod q$, giving $2^i s_q \equiv -4^k/q \pmod 1$ at $k = (i - q - 1)/2$.
  - Cubing $4^{3^{a-2}} \equiv 1 + 3^{a-1} \pmod{3^a}$ inductively (base $a = 2$: $4 = 1 + 3$) yields $4^p - 1 \equiv q/3 \pmod q$ ($p = q/9$) and $4^{3p} - 1 \equiv 0 \pmod q$, hence $A s_q \equiv -h/(3p) \pmod 1$ for $h \in \{p, 3p\}$.
  - For $q \ge 27$, $3 \mid p$, so $4^p \equiv 1 \pmod 9$; hence $3 \cdot 2^{i'}(s_q + j/9) \equiv 3 \cdot 2^i(s_q + j/9) \pmod 1$ for all $j \in \{0, \dots, 8\}$.
  - True vs. finite label: $12 \cdot 2^i(S - s_q) < 2/q + 3/(3q+2) < 3/q$ on $B_q$, while $12 \cdot 2^i(s_q + j/9) \in \frac{3}{q}\mathbb{Z}$ (since $9 \mid q$ for $q \ge 9$) clears the **next** integer by at least $3/q$ even if the finite phase is itself an integer (which occurs for certain $j \ne 0$ at $q = 9$). **Verified.** (Minor dummy-index collision noted in `N2`.)
- **Exact recurrence, signed differences, carries, and Fourier/coboundary test (3)–(5) (lines 66–99):**
  - (3) line 1: $Y_{i'} = 4^h Y_i + D_h(i)$ holds because $(i, i'] \subset (q, 3q)$ contains no powers of 3; multiplying by $E_{i'}$ gives $J_{i'} - 4^h (E_{i'}/E_i) J_i = E_{i'} D_h(i)$, invariant under $Y_i \mapsto Y_i + 2^i \Delta$.
  - (3) line 2: $Y_{i'} - Y_i - A(f - s_q) = A(X - f) + \Omega_i - \Omega_{i'} > 0$, with $\frac{h}{(i+1)(i'+1)} < \Omega_i - \Omega_{i'} < \frac{2h}{(i+1)(i'+1)}$ strict from the $r = 1$ term and geometric sum.
  - (3) line 3: $2^{i'} R_0 - 2^i R_0 \equiv AX + h/(3p) - A(S - s_q) \pmod 1$ (strictly negative core correction), and $\mathcal{R}_{i'}(Y_{i'})/E_{i'} - \mathcal{R}_i(Y_i)/E_i = A(f - C_t) > 0$.
  - (4): Since $0 < 4\tau_i < 4/(q+2) \le 4/11 < 1$, $\chi_{i,j} = \lfloor u_{i,j} + 4\tau_i \rfloor \in \{0, 1\}$, and $2^{i'} j/9 = 4^h (2^i j/9)$ exactly, so $(K_{i',j} + \chi_{i',j}) - (K_{i,j} + \chi_{i,j}) = (4^h - 1)K_{i,j} + \lfloor 4^h u_{i,j} + 4 D_h(i) \rfloor + \chi_{i',j} - \chi_{i,j}$ is exact in $\mathbb{Z}$.
  - (5): Standard 4-point DFT inversion gives $4F - M_\alpha = 2\Re(\zeta^{-\beta} A_1) + (-1)^\beta A_2$, tending to $-M/4$ (diagonal) or $+M/12$ (off-diagonal) under $U_{\mathrm{off}}$ as $M_\alpha/M \to 1/4$. Stepping by $h = p$ partitions $B_q$ into $p$ constant-label chains of length $q/p = 9$ (giving $8p$ pairs at $h=p$ and $6p$ pairs at $h=3p$, totaling $14q \in \{378, 1134, 3402, 10206\}$ shifted pairs, sum $15,120$). Telescoping differences along chains leaves only endpoint terms of undetermined sign, accurately identifying the missing step for (5). **Verified.**
- **Rejection of all four control origins at unadjusted $f$ (lines 100–109):**
  Under $X' = X + \Delta$ and $H = Y_i + 2^i \Delta$, $\mathcal{R}_i(H) = \mathcal{R}_i(Y_i) - E_i 2^i \Delta$:
  1. $4S + 1/3$: $X > 2(1/3 + 1/81) = 56/81$, $4S < 1/6 + 4/(9 \cdot 256) = 97/576 < 7/40 \implies X - 4S > 1673/3240 > 1/2$; $X < 56/81 + 1/540 = 1123/1620 < 7/10$, $4S > 1/6 \implies X - 4S < 8/15$. Thus $\Delta = 1/3 - (X - 4S) < -1/6$, shifting $\mathcal{R}_i(H)$ strictly above the allowed interval $(0, 1/(16(t+1)))$. **Verified.**
  2. Fair Cantor $4S + Y$ ($Y \in \{1, 2\}_4^{\mathbb{N}}$): $Y \in [1/3, 5/12] \cup [7/12, 2/3]$, clearing $(1/2, 8/15)$ by $\min(1/2 - 5/12, 7/12 - 8/15) = \min(1/12, 1/20) = 1/20$, shifting $\mathcal{R}_i(H)$ up on the lower arm and down on the upper arm by $> E_i 2^i / 20$. **Verified.**
  3. Digit-coupled Cantor ($0,1,2,3 \mapsto 1,1,2,2$): output still lies in $\{1, 2\}_4^{\mathbb{N}}$, inheriting the exact same two-arm support and $|\Delta| > 1/20$ clearance with zero independence assumptions. **Verified.**
  4. BA-268 protected lift $\Delta = z/(2^{q+1} g)$: since $g \mid E_{q+1} \mid E_i$, $E_i 2^i \Delta \in \mathbb{Z} \setminus \{0\}$ on every row $i \in B_q$. For $z > 0$, $\mathcal{R}_i(H) < 1/(16(t+1)) - 1 < -15/16$; for $z < 0$, $\mathcal{R}_i(H) > 1$. Using $f + \Delta$ cancels $\Delta$ in (2) and recovers $J_i + E_i 2^i \Delta$. **Verified.**

---

### 2.3 Section 4 & Section 5 — Krisman Theorem 1.1, Guard Shortfall, and Fair Cantor Denominator-Form Control (Checklist 3)
([w1-a1-ln2-taylor-sol.md:111-174](w1-a1-ln2-taylor-sol.md#L111-L174))

- **Krisman `2612.00577v1` Theorem 1.1 statement (lines 113–120):** Independently verified against Shawn Krisman, *Ridout's theorem for logarithms of rational numbers: the denominator form* (`hexagon:2612.00577v1`): for $x = u\log s + v$ ($s \in \mathbb{Q}_{>0}\setminus\{1\}$, $u \in \mathbb{Q}\setminus\{0\}$, $v \in \mathbb{Q}$), every finite prime set $D$, and every $\epsilon > 0$, $\exists Q_0(x, D, \epsilon)$ such that $\forall Q \ge Q_0, \forall P \in \mathbb{Z}$, $|x - P/Q| > s_D(Q) Q^{-2-\epsilon}$ (unreduced fractions allowed, threshold ineffective, Lean 4 formalization reported in the paper). Sol correctly marks it `External input` without claiming a local Hail Lean replay of `2612.00577v1`. **Verified.**
- **Mixed denominator profile (6) and valuation stability (lines 122–130):**
  - Equal genuine length-$m$ base-4 words of $R_0$ at $i$ and $i' = i + 2h$ imply $|2^{i'} R_0 - 2^i R_0 - k_0| < 4^{-m}$ for $k_0 \in \mathbb{Z}$. Using $A s_q \equiv -h/(3p) \pmod 1$ and $S - s_q < v_q = 2^{1-3q}/(3q)$ gives $|X - P/Q| < 4^{-m}/A + v_q$ with $Q = bA = b 2^i(4^h - 1)$ ($b = 3$ at $h = p$, $b = 1$ at $h = 3p$).
  - By LTE (proved elementarily via $z^2 + z + 1 \equiv 3 \pmod 9$ for $z \equiv 1 \pmod 3$), $v_3(4^h - 1) = 1 + v_3(h)$, so $v_3(Q) = v_3(b) + 1 + v_3(h) = a$ in both cases. Since $b(4^h - 1)$ is odd, $s_{\{2,3\}}(Q) = 2^i q$ and $r = b(4^h - 1)/q$.
  - For any fixed extra prime $\ell \notin \{2, 3\}$: if $\ell \mid (z - 1)$ then $z^2 + z + 1 \equiv 3 \not\equiv 0 \pmod \ell$, so $v_\ell(4^{3^c} - 1)$ freezes once nonzero; enlarging $D$ by fixed primes only scales $s_D(Q)$ by $O_D(1)$ and cannot improve exponents. **Verified.**
- **Normalized bound (7) and conditional repeated-word exclusion (lines 132–142):**
  - Multiplying $|X - P/Q| < 4^{-m}/A + v_q$ by $Q r = Q^2 / s_D(Q) = b^2 2^i (4^h - 1)^2 / q$ yields (7) identically: $\frac{b^2(4^h-1)}{q 4^m} + \frac{b^2 2^i (4^h-1)^2}{q} v_q$.
  - Both length-$m$ words fitting inside $B_q$ means $i' + 2(m-1) \le 3q - 1 \iff i + 2h + 2m \le 3q + 1$.
  - If $m \ge h + \eta q$ (feasible for $0 < \eta \le 1/3$ at $h = 3p$, and $0 < \eta \le 7/9$ at $h = p$), then $2(m - h) \ge 2\eta q$ and $3q - i - 4h = 3q - (i + 2h + 2m) + 2(m - h) \ge 2\eta q - 1$, while $\log_2 Q < i + 2h + \log_2 3 \le 3q + O(1)$. Thus both terms in (7) are $O(q^{-1} 2^{-2\eta q})$, which is strictly smaller than $Q^{-\epsilon} \gg 2^{-3\epsilon q}$ for every fixed $0 < \epsilon < 2\eta/3$ (in particular every $0 < \epsilon < \eta/2$) and all sufficiently large $q$ (uniformly over admissible $i$, since $Q > 2^{q+1} \to \infty$). **Verified.**
- **Logarithmic guard shortfall and $B_d$ tail-correction barrier (lines 144–158):**
  - For $m = O(\log q)$, $\log_2\!\left(\frac{b^2(4^h-1)}{q 4^m}\right) = 2h - O(\log q) > 0$, missing Krisman's negative threshold $-\epsilon \log_2 Q$ by $2h - O(\log q)$. At $m = h$, the term is $\asymp 1/q \gg Q^{-\epsilon}$ since $Q^\epsilon / q \to \infty$.
  - Subtracting $d$ terms of $\Omega_i - \Omega_{i'}$ scales the unreduced denominator by $B_d = 2^d \operatorname{lcm}(i+1, \dots, i+d, i'+1, \dots, i'+d)$ with new residual cofactor $r' \ge r$. The discarded tail starts at $2h \cdot 2^{-(d+1)}/((i+d+1)(i'+d+1))$. Dividing by $A$ and multiplying by $(QB_d) r'$ cancels $2^{-d}$ against $2^d \mid B_d$ and leaves $\frac{b h r' (B_d/2^d)}{(i+d+1)(i'+d+1)} \ge \frac{b h r}{(i+d+1)(i'+d+1)}$, which grows exponentially in $q$ for $d = O(q)$ (and even faster for larger $d$).
  - Factoring out $\gamma = \gcd(P, Q)$ tightens Krisman's bound by $\frac{s_D(Q/\gamma)(Q/\gamma)^{-2-\epsilon}}{s_D(Q)Q^{-2-\epsilon}} = \frac{\gamma^{2+\epsilon}}{s_D(\gamma)}$. **Verified.**
- **Fair Cantor almost-sure full denominator-form bound and zero native matches (lines 160–174):**
  - Cylinder mass bound: for $0 < l \le 1$, depth $k = \lfloor \log_4(1/l) \rfloor$ gives mesh size $4^{-k} \in [l, 4l)$ and cylinder mass $2^{-k} < 2\sqrt{l}$. Because $\mu$ is atomless, any interval of length $l$ meets at most 2 mesh interiors, so $\mu(J) \le \min(1, 4\sqrt{l}) \le 4\sqrt{l}$ (and trivially $\le 4\sqrt{l}$ for $l > 1$).
  - Shell grouping ($s = s_D(Q)$, $R \le r < 2R$, $R = 2^k$): distinct rational centers $P_1/(sr_1) \ne P_2/(sr_2)$ (unreduced allowed; equal centers collapsed) satisfy $|P_1/(sr_1) - P_2/(sr_2)| = |P_1 r_2 - P_2 r_1|/(sr_1 r_2) > 1/(4sR^2) = d_0$. Bad radius $s_D(Q)Q^{-2-\epsilon} = 1/(sr^2 (sr)^\epsilon) \le 4 d_0 (sR)^{-\epsilon} = H$.
  - Covering bound for $H \le d_0$ (all but finitely many shells and finitely many $Q$): depth $k_0$ with $4^{-k_0} \le d_0 < 4^{1-k_0}$ uses $2^{k_0} < 2 d_0^{-1/2}$ cylinders. Each enlarged by $H$ on both sides has length $\le d_0 + 2H \le 3 d_0$, containing at most 3 (hence $\le 4$) distinct centers spaced by $> d_0$. Union bound over closed balls $[x - H, x + H]$ gives mass $\le 2 d_0^{-1/2} \cdot 4 \cdot 4\sqrt{2H} = 32\sqrt{8}\,(sR)^{-\epsilon/2} < 96(sR)^{-\epsilon/2}$ (since $32^2 \cdot 8 = 8192 < 9216 = 96^2$).
  - Summing over $R = 2^k$ and $D$-smooth $s$ converges to $\frac{96}{1 - 2^{-\epsilon/2}} \prod_{d \in D}(1 - d^{-\epsilon/2})^{-1} < \infty$. First Borel–Cantelli plus countable intersection over all finite $D$ and $\epsilon = 1/j$ proves the strict eventual full denominator-form bound almost surely (with zero external input!).
  - Native avoidance: $\{4^n R'\} - \{3 \cdot 4^n S\} \equiv \{4^n Y\} \in [1/3, 2/3] \pmod 1$, so $d(4^n R') \ne d(3 \cdot 4^n S)$ at every start $n \ge 0$.
  - Intersecting with the Phase 60 normal and uniform-marginal full-measure set (using Stoneham normality of $S$ as `External input`) gives base-4 normality ($D^-(Z; 4) = 0$) and uniform marginals simultaneously with the full denominator-form bound and perpetual native avoidance. **Verified.**

---

## 3. Independent Replay, AST Audit, and Independent Numerical Cross-Check (Checklist 4)

### 3.1 Dual-Mode Replay & SHA-256 Parity
Replayed on Windows AMD64 CPython `3.13.13` directly via `subprocess.run` (capturing raw stdout/stderr bytes without shell redirection):

| Artifact / Stream | Mode | Exit | Bytes | Encoding / EOL | Observed SHA-256 | Note Parity |
|---|---|---:|---:|---|---|---|
| `scripts/phase61_w1_a1_ln2_sol.py` | source | — | 17,756 | ASCII / pure LF | `ba5b8d9a9533612cd38273de4831b2cfc8264452affe59acb63fd99cb8d59e2c` | Exact match ([L188](w1-a1-ln2-taylor-sol.md#L188)) |
| Stdout | `-I -B` | 0 | 1,924 | ASCII / pure LF | `5cc29cff7c9f5fc4af166d39f7c82860452906c532fbb108bc9e85fddc6d1e25` | Exact match ([L189](w1-a1-ln2-taylor-sol.md#L189)) |
| Stdout | `-I -B -O` | 0 | 1,924 | ASCII / pure LF | `5cc29cff7c9f5fc4af166d39f7c82860452906c532fbb108bc9e85fddc6d1e25` | Exact match (byte-identical) |
| Stderr | `-I -B` & `-I -B -O` | 0 | 0 | empty | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact match ([L190](w1-a1-ln2-taylor-sol.md#L190)) |

### 3.2 Independent AST Audit
An independent `ast.walk` of `scripts/phase61_w1_a1_ln2_sol.py` verified:
- `float` / `complex` literals, names, or attributes: **0**
- `ast.Div` (both `/` and `/=`): **0**
- `ast.Assert`: **0**
- Negative integer exponents in `ast.Pow` (`**`): **0** (all `pow(..., -1, g)` calls are 3-argument modular inverses returning exact `int`)
- Dynamic evaluation (`eval`, `exec`, `compile`, `__import__`, `round`): **0**
- Imports (stdlib-only, exact arithmetic only): `ast`, `sys`, `collections.Counter`, `fractions.Fraction as F`, `math.{gcd, isqrt, lcm}`, `pathlib.Path`.

### 3.3 Independent Numerical & Link Cross-Checks
- **Third independent logarithm representation:** Using exact integer/rational brackets for $\ln 2 = 2\operatorname{atanh}(1/17) + 4\operatorname{atanh}(1/26) + 8\operatorname{atanh}(1/19)$ (completely independent of Sol's `atanh(1/3)` and dyadic Taylor series), we independently recomputed all five sample packets $q \in \{9, 27, 81, 243, 729\}$:
  - All 9 shifted early-window and full-packet hit vectors matched stdout to the digit (native full: `2, 12, 24, 56, 192`; native early: `0, 0, 3, 6, 26`).
  - Internal signed cell counts $12F - M$ at $j = 0, L = 0, C = 1$ matched to the digit: early `(0, -2, 3, -17, -54)`, full `(-8, 22, -32, -86, -284)`.
  - At $q = 729$, guarded blocks starting at $738$ and $900$ both have labels `330210` and genuine remainder prefixes `030` and `001`, matching stdout and [Phase 60 exchange](../phase60/w2-ex-log-ab-astra.md#L165).
- **Worst-case `i_max` exponent check:** Independently checked `normalized_error**64 * denominator < 1` at the largest admissible even index $i_{\max}$ with $i_{\max} + 2h + 2(m - 1) \le 3q - 1$ for all $q \in \{27, 81, 243, 729\}$ and both $h \in \{q/9, q/3\}$; all 8 cases pass.
- **Links and baseline commit:** All 6 relative links and section anchors resolve to existing files/headings; starting commit `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` is valid in git history.

---

## 4. Evidence-Label Discipline (Checklist 5)

| Claim / Object | Label in Note | Audit Assessment |
|---|---|---|
| Finite inequality (1) | `Paper proof` | Sound (no external input). |
| Stoneham normality of $S$ | `External input` | Properly cited (Bailey–Borwein Theorem 1, p. 4). |
| Limiting discrepancy gap $D^-(X;4) \le 1 - \rho\delta$ | `Conditional` (§1); bundled under `Paper proof` in lead (L3) | Sound in §1; lead sentence compression flagged as `M1`. |
| Unadjusted recovery (2), signed identities (3)–(5), 4-control rejection | `Paper proof` | Sound (no external input). |
| Krisman `2612.00577v1` Theorem 1.1 | `External input` | Accurately stated; no false local Lean replay claim. |
| Repeated-word exclusion at $m \ge h + \eta q$ | `Conditional` | Sound; missing "eventually" in lead flagged as `N1`. |
| Guard shortfall $2h - O(\log q)$ & $B_d$ barrier | `Paper proof` | Sound. |
| Fair Cantor full denominator-form bound + native avoidance | `Paper proof` | Sound (zero external input); normality/uniform-marginal intersection properly labeled with Stoneham normality as `External input`. |
| Sample packet counts, 15,120 pair checks, replay receipt | `Finite certificate` | Sound; no overclaim to unbounded packets. |
| Native unbounded recurrence $H_{B_q}(0) \ge 1$, $D^-(\ln 2; 4) < 1$, `OB-12` | `Open` / "no benchmark update" | Strictly respected; `OB-12` remains `Open` ([occurrence-benchmarks.toml](../../docs/benchmarks/occurrence-benchmarks.toml#L244-L263)). |

---

## 5. Classified Findings

### Critical
None.

### Major
None.

### Minor
1. **`M1` — Lead paragraph omits $I \subset B_q$ ($\rho \le 3/4$) domain restriction and blurs `Conditional`/`External input` boundary for the limiting $\rho\delta$ gap** ([w1-a1-ln2-taylor-sol.md:3](w1-a1-ln2-taylor-sol.md#L3)):
   - Line 3 sits under `**Paper proof.**` and states: *"This gives a discrepancy gap of $\rho\delta$ for a cell deviation $\delta$ on proportional internal-start windows of fraction $\rho$."*
   - In general, inequality (1) gives gap $\frac{\delta}{\max(4/3, 1/\rho)} = \min(3/4, \rho)\delta$; equality with $\rho\delta$ holds because $I \subset B_q$ forces $\rho \le 2/3 < 3/4$ (as §1 properly proves on [line 27](w1-a1-ln2-taylor-sol.md#L27)). Moreover, the asymptotic conclusion in §1 is labeled `**Conditional.**` and uses Stoneham normality as `**External input.**` for $E = o(M)$.
   - *Suggested fix:* Clarify in line 3 that the gap $\rho\delta$ applies to proportional windows **inside $B_q$** (or write $\min(3/4, \rho)\delta$) and mark the asymptotic discrepancy transfer as `Conditional` (with Stoneham normality as `External input` for the clock error).
2. **`M2` — Terminal pre-rounding seed in verifier line 113 constructs `unrounded_end` using `direct_end` and `ct`** ([phase61_w1_a1_ln2_sol.py:112-116](../../scripts/phase61_w1_a1_ln2_sol.py#L112-L116)):
   - Line 113 computes `unrounded_end = 2**end * (f - ct) + direct_end` before rounding to `end_num` and starting the backward recurrence. Taken in isolation, that expression depends on `direct_end` rather than computing $2^e(f - s_q) - V_{e,t}$ directly.
   - Because lines 121–141 subsequently build `trunc_tail` $= V_{i,t}$ independently from scratch and verify `half_up_round(e_i * (2**i * (f - s) - trunc_tail)) == e_i * heads[i]` and `err == e_i * 2**i * (f - ct)` on **every** even row including `i = end`, the non-circular recovery at $e$ and all packet rows is fully checked; this is strictly a clarity/auditability hygiene issue, not a soundness gap.
   - *Suggested fix:* If the script is revised, compute `V_{end,t}` directly at line 113 (`2**end * (f - s) - sum(F(1, k * 2**(k - end)) for k in range(end + 1, t + 1))`) so the seeding step is visibly independent of `direct_end` as well.

### Nits
1. **`N1` — Missing asymptotic qualifier in abstract summary of Krisman exclusion** ([w1-a1-ln2-taylor-sol.md:5](w1-a1-ln2-taylor-sol.md#L5)): Add "for all sufficiently large $q$" (matching §4 line 142) since Krisman's threshold $Q_0$ is ineffective.
2. **`N2` — Index variable reuse ($a$) in §2 core congruence** ([w1-a1-ln2-taylor-sol.md:64](w1-a1-ln2-taylor-sol.md#L64)): $q = 3^a$ is fixed on line 7, while line 64 reuses $a$ as both the summation index in $2\sum_{a=1}^{\log_3 q} q/3^a = q - 1$ and the induction variable in $4^{3^{a-2}} \equiv 1 + 3^{a-1} \bmod 3^a$ (with base case $a = 2$ implicit). Using a distinct dummy letter (e.g., $b$) in the sum avoids any collision.
3. **`N3` — Finite sweep and exponent checks sample subsets of the parameter space** ([phase61_w1_a1_ln2_sol.py:305,329-343](../../scripts/phase61_w1_a1_ln2_sol.py#L305)): `verify_geometry()` tests sweeps up to $2/15$ (whereas the paper proof handles all $\lambda_\pm \ge 0$), and `verify_exponents()` checks only entry row `i = q + 1` (whereas the analytic proof covers all admissible $i \le 3q - 1 - 2h - 2(m-1)$). Both were independently verified on large sweeps and at $i_{\max}$ during this audit.
4. **`N4` — Cite `OB-12` explicitly in the closing open-status paragraph** ([w1-a1-ln2-taylor-sol.md:195](w1-a1-ln2-taylor-sol.md#L195)): Naming `OB-12` alongside "There is no benchmark update" improves traceability with the benchmark registry.

---

## 6. Verdict

**`Accept with minor fixes`.** The mathematical core—especially the factor-of-4 directed single-cell improvement from $16/3$ to $4/3$ (giving $\rho\delta$ on every proportional window inside $B_q$), the strictly positive unadjusted `atanh(1/3)` recovery error, the Krisman `2612.00577v1` repeated-word threshold vs. logarithmic-guard shortfall, and the almost-sure fair Cantor full denominator-form control—is rigorous, novel relative to Phase 60, and backed by an exact, byte-reproducible verifier. Cross-provider AI review is not independent human peer review.
