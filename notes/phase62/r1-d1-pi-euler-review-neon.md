# Phase 62 Cross-Provider Skeptical Audit: R1-D1-PiEuler-Neon

**Target:** `W1-D1-PiEuler` (Sol xhigh) on branch `research/phase-62-classical-digit-distribution`  
**Audited files:**
- `notes/phase62/w1-d1-pi-euler-sol.md` (15,283 bytes, 0 CR, SHA-256 `7eb49ca43939c53466e3e591e8e81c923b6fc7c72fda13bcaff22642cfe52340`)
- `scripts/phase62_w1_d1_pi_euler_sol.py` (18,869 bytes, 0 CR, SHA-256 `58c93a4532ec62c758d969ed834dbf3f66a38d8937b499ba50d911ee6d9dbed6`)

**Verdict:** **Accept with minor fixes**  
**Finding counts:** 0 Critical, 0 Major, 3 Minor, 4 Nit.  
**Notice:** Cross-provider AI review is not independent human peer review.

---

## 1. Executive Summary

Independent line-by-line mathematical re-derivation confirms that all core theorems, identities, conditional reductions, and barrier comparisons in `notes/phase62/w1-d1-pi-euler-sol.md` are valid:

- For **π (`BC-08`, `BA-278`)**, the pointwise oriented score identity `(P1)` retains orientation on both endpoint crossing corrections; the rounded parity class `(P2)` and opposing-class escape inequalities `(P3)` are exact; the candidate condition $8\min(O(N), V(N)) \ge N$ on an unbounded set of $N$ validly implies simultaneous escape from all fifteen modes $h \in [-7, 7]$ and hence $D^-(\pi; 16) < 1$ and $D^-(\pi; 2) < 1$ via the Phase 60 radix equivalences (with $8O(N) \ge N$ sufficient for $D^-(\pi; 2) < 1$); the guarded class `(P4)` certifies ordinary hexadecimal digit `1` (and base-four digit `1` at $2n$) with $\chi_n = \chi_{n-1} = 0$, $d_n = g_n = 1$, and $w_{n-1} = +1$ at $h=0$; the $3^{2r}$-cofactor mesh obstruction on protected prime residues is valid for all $n \ge 10$; and the `BA-278` comparison holds as stated.
- For **e (`BC-16`, `BA-285`)**, the Euler CF triple recurrence, first-hit band $[sW, bsW)$ (and $[sW, W/2]$ at $t=u$), anchored convergent and factorial enclosures `(E1)`–`(E2)`, open-endpoint-invariant feasible carry count `(E3)`, sufficient factorial residue inequality `(E4)`, disjoint path-matching bound $\ge \lceil R_J / 2 \rceil$, conditional reduction $\liminf R_J/J \ge \eta > 0 \implies \theta \le 1 - \eta/2$, and `BA-285` doubling-carry survival `(E5)` at $c = b^{K-1}$ with $O(\log\log N)$ rejections against $J \asymp \log N$ are all mathematically sound.
- **Evidence labels** are strictly separated with zero overclaiming and zero benchmark status changes.
- **Independent verifier replay** on Windows CPython 3.13.13 matches the reported SHA-256 digests byte for byte in both `-I -B` and `-I -B -O` modes, with exit code `0`, empty `stderr`, pure LF source and output, and clean exact-arithmetic AST.

Three minor fixes (tightening the ordinary-digit decoding check by removing the `% 16` mask, clarifying/aligning `euler_literal`'s dyadic factorial box and `mv` query with the $m_v$-free `(E2)`/`(E4)` exposition, and adding inline definitions of $J, R_J, \theta$ plus harmonizing the `BA-278` even-row ranges) are recommended before phase integration.

---

## 2. Independent Mathematical Re-Derivation

### 2.1 π: Disjoint Numerator Classes and Crossing Corrections (`w1-d1-pi-euler-sol.md:7-55`)

1. **BBP odd denominator and rounding basics (`:11`).**
   Combining the two even-denominator terms of $c_j = \frac{4}{8j+1} - \frac{2}{8j+4} - \frac{1}{8j+5} - \frac{1}{8j+6}$ gives $-\frac{1}{2}\big(\frac{1}{2j+1}+\frac{1}{4j+3}\big) = -\frac{3j+2}{(2j+1)(4j+3)}$, so $\operatorname{den}(c_j)$ divides the odd integer $(2j+1)(4j+3)(8j+1)(8j+5)$. Thus $E_n = \operatorname{lcm}_{0\le j\le n}\operatorname{den}(c_j)$ is odd and $A_n = E_n H_n \in \mathbb{Z}$. Since $0 < \tau_n = 16^n\pi - H_n < \beta_n = 1/[64(n+1)^2] < 1$, we have $\chi_n = m_n - r_n \in \{0, 1\}$, and $g_n - d_n = (m_n - 16 m_{n-1}) - (r_n - 16 r_{n-1}) = \chi_n - 16\chi_{n-1}$. Also $d_n, g_n \in [-8, 8]$ for all $n \ge 1$ (since $0 < c_n < 1/4$ for $n \ge 1$, giving $|d_n| < 16/2 + 1/2 + 1/4 < 9$, and $|g_n| = |16 e_{n-1} - e_n| < 8.5$).

2. **Pairing absolute Machin phase with signed BBP increment — identity `(P1)` (`:13-19`).**
   For $-7 \le h \le 7$, $z_j = e_j - h/15$ satisfies $|z_j| < 1/2 + 7/15 = 29/30 < 1$ (and $z_j \ne 0$ by irrationality of $\pi$, guaranteeing termination of Machin truncation refinement at every fixed $j, h$). Moreover,
   $$16 z_{n-1} - z_n = (16 e_{n-1} - e_n) - 15(h/15) = g_n - h.$$
   Whenever $g_n \ne h$, $|g_n - h| \ge 1 > 29/30 > |z_n|$, so $\operatorname{sgn}(z_{n-1}) = \operatorname{sgn}(g_n - h)$, whence $w_{n-1}(g_n - h) = |g_n - h|$ holds identically (including when $g_n = h$, where both sides vanish). Substituting $g_n = d_n + \chi_n - 16\chi_{n-1}$ gives
   $$w_{n-1}(d_n - h) + w_{n-1}\chi_n - 16 w_{n-1}\chi_{n-1} = |g_n - h|. \tag{P1}$$
   Orientation $w_{n-1}$ multiplies both endpoint corrections explicitly; every term is pointwise nonnegative. On even $n = 2k \ge 2$, the pairs $(2k-1, 2k)$ are pairwise disjoint, so every crossing row ($\chi_j = 1$) enters at most one pair (charged $+w_{j-1}$ if $j$ is even, $-16 w_j$ if $j$ is odd, without relying on cancellation from the adjacent odd-indexed pair outside the cut). Because Phase 60/61 crossing separation gives $O(N/\log N) = o(N)$ crossings through $N$, the number $X(N)$ of even pairs touching a crossing is $o(N)$. **Verified.**

3. **Odd/even rounded parity class `(P2)`, escape counts `(P3)`, and conditional discrepancy implication (`:23-39`).**
   Write $A_n = 2 E_n q + a_n$ with $0 \le a_n < 2 E_n$. Then $H_n = 2q + a_n/E_n$, so $r_n = \lfloor H_n + 1/2 \rfloor = 2q + \lfloor a_n/E_n + 1/2 \rfloor$ with $\lfloor a_n/E_n + 1/2 \rfloor \in \{0, 1, 2\}$. Thus $r_n \equiv 1 \pmod 2 \iff 1 \le a_n/E_n + 1/2 < 2 \iff E_n \le 2 a_n < 3 E_n$ (strictly, since $E_n$ is odd), and $d_n = r_n - 16 r_{n-1} \equiv r_n \pmod 2$. Selecting even rows in the class opposite to $h \bmod 2$ guarantees $d_n \ne h$ on all $O(N)$ (for even $h$) or $V(N) = \lfloor N/2 \rfloor - O(N)$ (for odd $h$) rows, giving
   $$A_0(0, N) \ge O(N), \qquad \min_{-7 \le h \le 7} A_h(0, N) \ge \min(O(N), V(N)). \tag{P3}$$
   On each crossing-free row ($\chi_{n-1} = \chi_n = 0$) in the opposing class, $g_n = d_n \ne h$, so `(P1)` is $|g_n - h| \ge 1$; since `(P1)` is pointwise nonnegative everywhere, the corrected sum over every opposing class is at least $\min(O(N), V(N)) - X(N)$. If $8\min(O(N), V(N)) \ge N$ holds on an unbounded set of $N$, then $\limsup_{N \to \infty} L_N / N \ge 1/8 > 0$ (where $L_N = \min_{-7 \le h \le 7} A_h(0, N)$) and $\limsup_{N \to \infty} A_0(0, N) / N \ge 1/8 > 0$, which by Phase 60 §2 eq. (3) and the binary displacement inequality imply $D^-(\pi; 16) < 1$ and $D^-(\pi; 2) < 1$ (with $8 O(N) \ge N$ alone sufficient for $D^-(\pi; 2) < 1$). **Verified.**

4. **Guarded class `(P4)` for ordinary hexadecimal digit `1` (`:41-48`).**
   With $L_n = A_n \bmod 16 E_n$, condition $9 E_n \le 8 L_n \le 11 E_n$ places $H_n \bmod 16 \in [1+1/8, 1+3/8]$. Adding $0 < \tau_n < \beta_n \le 1/64$ places $16^n\pi \bmod 16 \in (1+1/8, 1+25/64) \subset (1, 3/2)$, keeping both $H_n$ and $16^n\pi$ in the same floor cell $[1, 2)$ and rounding cell $(1/2, 3/2)$. Thus $u_n = 1$, $\chi_n = 0$, and $d_n \equiv r_n \equiv 1 \pmod{16}$; since $d_n \in [-8, 8]$, $d_n = 1$. Since $\chi_{n-1} = 1$ forces $d_n = 8$, we also have $\chi_{n-1} = 0$, hence $g_n = 1$, hence $w_{n-1} = +1$ at $h=0$. At $u_n = 1 = 4 \cdot 0 + 1$, the base-four digit at 1-based position $2n$ is $1$. On literal $\pi$ rows $1\text{–}384$, independent Machin evaluation confirms the 3 even rows passing `(P4)` are $n \in \{146, 202, 250\}$ (with fractional parts $\approx 0.1916, 0.1738, 0.3410$ and hex digit `1` at each; 4 additional odd rows $\{17, 77, 299, 335\}$ also pass `(P4)`). **Verified** (see Minor Finding 1 regarding `% 16` on line 48).

5. **Protected-prime mesh obstruction and `BA-278` comparison (`:50-55`).**
   For $n \ge 6$, every prime in $(3n, 4n]$ and every prime $p \equiv 1 \pmod 4$ in $(4n+3, 8n]$ occurs in a unique BBP denominator across $0 \le j \le n$ with $p$-adic unit numerator, so $P_n \mid E_n$. For $r = \max\{k \ge 1 : 3^{2k} \le 8n+1\}$ and $j = (3^{2r}-1)/8 \in \mathbb{Z}_{\cap [1, n]}$, the four original denominators have 3-adic valuations $v_3(8j+1) = 2r \ge 2$, $v_3(8j+4) = 1$, $v_3(8j+5) = v_3(8j+6) = 0$, and $3 \nmid 4$, so by the ultrametric inequality $v_3(c_j) = -2r$ and $3^{2r} \mid E_n$ (even though $3 \parallel (120j^2+151j+47)$, which only cancels $v_3(2j+1) = 1$). Since $3 \nmid P_n$ for all $n \ge 1$, $E_n / P_n \ge 3^{2r} > (8n+1)/9$ (and $\ge 81 > 64$ already for $n \ge 10$). Fixing $A_n \bmod 16$ and $A_n \bmod p$ for all $p \mid P_n$ fixes one residue class modulo $16 P_n$ inside $[0, 16 E_n)$, with spacing $16 P_n < E_n / 4$ for $n \ge 10$, hitting every closed interval $[(d+1/8)E_n, (d+3/8)E_n]$ of length $E_n / 4$. On the strengthened `BA-278` orbit $y_8$ (both standard and factor-16 splices), $d_n \in \{0, 8\}$ eventually, so both odd-quotient and guarded digit-1 counts are bounded, while `(P1)` still holds with $y_8$'s own absolute phases and unadjusted literal Machin clearance fails at all large rows (and at rows 24–384 in the finite replay, with a single transient odd quotient at even row $n = 80$ for the factor-16 splice). **Verified.**

---

### 2.2 e: Signed First-Hit Carries, Conditional Reduction, and BA-285 (`w1-d1-pi-euler-sol.md:56-116`)

1. **Euler CF triple recurrence and chain parameters (`:58-60`).**
   With $e = [2; 1, 2, 1, 1, 4, 1, \dots, 1, 2m, 1, \dots]$, direct induction from $q_0 = q_1 = 1$, $q_2 = 3, q_3 = 4, q_4 = 7$ confirms $q_{3m-1} = (D_{m+1}-D_m)/2$, $q_{3m} = (D_{m+1}+D_m)/2$, $q_{3m+1} = D_{m+1}$ for $m \ge 1$ where $D_0 = D_1 = 1$, $D_{m+1} = (4m+2)D_m + D_{m-1}$. **Verified.**

2. **First-hit band (`:62`).**
   Let $x_u = Q_u e - m_u \in (-1/2, 1/2) \setminus \{0\}$, $\epsilon = \operatorname{sgn}(x_u)$, $Y = \epsilon(Q_v e - D m_u) = W b^{t-u} |x_u|$ where $D = b^{v-u}$, $W = b^K$, $v = t + K$, and $s = 1/(b+1)$ so $bs = 1 - s$.
   - If $t = t(u) > u$: induction on $j = u, \dots, t-1$ shows $b^{j-u}|x_u| < s$ (since $b^{j-u}|x_u| < s \implies b^{j+1-u}|x_u| < 1-s$, and if it were $\ge s$ its distance to $\mathbb{Z}$ would be $\ge s$, triggering a hit). Hence $s \le b^{t-u}|x_u| < bs$, i.e. $sW \le Y < bsW$. Conversely, $sW \le Y < bsW$ forces $b^{j-u}|x_u| < s$ for all $u \le j \le t-1$ and $\|Q_t e\| = \min(b^{t-u}|x_u|, 1 - b^{t-u}|x_u|) \ge s$, so $t(u) = t$.
   - If $t = u$: $Y = W\|Q_u e\| \in [sW, W/2)$. **Verified.**

3. **Anchored convergent and factorial enclosures `(E1)`–`(E2)` (`:64-77`).**
   Consecutive convergents $h_i/q_i, h_{i+1}/q_{i+1}$ strictly bracket $e$, so $\epsilon(Q_v h_i - D m_u q_i)/q_i$ and $\epsilon(Q_v h_{i+1} - D m_u q_{i+1})/q_{i+1}$ bracket $Y$ with interval width $Q_v |h_i q_{i+1} - h_{i+1} q_i|/(q_i q_{i+1}) = Q_v / (q_i q_{i+1})$. For $S_m = A_m / m!$ ($m \ge 1$), $m!(e - S_m) = \sum_{j\ge 1} m!/(m+j)! < \sum_{j\ge 1}(m+1)^{-j} = 1/m \le 1$, so $A_m/m! < e < (A_m + 1)/m!$, giving the exact signed endpoints `(E2)` ordered by $\epsilon$. **Verified.**

4. **Feasible integer carry count `(E3)` and endpoint invariance (`:79-86`).**
   A departure $u$ is exceptional iff $Y < D\gamma_u$, and a successor $v$ is exceptional iff there exists $m_v = D m_u + \epsilon c \in \mathbb{Z}$ with $|Y - c| = |Q_v e - m_v| < \gamma_v$ (and $\gamma_v = \frac{b}{b+1} b^{-(1-\delta)v} < 1/2$ for all $v \ge 1, b \ge 2, 0 < \delta \le 1/8$, so $m_v$ is automatically the unique nearest integer). For any nonempty interval $I$ with $\ell = \inf I \le \sup I = U$ (whether open, half-open, or closed, including singletons $[\ell, \ell]$), because $(c-\gamma_v, c+\gamma_v)$ is open,
   $$I \cap (c - \gamma_v, c + \gamma_v) \ne \varnothing \iff \ell - \gamma_v < c < U + \gamma_v.$$
   The integers strictly between $\ell - \gamma_v$ and $U + \gamma_v$ run from $\lfloor \ell - \gamma_v \rfloor + 1$ through $\lceil U + \gamma_v \rceil - 1$, giving exact count $\max\{0, \lceil U + \gamma_v \rceil - \lfloor \ell - \gamma_v \rfloor - 1\}$ (`(E3)`). At $b=2, \delta=1/8$, $(2/3)2^{-\lceil 7j/8 \rceil} \le \gamma_j \le (2/3)2^{-\lfloor 7j/8 \rfloor}$ are valid rational lower/upper bounds, and using the upper bound with a closed outer interval gives a valid upper bound on the feasible carry count. **Verified.**

5. **Sufficient factorial residue condition `(E4)` (`:88-96`).**
   Writing $\epsilon Q_v A_m = q \cdot m! + r$ with $0 \le r < m!$ and $k = q - \epsilon D m_u \in \mathbb{Z}$, the endpoints of `(E2)` are $k + r/m!$ and $k + (r + \epsilon Q_v)/m!$. For both $\epsilon = +1$ and $\epsilon = -1$, the interval is $[k + (r + \min(0, \epsilon Q_v))/m!,\ k + (r + \max(0, \epsilon Q_v))/m!]$, which `(E4)` traps inside $[k + \gamma_v, k + 1 - \gamma_v]$, disjoint from $(c - \gamma_v, c + \gamma_v)$ for every $c \in \mathbb{Z}$. **Verified.**

6. **Conditional reduction (`:98-104`).**
   For nonempty $I$, `(E3)` vanishes iff $(\ell - \gamma_v, U + \gamma_v) \cap \mathbb{Z} = \varnothing \iff j + \gamma_v \le \ell \le U \le j + 1 - \gamma_v$ for $j = \lfloor \ell - \gamma_v \rfloor \in \mathbb{Z}$. On a path of $J$ vertices ($J - 1$ departure-to-departure edges), any subgraph of $R_J$ rejected edges decomposes into vertex-disjoint paths of lengths $m_i$ with $\sum m_i = R_J$, yielding a maximum matching of size $\sum \lceil m_i / 2 \rceil \ge \lceil R_J / 2 \rceil$. Each matched edge has at least one ordinary endpoint, certifying $\ge \lceil R_J / 2 \rceil$ distinct ordinary departures, so the exceptional share satisfies $E_J / J \le 1 - |M|/J \le 1 - R_J/(2J)$. Taking $\limsup$ gives $\theta \le 1 - \eta/2$ (or $\theta \le 1 - \rho$ from matching share $\rho$). Since $(1-\theta)\log(2-\delta) + \theta\log 2$ is strictly increasing in $\theta$ for $0 < \delta \le 1/8$, substituting $\theta \le 1 - \eta/2$ into the Phase 61 packing bound gives $\liminf N(1 - D_N(e; b))/(\log N)^2 \ge 1/\{\log b[(\eta/2)\log(2-\delta) + (1-\eta/2)\log 2]\}$. **Verified** (see Minor Finding 3 for inline symbol definitions).

7. **Exact `BA-285` doubling-carry survival `(E5)` and compressed check (`:106-116`, `scripts:378-477`).**
   On the Phase 61 sparse orbit $a x = \sum_{j \ge j_0} b^{-n_j}$ with $n_j = \lfloor c_0 q^{t_j} 2^{j-t_j} \rfloor$, $q = 33/32$, $t_j = \lfloor \log_q j \rfloor$, at large horizons $K = O_b(\log N) = o(p_0)$ and every interior departure has the form $u = n_{j-1} + K - 1$. The first future spike $n_j$ satisfies $n_j - u \ge \frac{1}{32} n_{j-1} - K - O(1) \to \infty$, so $Q_u x - m_u = \sum_{h \ge j} b^{u - n_h} > 0$, $\epsilon = +1$, $t(u) = n_j - 1$, $v = n_j + K - 1$, and
   $$Y = b^{v-u}\sum_{h \ge j} b^{u - n_h} = b^{K-1} + \sum_{h > j} b^{v - n_h}, \qquad c = b^{K-1}. \tag{E5}$$
   Since $\sum_{h > j} b^{v - n_h} < 2 b^{v - n_{j+1}} < 1/2$, $c = b^{K-1} \in (sW, bsW)$ is the exact oriented carry even on reset edges. When both $u$ and $v$ are doubling departures ($t_j = t_{j-1}$ and $t_{j+1} = t_j$), both remainders are strictly below $\gamma_u, \gamma_v$, so $Y \in I \cap (c-\gamma_v, c+\gamma_v) \ne \varnothing$ for every valid enclosure of $x$, preventing rejection. Only the $O(\log\log N)$ reset-incident edges and the seed edge can reject against $J \asymp_b \log N$. In `compressed_euler_control()` ($N = 2^{68100}$), our re-derivation confirmed:
   - $m^m < D_{m+1} < (8m)^m$ holds for all $m \ge 1$ (using $D_{m+1} > 4^m m! > (4/e)^m m^m$ and $D_{m+1} \le \prod_{k=1}^m (4k+3) < (8m)^m$),
   - `16*(d+4)*(lo+4) < 15*u < 16*d*(hi-4)` traps every allowed label strictly inside $(\text{lo}, \text{hi}) \subset (2^d, \frac{8}{7} 2^d)$, missing all annuli and both adjacent dyadic tubes of half-width $< 2^k/(2k)$,
   - `early[i][2]//32 - 2 > restart + 2` rigorously enforces alignment of every departure from the seed through $j = 68001$,
   - `gap - 1 >= (7*old_u+7)//8 + 1` implies $2^{1-\text{gap}} \le \frac{1}{2} 2^{-\lceil 7\text{old\_u}/8 \rceil} < \gamma_{\text{lower}}(\text{old\_u})$, while `gap <= 7*old_u//8` implies $2^{-\text{gap}} > \gamma_{\text{upper}}(\text{old\_u})$, and the unique reset among $65000 \le j \le 68000$ occurs at $j = 66740$, yielding exactly 2 rejected incident edges and matching size 1. **Verified.**

---

## 3. Evidence Labels and Cross-Reference Audit

- **Evidence labels checked:** `Open` (`:5`), `External input` (`:9, 58`), `Paper proof` (`:11, 52, 60, 62, 108`), `Conditional` (`:98`), `Finite certificate` (`:119`).
- **Zero overclaiming:** No classical benchmark status (`BC-08`, `BC-16`) changes; finite computations are explicitly scoped to their tested horizons (`:127`); cross-model review disclaimer is present (`:127`).
- **Internal links checked:** All 10 relative markdown links in `notes/phase62/w1-d1-pi-euler-sol.md` resolve to existing files, and all 9 section anchors resolve to exact headings in the target Phase 60/61 notes.

---

## 4. Independent Verifier Replay & AST Audit

Executed locally on Windows (CPython 3.13.13) from repository root:

| Check | Result |
| --- | --- |
| `scripts/phase62_w1_d1_pi_euler_sol.py` bytes / CR | `18,869` bytes / `0` CR (pure LF) |
| Script SHA-256 | `58c93a4532ec62c758d969ed834dbf3f66a38d8937b499ba50d911ee6d9dbed6` (exact match) |
| `notes/phase62/w1-d1-pi-euler-sol.md` bytes / CR | `15,283` bytes / `0` CR (pure LF) |
| `python -I -B scripts/phase62_w1_d1_pi_euler_sol.py` | exit `0`, `stderr` `0` bytes, `stdout` `764` bytes (`0` CR) |
| `python -I -B -O scripts/phase62_w1_d1_pi_euler_sol.py` | exit `0`, `stderr` `0` bytes, `stdout` `764` bytes (`0` CR) |
| Byte-identical stdout across `-I -B` and `-I -B -O` | **Yes** |
| Stdout SHA-256 | `86b4754c7a7aa256b8cdfb89f829b6c76240c88ff951f879445ade3247b88335` (exact match) |
| Independent AST audit | Zero `float`/`complex` constants or calls, zero `eval`/`exec`/`compile`/`__import__`, zero `ast.Div`/`AugAssign(Div)`, zero `ast.Assert`, zero `Try`/`Except` silent skips (sole `getattr` is AST field inspection in `audit()` at line 30) |

*(Note: This audit independently replayed both modes on Windows CPython 3.13.13 and verified exact SHA-256 parity against the receipt in line 125; it did not separately re-run on Hail over SSH.)*

Additional independent diagnostic checks (read-only):
- Confirmed literal $\pi$ rows 1–384 have `0` crossings (`enter = leave = cross_even = 0`), guarded hex `1` even rows are `[146, 202, 250]`, and the factor-16 splice's single odd even-row is `n = 80` (`r % 16 == 11`).
- Confirmed exact unwrapped ordinary digit identity `d + c1 - 16*c0 - int(el < 0) + 16*int(pl < 0) == digit` holds with `0` mismatches (without `% 16`) on all 384 literal $\pi$ rows and all 360 `BA-278` control rows (including all 5 crossing pairs).
- Confirmed on `euler_control` ($N = 65536$) that all 7 edges (`u = 123 -> 3176 -> 3276 -> 6550 -> 13098 -> 26194 -> 52386 -> 54023`) have unambiguous endpoint exception status: the 3 retained edges (indices 2, 3, 4) are genuine double exceptions with $c = 4 = 2^{K-1}$ and the 4 rejected edges (indices 0, 1, 5, 6) are genuine reset-incident edges.
- Confirmed on `euler_literal(14)` that `signed_box(vlo, vhi, direction, 1, carry)` is bit-for-bit identical to the $m_v$-free 32-bit dyadic outer box from `factorial_cell` on all 5,399 edges, and that each of the four boxes individually rejects all 5,399 edges.

---

## 5. Classified Findings

### Critical (0)
None.

### Major (0)
None.

### Minor (3)

1. **[Minor] Unwrapped ordinary-digit identity masked by `% 16` (`notes/phase62/w1-d1-pi-euler-sol.md:48`, `scripts/phase62_w1_d1_pi_euler_sol.py:109`).**  
   Line 48 states the ordinary digit formula as "$d_n + \chi_n - 16\chi_{n-1} - k_n + 16 k_{n-1}$ modulo 16", and script line 109 checks `(d + c1 - B*c0 - int(el < 0) + B*int(pl < 0)) % B == digit`. Reducing modulo $16$ algebraically annihilates the $-16\chi_{n-1} + 16 k_{n-1}$ terms, so a sign error in those terms would pass line 109 silently. In fact, $u_n = d_n + \chi_n - 16\chi_{n-1} - k_n + 16 k_{n-1}$ holds as an exact integer identity in $\{0, \dots, 15\}$ (Phase 61 eq. (8), verified with 0 mismatches without `% B` across literal $\pi$ and `BA-278`).  
   *Suggested fix:* Remove "modulo 16" on line 48 and `% B` on script line 109.

2. **[Minor] `euler_literal` queries `mv` and uses a 32-bit dyadic outer box instead of directly testing `(E2)`/`(E4)` (`scripts/phase62_w1_d1_pi_euler_sol.py:341-353`, `notes/phase62/w1-d1-pi-euler-sol.md:71-96`).**  
   Lines 71–96 highlight the raw rational factorial interval `(E2)`, the sufficient residue inequality `(E4)`, and rejecting an edge "without knowing $m_v$" (line 86). In `euler_literal`, `check_edge` calls `departure(v)` to compute `mv` and `carry = direction*(mv - anchor)` and forms `signed_box(vlo, vhi, direction, 1, carry)`. Although `mv` cancels algebraically (the box is identical to the $m_v$-free 32-bit dyadic outer box from `factorial_cell`, so soundness is unaffected), the code operationally still reads `mv`, does not directly evaluate `(E2)` or `(E4)`, and does not exercise a case where `(E4)` fails while clipping in `(E3)` succeeds (every individual box already rejects all 5,399 edges at $N = 16384$).  
   *Suggested fix:* Either build the successor factorial box directly from `cell` without calling `departure(v)` (separating the `carry >= 0` sanity check) and/or add an explicit finite check of `(E2)` and `(E4)`, or note in line 122 that the finite check uses a 32-bit dyadic outer enclosure derived from the factorial cell.

3. **[Minor] Unintroduced symbols in `e` Conditional block and slight range asymmetry in `BA-278` even-row description (`notes/phase62/w1-d1-pi-euler-sol.md:98-104, 121`, `scripts/phase62_w1_d1_pi_euler_sol.py:208, 216`).**  
   - Lines 98–104 use $J$, $R_J$, $\theta$, and "lower discrepancy coefficient" without defining them inline (they are inherited from the linked Phase 61 note, with line 104 clarifying the numerator/denominator of $R_J/J$). Adding one defining sentence makes the conditional theorem self-contained.
   - Line 121 reports `0` odd / `180` even rows for the original sparse control (even rows $26\text{–}384$ via `pi_edges(control, 25)`), while `congruent_odd` on script line 208 scans even rows $24\text{–}384$ (181 even rows) and does not check `digit_one` for the factor-16 splice. Because the single odd row is $n = 80$ (inside both ranges) and line 121 avoids claiming a finite `digit_one` check for the factor-16 splice, no reported figure is wrong, but aligning the two even-row ranges (e.g., `n >= 25` or explicitly stating `26–384` vs `24–384`) removes ambiguity.

### Nit (4)

1. **[Nit] Unused symbol $T_n$ (`notes/phase62/w1-d1-pi-euler-sol.md:11`).** $T_n$ is defined on line 11 ("the unadjusted lower Machin truncation at the same start $n$") and never appears again by symbol in lines 12–55.
2. **[Nit] Minor evidence-label hygiene (`notes/phase62/w1-d1-pi-euler-sol.md:9, 39, 48`).** Line 9 sits under `**External input.**` while its second sentence cites Phase 61 §5 (a repository `Paper proof`). Lines 39 and 48 state conditional implications inside a `**Paper proof.**` block, whereas the analogous implication in the `e` section (line 98) carries an explicit `**Conditional.**` label. No overclaiming occurs because line 5 already marks both unbounded estimates `**Open.**`.
3. **[Nit] `audit()` completeness (`scripts/phase62_w1_d1_pi_euler_sol.py:21-33`).** Unlike Phase 60–61 verifiers, `audit()` includes no negative self-test fixtures and does not explicitly list `compile`, `__import__`, `truediv`, or `Decimal` in `forbidden` (independently verified absent from the script).
4. **[Nit] Crossing-free filter in `scores[h]` (`scripts/phase62_w1_d1_pi_euler_sol.py:121-123`).** `scores[h]` sums only over `not (c0 or c1)` even rows, whereas prose line 30 refers to "the corrected sums over all fifteen opposing classes" (which on a general sequence would include crossing-touching rows as $|g_n - h| \ge 0$). On literal $\pi$ rows 1–384 there are zero crossings, so both sums coincide identically (`min = 393`).
