# Phase 62 Wave I · Cross-Provider Skeptical Review (`R1-D2-QuadGate-Neon`)

- **Reviewer:** `R1-D2-QuadGate-Neon` (`gemini-4-neon`, `xhigh`)
- **Branch:** `research/phase-62-classical-digit-distribution`
- **Audited targets (strictly read-only; unmodified):**
  - `notes/phase62/w1-d2-quad-gate-astra.md` (`28,728` bytes, pure LF, `0` CR bytes, `589` lines, SHA-256 `f20d87e89261e572dc4fb10ebab864a5df36e513635254b85611ef4cb194f8c1`, authored by Astra `xhigh`)
  - `scripts/phase62_w1_d2_quad_gate_astra.py` (`9,329` bytes, pure LF, `0` CR bytes, `263` lines, SHA-256 `87c6e7ff2ce6806cb47b3afed8f686fec0200818c23f1cf7cd53d97b382bdd51`)
- **Base revision:** `6663f54f8de77da456fd3286c0196fef18a9fc7b` (verified present in local git history)
- **Verdict:** **`Accept`** (`0` `Critical`, `0` `Major`, `2` `Minor`, `3` `Nit`; no mandatory blocking fixes)
- **Review provenance:** **Cross-provider AI review is not independent human peer review.**

---

## Executive Summary

Every mathematical derivation in `notes/phase62/w1-d2-quad-gate-astra.md` and every exact integer/rational verification in `scripts/phase62_w1_d2_quad_gate_astra.py` withstands independent, line-by-line adversarial scrutiny:

1. **Exact carry gate & one-sided defect inequality (§1, Eqs. (2)–(4)) — PASS:** The Phase 61 exact gate $T_{R-3} = 0 \iff 1 < U_R(h) < 7$, the isolated-successor tests ($\lfloor U_R(h+3)\rfloor = 8T_{R-3}+2$ for $V - R \ge 6$ and $|U_R(h+6) - 8T_{R-3} - \sqrt{\Delta}| < 1/16$ for $\min(R, V - R) \ge 8$), and the new one-sided defect bounds $P(n) \ge 2n - 2G(n) - O(S(n)+1)$ and $A(n) \le 2(P(n) - 2n) + 4G(n) + O(S(n)+1)$ (Eq. (3)) are completely airtight. Restricting the signed recurrence sum to $\{r_m > 2\}$ eliminates interior run zeros (where $r_m = 0$) and cuts the $\Lambda(n)$ coefficient on $G(n)$ from Phase 59's $6(2+H) \in \{30, 36\}$ down to $8$. Combining Eq. (3) with the kernel-verified Phase 57 Abel envelope (`NormalityChecker/Phase57QuadraticFamily.lean#L521`) and $4cK_0 < 1/60$ rigorously yields Eq. (4).
2. **Ridout-free cofinality at $\mathcal{E}(X) \ge 87X/50$ and conditional Candidate P propagation (§2, Eq. (5)) — PASS:** Both halves of the Ridout-free argument are genuinely saturation-free and mathematically complete:
   - Unconditionally for any binary support with $S(n) = O(\sqrt{n})$, Parseval and the $L^1$ reverse triangle inequality on the circle yield $(1-s)\sum_{j\ge 0}(r_j - 2)^2 s^j \ge m + (m - 2)^2 - o(1) \ge 7/4 - o(1)$ (even if $m \to 0$ along a subsequence), proving $\limsup_{X\to\infty} \mathcal{E}(X)/X \ge 7/4 > 87/50$ without global saturation or Ridout.
   - Along any unbounded sequence $N = 2X$ satisfying Eq. (1) and $G(N) = O(N^{3/5})$, monotonicity of $G$, Eq. (3), and the exact Abel integral recover $S(i) = c\sqrt{i} + o(\sqrt{X})$ uniformly on $[1, N]$, giving $S(X) \le (8/5)\sqrt{X}$ and $r_s \le (47/50)\sqrt{X}$. Splitting columns at $b = (1+\eta)\sqrt{(8/5)\max(D_X, 1)\sqrt{X}}$ and $\delta\sqrt{X}$ via the $2A(2X) + S(X)$ overlap bound and Bonferroni union bound lowers the macroscopic energy cap from $7/4$ to $(47/50)^2 + (33/50)^2 = 1649/1250 < 33/25$, rigorously proving Eq. (5) with exact coefficient $2\sqrt{8/5} = 2^{1/4}(2^{3/5})^{5/4}\sqrt{8/5}$.
   - Both fourth-power margins (`17555443/1518750000` at $(87/50, 1/20)$ and `18073350691/949218750000` at $(19/10, 7/100)$) and the long-interval split ($B_R(N) > N^{1/10}/100$ budgeted at $(1/30 + o(1))N^{3/5}$, using $1/30 + 1.6/100 = 37/750 < 1/20$) check out exactly, and the Candidate P saturation requirement is cleanly separated (not needed for $87X/50$; required only for cofinality of $19X/10$).
3. **Gating reduction of original `BA-285` (§3, Eq. (6)) — PASS:** The universal $O(N^{3/4})$ bound, upper-half $G_{\mathrm{upper}}(N) = O(M^2 \log M) = O(\sqrt{N}\log N)$, full $G(N) = O_\varepsilon(M^{5/2+\varepsilon}) = O_\varepsilon(N^{5/8+\varepsilon})$ via Dirichlet approximation + local quadratic congruence root counting modulo $p^e \parallel a$ (including $u = 0$) + divisor-sum estimate, and the modulus-selection $o(N_i^{3/5})$ variant are all verified rigorous.
4. **Sharp $\Theta(N^{3/4})$ gated obstruction with local signed-carry continuation (§4, Eqs. (7)–(8)) — PASS:** The block-progression + separated-helper construction preserves $|S(n) - c\sqrt{n}| \le 2$ (in fact $< 2$ for all $n \ge 1$), gaps $\Theta(\sqrt{p})$, upper-half gap asymptotic $2\sqrt{p}/c + O(p^{1/4})$, fixed-modulus equidistribution, and uniform relative balance modulo $M_i$ at $N_i$, while achieving $G(N_i) \ge (1/256 - o(1))N_i^{3/4}$ and $\mathcal{E}(N_i/2) \ge (2 - o(1))N_i/2$ even after enforcing both isolated-successor tests and exact local signed-carry continuation through $R + L$ ($L \ge h + 6$). The scope section honestly establishes why every such off-root support has only finitely many global zero carries. One compressed justification in the helper-uniqueness step ($k \le 4L - 1$ vs. $1 \le k \le L + 1$, using $14/13 < 2$ and $q > L + M$) is noted as `Minor 1`.
5. **Independent dual-mode replay, AST audit, and evidence discipline (§5) — PASS:** Replays under `-I -B` and `-I -B -O` on both Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 (`memfd_create`) exited `0` with empty stderr, byte-identical stdout across modes, and 100% SHA-256 parity with the note. Independent AST audit confirmed zero floats, zero assertions, zero true division, zero dynamic evaluation, zero silent skips, and nonnegative integer exponents on all 25 `ast.Pow` nodes. All evidence labels are strictly separated with zero overclaiming and zero benchmark promotions.

---

## Checklist 1 · Independent Mathematical Re-Derivation

### 1(a). Exact Gate Recovery & One-Sided Defect Inequality (§1, lines 39–133) — **PASS**

- **Gate identity & isolated tests (lines 41–81):**
  - For $(H, C, \Delta) \in \{(4, 2, 8), (3, 1, 5)\}$ and $z = (H - \sqrt{\Delta})/2$, the recurrence $T_0 = -C$, $T_m = 2T_{m-1} - r_m + H d_m$ has exact real tail $T_m = \sum_{s > m} 2^{m-s} r_s - H\{2^m z\}$, satisfying $-H < T_m < S(m) + 1 < S(m) + 2$ (using $r_{m+j} \le S(m) + j - 1$).
  - At consecutive $p < R$ with $R - p \ge 3$ ($R \ge 4$), $d_{R-2} = d_{R-1} = 0$ gives $4T_{R-3} \ge T_{R-1} > -H \ge -4 \implies T_{R-3} \ge 0$, and $U_R(\infty) = 8T_{R-3} + \sqrt{\Delta}(1+u) + 2^{-R}(1+u)^2$ with noncarry part $D_R \in (2, 7)$ and strict truncation error $0 \le U_R(\infty) - U_R(h) < S(p) 2^{-h} \le 1$, so $T_{R-3} = 0 \iff 1 < U_R(h) < 7$. Backward unwinding yields $0 \le J_0(N) - G(N) \le \min E + 2S(N)$.
  - For $V - R \ge 6$: $u < 2^{-5} = 1/32$ and $R \ge 4$ give exact rational checks $(17/8)^2 = 289/64 < 5 \implies D_R > 2 + 1/8$ and $8(33/32)^2 = 8.5078125 < (3 - (33/32)^2/16)^2 \approx 8.605614 \implies D_R < 3$; with truncation error $< 1/8$, $\lfloor U_R(h+3) \rfloor = 8T_{R-3} + 2$. For $\min(R, V - R) \ge 8$, $0 < D_R - \sqrt{\Delta} < \sqrt{8}/128 + (129/128)^2/256 < 0.0262$ and truncation $< 1/64 = 0.015625$, giving $|U_R(h+6) - 8T_{R-3} - \sqrt{\Delta}| < 1/16$.
- **One-sided defect bounds (lines 85–109, Eq. (3)):**
  - With $s_m = T_m - 2$ and $e_m = (-s_m)_+ = (2 - T_m)_+$, negative carries occur only on $[0, \min E - 1]$ or $\{R - 2, R - 1\}$ of each gap ($O(S(n) + 1)$ cuts, each with $e_m \le H + 1 \le 5$). Parity of $T_m = 2T_{m-1} - r_m + H d_m$ restricts $T_m = 1$ to cuts with $d_m = 1$ or an occupied diagonal $m = 2j \in 2E$ ($\le 2S(n)$ cuts). Since $T_m = 0$ has $e_m = 2$ and count $J_0(n) = G(n) + O(S(n)+1)$, we obtain $\sum_{m=0}^n e_m = 2G(n) + O(S(n)+1)$.
  - On $\{1 \le m \le n : r_m > 2\}$, every zero cut strictly past the start $\max(p, \sigma(R-3))$ of its deep-zero interval has $r_m = 0$ (even in a clipped terminal gap), so at most one deep zero per passing gap plus boundary/initial/negative/$T_m=1$ cuts can contribute: $\sum_{1 \le m \le n,\, r_m > 2} e_m = O(S(n)+1)$.
  - Using $r_m - 2 = 2s_{m-1} - s_m + H d_m$:
    1. Summing over $1 \le m \le n$ gives $P(n) - 2n = \sum_{m=0}^{n-1}(s_m)_+ - \sum_{m=0}^{n-1} e_m + s_0 - s_n + H S(n)$. Since $(s_m)_+ \ge 0$, $s_n \le S(n)$, $s_0 = -C - 2$, and $H S(n) \ge 0$, this yields $P(n) \ge 2n - 2G(n) - O(S(n)+1)$.
    2. Summing over $\{1 \le m \le n : r_m > 2\}$ gives $A(n) \le 2\sum_{m=0}^{n-1}(s_m)_+ + \sum_{r_m > 2} e_m + H S(n) = 2\sum_{m=0}^{n-1}(s_m)_+ + O(S(n)+1)$. Substituting $\sum_{m=0}^{n-1}(s_m)_+$ from step (1) yields $A(n) \le 2(P(n) - 2n) + 4G(n) + O(S(n)+1)$ (Eq. (3)).
    3. Hence $\Lambda(n) = 2A(n) - P(n) + 2n \le 3(P(n) - 2n) + 8G(n) + O(S(n)+1)$, confirming the coefficient $8$ in line 109 and $8\lambda < M_* - 6cK_0$ in line 127 (verified against `NormalityChecker/Phase58SaturationEndpoint.lean#L1560`, where $M_* = (36\sqrt{3})^{-4/5}/2^{3/5}$).
- **Abel envelope & $4cK_0 < 1/60$ (lines 111–117, Eq. (4)):**
  - Verified against `NormalityChecker/Phase57QuadraticFamily.lean#L27` and `#L521` (`pairMass_le_abel_envelope`). Under Eq. (1), choosing a nonnegative uniform allowance $D = K_0 n^{1/10} + C_0$ gives $P(n) - 2n \le 2cK_0 n^{3/5} + O(\sqrt{n})$, hence $A(n) \le 4cK_0 n^{3/5} + 4G(n) + O(\sqrt{n})$ (Eq. (4)).
  - Exact fifth-power check: $(4cK_0)^5 = (2/3)^5 / (40^4 \cdot 9 \cdot 8) = 1/1399680000 < 1/777600000 = (1/60)^5$.

### 1(b). Ridout-Free Energy Cofinality & Candidate P Propagation (§2, lines 134–249) — **PASS**

- **Saturation-free cofinality $\limsup \mathcal{E}(X)/X \ge 7/4 > 87/50$ (lines 136–161):**
  - Given any binary support with $S(n) = O(\sqrt{n})$, $F(s) = (1-s)\sum_{n\ge 1} S(n) s^n = O((1-s)^{-1/2})$, so $m = (1-s)F(s)^2 = O(1)$ is the exact mean of $r_j$ ($r_0 = 0$) under $(1-s)s^j$.
  - On the unit circle with normalized Haar measure, Parseval, Cauchy–Schwarz ($\|\cdot\|_2 \ge \|\cdot\|_1$), and $\|F(tw)^2\|_1 = \|F(tw)\|_2^2 = \sum_{j\ge 1} d_j^2 s^j = F(s)$ (using $d_j \in \{0, 1\}$) yield
    $$(1-s)\sum_{j\ge 0}(r_j - m)^2 s^j = (1-s)\|F(tw)^2 - m/(1-tw)\|_2^2 \ge \big[\sqrt{m} - Y_s\big]_+^2,$$
    where $Y_s = \sqrt{1-s}\,m\|1/(1-tw)\|_1 = O(\sqrt{1-s}\log(1/(1-s))) \to 0$.
  - Crucially, $[\sqrt{m} - Y_s]_+^2 \ge m - 2\sqrt{m}\,Y_s = m - o(1)$ holds unconditionally—even along subsequences where $m \to 0$ and $\sqrt{m} < Y_s$—because $m < Y_s^2 = o(1)$ in that case.
  - Centering at $2$ adds $(m - 2)^2$, yielding $m + (m - 2)^2 - o(1) = (m - 3/2)^2 + 7/4 - o(1) \ge 7/4 - o(1)$. Dropping the $j=0$ term $4(1-s) \to 0$ and summing by parts $(1-s)\sum_{j\ge 1}(r_j - 2)^2 s^j = (1-s)^2\sum_{X\ge 1} s^X \mathcal{E}(X)$ refutes any eventual $\mathcal{E}(X) \le aX$ with $a < 7/4$. Thus $\mathcal{E}(X) \ge (87/50)X$ holds for unbounded $X$ with **zero global saturation and zero Ridout input**.
- **Energy upper bound Eq. (5) (lines 165–221):**
  - Along any unbounded sequence $N = 2X$ satisfying Eq. (1) and $G(N) = O(N^{3/5})$:
    1. **Uniform profile:** $G(i)$ is nondecreasing in $i$, so Eq. (3) gives $P(i) \ge 2i - 2G(N) - O(\sqrt{N}) = 2i - o(X)$ uniformly for $1 \le i \le N$. Conversely, $P(i) = \sum_{j=1}^{i-1} d_j S(i-j) \le c\sum_{j=1}^i d_j\sqrt{i-j} + D S(i) = c\int_0^i \frac{S(v)}{2\sqrt{i-v}}\,dv + D S(i)$ (exact identity via $\sqrt{i-j} = \int_j^i \frac{dv}{2\sqrt{i-v}}$). Substituting $S(v) \le c\sqrt{v} + D$ gives $2i + o(X)$. If $S(i) \le c\sqrt{i} - \varepsilon\sqrt{X}$, nonnegativity $S(i) \ge 0$ guarantees $i \ge \varepsilon^2 X / c^2 > \delta := \varepsilon^2 X / (4c^2)$ (see `Nit 1`), and on $[i-\delta, i]$ monotonicity gives $(c\sqrt{v} + D) - S(v) \ge \varepsilon\sqrt{X} - c\sqrt{i-v} \ge \varepsilon\sqrt{X}/2$, deducting at least $c(\varepsilon\sqrt{X}/2)\sqrt{\delta} = (\varepsilon^2/4)X$ from the upper bound—contradicting $P(i) \ge 2i - o(X)$. Hence $S(i) = c\sqrt{i} + o(\sqrt{X})$ uniformly on $[1, N]$.
    2. **Mass and column caps:** Since $c = \sqrt{8/\pi} < 8/5$ ($\pi > 25/8$), $S(X) \le (8/5)\sqrt{X}$ eventually. Uniformly for all $1 \le s \le X$, $r_s \le 1 + 2(S(s) - S(\lfloor s/2\rfloor)) \le ((2 - \sqrt{2})c + o(1))\sqrt{X} \le (47/50)\sqrt{X}$, verified strictly via $(2 - (47/50)(5/8))^2 = 12769/6400 < 2$.
    3. **Overlap bound:** For any fixed $h > 0$ attaining $D_X$, the injective map $(i, j) \mapsto (i, j + h)$ ($i \ne j$ in the shift set) lands in column $s = i + j + h \le 2X$, which simultaneously contains the distinct unordered representation $\{j, i + h\}$ (cannot equal $\{i, j + h\}$ since $i \ne j$ and $h > 0$). Thus $r_s \ge 3$ always; $r_s \le 2(r_s - 2)$ for $r_s \ge 4$, while $r_s = 3$ is odd and requires a diagonal in $[1, X]$. Hence $D_X(D_X - 1) \le 2A(2X) + S(X)$ and $\limsup D_X / X^{3/10} \le \sqrt{2 \cdot 2^{3/5} a}$.
    4. **Three-regime decomposition of $\mathcal{E}(X)$:** With $b = (1+\eta)\sqrt{(8/5)\max(D_X, 1)\sqrt{X}} = O(X^{2/5})$ (handling $a = 0$ cleanly since $1/X^{3/10} \to 0$), incidence Cauchy–Schwarz on fibers $r_s \ge b$ gives $W^2 \le S(X)(W + D_X W^2 / b^2)$, whence $W = O_\eta(\sqrt{X})$.
       - *Large fibers ($r_s \ge \delta\sqrt{X}$):* Bounded in number ($k \le W/(\delta\sqrt{X}) = O_{\eta,\delta}(1)$), so Bonferroni gives $\sum r_s \le S(X) + \binom{k}{2} D_X = (8/5 + o_{\eta,\delta}(1))\sqrt{X}$. Convexity of $x \mapsto x^2$ on $[0, 47/50]$ under sum cap $8/5 + o(1) < 2(47/50)$ caps $\sum (r_s - 2)^2/X \le (47/50)^2 + (33/50)^2 + o(1) = 1649/1250 + o(1) < 33/25$ eventually.
       - *Intermediate fibers ($b \le r_s < \delta\sqrt{X}$):* Contribute $\le \delta\sqrt{X}\,W = O_\eta(\delta X)$.
       - *Small columns ($r_s < b$):* Positive excesses give $\le b A(X) \le b A(2X)$, negative defects ($0 \le 2 - r_s \le 2$) give $\le 2\Lambda(X) \le 2\Lambda(2X) = O(X^{3/5}) = o(X)$ by Eqs. (3)–(4).
       - Dividing by $X$ and sending $\delta \to 0^+$ then $\eta \to 0^+$ yields $\limsup \mathcal{E}(X)/X \le 33/25 + \sqrt{8/5} \cdot 2^{1/4}(2^{3/5})^{1/4} \cdot 2^{3/5} a^{5/4} = 33/25 + 2\sqrt{8/5}\,a^{5/4}$ (Eq. (5)), where $2^{1/4}(2^{3/5})^{5/4} = 2^{1/4 + 3/4} = 2$.
- **Conditional propagation & Candidate P saturation check (lines 223–249):**
  - Substituting $a \le 4cK_0 + 4\lambda < 1/60 + 4\lambda$ into Eq. (5) refutes $G(2X) \le (\lambda + o(1))(2X)^{3/5}$ whenever $(e - 33/25)^4 > 16(8/5)^2(1/60 + 4\lambda)^5$. Independently verified exact slacks:
    - $(e, \lambda) = (87/50, 1/20)$: slack $= 17555443/1518750000 > 0$.
    - $(e, \lambda) = (19/10, 7/100)$: slack $= 18073350691/949218750000 > 0$ (incidentally improving Phase 59's $6(2+H)$ and even Eq. (3)'s $8$-coefficient threshold $(M_* - 6cK_0)/8 \approx 2.44 \times 10^{-4}$ by a factor of $\approx 286\times$).
  - For the first pair, splitting passing terms at $B_R(N) > N^{1/10}/100$: there are at most $S(N) \le (c + o(1))\sqrt{N}$ terms in $G(N)$, so shorter passing terms total at most $(c/100 + o(1))N^{3/5}$, and $1/30 + 1.6/100 = 37/750 < 1/20 = 37.5/750$. Thus bounding long passing weights by $(1/30 + o(1))N^{3/5}$ along unbounded first-type cuts refutes Eq. (1), which by irrationality $d_j(2 - x) = 1 - d_j(x)$ yields $\#\{1 \le j \le n : d_j(x) = 0\} > c\sqrt{n} + K_0 n^{1/10}$ for unbounded $n$ — **completely free of Ridout and global saturation** for the $87X/50$ branch, while accurately stating on lines 22–24 that the $19X/10$ branch uses global saturation for cofinality.

### 1(c). Gating Reduction of Original `BA-285` (§3, lines 250–351) — **PASS**

- **Universal $O(N^{3/4})$ bound (lines 269–274):** Verified exact; taking $e = \max(E \cap [1, d - 3])$ when $d - 3 \ge p_{\mathrm{first}}$ gives $p + e \le R - 3$ and $B_R(N) \le d - 2 - e = O(1 + \sqrt{d})$, including the clipped terminal gap ($d = O(\sqrt{N})$), summing to $O(N^{3/4})$.
- **Upper-half bound $G_{\mathrm{upper}}(N) = O(M^2 \log M) = O(\sqrt{N}\log N)$ (lines 276–282):** For moved $R = e_j$ with $t = j \bmod M$ and $t + h < M$, $[R - 2, R + h] \bmod 4M \subseteq [0, 2M - 1]$ (or $\ni 4M - 1$ if $M = 1$, still avoiding $[2M, 4M - 2]$), excluding pairs of two moved points. On $N/2 \le p < R \le N$, $R - p \ge (\sqrt{\pi}/2 - o(1))\sqrt{N} > K' + 2 = (3/4 + o(1))\sqrt{N}$, excluding pairs using an early point $\le K'$. Only $O(M\log M)$ exceptional $t$'s ($t + h \ge M$) survive across all moved points, each with charge $O(M)$, giving $O(M^2 \log M)$.
- **Full bound $G(N) = O_\varepsilon(M^{5/2+\varepsilon}) = O_\varepsilon(N^{5/8+\varepsilon})$ (lines 284–336):**
  - Discarding $j \le C_1 M$ (with $\alpha C_1^2 > 25$ and $2\alpha C_1 > 5$) costs $O(M^2)$ and ensures $R - 2 > 2K'$ and $R - p - 2 > N_{i-1} = O(\sqrt{M})$. Thus any remaining nonexceptional pass requires $e_{j-\ell} + b_k = R + v$ ($-2 \le v \le h$, $e_{j-\ell}$ moved, $b_k \le K'$ unmodified baseline, $k = O(M)$).
  - Reducing modulo $M$ gives $b_k \equiv \ell + v \pmod M$; expanding squares gives $\alpha(2j\ell - \ell^2) = b_k + O(M)$, forcing $\ell < 3M = O(M)$ (since $j - \ell \gg M$), $j = O(M^2/\ell)$, $O(M/\ell + 1) = O(M/\ell)$ candidate $j$'s per $(k, \ell)$, and charge $O(1 + \sqrt{M^2/\ell}) = O(M/\sqrt{\ell})$ each — total weight $O(M^2/\ell^{3/2})$ per $(k, \ell)$.
  - **Uniform congruence bin bound $O_\varepsilon(M^{1/2+\varepsilon})$ (lines 299–336):**
    - Dirichlet approximation + gcd reduction gives coprime $a, b$ with $1 \le b \le \lfloor\sqrt{M}\rfloor$, $|bM/\alpha - a| \le 1/\lfloor\sqrt{M}\rfloor$, and $a \asymp bM$.
    - Writing $b_k = Mn + w$ ($0 \le w < M$, $n = O(M)$) yields $u := bk^2 - an = bw/\alpha + O(\sqrt{M})$, trapping $u$ in an interval of $O(\sqrt{M})$ consecutive integers.
    - Modulo $p^e \parallel a$ with $d = \gcd(u, a)$: $p^e \mid u$ forces $p^{\lceil e/2\rceil} \mid k$ ($1$ class, step $\ge p^{e/2}$); odd valuation $r < e$ gives $0$ solutions; even valuation $2v < e$ gives at most $2$ classes mod $p^{e-v}$ for odd $p$ and at most $4$ classes mod $2^{e-v}$ for $p = 2$ (step $p^{e-v} = p^e/\sqrt{p^{2v}}$). CRT yields at most $4^{\omega(a)}$ progressions of step $\ge a/\sqrt{d}$, contributing $O(4^{\omega(a)}(1 + \sqrt{d}/b))$ solutions $k = O(M)$ per $u$, **valid identically at $u = 0$** (where $d = a$ and $\sqrt{a}/b \asymp \sqrt{M/b} \le \sqrt{M}$).
    - Summing over the $O(\sqrt{M})$ consecutive integers $u$ (see `Nit 2` for explicitly mentioning the $+1$ term) gives $\frac{1}{b}\sum_{d \mid a}\sqrt{d}(\sqrt{M}/d + 1) \ll \tau(a)(\sqrt{M}/b + \sqrt{a}/b) \ll \tau(a)\sqrt{M}$, and $4^{\omega(a)}\tau(a) \ll_\varepsilon a^{2\varepsilon/3} \ll_\varepsilon M^\varepsilon$ since $a \ll M^{3/2}$.
    - Multiplying by $\sum_{\ell=1}^{O(M)} O(M^2/\ell^{3/2}) = O(M^2)$ and $h + 3 = O(\log M)$ proves Eq. (6).
- **Modulus-selection variant (lines 338–351):** Verified exact. Equality $b_k = \ell + v$ is impossible since $R - e_{j-\ell} = b_k - v = \ell$ cannot occur when all moved gaps exceed $1$. Thus $|b_k - \ell - v| \in [1, O(U^2)]$ has $O_\varepsilon(U^\varepsilon)$ divisors $M \in [U, 2U]$, yielding average mixed cost $O_\varepsilon(i!\,U^{2+\varepsilon}) = o(N_i^{3/5})$ over multiples of $i!$ once $U$ is sufficiently large.

### 1(d). Sharp $\Theta(N^{3/4})$ Gated Obstruction & Local Continuation (§4, lines 353–513) — **PASS**

- **Construction, displacement, gaps, counting error, and balance (lines 369–456):**
  - Replacing $\{1, 3, 6\}$ by $\{1, 4, 6, 8\}$ ($H = 4$) or $\{2, 3, 7, 8\}$ ($H = 3$) shifts $S(n)$ by $+1$ relative to $S_b(n) = \lceil c\sqrt{n+1}\rceil - 2$ for all $n \ge 9$, centering the baseline error so that $b_{k-1} \le e'_k < b_{k+1}$ enforces $-2 < S(n) - c\sqrt{n} < 1 + c/6 < 2$ for every $n \ge 9$. Direct check on $1 \le n \le 8$ gives max errors $1.763953$ ($H=4$) and $1.908820$ ($H=3$), proving $|S(n) - c\sqrt{n}| \le 2$ everywhere.
  - Note on $H = 3$: $2 - \varphi$ has first 8 bits $\{2, 3, 8\}$ ($01100001_2$); inserting bit $7$ ($\{2, 3, 7, 8\}$) is deliberately required to preserve $|S(7) - c\sqrt{7}| \le 2$ while keeping $|x - z| \approx 0.00677 < 1/64$ (so $2|x - z| < 1/32 < 1/16$).
  - Progression blocks on $[17M^2, 35M^2/2)$ lie strictly below $N/2$ ($35^2 \alpha \approx 481.06 < 512$), have step $13M^2 < A < 14M^2$ ($4M \mid q \mid A$, $A/q \equiv 1 \pmod{L+1}$), and satisfy $0 \le b_{j+i} - x_i < 4M + 2 + 4L((L+1)q + 4L) = o(M^2) \ll b_{j+i} - b_{j+i-1} \approx 13.35M^2$, keeping $b_{j+i-1} < x_i \le b_{j+i}$ and all block-boundary gaps $\Theta(M^2)$.
  - Helper points $y = (i+1)A + i$ ($0 \le i \le L$, $i \notin E$, excluding $H=3, i=1$) are well-defined inductively because $L < K'$ and stage-$i$ edits occur strictly above $K'$ (while earlier stages $1, \dots, i-1$ are already fixed). Distinct products $kA$ ($1 \le k \le L+1$) differ by $\ge q \asymp M^2/L^3$, so helper spacing $q - L \gg M\sqrt{L}$ keeps all $O(L^3)$ helper neighborhoods disjoint. The replacement rule preserves $b_{k-1} \le y < b_{k+1}$ and global gaps $\Theta(\sqrt{p})$ in both forced-left ($2\sqrt{13\alpha} - 4 > 0.52$) and closer-neighbor cases.
  - Fixed-modulus equidistribution (via equal block lengths $4L$ cycling mod $m \mid M_i$, $O(L^3)$ helpers after $\gg M$ indices, and Weyl differencing on untouched blocks) and uniform relative balance modulo $M_i$ at $N_i$ ($O(L)$ block remainder + $O(L^3)$ helpers + $O_\varepsilon(M^{1/2+\varepsilon})$ initial baseline + $o(M)$ previous stages, all $o(M)$ against mean $\asymp M$) are both verified rigorous.
- **Passing gaps, isolated tests, local signed continuation, and energy (lines 457–495):**
  - For any block with $v \bmod M < M - L$ and target $R$ at offset $m \in [2L, 4L - 1]$:
    - $[R - M + 1, R + L] \bmod 4M \subseteq [1, 2M - 1]$, excluding two ordinary moved or progression points.
    - $A > 13M^2 > K' + M$ excludes any pair using an early point $\le K'$ (including all previous stages).
    - Two helpers sum to $O(LM^2) \ll b_{17M^2} \le R - M + 1$.
    - A helper $y = (i+1)A' + i$ paired with a moved/progression point $x$ must satisfy $R - x \le 14(L+1)M^2 + L + M - 1 < 2LA$, forcing $x = R - kA$ in the same block. As noted in `Minor 1`, $q > L + M - 1$ forces $kA = (i+1)A'$ and $u = i$, and $k \equiv i + 1 \pmod{L+1}$ together with $A'/A < 14/13 < 2$ forces $k = i + 1$ and $A' = A$ even for $k$ up to $4L - 1$.
  - Hence the sole old columns in $[R - M + 1, R + L]$ are $R + i$ ($0 \le i \le L$, $i \notin E$, not $H=3, i=1$) with multiplicity $2$ each, giving $r_{R-2} = r_{R-1} = 0$, $r_R = 2$, $B_R(N) \ge M - 2$, and exact formula $U_R(k) = H - 2\sum_{i=1}^k d_i 2^{-i} - 2^{1-k}$ for $1 \le k \le L$ (including $H = 3$ via $d_1 = 0$ and the deleted offset-$1$ helper).
  - Since $|x - z| < 1/64$, $H - 2x = \sqrt{\Delta} - 2(x - z)$ lies within $1/32$ of $\sqrt{\Delta}$, passing $1 < U_R(h) < 7$, $\lfloor U_R(h+3)\rfloor = 2$, and $|U_R(h+6) - \sqrt{\Delta}| < 1/16$.
  - Local signed continuation starting at $T^{\mathrm{loc}}_{R-3} = 0$: fresh pairs at $R + i$ ($1 \le i \le L$) are solely $(R, i)$ and $(i, R)$ (since $V - R \gg M^2 > L$), adding $2d_i$, so total $r_{R+i} = 2$ for all $1 \le i \le L$ except $r_{R+1} = 0$ when $H = 3$. Thus $T^{\mathrm{loc}}_{R-2} = T^{\mathrm{loc}}_{R-1} = 0$, $T^{\mathrm{loc}}_R = H - 2$, and $T^{\mathrm{loc}}_{R+i} = 2$ for every $1 \le i \le L$ ($H = 3$: $2(1) - 0 = 2$ at $i = 1$, then $2(2) - 2 = 2$).
  - Subtotal across $\lfloor M^2/(8L)\rfloor (1 - o(1))$ qualifying blocks with $2L$ targets each is $(1/4 - o(1))M^3 = (1/256 - o(1))N^{3/4}$ (Eq. (7)). On $[1, N/2]$, at most $2 \cdot O(M + L^3) \cdot S(N/2) = O(M^3) = o(N)$ pairs involve an early or helper point, leaving $X/2 - o(X)$ zero columns below $2M \pmod{4M}$ and proving $\mathcal{E}(N/2) \ge (2 - o(1))N/2$.
- **Scope & failure of global root consistency (lines 497–512):** Exact identity $2^{-m} T_m = -C + H\sum_{j\le m} d_j 2^{-j} - \sum_{s\le m} r_s 2^{-s} \to -C + Hx - x^2 \ne 0$ (modified supports disagree by bit 10 for $H = 4$ and bit 7 for $H = 3$; original `BA-285` starts $\{1, 3, 6\}$; the other conjugate exceeds $1$), forcing finitely many global zero carries.

---

## Checklist 2 · Independent Verifier Replay, Code & AST Audit

### 2(a). Pure-LF & Independent AST Audit — **PASS**

- **Line endings:** `scripts/phase62_w1_d2_quad_gate_astra.py` (`9,329` B, `0` CR, `263` LF) and `notes/phase62/w1-d2-quad-gate-astra.md` (`28,728` B, `0` CR, `589` LF) are both pure LF.
- **AST walk of `scripts/phase62_w1_d2_quad_gate_astra.py`:**
  - **Imports (lines 3–6):** strictly stdlib exact arithmetic/containers (`array.array`, `bisect.bisect_right`, `fractions.Fraction`, `math.isqrt`).
  - **Forbidden constructs:** `0` `ast.Assert`, `0` `ast.Div`, `0` `float`/`complex` constants, `0` `float`/`complex`/`eval`/`exec`/`compile`/`__import__`/`open`/`getattr`/`setattr`/`delattr` names, `0` `__float__`/`__complex__`/`__truediv__` attributes, `0` `ast.Try` blocks (no silent exception swallowing).
  - **Exponentiation safety:** All `25` `ast.Pow` nodes apply strictly nonnegative integer exponents to `int` or `Fraction`.
- **Algorithmic code inspection:** Verified exact `root_word` floor bracket, overflow-free 3-byte-packed convolution (`len(points) < 1 << 24`, cross-checked against direct ordered convolution at 132 indices), exact `old_score` fresh-pair subtraction (handles both $s - i < R$ with weight 2 and $s - i \ge R$ with weight 1), exact `near_root` squared inequality, exact Machin outward bracket `pi_eighth` ($t = 20$ even alternating partial sum), exact `plant` / `model` / `compressed` checks, and all 12 markdown links/anchors in the note resolving cleanly.

### 2(b). Dual-Mode Replay & SHA-256 Parity — **PASS**

| Environment | Command | Exit | Stderr | Stdout bytes | Stdout SHA-256 |
| :--- | :--- | ---: | ---: | ---: | :--- |
| Windows CPython 3.13.13 | `python -I -B scripts/phase62_w1_d2_quad_gate_astra.py` | `0` | `0 B` | `1,265` (CRLF) / `1,247` (LF) | `774455574ec189c4ccce214296593984af4a3265e610eb2708aee79bc606aec6` (raw) / `7cea6c709ef4210a355b378883be1d56534612579d1a8a1d357e03f04b720732` (LF) |
| Windows CPython 3.13.13 | `python -I -B -O scripts/phase62_w1_d2_quad_gate_astra.py` | `0` | `0 B` | `1,265` (CRLF) / `1,247` (LF) | Byte-identical to `-I -B` |
| Hail Linux CPython 3.14.4 (`memfd_create`) | `python3 -I -B /proc/self/fd/<fd>` | `0` | `0 B` | `1,247` (LF) | `7cea6c709ef4210a355b378883be1d56534612579d1a8a1d357e03f04b720732` |
| Hail Linux CPython 3.14.4 (`memfd_create`) | `python3 -I -B -O /proc/self/fd/<fd>` | `0` | `0 B` | `1,247` (LF) | Byte-identical to `-I -B` |

- **Source SHA-256:** `87c6e7ff2ce6806cb47b3afed8f686fec0200818c23f1cf7cd53d97b382bdd51` — exact parity with line 583.
- **Windows / Hail stdout & empty stderr SHA-256:** Exact parity with lines 584–586.
- **Numerical table parity:** Every number in lines 521, 528–560 (both slacks, both zero sets, all 8 literal-root rows, all 5 one-stage control rows, `38` passes / `690` subtotal, and compressed `L = 91` lower bound `332306998913285739641912166163938600`) matches stdout verbatim.

---

## Checklist 3 · Evidence-Label Discipline — **PASS**

- `Paper proof`, `Kernel-verified input`, `Lean-supported paper proof, conditional application`, `External input`, `Conditional`, `Finite certificate`, and `Open` are strictly separated throughout.
- Lines 32–37 explicitly retain $G(N) = o(N^{3/5})$ and the Ridout-free opposite-orientation overshoot as `Open`.
- Lines 540–541 explicitly scope the root tables as finite measurements that do not refute the eventual envelope; lines 559–561 explicitly scope the $M = 2^{40}$ compressed check as arithmetic evaluation of §4's proved estimates without enumerating that support.
- Lines 588–589 state *"Cross-model review is not independent human peer review. No benchmark status changes."* Zero overclaiming.

---

## Classified Findings

### Critical
*None.*

### Major
*None.*

### Minor

1. **Minor 1 (`notes/phase62/w1-d2-quad-gate-astra.md`, lines 404–406 & 465–468 — compressed uniqueness step in helper pairing for $k$ up to $4L - 1$):**
   Line 404 establishes separation of the products $kA$ only for $1 \le k \le L + 1$, whereas in line 465–467 a participating helper $y = (i+1)A' + i$ ($0 \le i \le L$) pairs with $x = R - kA$ where $k$ a priori ranges up to $4L - 1$. The claimed conclusion $A' = A$ and $k = i + 1$ holds rigorously, but relies on two unstated steps: (i) $|i - u| \le L + M - 1 < q$ (stronger than $q > L$, satisfied since $q \asymp M^2/L^3 \gg M$ and checked in `compressed()` line 239) forces $kA = (i+1)A'$ and $u = i$; and (ii) reducing $k(A/q) = (i+1)(A'/q)$ modulo $L + 1$ gives $k \equiv i + 1 \pmod{L+1}$, so $k \ne i + 1$ with $1 \le i + 1 \le L + 1$ would force $k \ge 2(i+1)$ and hence $A'/A = k/(i+1) \ge 2$, contradicting $13M^2 < A, A' < 14M^2$ ($14/13 < 2$). Making this two-line deduction explicit is a recommended non-blocking polish.
2. **Minor 2 (`scripts/phase62_w1_d2_quad_gate_astra.py`, lines 14–22 & `notes/phase62/w1-d2-quad-gate-astra.md`, lines 577–579 — no embedded AST self-audit & minor unverified arithmetic check):**
   Unlike the Phase 61 checkers, the script does not embed an in-script AST audit (line 577 accurately refers to an external AST check, which our independent AST walk confirmed clean). In addition, `margins()` verifies the Abel cost, column cap, macroscopic energy, and both fourth-power slacks, but does not include the elementary long-interval split check `Q(1, 30) + Q(8, 5)*Q(1, 100) < Q(1, 20)` ($37/750 < 1/20$, independently verified). Also, while `model(16, H)` checks all planted gates/bands and honestly caps the local recurrence at `min(L, M-1) = 15` (the protected residue range at $M = 16$), checking $|S(m) - c\sqrt{m}| \le 2$ inside `model(16, H)` (independently verified: max errors $1.763953$ and $1.908820$) is optional hardening.

### Nit

1. **Nit 1 (`notes/phase62/w1-d2-quad-gate-astra.md`, lines 182–185 — explicit $i \ge \varepsilon^2 X / c^2$ lower bound):**
   Noting explicitly that $S(i) \le c\sqrt{i} - \varepsilon\sqrt{X}$ together with $S(i) \ge 0$ forces $i \ge \varepsilon^2 X / c^2 > \varepsilon^2 X / (4c^2)$ immediately justifies why the last $\varepsilon^2 X / (4c^2)$ of the interval lies inside $[0, i]$ and yields $\sqrt{i} - \sqrt{v} \le \sqrt{i - v} \le \varepsilon\sqrt{X}/(2c)$.
2. **Nit 2 (`notes/phase62/w1-d2-quad-gate-astra.md`, lines 320–328 — explicit $+1$ term in the $u$-sum):**
   Line 321 bounds the solutions per $u$ by $O(4^{\omega(a)}(1 + \sqrt{d}/b))$, while line 325 sums only $\sqrt{\gcd(u,a)}/b$; adding half a clause noting that the constant $1$ summed over $O(\sqrt{M})$ values of $u$ gives $O(4^{\omega(a)}\sqrt{M}) = O_\varepsilon(M^{1/2+\varepsilon})$ completes the sum accounting explicitly.
3. **Nit 3 (`notes/phase62/w1-d2-quad-gate-astra.md`, lines 381–382 & 488 — parity of $M_1$ in block count):**
   For odd $M_1$, $[17M^2, 35M^2/2)$ has $(M^2 + 1)/2$ integers and $\lfloor (M^2 + 1)/(8L) \rfloor \ge \lfloor M^2/(8L) \rfloor$ full blocks (exact equality $\lfloor M^2/(8L) \rfloor$ holds for every $i \ge 2$ since $M_{i+1} = (i+1)(4M_i)^8$ is always even). Immaterial to all asymptotic bounds.

---

## Final Verdict

**`Accept`.** Zero mathematical errors, zero critical or major findings, exact cross-platform dual-mode replay and SHA-256 parity on both Windows and Hail, clean AST audit, and rigorous evidence-label discipline.

*Cross-provider AI review is not independent human peer review.*
