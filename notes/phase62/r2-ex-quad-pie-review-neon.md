# Phase 62 Wave II · Cross-Provider Skeptical Review (`R2-Ex-QuadPiE-Neon`)

- **Reviewer:** `R2-Ex-QuadPiE-Neon` (`gemini-4-neon`, `xhigh`)
- **Branch:** `research/phase-62-classical-digit-distribution`
- **Audited targets (strictly read-only; unmodified):**
  - `notes/phase62/w2-ex-quad-pie-sol.md` (`16,370` bytes, pure LF, `0` CR bytes, `134` lines, raw SHA-256 `2ea563439ce77c56906218656b9ee7f7dfa0b11205a0b09fc16fb4a94d176a6a`, self-referential zeroed-field SHA-256 `b582bd2dd442ba7751fca65318b36d80e86446cd7a9cdd03682a98fa72a587e7`, authored by Sol `xhigh`)
  - `scripts/phase62_w2_ex_quad_pie_sol.py` (`11,665` bytes, pure LF, `0` CR bytes, `274` lines, SHA-256 `629a7e777ababbceae3b88bc6c243e9fda2be1c2686f6d9e5c2d2a5d8bbc3c18`)
- **Base revision:** `6663f54f8de77da456fd3286c0196fef18a9fc7b` (verified as current `HEAD`)
- **Verdict:** **`Accept`** (`0` `Critical`, `0` `Major`, `0` `Minor`, `5` `Nit`; no mandatory fixes)
- **Review provenance:** Cross-provider AI review is not independent human peer review.

---

## Executive Summary

Independent line-by-line mathematical re-derivation, exact arithmetic checks, AST inspection, and dual-mode verifier replay confirm that every theorem, constant, rational slack, and finite check in `W2-Ex-QuadPiE` is mathematically sound and strictly scoped:

1. **Global carry consistency killing Wave I's $\Theta(N^{3/4})$ adversaries (§1) — PASS:** The exact prefix identity $B T_m = (A^2 - B L_m) - D_m$ and tail bound $0 \le (A^2 - B L_m)/B \le S(m)$ (strict for $S(m) > 0$) sharpen Wave I's genuine-root range to $-H < T_m < S(m)$ for every $m \ge 0$ (including $m = 0$ and $S(m) = 0$ because $D_m > 0$). Both exit walls ($T_m \le -H$, and $T_m \ge S(m)$ with $T_m > 0$) are absorbing under $r_{m+1} \le S(m)$, permanently eliminating all further signed zeros for every continuation. All four control exits — modified $H=4$ at $m=10$ ($T_{10}=-4$, $S=5$), modified $H=3$ at $m=8$ ($T_8=5$, $S=4$), `BA-285` $H=4$ at $m=3$ ($T_3=2$, $S=2$), and `BA-285` $H=3$ at $m=1$ ($T_1=1$, $S=1$) — together with their exact total signed-zero weighted scores (`1`, `0`, `0`, `0`) and preservation of literal $2-\sqrt{2}$ and $2-\varphi$ are independently verified.
2. **Sharper pair-column energy bound ($59/50$) and enlarged long-weight budget ($11/200$) (§2) — PASS:** The uniform bound $r_s \le (47/50)\sqrt{s} + o(\sqrt{X})$ for $s \le X$ combines with the two-fiber reflection/capacity inequality $a + b/2 - (8/5)(\sqrt{\sigma} - \sqrt{\sigma - q}) > (8/5)(1 - \sqrt{q})$ across three certified $(a, b, q, \sigma)$ rows (rational slacks $1/250$, $7/2250$, $7/500$) to lower the macroscopic pair-column energy cap from Wave I's $33/25$ to $59/50$. All breakpoint cases, convexity/majorization checks, the tightened fifth-power bound $4cK_0 < 1/67$, the short-weight cap $(2/125 + o(1))N^{3/5}$, and the exact positive rational fourth-power slack `599611688672412176/1030063710784912109375` check out exactly, raising the sufficient long-weight budget on cofinal $87X/50$ energy cuts from $1/30$ to $11/200$ toward the Ridout-free opposite-orientation overshoot (Candidate P).
3. **$\pi$ logarithmic-window translated-phase guarded-pattern theorem (§3) — PASS:** Using $P = 3^{v_3(E_n)} > (8n+1)/9$ and shifts $\Delta = 16m/P$, the BBP recurrence preserves $A_{n+j} \bmod 16$ and $A_{n+j} \bmod E_{n+j}^{(3')}$ (hence every Wave I protected prime for large $n$) simultaneously across all forward rows. Whenever $16^{2k} < P$ (allowing $k = \Theta(\log n)$), every arbitrary even-row pattern $(d_0, \dots, d_{k-1}) \in \{0, \dots, 15\}^k$ has a translated phase strictly inside the cylinder $(d_0; 4, d_1, 4, \dots, d_{k-1}, 4)$ of length $16^{1-2k} > 16/P$; subtracting the positive BBP tail $0 < \tau_{n+2j} < 1/[64(n+2j+1)^2] \le 1/64$ traps every selected even-row head inside $d_j + [1/8, 3/8] \pmod{16}$ with exact rounded parity $d_j \bmod 2$, cleanly showing that literal unadjusted Machin clearance is required to distinguish translates.
4. **$e$ exact $K \ge 5$ first-hit band carry-admission & $K = 4$ sharp cutoff theorem (§4) — PASS:** At $b = 2$, $\delta = 1/8$, immediate hits at $u \ge 2$ are ordinary ($\gamma_u < 1/3$). For $t > u$, the first-hit + departure-exception band $[W/3, \min\{2W/3, (W/3)2^{L+1-7u/8}\})$ is empty iff $L + 1 \le 7u/8$; otherwise $L + 1 - 7u/8 \ge 1/8$, and for every $K \ge 5$ ($W \ge 32$) the integer $c = \lceil W/3 \rceil$ lies strictly inside the band (via $2^{1/8} > 17/16 \implies (W/3)2^{1/8} > W/3 + W/48 \ge W/3 + 2/3 \ge c$), admitting $Y = c$ for every $\gamma_v > 0$. At $K = 4$, $u \equiv 1 \pmod 8$, $u \ge 9$, $L = \lfloor 7u/8 \rfloor \ge 1$ gives a nonempty band $[16/3, (16/3)2^{1/8}) \subset [16/3, 160/27)$ separated by at least $2/27 > \gamma_{20}$ (even $> \gamma_8 = 1/192$) from $\{5, 6\}$, proving sharpness of $K = 5$.
5. **Verifier replay, AST audit, and evidence discipline — PASS:** Dual-mode replay (`python -I -B` and `python -I -B -O`) exited `0` with empty `stderr`, byte-identical `643`-byte pure-LF `stdout`, 100% SHA-256 parity across all four digests (verifier, stdout, stderr, and self-referential note digest), clean exact-arithmetic AST, all 12 links/anchors verified, and strict evidence-label separation with zero overclaiming.

---

## Checklist 1 · Independent Mathematical Re-Derivation

### 1(a). Global Consistency from a Fixed Prefix (§1, lines 9–33) — **PASS**

- **Exact prefix identity and tail bound (lines 11–16):**
  - For $(H, C) \in \{(4, 2), (3, 1)\}$, $F(x) = x^2 - Hx + C$ satisfies $F'(x) = 2x - H \le -1 < 0$ on $[0, 1]$, $F(0) = C > 0$, $F(1) = 1 - H + C = -1 < 0$, with unique root $z \in (0, 1)$ ($2 - \sqrt{2}$ and $2 - \varphi$ respectively; the conjugate root exceeds $1$).
  - With $B = 2^m$, $A = \sum_{j=1}^m d_j 2^{m-j}$, $L_m = \sum_{s=1}^m 2^{m-s} r_s$, and $D_m = A^2 - H A B + C B^2$, we have $(A^2 - B L_m) - D_m = B(H A - L_m - C B)$. Direct induction from $m = 0$ ($H \cdot 0 - 0 - C \cdot 1 = -C = T_0$) using $A_m = 2 A_{m-1} + d_m$, $L_m = 2 L_{m-1} + r_m$, $B_m = 2 B_{m-1}$ confirms $T_m = H A - L_m - C B$, hence $B T_m = (A^2 - B L_m) - D_m$ identically for every binary support.
  - Because every ordered pair $(i, j)$ with $i + j = s \le m$ has $i, j \le m - 1$, subtracting $B L_m$ from $A^2$ leaves exactly the tail of pairs with $1 \le i, j \le m$ and $i + j > m$:
    $$\frac{A^2 - B L_m}{B} = \sum_{i=1}^m d_i \sum_{j = m - i + 1}^m d_j 2^{m - i - j} \le \sum_{i=1}^m d_i \sum_{k=1}^i 2^{-k} = \sum_{i=1}^m d_i (1 - 2^{-i}) \le S(m),$$
    with strict inequality whenever $S(m) > 0$ (and $0 = 0$ when $S(m) = 0$).
- **Tight genuine-prefix invariant and absorbing exit walls (lines 18–22):**
  - Irrationality of $z \in (0, 1)$ gives $0 \le A/B < z < (A + 1)/B \le 1$, hence $F(A/B) > 0 > F((A+1)/B)$ and $D_m = B^2 F(A/B) > 0$ for **every** $m \ge 0$. Combining $D_m / B > 0$ with $(A^2 - B L_m)/B \le S(m)$ yields $T_m < S(m)$ strictly for every $m \ge 0$, including at $m = 0$ and $S(m) = 0$ ($T_0 = -C < 0$; at $m = 1$ for $2 - \varphi$, $T_1 = -2 < 0 = S(1)$).
  - From $2^m(z^2 - Hz + C) = 0$, $T_m = \sum_{s > m} 2^{m-s} r_s - H\{2^m z\} > 0 - H(1) = -H$ strictly for all $m \ge 0$. Thus every genuine prefix satisfies $-H < T_m < S(m)$, sharpening Wave I's $-H < T_m \le S(m) + 2$ so that the genuine interval meets the absorbing failure walls with zero gap.
  - For any binary support, $i \in [1, m]$ uniquely determines $j = m + 1 - i$, so $r_{m+1} \le S(m)$.
    - *Lower wall:* $T_m \le -H \implies T_{m+1} = 2 T_m - r_{m+1} + H d_{m+1} \le 2 T_m + H \le -H < 0$.
    - *Upper wall:* $T_m \ge S(m)$ and $T_m > 0 \implies T_{m+1} = T_m + (T_m - r_{m+1}) + H d_{m+1} \ge T_m + H d_{m+1} \ge S(m) + d_{m+1} = S(m+1)$ (since $H \ge 1$) and $T_{m+1} \ge T_m > 0$. Moreover, with $T_0 = -C < 0$, $S(m) = 0$ implies $T_m = -C 2^m < 0$, so $T_m \ge S(m)$ automatically forces $S(m) \ge 1$ and $T_m > 0$.
  - Induction permanently excludes $T_k = 0$ for every $k \ge m$ on every continuation.
- **Prefix exits, early zeros, and signed-zero weighted scores (lines 24–33):**
  - Baseline points $b_j = \lfloor (\pi/8) j^2 \rfloor$ for $j = 2, 3, 4, 5, 6$ are $1, 3, 6, 9, 14$ (certified rationally using $\frac{47}{15} = c_0 < \pi < c_0 + \frac{1}{64}$). Since Wave I stage moves satisfy $e > K' - 4M = 12M^2$ and helpers satisfy $y \ge 13M^2$, all stages leave these prefixes fixed.
  - Independent exact trace through $m = 15$ confirms every table entry and every early-score claim in line 31:
    - **Modified $H = 4$** (`1, 4, 6, 8, 9, 14, ...`): $T_{0..10} = [-2, 0, -1, -2, 0, -2, 0, -2, -1, 0, -4]$, first exit $m = 10$ ($T_{10} = -4 \le -4$, $S(10) = 5$), zeros $\{1, 4, 6, 9\}$. The only eligible gap $(p, R)$ with $T_{R-3} = 0$ is $(1, 4)$ ($R - 3 = 1$, $T_1 = 0$, $B_4(N) = 1$ for all $N \ge 1$); $(9, 14)$ has $R - 3 = 11 > 10$ ($T_{11} = -8$). Total signed-zero weighted score is `1` for every cut $N \ge 1$.
    - **Modified $H = 3$** (`2, 3, 7, 8, 9, 14, ...`): $T_{0..8} = [-1, -2, -1, 1, 1, 0, -1, 1, 5]$, first exit $m = 8$ ($T_8 = 5 \ge S(8) = 4$), unique zero $\{5\}$. The early eligible gap $(3, 7)$ has $R - 3 = 4$ with $T_4 = 1 \ne 0$; $(9, 14)$ has $R - 3 = 11 > 8$ ($T_{11} = 32$). Total signed-zero weighted score is `0` at every cut.
    - **`BA-285` $H = 4$** (`1, 3, 6, 9, 14, ...`): $T_{0..3} = [-2, 0, -1, 2]$, first exit $m = 3$ ($T_3 = 2 = S(3) > 0$), unique zero $\{1\}$. Gap $(1, 3)$ has length $2 < 3$ (ineligible); $(3, 6)$ has $R - 3 = 3$ ($T_3 = 2$). Total signed-zero score is `0` at every cut.
    - **`BA-285` $H = 3$** (`1, 3, 6, 9, 14, ...`): $T_{0..1} = [-1, 1]$, first exit $m = 1$ ($T_1 = 1 = S(1) > 0$), zero set $\varnothing$. Total signed-zero score is `0` at every cut.
  - Cross-checked line 33 directly against `notes/phase62/manifests/p62-quad-gate-results.json`: `cuts_sampled = 57345` ($X \in [8192, 65536]$, even cuts $N \in [16384, 131072]$), `cuts_passing_energy = {'19/10': 57345, '87/50': 57345}`, `G = 1` for both roots; `BA-285` $M = 8$ has `G = 3753` and `signed_zero_weight = 0` for both quadratic recurrences (with `T[3], T[6], T[11]` matching `2, 11, 324` for `sqrt2` and `5, 34, 1056` for `phi`).

### 1(b). Sharper Pair-Column Energy Bound ($59/50$) & Enlarged Long-Weight Budget ($11/200$) (§2, lines 35–88) — **PASS**

- **Uniform scale-aware column bound (lines 39–48):**
  - Verified Phase 57 Lean input `pairMass_le_abel_envelope` at `NormalityChecker/Phase57QuadraticFamily.lean#L521`.
  - Under Wave I's uniform estimate $S(t) = c\sqrt{t} + o(\sqrt{X})$ for $1 \le t \le N = 2X$ (along any unbounded sequence with $G(N) = O(N^{3/5})$), every $1 \le s \le X$ satisfies
    $$r_s \le 1 + 2\big(S(s) - S(\lfloor s/2 \rfloor)\big) = (2 - \sqrt{2})c\sqrt{s} + o(\sqrt{X}) \le \frac{47}{50}\sqrt{s} + o(\sqrt{X}),$$
    using $\sqrt{s/2} - \sqrt{\lfloor s/2 \rfloor} \le 1/\sqrt{2} = O(1)$, $c = \sqrt{8/\pi} < 8/5$, and $(2 - \sqrt{2})(8/5) \approx 0.937258 < 0.94 = 47/50$ (exact check: $(2 - 47/80)^2 = 12769/6400 < 2$).
- **Two-fiber reflection/capacity inequality (lines 51–65):**
  - Let $1 \le s, t \le X$ with $s \ne t$, $r_s \ge a\sqrt{X}$, $r_t \ge b\sqrt{X}$, and $0 < q < \sigma \le 1$ (see `Nit 1`) satisfying strict location bounds $a > (47/50)\sqrt{\sigma}$ and $b > (47/50)\sqrt{2q}$.
  - For all sufficiently large $X$, $r_s \le (47/50)\sqrt{s} + o(\sqrt{X})$ forces $s > \sigma X$ and $t > 2qX$.
  - Reflection $i \mapsto s - i$ injects $F_s \cap [1, qX]$ into $E \cap [s - qX, s]$, whose cardinality is $S(s) - S(\lceil s - qX \rceil - 1) = c\sqrt{X}(\sqrt{s/X} - \sqrt{s/X - q}) + o(\sqrt{X})$. Because $v \mapsto \sqrt{v} - \sqrt{v - q} = q/(\sqrt{v} + \sqrt{v - q})$ strictly decreases on $[q, \infty)$ and $s/X > \sigma > q$, $|F_s \cap [1, qX]| \le (8/5)(\sqrt{\sigma} - \sqrt{\sigma - q})\sqrt{X} + o(\sqrt{X})$.
  - Because $t > 2qX$, the involution $i \mapsto t - i$ on $F_t$ injects $F_t \cap [1, qX]$ into $F_t \cap (qX, X]$ (and any diagonal $i = t/2$ lies above $qX$), giving $|F_t \cap (qX, X]| \ge r_t / 2$ (a fortiori $\ge r_t / 2 - O(1)$).
  - Since $|F_s \cap F_t| \le D_X = O(X^{3/10}) = o(\sqrt{X})$ and $|E \cap (qX, X]| = S(X) - S(\lfloor qX \rfloor) \le (8/5)(1 - \sqrt{q})\sqrt{X} + o(\sqrt{X})$, inclusion–exclusion yields a contradiction for large $X$ whenever
    $$a + \frac{b}{2} - \frac{8}{5}(\sqrt{\sigma} - \sqrt{\sigma - q}) > \frac{8}{5}(1 - \sqrt{q}).$$
  - Independent verification of all three table rows (including conservative rational square-root brackets `high > sqrt(sigma)`, `low < sqrt(sigma - q)`, `cut <= sqrt(q)`):
    - $(a, b, q, \sigma) = (3/4, 7/10, 1/4, 63/100)$: $a - \frac{47}{50}\sqrt{\sigma} \approx 0.003898 > 0$, $b - \frac{47}{50}\sqrt{2q} \approx 0.035320 > 0$, exact irrational slack $\approx 0.016346 > 1/250 = 0.004$ (verified via `(4/5, 123/200, 1/2)`).
    - $(a, b, q, \sigma) = (4/5, 3/5, 1/5, 18/25)$: $a - \frac{47}{50}\sqrt{\sigma} \approx 0.002384 > 0$, $b - \frac{47}{50}\sqrt{2q} \approx 0.005492 > 0$, exact irrational slack $\approx 0.011673 > 7/2250 \approx 0.003111$ (verified via `(17/20, 18/25, 4/9)`).
    - $(a, b, q, \sigma) = (9/10, 1/2, 7/50, 9/10)$: $a - \frac{47}{50}\sqrt{\sigma} \approx 0.008238 > 0$, $b - \frac{47}{50}\sqrt{2q} \approx 0.002599 > 0$, exact irrational slack $\approx 0.025620 > 7/500 = 0.014$ (verified via `(19/20, 87/100, 37/100)`).
- **Macroscopic optimization & breakpoint compactness (line 67):**
  - For fixed $\delta > 0$, the macroscopic fibers ($r_s \ge \delta\sqrt{X}$) are bounded in number ($K = O_{\eta, \delta}(1)$); passing to a convergent subsequence of padded normalized sizes $x_1 \ge x_2 \ge \dots \ge x_K \ge 0$ satisfies $\sum x_i \le 8/5$ and $x_1 \le 47/50$.
  - On $[0, 3/4]$ (including $x_1 = 3/4$ unconditionally), $x_i \le 3/4$ and $2(3/4) \le 8/5 \le 3(3/4)$ maximize $\sum x_i^2$ at $2(3/4)^2 + (1/10)^2 = 227/200 = 1.135$.
  - On each left-open, right-closed interval $(L, R] \in \{(3/4, 4/5], (4/5, 9/10], (9/10, 47/50]\}$, strict inequality $x_1 > L$ forces $x_1(X) \ge L$ eventually along the subsequence (even if $x_1(X) \nearrow R$ from below!), so the capacity test for $a = L$ forces $x_2 \le b \in \{7/10, 3/5, 1/2\}$. On each interval $b \le 8/5 - R \le 8/5 - x_1 \le 8/5 - L \le 2b$ and $x_1 \ge L > b$, so convexity of $\sum_{i\ge 2} x_i^2$ maximizes $\sum x_i^2$ at $x_1^2 + b^2 + (8/5 - x_1 - b)^2$, whose maxima at endpoints are:
    - $[3/4, 4/5]$, $b = 7/10$: $\max(43/40, 57/50) = 57/50 = 1.14$;
    - $[4/5, 9/10]$, $b = 3/5$: $\max(52/50, 59/50) = 59/50 = 1.18$;
    - $[9/10, 47/50]$, $b = 1/2$: $\max(11/10, 1449/1250) = 1449/1250 = 1.1592$.
  - At every breakpoint ($3/4, 4/5, 9/10$), the left-side bound (the weaker of the two adjacent bounds) holds unconditionally, and the right-side bound also holds if approached from above. Thus the macroscopic contribution is $\le 59X/50 + o(X)$.
- **Energy inequality, fifth-power Abel bound, and fourth-power rational slack (lines 69–88):**
  - Combining the $59/50$ macroscopic bound with Wave I's unchanged intermediate ($O_\eta(\delta X)$) and small ($b_X A(N) + 2\Lambda(N)$) regimes gives $\limsup \mathcal{E}(X)/X \le 59/50 + 2\sqrt{8/5}\, a_*^{5/4}$ (with $2^{1/4}(2^{3/5})^{5/4} = 2$).
  - Splitting $G(N) = G_{\mathrm{long}}(N) + G_{\mathrm{short}}(N)$ at $B_R(N) > N^{1/10}/100$: since at most $S(N) \le c\sqrt{N} + O(N^{1/10})$ gaps are charged, $G_{\mathrm{short}}(N) \le (c/100 + o(1))N^{3/5} \le (2/125 + o(1))N^{3/5}$. Along a qualifying subsequence attaining $L = \liminf_{N \in Q} G_{\mathrm{long}}(N)/N^{3/5}$ (if finite), $a_* \le 4cK_0 + 4(L + c/100)$ yields
    $$L \ge \frac{1}{4}\left(\frac{87/50 - 59/50}{2\sqrt{8/5}}\right)^{4/5} - cK_0 - \frac{c}{100} \approx 0.0551579 > \frac{11}{200} = 0.055.$$
  - Exact fifth-power check for $4cK_0 < 1/67$: $(4cK_0)^5 = (2/3)^5 / (40^4 \cdot 9 \cdot 8) = 1/1{,}399{,}680{,}000 < 1/1{,}350{,}125{,}107 = (1/67)^5$ (the sharpest unit fraction bound since $68^5 = 1{,}453{,}933{,}568$).
  - Exact fourth-power slack check:
    $$(87/50 - 59/50)^4 - 16(8/5)^2\left(\frac{1}{67} + 4\left(\frac{11}{200} + \frac{2}{125}\right)\right)^5 = \frac{599611688672412176}{1030063710784912109375} > 0,$$
    matching line 85 verbatim. Thus $G_{\mathrm{long}}(N) \le (11/200 + o(1))N^{3/5}$ on unbounded $87X/50$ cuts refutes the contrary envelope and implies $\#\{1 \le j \le n : d_j(x) = 0\} > c\sqrt{n} + K_0 n^{1/10}$ for unbounded $n$ ($x \in \{\sqrt{2}, \varphi\}$) without Ridout or global saturation, while honestly retaining that upper bound as **Open**.

### 1(c). $\pi$: Logarithmic-Window Translated-Phase Guarded-Pattern Preservation (§3, lines 89–100) — **PASS**

- **Odd denominator, BBP tail bound, and $3$-adic valuation lower bound (lines 91–93):**
  - Combining the even-denominator terms of $c_k = \frac{4}{8k+1} - \frac{2}{8k+4} - \frac{1}{8k+5} - \frac{1}{8k+6}$ gives the exact algebraic identity
    $$c_k = \frac{120k^2 + 151k + 47}{(8k+1)(2k+1)(8k+5)(4k+3)},$$
    whose denominator is odd, so $E_n = \operatorname{lcm}_{0 \le i \le n} \operatorname{den}(c_i)$ is odd. Moreover, $15 \cdot (8k+1)(2k+1)(8k+5)(4k+3) - 64 k^2 (120k^2 + 151k + 47) = 5696k^3 + 7912k^2 + 3270k + 225 > 0$ for all $k \ge 1$, so $0 < c_k < \frac{15}{64 k^2}$ for all $k \ge 1$ and hence $0 < \tau_n = \sum_{r \ge 1} 16^{-r} c_{n+r} < \frac{1}{15} \cdot \frac{15}{64(n+1)^2} = \frac{1}{64(n+1)^2}$ for all $n \ge 0$.
  - For $n \ge 1$ (see `Nit 2`) and the largest $r \ge 1$ with $3^{2r} \le 8n + 1$, $j = (3^{2r} - 1)/8 \in \mathbb{Z} \cap [1, n]$ has $v_3(8j+1) = 2r \ge 2$, $v_3(8j+4) = 1$, $v_3(8j+5) = v_3(8j+6) = 0$, and $3 \nmid 4$, so $v_3(c_j) = -2r$ by the ultrametric inequality. Hence $P = 3^{v_3(E_n)} \ge 3^{2r} > (8n + 1)/9$.
- **Exact recurrence translation & congruence preservation (line 95):**
  - Shifting $H_n \mapsto \tilde{H}_n = H_n + \Delta$ with $\Delta = 16m/P$ ($m \in \mathbb{Z}$) and applying the literal recurrence $\tilde{H}_{n+j} = 16\tilde{H}_{n+j-1} + c_{n+j}$ yields $\tilde{H}_{n+j} = H_{n+j} + 16^j \Delta$ and translated phases $\tilde{H}_{n+j} + \tau_{n+j} = 16^j(16^n\pi + \Delta)$ for all $j \ge 0$.
  - Because $E_n \mid E_{n+j}$ and $P = 3^{v_3(E_n)} \mid 3^{v_3(E_{n+j})}$, $E_{n+j}/P$ is an integer multiple of the prime-to-$3$ part $E_{n+j}^{(3')}$, so $\tilde{A}_{n+j} - A_{n+j} = 16^{j+1} m (E_{n+j}/P) \equiv 0 \pmod{16 E_{n+j}^{(3')}}$. Every Wave I protected prime $p \in (3(n+j), 8(n+j)]$ ($n + j \ge 1$) is coprime to $3$ and divides $E_{n+j}^{(3')}$ for large $n$, so all protected residues and raw mod-16 classes are simultaneously preserved across the entire forward window.
- **Cylinder interior, guarded cell, and rounded parity (line 97):**
  - For $16^{2k} < P$ (permitting $k = \lfloor \log_{256}(P - 1) \rfloor = \Theta(\log n)$) and arbitrary digits $d_0, \dots, d_{k-1} \in \{0, \dots, 15\}$, the base-16 cylinder $(d_0; 4, d_1, 4, \dots, d_{k-1}, 4) \subset [0, 16)$ has length $16^{1-2k} > 16/P$. Strict inequality guarantees an integer $m$ placing the translated phase $(16^n\pi + \Delta) \bmod 16$ strictly in the interior of the cylinder.
  - At each selected even row $n + 2j$ ($0 \le j \le k - 1$), the translated phase lies in $(d_j + 1/4, d_j + 5/16) \pmod{16}$. Subtracting $0 < \tau_{n+2j} < 1/64$ places the translated head in $(d_j + 15/64, d_j + 20/64) \subset [d_j + 1/8, d_j + 3/8] \pmod{16}$ with no wrap-around at $d_j = 0$ or $d_j = 15$. Adding $1/2$ lands in $(d_j + 5/8, d_j + 7/8)$, so its floor is congruent to $d_j \pmod{16}$ and has rounded parity $d_j \bmod 2$ (and meets Wave I's guarded digit-1 class `(P4)` whenever $d_j = 1$).
  - Line 99 accurately retains the Wave I conditional discrepancy/recurrence thresholds and correctly identifies literal unadjusted Machin clearance as the missing phase-fixing input.

### 1(d). $e$: Exact Limit of First-Hit Geometry in Base Two (§4, lines 101–114) — **PASS**

- **Immediate-hit threshold and $t > u$ band (lines 103–108):**
  - At $b = 2, \delta = 1/8$, $s = 1/3$, $W = 2^K$, $L = t - u$, $D = W 2^L$, and $\gamma_j = (2/3) 2^{-7j/8}$.
  - $\gamma_u < 1/3 \iff 7u/8 > 1 \iff u \ge 2$, so every immediate hit ($t = u$, $\|Q_u e\| \ge 1/3$) at $u \ge 2$ is ordinary.
  - For $t > u$, intersecting the exact Wave I first-hit band $W/3 \le Y < 2W/3$ with the departure-exception condition $Y < D \gamma_u = (W/3) 2^{L + 1 - 7u/8}$ gives exactly $W/3 \le Y < \min\{2W/3, (W/3) 2^{L + 1 - 7u/8}\}$.
- **Universal carry admission at $K \ge 5$ (line 109):**
  - The band is empty iff $L + 1 \le 7u/8$ (forcing an ordinary departure). Otherwise $8(L + 1) - 7u \in \mathbb{Z}_{\ge 1}$, so $L + 1 - 7u/8 \ge 1/8$.
  - For $K \ge 5$ ($W = 2^K \ge 32$), $c = \lceil W/3 \rceil$ satisfies $W/3 < c \le W/3 + 2/3 < 2W/3$. Since $17^8 = 6{,}975{,}757{,}441 < 8{,}589{,}934{,}592 = 2 \cdot 16^8$, we have $2^{1/8} > 17/16$, hence
    $$\frac{W}{3} 2^{L + 1 - 7u/8} \ge \frac{W}{3} 2^{1/8} > \frac{W}{3} + \frac{W}{48} \ge \frac{W}{3} + \frac{32}{48} = \frac{W}{3} + \frac{2}{3} \ge c.$$
  - Thus $Y = c$ lies strictly inside the band and satisfies $|Y - c| = 0 < \gamma_v$ for every $\gamma_v > 0$, so first-hit + departure-exception geometry alone cannot reject any edge at $K \ge 5$ once $L + 1 > 7u/8$.
- **Sharpness at $K = 4$ and conditional scope (lines 111–113):**
  - At $K = 4$ ($W = 16$), taking $u = 8q + 1 \ge 9$ ($q \ge 1$, ensuring $L = \lfloor 7u/8 \rfloor = 7q \ge 1$ so $t > u$) yields $L + 1 - 7u/8 = 1/8$ and $v = u + L + 4 = 15q + 5 \ge 20$.
  - Since $2 \cdot 9^8 = 86{,}093{,}442 < 10^8$, $2^{1/8} < 10/9$, so the nonempty band $[16/3, (16/3) 2^{1/8})$ lies inside $[16/3, 160/27)$. Its distances to the adjacent integers $5$ and $6$ are $1/3 = 9/27$ and at least $6 - 160/27 = 2/27$, exceeding $\gamma_v \le \gamma_{20} < \gamma_8 = 1/192 < 2/27$. Thus `(E3)` vanishes and the geometry excludes a double exception (honestly scoped as a feasible-band statement with no incidence claim on the literal chain).
  - Independent check confirms $K \in \{1, 2, 3, 4\}$ all fail worst-case admission at $L + 1 - 7u/8 = 1/8$, while $K \ge 5$ succeeds uniformly. Line 113's discrepancy coefficient formula matches Wave I (`w1-d1-pi-euler-sol.md:98-104`) at $b = 2, \delta = 1/8$.

---

## Checklist 2 · Independent Verifier Replay, Code & AST Audit

### 2(a). Dual-Mode Replay & SHA-256 Parity — **PASS**

Executed locally on Windows (CPython `3.13.13`, repository `HEAD` `6663f54f8de77da456fd3286c0196fef18a9fc7b`):

| Check | Observed Result | Parity with Note |
| :--- | :--- | :--- |
| `scripts/phase62_w2_ex_quad_pie_sol.py` | `11,665` bytes, `0` CR (pure LF, trailing LF), SHA-256 `629a7e777ababbceae3b88bc6c243e9fda2be1c2686f6d9e5c2d2a5d8bbc3c18` | Exact match (`:119, 128`) |
| `notes/phase62/w2-ex-quad-pie-sol.md` | `16,370` bytes, `0` CR (pure LF, trailing LF), zeroed-field SHA-256 `b582bd2dd442ba7751fca65318b36d80e86446cd7a9cdd03682a98fa72a587e7` | Exact match (`:119, 132`) |
| `python -I -B scripts/phase62_w2_ex_quad_pie_sol.py` | exit `0`, `stderr` `0` B (`e3b0c442...`), `stdout` `643` B (`0` CR), SHA-256 `6ed6b2fcf7c56ff6dbb38e6dd94c64664cf5103eed5753787cd64efc0f27fce8` | Exact match (`:119, 129-130`) |
| `python -I -B -O scripts/phase62_w2_ex_quad_pie_sol.py` | exit `0`, `stderr` `0` B (`e3b0c442...`), `stdout` `643` B (`0` CR), SHA-256 `6ed6b2fcf7c56ff6dbb38e6dd94c64664cf5103eed5753787cd64efc0f27fce8` | Byte-identical to `-I -B` |

### 2(b). Independent AST, Code & Link Audit — **PASS**

- **AST walk of `scripts/phase62_w2_ex_quad_pie_sol.py`:**
  - *Imports:* strictly exact stdlib modules (`ast`, `fractions.Fraction`, `math.isqrt`, `math.lcm`, `pathlib.Path`, `sys`).
  - *Forbidden constructs:* `0` `ast.Assert`, `0` `ast.Div` (neither `/` nor `/=`), `0` `float`/`complex` constants, `0` `float`/`complex`/`eval`/`exec`/`compile`/`__import__`/`open`/`getattr`/`setattr`/`delattr`/`Decimal`/`truediv`/`pow` names or attributes.
  - *Exception handling:* exactly `1` `ast.Try` block (lines 42–46), strictly inside `check_audit()`'s negative-fixture rejection loop (raises `ArithmeticError` if any of the 11 bad specimens fails to trigger `ValueError`; zero silent skips).
  - *Exponents:* all `29` `ast.Pow` nodes apply strictly positive integer exponents (`2`, `4`, `5`, `8`, `k`, `2 * k`, `2 * k - 1` with `k in {1, 2}`) to `int` or `Fraction`.
  - *Optimization invariance:* every check goes through `require()` raising `ArithmeticError`, active identically under `-O`.
- **Algorithmic code inspection:**
  - `root_prefix(h, c, depth)` uses exact integer floor `((h << depth) - isqrt(radicand << (2 * depth)) - 1) // 2` (exact since $\Delta \in \{5, 8\}$ is nonsquare) and `quadrant()` cross-checks `defect > 0 > polynomial(h, c, head + 1, scale)` and the terminal gap zero-free condition `all(carry != 0 for carry in carries[points[-1]:])` at every $m \le 512$.
  - `pi_mesh()` enforces `left < translated and translated + beta < right` (lines 215), which rigorously certifies that both the translated head $\tilde{H}_n$ and the true translated phase $\tilde{H}_n + \tau_n$ lie strictly inside the cylinder `(left, right)` using pure rational arithmetic without approximating $\pi$, and checks both prime-to-3 residue preservation mod $16 E_{n+j}^{(3')}$ across all $2k$ rows and guarded head membership / rounded parity at every even row $n, n + 2, \dots, n + 2k - 2$. At $n = 66{,}430$, $8n + 1 = 531{,}441 = 3^{12} > 16^4$, and line 117 transparently discloses that this two-row run uses a synthetic old numerator with literal forward BBP coefficients.
  - `e_geometry()` checks all `512` first-lag pairs $(u, K) \in [2, 65] \times [5, 12]$ via exact eighth-power integer inequalities plus the $K = 4, u = 9, v = 20$ witness.
- **Links, anchors, and LaTeX hygiene:** All `12` relative markdown links in `notes/phase62/w2-ex-quad-pie-sol.md` resolve to existing repository files, all `8` section/line anchors resolve to exact headings or Lean line `521` (`pairMass_le_abel_envelope`), and LaTeX delimiters are balanced (`224` `\(..\)`, `10` `\[..\]`, `0` stray `$`).

---

## Checklist 3 · Evidence-Label Discipline — **PASS**

- Every section strictly separates `Paper proof`, `Kernel-verified input`, `External input`, `Conditional`, `Finite certificate`, and `Open` (lines 5, 7, 11, 33, 37, 39, 82, 87, 91, 93, 99, 103, 105, 113, 117).
- All four open fronts — upper bound on $G_{\mathrm{long}}(N)$ for genuine roots / $G(N) = o(N^{3/5})$ / Ridout-free opposite-orientation overshoot, $\pi$ literal even-row parity and guarded recurrence counts, and $e$ positive lower share of rejected edges from literal numerator windows — are explicitly declared `Open` with zero overclaiming and zero benchmark promotions.
- Finite measurements (Hail cuts, 512-bit literal prefixes, control suffix enumerations, $\pi$ and $e$ finite checks) are explicitly scoped to the stated finite cases, and line 134 includes the mandatory disclaimer that cross-model review is not independent human peer review.

---

## Classified Findings

### Critical (0)
*None.*

### Major (0)
*None.*

### Minor (0)
*None.*

### Nit (5)

1. **Nit 1 (`notes/phase62/w2-ex-quad-pie-sol.md`, line 51 — implicit domain hypotheses in two-fiber capacity lemma):**
   Stating explicitly $s, t \le X$ (carried from lines 46, 49) and $0 < q < \sigma \le 1$ alongside the location inequalities makes the reflection domain $s - qX > 0$ and $\sqrt{\sigma - q}$ self-contained. All three applied rows in lines 63–65 satisfy $0 < q < \sigma < 1$.
2. **Nit 2 (`notes/phase62/w2-ex-quad-pie-sol.md`, line 93 — $n \ge 1$ for $r \ge 1$ and "BBP slot" terminology):**
   Existence of an integer $r \ge 1$ with $3^{2r} \le 8n + 1$ holds for $n \ge 1$ (at $n = 0$, $P = 3 > 1/9$ still holds directly, and $16^{2k} < P$ for $k \ge 1$ forces $n \ge 91$). Also, "first BBP slot ... other slots" refers to the four partial-fraction summands of $c_j$, whereas Wave I used "slot" for $c_j$ itself.
3. **Nit 3 (`scripts/phase62_w2_ex_quad_pie_sol.py`, lines 153–180 — optional early-score check in `control_exits()`):**
   `control_exits()` checks the four first exits, 256 eight-bit continuations each, and baseline positions $j \in \{2, 3, 5, 6\}$ (matching line 117 exactly), without directly asserting `carries[4] == 1` (modified $H = 3$) or the pre-exit signed-zero weighted scores (`1, 0, 0, 0`) stated in prose line 31 (independently verified above).
4. **Nit 4 (`scripts/phase62_w2_ex_quad_pie_sol.py`, lines 15–30, 201, 221 — variable naming in `pi_mesh()` and optional `audit()` hardening):**
   In `pi_mesh()`, `tails` (line 201) stores forward BBP coefficients $c_{n+j}$ rather than tails $\tau_{n+j}$, and `phase = translated % 16` (line 221) stores the translated head modulo 16 rather than the phase $\tilde{H}_{n+j} + \tau_{n+j}$; neither affects correctness. In `audit()`, adding `pow`, `Decimal`, and `getattr` to `forbidden` would harden the self-audit further (all verified absent from the script by our independent AST walk).
5. **Nit 5 (`notes/phase62/w2-ex-quad-pie-sol.md`, lines 91 & 103 — conservative `External input` grouping):**
   Lines 91 and 103 group classical published identities (BBP, Machin, Euler continued fraction) together with elementary Wave I derivations (the BBP tail bound, odd-denominator reduction, and factorial enclosure) under `**External input.**`. This is conservative, matches Wave I's style, and introduces zero overclaiming.

---

## Final Verdict

**`Accept`.** Zero `Critical`, zero `Major`, and zero `Minor` findings (`5` non-blocking `Nit`s). Every mathematical claim in §§1–4 withstands independent re-derivation, dual-mode replay confirms exact `643`-byte pure-LF stdout and 100% SHA-256 parity across all four digests, the AST is strictly exact-arithmetic with zero silent skips, and evidence-label discipline is spotless.

*Cross-provider AI review is not independent human peer review.*
