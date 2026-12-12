# Phase 61 W1-C Skeptical Review (`R1-C-PiMachin-Neon`)

- **Reviewer:** `R1-C-PiMachin-Neon` (Gemini 4 Neon, `xhigh`, cross-provider skeptical review)
- **Audited files (read-only):**
  - `notes/phase61/w1-c-pi-machin-sol.md` (`26,800` bytes, pure LF, SHA-256 `0c86231576941bc104cf7da1c23a01cc91ba622d99560730701b0292b17b32f2`)
  - `scripts/phase61_w1_c_pi_sol.py` (`13,170` bytes, pure LF, SHA-256 `beff2678b828c3370eb6b7e701b8ab243c554f0ec318f0e5a1fd961034d526e4`)
- **Repository base verified:** `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` (`HEAD` matches line 3 of the note)
- **Verdict:** **`Accept with minor fixes`** (`0 Critical`, `0 Major`, `2 Minor`, `3 Nit`)

Cross-provider AI review is not independent human peer review.

---

## Executive Summary

All core mathematical arguments, inequalities, edge cases, sparse-control constructions, and finite exact replays in `notes/phase61/w1-c-pi-machin-sol.md` and `scripts/phase61_w1_c_pi_sol.py` check out cleanly under independent verification:

1. **Yu `2612.11441` Theorem 1.1 on signed BBP repetitions and raw rationals (§§2–3):** Verified verbatim against Yu's Theorem 1.1 (unreduced pairs and overlapping $P, D$ permitted). Both the growing-lag bound $(L - h)_+ / (i + h) \to 0$ with unrestricted odd $B^h - 1$ (plus LTE $O_D(\log(2h))$ odd-factor control) and the fixed-lag / $h = o(i)$ subexponential fixed-prime numerator bound $\log s_P(|r_{i+h} - r_i|) = o(i)$ (and $\log s_P(r_i) = o(i)$) are airtight. The two-band prime product giving $e'_n \ge \exp((3+o(1))n)$ with $3 > \log 16$ rigorously rules out raw-BBP Yu tension even if the full numerator is counted in $s_P$.
2. **`BA-278` two-sided-Ridout sparse control with factor-16 grid and unadjusted Machin separation (§3, §5):** The self-contained Borel–Cantelli proof in §5 is watertight in every step (including the uniform upper bound on $M$ across both branches of $m = \max(\lfloor \varepsilon n/8 \rfloor, j_0)$, cross-determinant divisibility by $H = p_* q_*$ for unreduced/overlapping pairs, and carry-free choice-vector separation $\ge b^{-M}$). The factor-16 grid $(16/G_a)\mathbb{Z}$ preserves exact $E_n$, protected slotwise prime residues ($p > 3n$), exact raw Machin–BBP residue mod 16 at every row, exponential convergence to $y_8$, eventual signed pairs $(0,0), (0,1), (8,-8)$, and $D_N \to 1$ in bases 2 and 16, while failing unadjusted Machin tail clearance via (4) because $B^n(\pi - y_8) \asymp +16^n \gg \beta_n$.
3. **Weighted signed-increment identity and crossing endpoints (§4):** Identities (5)–(8), the crossing exclusion bound, the reverse order inequality, and modular clearance (9) are algebraically exact across all boundary, single-edge ($t = s + 1$), zero-phase ($z_j = 0$), sign-reversal, and crossing-endpoint cases.
4. **Script replay and AST audit (§6):** Independently replayed in both `-I -B` and `-I -B -O` modes on both Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 (via anonymous memory file). Exit 0, empty stderr, byte-identical stdout across modes, exact Hail Linux SHA-256 and byte-length parity (`379` bytes, `abbab5dd0a1973713830dd2c3efbaffa17c6d0cf886fef160ef4115c2a1cead3`), and clean independent AST audit (`0` float/complex, `0` `ast.Div`, `0` `ast.Assert`, `0` negative exponents, only exact stdlib imports).
5. **Evidence-label discipline:** `OB-07`, $D^-(\pi; 2) < 1$, and $D^-(\pi; 16) < 1$ remain strictly `Open`; Yu `2612.11441` is explicitly flagged as unrefereed `External input`; finite measurements are confined to `Finite certificate`.

Two minor precision/labeling points (plus three non-blocking nits) should be tightened before Phase 61 integration.

---

## Findings

### Critical
None.

### Major
None.

### Minor

1. **[Minor 1 — §2, line 50] Omission of large odd reduction $G = \gcd(p, B^h - 1)$ as a third linear-improvement lever for $h \asymp i$.**
   - **Location:** `notes/phase61/w1-c-pi-machin-sol.md`, §2 ("Growing lag"), line 50:
     *"An additional linear improvement for $h \asymp i$ would require new control of the fixed-prime part of $p$, the actual residual in (1), or both."*
   - **Analysis:** In the unreduced display (2), only $U = s_P(|p|) s_{D_o}(M)$ and the trivial bound $|M a_t - T_t| < 2M$ appear, so the sentence is literally true *within (2) without reduction*. However, line 47 immediately above explicitly shows that reducing by $G = \gcd(p, Q)$ improves Yu's lower bound by $G^{2+\varepsilon} / [s_P(G) s_D(G)]$, and the Wave II handoff (line 153) specifically asks to report $G$. If $p = r_{i+h} - r_i$ and $M = B^h - 1$ share an exponentially large odd divisor $G$ supported outside $P \cup D$ (for example, whenever the repeating block has a shorter primitive period dividing $h$), then reducing by $G$ lowers the upper bound on $L$ by $(2+\varepsilon)\log_B G$ even when $s_P(|p|) = 1$ and $|M a_t - T_t| \asymp M$.
   - **Suggested fix:** Either scope the sentence explicitly to *"within the unreduced display (2)"*, or list large odd reduction $G = \gcd(p, M)$ alongside $s_P(|p|)$ and the residual in (1).

2. **[Minor 2 — §3, lines 64–73] Paragraph-level evidence label `**Paper proof.**` covers a Yu-dependent inequality.**
   - **Location:** `notes/phase61/w1-c-pi-machin-sol.md`, §3, lines 64–73.
   - **Analysis:** The paragraph begins with `**Paper proof.**` and proves the elementary Machin error bounds ($0 < B^n(\pi - T_n) < \sigma_n$, $\pi - T_n \asymp B^{-n}(n+1)^{-4}$), $V_n$ odd, $v_2(b_n) = 2$, and the valuation upper bounds on $V_n$. However, lines 69–73 deduce $s_P(|b_n|) s_D(V_n) \ll V_n^{2+\varepsilon} B^{-n} (n+1)^{-4}$ from Yu's Theorem 1.1. Although line 69 explicitly attributes that step ("Yu gives the joint necessary budget") and line 155 flags Yu as unrefereed `External input`, tagging that deduction (or splitting the final three sentences under `**Paper proof using External input.**`, matching line 58) will keep paragraph-level evidence labels strictly uniform. Likewise, classical PNT is used in §3 line 56 (unlabeled paragraph before line 58) and §3 line 86 (inside the BA-278 grid bound).
   - **Suggested fix:** Label the Yu-dependent Machin budget in lines 69–73 explicitly as `**Paper proof using External input.**` so no unrefereed external theorem sits inside an unadorned `**Paper proof.**` block.

### Nit

1. **[Nit 1 — §3 line 86 vs §5 line 124 and Phase 58] Symbol collision on $G_a$ / $G(N)$.**
   - In §3 line 86, $G_a$ denotes the odd packet prime product $\prod_{\lfloor 3a/2 \rfloor < p \le 3a} p$ ("the odd Phase 60 packet grid"), whereas Phase 58 eq. (7) called that product $M_a$ and reserved $G_a$ in eq. (9) for the $\{3, 5, 7\}$-augmented grid, and §5 line 124 uses $G(N) \to \infty$ for the BA-278 growth function. (Both prime products have $\log = (3/2 + o(1))a$ and divide $E_{a-1}$, so the mathematics is unaffected.) Writing the explicit product $\prod_{\lfloor 3a/2 \rfloor < p \le 3a} p$ (or using $M_a$) in §3 removes the symbol overload.

2. **[Nit 2 — `scripts/phase61_w1_c_pi_sol.py`, `control_rows()`] Explicit control phase-sign check across `[lo, hi]`.**
   - `literal_rows()` (lines 153–156) explicitly checks `sign(scale*low - center) == sign(scale*high - center) != 0` across `[low, high]` for all $h \in [-7, 7]$, whereas `control_rows()` (line 230) checks `nearest` and `floor` constancy across `[lo, hi]` without explicitly asserting phase-sign constancy across `[lo, hi]`. Our independent verification confirmed that all control phase signs are indeed constant and nonzero across `[lo, hi]` for $24 \le n \le 192$ and $h \in [-7, 7]$ (since `lo` has denominator dividing $16^{768}$, leaving clearance $\ge \frac{1}{15 \cdot 16^{768-n}} \gg 16^{n-1023}$), and the note's prose in §6 is careful not to overclaim. Adding the same 3-line sign check to `control_rows()` would make the literal and control interval certificates symmetric.

3. **[Nit 3 — §5 line 132 & §6 line 155] Two minor phrasing clarifiers.**
   - In §5 line 132, *"which then omits the prescribed one entirely"* refers to fractional digits (since the integer part is fixed at $3$, which uses digit $3$ in base $4$ and digits $1, 0$ in base $3$); writing *"in its fractional expansion"* is completely airtight.
   - In §6 line 155 (`**Open.**`), restating the explicit benchmark/target tags (`OB-07`, $D^-(\pi; 2) < 1$, $D^-(\pi; 16) < 1$, already connected in lines 3, 7, 21) would make the closing status line self-contained.

---

## Detailed Checklist Verification

### Checklist 1: Yu `2612.11441` Theorem 1.1 on signed BBP repetitions and fixed-lag prime parts

- **External theorem statement verified:** Yu's `arXiv:2612.11441` Theorem 1.1 states that for fixed finite prime sets $P, D$ and fixed $\varepsilon > 0$, $|\pi - p/q| > s_P(|p|) s_D(q) q^{-2-\varepsilon}$ for all sufficiently large $q$ and all nonzero integers $p$, explicitly permitting unreduced fractions and overlapping $P, D$. (Consistency check: scaling $(p, q) \mapsto (Gp, Gq)$ multiplies the RHS by $s_P(G) s_D(G) / G^{2+\varepsilon} \le G^{-\varepsilon} \le 1$, so unreduced/overlapping presentations weaken the lower bound rather than contradicting it.)
- **Residual identity (1) verified:** For $i \ge 0$, $h \ge 1$, $L \ge 0$, $t = i + h + L$ with $d_{i+j} = d_{i+h+j}$ ($1 \le j \le L$), the periodic signed continuation from $r_i / B^i$ sums to $p/Q$ with $M = B^h - 1$, $Q = B^i M$, and
  $$p = M r_i + \sum_{u=1}^h d_{i+u} B^{h-u} = M r_i + (r_{i+h} - B^h r_i) = r_{i+h} - r_i.$$
  Truncating the periodic expansion at $t$ yields $r_t / B^t$, and the remaining tail is $T_t / (B^t M)$ where $T_t$ is the word rotated by $(t - i) \bmod h$. Subtracting from $\pi = (r_t + a_t)/B^t$ and multiplying by $Q = B^i M$ gives $Q\pi - p = B^{i-t}(M a_t - T_t)$ identically, including at $L = 0$. Since $|a_t| < 1/2 + \beta_t \le 1/2 + 1/256$ (for $t \ge 1$) and $|T_t|/M \le 8/15$, $|\pi - p/Q| < (1/2 + 1/256 + 8/15) B^{-t} < 2 B^{-t}$. Because $t \ge 1$, $p/Q > \pi - 2/16 > 3 > 0$, so $p > 0$ unconditionally for all $i \ge 0, h \ge 1, L \ge 0$.
- **Approximation budget (2) verified:** With $D = \{2\} \cup D_o$ ($D_o$ odd), $s_D(Q) = B^i s_{D_o}(M)$ exactly because $M = 16^h - 1$ is odd. Putting $U = s_P(|p|) s_{D_o}(M)$, Yu's bound $|Q\pi - p| > B^i U Q^{-1-\varepsilon}$ with (1) gives $|M a_t - T_t| > U Q^{-\varepsilon} B^{h+L} / M$. Combining $B^i U Q^{-2-\varepsilon} < 2 B^{-(i+h+L)}$ with $Q = B^i M < B^{i+h}$ yields
  $$B^L < \frac{2 M^2 Q^\varepsilon}{B^h U} < \frac{2 B^h B^{\varepsilon(i+h)}}{U} = \frac{2 B^{\varepsilon i + (1+\varepsilon)h}}{U},$$
  giving $L < \varepsilon i + (1+\varepsilon)h - \log_B U + \log_B 2$ exactly. Under reduction by $G = \gcd(p, Q)$, complete multiplicativity of $s_S$ yields the exact improvement factor $G^{2+\varepsilon}/[s_P(G)s_D(G)]$, and bounded reduced denominators cannot persist as $t \to \infty$ by irrationality of $\pi$.
- **Fixed-lag subexponential fixed-prime part verified:** Taking $D = \{2\}$ ($D_o = \emptyset$) and $L = 0$, $Q = B^i(B^h - 1) \ge 15 B^i$ exceeds $Q_0(P, \{2\}, \varepsilon)$ for all $i \ge i_0(P, \varepsilon)$ uniformly in $h \ge 1$. Equation (2) gives $0 \le (\log_B s_P(|r_{i+h} - r_i|))/i < \varepsilon + (1+\varepsilon)(h/i) + (\log_B 2)/i$, proving $\log s_P(|r_{i+h} - r_i|) = o(i)$ for fixed $h, P$ and uniformly along $h = o(i)$. The direct approximation $r_i / B^i$ satisfies $s_P(r_i) B^{-(1+\varepsilon)i} < |\pi - r_i/B^i| < B^{-i}$, giving $\log s_P(r_i) = o(i)$. Constant-symbol specialization ($h = 1$, $p = 15 r_i + a$, so $\ell \nmid a \implies \ell \nmid p$ for $\ell \in \{3, 5\}$) and $16^k \mid p \iff r_{i+h} \equiv r_i \pmod{16^k}$ are exact.
- **Growing-lag bound verified:** With $D = \{2\}$ and unrestricted odd $M = B^h - 1$, $Q \ge (15/16) B^{i+h}$ exceeds Yu's threshold for all $i + h \ge N_0(\varepsilon)$, giving $(L - h)_+ / (i + h) < \varepsilon + (\log_B 2)/(i+h)$. Finitely many pairs with $i + h < N_0(\varepsilon)$ have bounded $L$ by irrationality of $\pi$, so $(L - h)_+ / (i+h) \to 0$ along all matches. For every odd prime $\ell$, $\ell \nmid B = 16$, so LTE yields $v_\ell(B^h - 1) = v_\ell(B^a - 1) + v_\ell(h/a)$ when $a = \operatorname{ord}_\ell(B) \mid h$ and $0$ otherwise, giving $\log_B s_{D_o}(M) = O_D(\log(2h))$.
- **Raw BBP odd cofactor and Yu comparison (§3, lines 54–62) verified:** Combining the even-denominator BBP terms gives $c_j = \frac{4}{8j+1} - \frac{1}{8j+5} - \frac{3j+2}{(2j+1)(4j+3)}$ with $\gcd(2j+1, 4j+3) = 1$, so by the ultrametric inequality $\operatorname{den}(c_j) \mid \operatorname{lcm}(1, 3, \dots, 8n+5)$ for all $j \le n$, hence $E_n$ is odd, $e'_n \mid E_n$ is odd, and $s_{D \setminus \{2\}}(e'_n) \le (8n+5)^{|D|}$. For $n \ge 3$ ($3(3n+1) > 8n+5$), every prime in Band 1 $(3n, 4n]$ appears uniquely across rows $0, \dots, n$ ($p$ if $p \equiv 1 \pmod 4$, $2p = 8j+6$ if $p \equiv 3 \pmod 4$); for all $n \ge 1$, every $p \equiv 1 \pmod 4$ in Band 2 $(4n+3, 8n]$ appears uniquely. (At $n = 2$, $p = 7$ appears in both $j = 1$ and $j = 2$ without cancelling mod $7$, so the script's check for $n \ge 1$ still passes.) PNT + PNT mod 4 give $\log e'_n \ge (3 + o(1)) n$. With reduced denominator $q = 2^v e'_n$ ($0 \le v \le 4n$) and $|p| < 4q$, Yu's RHS is $\le 4(8n+5)^{|D|}(e'_n)^{-1-\varepsilon}$ (whether $2 \in D$ or $2 \notin D$), exponentially below $B^{-n} \tau_n \asymp 16^{-n}(n+1)^{-2}$ because $3 > \log 16 \approx 2.7726$.

### Checklist 2: `BA-278` two-sided-Ridout sparse control, factor-16 grid, and unadjusted Machin separation

- **Section 5 Borel–Cantelli proof verified:**
  - Fix $b \ge 3$, distinct digits $a, d$, integer part $3$ (so $3 < x < 4$), shell $[2^j, 2^{j+1})$ partitioned into $k_j$ nearly equal cells ($k_j \to \infty$, $k_j \le j$), one uniform independent digit $d$ in each cell's middle half.
  - For $b^n \le q < b^{n+1}$, any bad pair ($p \ne 0$) has $|x - p/q| \le s_P(|p|) s_D(q) q^{-2-\varepsilon} \le |p/q| q^{-\varepsilon}$, ruling out $p < 0$ for $q \ge 2$ and forcing $0 < p \le 8q$ once $q^{-\varepsilon} \le 1/2$.
  - Grouping by $(p_*, q_*) = (s_P(|p|), s_D(q))$ yields $O_{P, D}((n+1)^{|P|+|D|})$ groups. Writing $p_i = p_* \tilde{p}_i$ and $q_i = q_* \tilde{q}_i$, any two distinct rational values $p_1/q_1 \ne p_2/q_2$ in the group have $p_1 q_2 - p_2 q_1 = p_* q_* (\tilde{p}_1 \tilde{q}_2 - \tilde{p}_2 \tilde{q}_1) \ne 0$, hence $|p_1/q_1 - p_2/q_2| > H b^{-2n-2} = r$ (where $H = p_* q_*$), even for unreduced pairs and overlapping $P, D$. Bad-interval radius is $\le \delta = H b^{-(2+\varepsilon)n} = r b^{2 - \varepsilon n}$.
  - With $j_0 = \min\{j \ge 0 : b^{-j} \le r/4\}$, $m = \max(\lfloor \varepsilon n/8 \rfloor, j_0)$, $M = m + \lfloor \varepsilon n/4 \rfloor$: since $1 \le H < 8 b^{2n+2}$, we have $-\log_b r \in (-\log_b 8, 2n+2]$. Checking both cases of $m$:
    - If $m = \lfloor \varepsilon n/8 \rfloor$, then $M \le 3\varepsilon n/8 \le -\log_b r + 3\varepsilon n/8 + \log_b 8$.
    - If $m = j_0$, then $j_0 \le \max(0, -\log_b r + \log_b 4 + 1) \le -\log_b r + \log_b 8 + 1$, so $M \le -\log_b r + \varepsilon n/4 + \log_b 8 + 1 \le -\log_b r + 3\varepsilon n/8 + \log_b 8 + 1$.
    Hence $2\delta / b^{-M} \le 2 b^{3 + \log_b 8 - (5/8)\varepsilon n} \to 0$ uniformly in $H$, giving $2\delta < b^{-M}$ eventually. Moreover $b^{-m} \le b^{-j_0} \le r/4$ in both cases.
  - Because $(m, M] \subset [\lfloor \varepsilon n/8 \rfloor, 3n]$ has length $\lfloor \varepsilon n/4 \rfloor$, it meets $O_\varepsilon(1)$ dyadic shells, at least one with intersection $\gg_\varepsilon n$; since $j \ge \log_2(\varepsilon n/20) \to \infty$, max cell length is $o_\varepsilon(n)$, choice-set size is $\ge \lfloor \varepsilon n / (40 \log_2(3n)) \rfloor \ge \sqrt{n}$, and the complete-cell count $k(n, H) \to \infty$ uniformly in $H$.
  - Conditioning on external cells, possible values vary by $< |d - a| b^{-m}/(b - 1) \le b^{-m} \le r/4$. Distinct choice vectors $\mathbf{t} \ne \mathbf{t}'$ satisfy $x(\mathbf{t}) - x(\mathbf{t}') = (d - a) b^{-M} \sum_i (b^{M - t_i} - b^{M - t'_i})$, where the integer sum is nonzero by uniqueness of $\{0, 1\}$-digit integers in base $b \ge 2$, giving exact separation $\ge |d - a| b^{-M} \ge b^{-M}$ with zero carry ambiguity. Enlarging the conditional range by $\delta$ on both ends gives length $\le r/4 + 2\delta < r$, admitting at most one rational center in the group, whose $2\delta$-interval admits at most one choice vector. Bad probability per group is $\le n^{-k(n, H)/2}$; summing over polynomially many groups and $n$ converges. Borel–Cantelli, countable intersection over finite $(P, D)$ and $\varepsilon \in (0, 1) \cap \mathbb{Q}$, non-atomicity (since $a \ne d$ makes the infinite-sequence map injective), and restriction to any positive-probability finite cylinder all hold rigorously.
- **Discrepancy $D_N \to 1$ verified:** Spike count through $N + K$ ($K = \lceil \log_b N \rceil$) is $O((\log N)^2)$, leaving all but $O((\log N)^3)$ shifts in $0 \le n < N$ with next $K$ digits equal to $a$, whose phases lie in a single arc of length $b^{-K} \le 1/N$; thus $1 - D_N(x; b) = O((\log N)^3 / N) \to 0$. For $y_8$ ($b = 16, a = 0, d = 8$), binary spikes occur only at $4t - 3$, giving $D_N(y_8; 2) \to 1$ and $D_N(y_8; 16) \to 1$ simultaneously alongside $\mu(y_8) = 2$ and all Yu v3 smooth bounds.
- **Factor-16 grid preservation & unadjusted Machin separation (§3, lines 64–87) verified:**
  - Unadjusted Machin rational $T_n = b_n / V_n$: even $K_5(n) \ge 4$ and odd $K_{239}(n) \ge 1$ make both alternating-series errors in $\pi - T_n$ positive, giving $0 < B^n(\pi - T_n) < \frac{16/9 + 4/3}{2^{14}(n+1)^3} < \frac{1}{512(n+1)^3} = \sigma_n$ and $\pi - T_n \asymp B^{-n}(n+1)^{-4}$; $V_n$ is odd, $v_2(b_n) = 2$ (odd number of $\equiv 1 \pmod 2$ terms in $S_{K_{239}}(1/239)$ multiplied by $-4$, vs $16 S_{K_5}(1/5)$).
  - For $J_n^* = F_n(B^n T_n - H_n)$ ($F_n = \operatorname{lcm}(V_n, E_n)$): $J_n^* \equiv -(F_n/E_n)A_n \pmod{16}$ for $n \ge 1$; $0 < J_n^*/F_n = \tau_n - B^n(\pi - T_n) < \beta_n$ for all $n \ge 0$ (using $\tau_n > 1/[512(n+1)^2]$ and strict inequality in $\sigma_0$); $120n^2 + 151n + 47 \equiv n + 1 \pmod 2$ makes $J_n^*$ odd at all even $n \ge 2$; since $2K_5(n) - 1 \sim (\log 16 / \log 5) n \approx 1.723 n < 3n$ (independently checked: $J_n < 3n$ for every $n \ge 10$), all primes in both bands survive in the reduced denominator of $J_n^*/F_n$ once $3n > 239$ ($n \ge 80$, and for $n \ge 32, p \notin \{5, 239\}$ in the replay).
  - On the factor-16 grid $(16/G_a)\mathbb{Z}$, each entry lift $V_a = 16 k / G_a$ satisfies $G_a \mid E_{a-1}$, leaving $\operatorname{lcm}_{j \le n} \operatorname{den}(c'_j) = E_n$ unchanged by primewise ultrametric comparison, leaving all corrections $p$-integral for $p > 3n$, making $F_n V_n$ a multiple of $16$ at every row $n \ge a_0$ (preserving the exact raw residue $F_n(B^n T_n - H'_n) \equiv J_n^* \pmod{16}$ at every row), and incurring propagated error $\le \frac{8 \cdot 16^{n-a}}{G_a} = O(\exp(-cn))$ ($c < 1 - \frac{4}{3}\log 2 \approx 0.0758$), so eventual pairs $(0,0), (0,1), (8,-8)$ persist (the three transient deviations at edges 79–81 in the finite replay stem solely from the small-$a = 54$ prime-density dip where $\frac{8 \cdot 16^{26}}{G_{54}} \approx 14.8$, after which $a = 81, 121, 181$ drop to $9.0 \times 10^{-5}, 0.144, 0.079$).
  - Equation (4) $B^n T_n - H'_n = B^n(\pi - y_8) + \tau_n - B^n(\pi - T_n) + O(\exp(-cn))$ has leading term $B^n(\pi - y_8) > 16^n / 8 \gg \beta_n$, rigorously separating $H'_n$ from literal $\pi$ on absolute tail clearance at all sufficiently large rows (and all 169 tested rows 24–192).

### Checklist 3: Weighted signed-increment identity and crossing endpoints

- **Identity (5) verified:** From $g_n - h = B z_{n-1} - z_n$ ($z_j = e_j - h/15$, $w_j = \operatorname{sgn}(z_j)$ with $\operatorname{sgn}(0) = 0$),
  $$w_{n-1}(g_n - h) = 16|z_{n-1}| - w_{n-1} z_n = 15|z_{n-1}| + (|z_{n-1}| - |z_n|) + (|z_n| - w_{n-1} z_n).$$
  Summing over $s < n \le t$ gives (5) identically for all $s < t$, including single-edge $t = s + 1$ and arbitrary ties $z_j = 0$ (where $w_{n-1} z_{n-1} = 0 = |z_{n-1}|$, and $|z_n| - w_{n-1} z_n$ equals $0$ on same sign, $2|z_n|$ on sign reversal, and $|z_n|$ on $z_{n-1} = 0$).
- **Crossing-endpoint identity (6) verified:** Substituting $d_n - g_n = B \chi_{n-1} - \chi_n$ and re-indexing gives
  $$C_w = \sum_{n=s+1}^t w_{n-1}(d_n - g_n) = B w_s \chi_s - w_{t-1} \chi_t + \sum_{j=s+1}^{t-1} (B w_j - w_{j-1}) \chi_j$$
  identically for all $s < t$, including single-edge $t = s + 1$ (empty interior sum, $B w_s \chi_s - w_s \chi_{s+1}$). With $|w_j| \le 1$ and $\chi_j \in \{0, 1\}$, $|C_w| \le 17 \sum_{j=s+1}^{t-1} \chi_j + 16 \chi_s + \chi_t$ is exact and sharp: at any crossing $j$, $e_j \in [-1/2, -31/64) < -7/15$, so $w_j = -1$ for all $h \in [-7, 7]$, and at $h = 0$ on a sparse crossing pair $(w_{j-1} = +1, w_j = -1)$ the interior charge is $16(-1) - (+1) = -17$, reflecting exact sign reversal from $g_{j+1} = -8$ to $d_{j+1} = +8$. Independently tested across 500 randomized synthetic boundary/tie/$z_j = 0$/double-crossing cases: all pass.
- **Bounds (7), reverse inequality, (8), and (9) verified:** Upper-bounding $\sum_{n=s+1}^t w_{n-1}(d_n - h) \le (8+|h|)A_h(s, t)$ yields (7). From $B|z_j| \le |g_{j+1} - h| + |z_{j+1}|$, summing gives $15 \sum_{j=s}^{t-1} |z_j| + |z_s| \le \sum_{n=s+1}^t |g_n - h| + |z_t|$, verifying the reverse bound and the binary/hexadecimal equivalences (uniformly across $h$ because $|C_w| = o(N)$). Using $\lfloor B^n \pi \rfloor = m_n - k_n$ ($k_n = \mathbf{1}_{e_n < 0}$, valid even at $e_n = -1/2$) gives (8) and $u_{j+1} = 8$ (base-4 pair $(2, 0)$) on crossing successors. Strict tail inequalities $0 < \tau_n < \beta_n$ and $0 < B^n(\pi - T_n) < \sigma_n$ validate right-endpoint equality in (9).

### Checklist 4: Exact script replay, SHA-256 parity, and independent AST audit

| Check | Expected (Note §6) | Windows CPython 3.13.13 | Hail Linux CPython 3.14.4 (`memfd`) | Status |
| :--- | :--- | :--- | :--- | :--- |
| Source bytes & LF | `13,170` bytes | `13,170` bytes (`0` CRLF) | `13,170` bytes | Match |
| Source SHA-256 | `beff2678b828c3370eb6b7e701b8ab243c554f0ec318f0e5a1fd961034d526e4` | Exact match (unchanged before/after) | Exact match | Match |
| Exit code (`-I -B` / `-I -B -O`) | `0` / `0` | `0` (`3.540s`) / `0` (`3.379s`) | `0` (`2.323s`) / `0` (`2.363s`) | Match |
| Stderr bytes & SHA-256 | `0` bytes / `e3b0c442...855` | `0` bytes / `e3b0c442...855` (both modes) | `0` bytes / `e3b0c442...855` (both modes) | Match |
| Stdout mode parity | Byte-identical | Byte-identical (`386` B CRLF; `379` B LF-norm) | Byte-identical (`379` B LF) | Match |
| Stdout LF SHA-256 | `abbab5dd0a1973713830dd2c3efbaffa17c6d0cf886fef160ef4115c2a1cead3` | Exact match (after CRLF→LF) | Exact match (raw bytes) | Match |

- **Independent AST walk of `scripts/phase61_w1_c_pi_sol.py`:**
  - Imports: `ast`, `fractions.Fraction as F`, `math.{gcd, isqrt, lcm, prod}`, `pathlib.Path` (100% approved exact stdlib).
  - `ast.Div` (binary or augmented): `0`.
  - `ast.Assert`: `0`.
  - `float` / `complex` constants, names, attributes, aliases: `0`.
  - All 23 `ast.Pow` expressions manually inspected: every exponent is a nonnegative integer (zero implicit float coercion).
  - All numeric counts in §6 (`10`, `192`, `96`, `8,486`, `8,184`, `169`, `79–81`, `150`, `135`, `85`, `70`, `9,574`, `21,396`) match stdout verbatim, and all local markdown links and section anchors resolve to existing files and headings.

### Checklist 5: Evidence-label discipline

- `OB-07`, $D^-(\pi; 2) < 1$, and $D^-(\pi; 16) < 1$ remain explicitly **Open**; no benchmark status change is claimed for `BC-08`, `BF-24`, or `OB-07`.
- Yu `2612.11441` Theorem 1.1 is consistently identified as unrefereed `External input` (subject to Minor 2 for paragraph-level uniformity at §3 lines 64–73).
- Finite prefix checks are strictly segregated as `Finite certificate` with explicit disclaimer against unbounded inference.
- Review provenance disclaimer ("Cross-model review is not independent human peer review.") is present at line 155.

---

## Verdict

**`Accept with minor fixes.`** The mathematics, sparse control, crossing-endpoint identities, and exact finite replay are sound and independently verified. Addressing Minor 1 (noting large odd $\gcd(p, B^h - 1)$ reduction in §2 line 50) and Minor 2 (tagging the Yu-dependent Machin budget in §3 lines 69–73 with `External input`), plus optionally Nits 1–3, will make the note ready for Phase 61 integration.
