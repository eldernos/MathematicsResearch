# Cross-Provider Skeptical Audit Report — Phase 60, Wave II, Logarithm Exchange A & B (`R2-Ex-LogAB-Neon`)

- **Auditor:** `R2-Ex-LogAB-Neon` (Gemini 4 Neon, XHigh — cross-provider AI skeptical auditor)
- **Date:** 2026-12-11
- **Audited targets (read-only; zero edits made, zero git commits):**
  1. `notes/phase60/w2-ex-log-ab-astra.md` (194 lines, 33,266 bytes, pure LF)
  2. `scripts/phase60_w2_ex_log_ab_astra.py` (637 lines, 26,827 bytes, pure LF)
- **Verdict:** **`Accept with minor fixes`**
- **Findings summary:** 0 Critical, 0 Major, 3 Minor, 2 Nit.
- **Peer-review caveat:** **Cross-provider AI review is not independent human peer review.**

---

## 1. Executive Summary

All mathematical theorems, sharp geometric constants, backward Taylor recovery identities, counterexamples, conditional discrepancy bounds, exact Cantor limiting laws, and finite certificates in `notes/phase60/w2-ex-log-ab-astra.md` and `scripts/phase60_w2_ex_log_ab_astra.py` withstand independent skeptical re-derivation, independent exact-rational computation, independent AST auditing, and dual-mode Python replay:

1. **Common $q \cdot 2^{w+2}$ grid & Krisman-free backward Taylor recovery (§§1–2):** Independently verified that $D = q 2^{w+2}$ already absorbs both the ninth shifts ($9 \mid q$ for $q = 3^a, a \ge 2$) and the odd rounding multipliers ($b \in \{1, 3\}$ dividing $q$), with $D^3 (v + 2^{-t})^2 < 1$ for every $q = 3^a \ge 9$, settling all 9 genuine quarter words and all 18 half-up rounded remainder words simultaneously on every sufficiently late $W_q$ under Krisman's smooth-denominator theorem. Without Krisman or any external input, rounding $J_e$ from the single `atanh(1/3)` prefix has signed pre-rounding error in $(-1/16, 1/(16(t+1)))$ and backward iteration $Y_{k-1} = (Y_k - 1/k)/2$ over $q+1 < k \le e$ (no core index present) reproduces every exact raw Taylor residue and tie on the entire packet $B_q$. Both grid-settled replacement counterexamples ($q=27, i=28$ native entry and $q=243, i=266, j=2$ internal terminal) are independently confirmed.
2. **Sharp `4/17` clearance `7/408` & fixed simultaneous pair bound `Z/27` (§3):** Independently re-derived the common-clearance interval, the converse weighted-average lift (confirming no alternate-quarter matches exist), the exact constants $\lambda_1 = 7/240, 31/816$ and $\lambda_2 = 1/120, 7/408$ at $s = 1/5, 4/17$, sharpness of multiplicity $2$ ($4/51 < 1/12$, explicit witness $v_0 = -1/1000 \bmod 1, u = s/3$ giving precisely $j \in \{5, 7\}$), and the pigeonhole denominator tightening from $\binom{9}{2} = 36$ to $27$ by excluding the 9 same-mod-3 pairs (the 27 unit-difference pairs partition into three edge-disjoint 9-cycles of modulo-$1/4$ neighbors across $n \bmod 3$). Verified the `{2,3,5}` / affine `5X` subtlety at the $4/17$ fold junction ($15 \cdot 4^{u'}$) and the Krisman-free CC-05 ($\nu_0 = \log(180)/\log(4/3) < 19$) and Marcovecchio ($\nu = 3.57455391$) packet-group bounds.
3. **Shifted raw bias & signed entropy discrepancy gaps (§4):** Independently re-derived the shifted raw-bias gap $\min(1/b, \rho)\delta$ (specializing to $\delta/5$ on $W_q$ for both $b = 1, 3$), the Fano upper bound $H(C_j \mid L_j) \le f(p_j) = h_2(p_j) + (1 - p_j)\log_2 3 \le \log_2 4 = 2$, the total-variation coupling bound $\sigma / \max(16/3, 1/\rho)$ (with $1/\rho = 5 < 16/3$ on $W_q$, giving $3 p_*(\eta)/16$ for an entropy surplus), and the two-sided signed conditional-entropy gap $g^{-1}(\eta)/\max(16/3, 1/\rho)$ via $g(r) = h_2(r) + r\log_2 3$ on $[0, 3/4]$ for both surplus ($\eta \le \log_2(4/3)$) and deficit ($\eta \le \log_2 3 < 2 = g(3/4)$). Also confirmed the direct $Z_I(s)/|I| \ge \beta$ gap $\min(s, \rho \beta/2)$.
4. **9-shift Cantor frequency matrices & B1 vs. B2 laws (§5):** Independently verified every entry of the diagnostic matrix and both Cantor limiting calculations: B1's almost-sure base-4 normal fair-Cantor family has native entropy $3/2$, uniform raw/restored marginals, and 9-shift hit vector $(0, 205/864, 205/864, 5/12, 205/864, 205/864, 5/12, 205/864, 205/864)$ (cross-checked by both exact recurrence and depth-10 exact interval bounds); B2's digit-coupled control $4S + F(\{3S\})$ has native entropy $1$, raw laws $(1,4,7,4)/16$ and $(13,12,11,12)/48$, restored laws $(23,20,17,20)/80$ and $(29,20,11,20)/80$ (refuting base-4 normality), and 9-shift hit vector $(0, 3/14, 3/14, 1/3, 3/14, 3/14, 1/3, 3/14, 3/14)$ (cross-checked via an independent 130-state exact linear system for $G(x,z)$, hand solution of the 4-state $D_Z$ system, and exhaustive depth-7 16,384-cylinder enclosures).
5. **Independent script replay & AST audit (§6):** Local `python -I -B` and `python -I -B -O` executions both exited `0` with empty stderr and byte-identical 11,980-byte pure-ASCII/LF stdout matching every reported SHA-256 digest byte-for-byte. Independent AST inspection verified zero `float`/`complex` constants or identifiers, zero `ast.Div` or `ast.Assert`, strict stdlib exact imports only, nonnegative integer `**` exponents only, 3-argument modular `pow` only, and integer-only `Fraction` constant arguments.
6. **Evidence-label discipline:** No open problem is overclaimed (`OB-07`, `OB-12`, literal native recurrence, positive density, fixed discrepancy gap, and normality all remain strictly `Open`). However, two minor internal evidence-label inconsistencies warrant small prose fixes: the lead paragraph at line 5 places the 9-shift conditional discrepancy implication under `Paper proof without external input` despite §4 (line 78) proving it via Stoneham normality as `External input`, and the closing `Evidence and review` ledger at line 194 (alongside line 109) omits Stoneham normality and Marcovecchio from its `External input` summary.

---

## 2. Detailed Independent Audit by Target

### Target 1: Common $q \cdot 2^{w+2}$ grid & backward Taylor recurrence without Krisman (§§1–2)

1. **Common grid denominator $D = q 2^{w+2}$, ninth shifts, and $D^3 E_q^2 < 1$ margin (`w2-ex-log-ab-astra.md:24-40`):**
   - For $q = 3^a$ ($a \ge 2$), $e = 3q - 1$, $w = 2\lfloor 5q/8 \rfloor$, $E^* = \operatorname{lcm}(1, \dots, e)$, $t = e + \lfloor \log_2 E^* \rfloor + 5$, and $m = \lfloor (t+3)/3 \rfloor$:
     - $3m \ge t + 1$ and $9^m > 8^m = 2^{3m} \ge 2^{t+1}$, so $0 < X - f < \frac{2}{(2m+1)3^{2m+1}} \cdot \frac{9}{8} = \frac{3}{4(2m+1)9^m} < 2^{-t}$.
     - $0 < S - s_q = \sum_{h \ge a+1} 2^{-3^h}/3^h < \frac{2^{-3q}}{3q}(1 + 2^{-6q} + \dots) < \frac{2^{1-3q}}{3q} = v$.
     - Hence $R_0 = X - S \in (x_-, x_+) = (f - s_q - v,\, f + 2^{-t} - s_q)$ strictly, and $E_q := x_+ - x_- = v + 2^{-t}$.
   - **No extra factor of 9 or 3 is needed in $D = q 2^{w+2}$:** Since $a \ge 2$, both $9 \mid q$ and $b \mid q$ ($b \in \{1, 3\}$). For every $0 \le j < 9$ and $i \le w$:
     - Genuine quarter boundaries $j/9 + h/2^{i+2}$ satisfy $D(j/9 + h/2^{i+2}) = (q/9)j 2^{w+2} + q h 2^{w-i} \in \mathbb{Z}$.
     - Half-up rounding boundaries $j/9 + (2h+1)/(b 2^{i+1})$ satisfy $D(j/9 + (2h+1)/(b 2^{i+1})) = (q/9)j 2^{w+2} + (q/b)(2h+1) 2^{w+1-i} \in \mathbb{Z}$ (with $w + 1 - i \ge 1$).
     - Moreover, if $\lfloor D x_- \rfloor = \lfloor D x_+ \rfloor = M$, setting $N_j = M - j(D/9) \in \mathbb{Z}$ yields $R_j \in [N_j/D, (N_j+1)/D)$ strictly. Scaling by $2^{i+2}$ gives $[N_j/K, (N_j+1)/K)$ with $K = q 2^{w-i} \in \mathbb{Z}_{>0}$; scaling by $b 2^i$ and adding $1/2$ gives $[(N_j + (q/b)2^{w+1-i})/K_b,\, (N_j + 1 + (q/b)2^{w+1-i})/K_b)$ with $K_b = (q/b)2^{w+2-i} \in \mathbb{Z}_{>0}$ (the factor $b$ cancels cleanly into $q$, keeping numerator step $1$!). Thus one cell of $D^{-1}\mathbb{Z}$ settles all 9 genuine quarter words and all 18 half-up rounded remainder words simultaneously, including left-endpoint attainment.
     - The remark at line 34 that the dyadic grid $2^{w+2}$ alone misses $b = 3$ boundaries such as $1/6$ (where $d(1/6 \pm 1/100) = 0$ yet $[3(1/6 - 1/100)] = 0 \ne 1 = [3(1/6 + 1/100)]$) is exact.
   - **Krisman contradiction & $D^3 E_q^2 < 1$ check:** If $\lfloor D x_- \rfloor < \lfloor D x_+ \rfloor$, then $h := \lfloor D x_+ \rfloor$ satisfies $x_- < h/D \le x_+$. Since $w \ge q + 1$ for $q \ge 9$, $q 2^q \mid D$, so $c = s_q + h/D$ has $D c \in \mathbb{Z}$. Adding $s_q$ places both $X \in (f, f + 2^{-t})$ and $c \in (f - v, f + 2^{-t}]$ inside $(f - v, f + 2^{-t}]$, so $|X - c| < v + 2^{-t} = E_q$ (including attainment of $h/D = x_+$). Since $q^2 \le 2^q$ for $q \ge 4$ and $t \ge 3q + 4$,
     $$D^3 E_q^2 \le q^3 2^{15q/4 + 6} \left(\frac{2}{3q} + \frac{1}{16}\right)^2 2^{-6q} < \frac{1}{49} 2^{6 - 3q/4} < 1 \qquad (q \ge 9).$$
     Independently verified in exact rational arithmetic for $q = 3^2, \dots, 3^8$ (e.g., at $q=9$, $D^3 E_q^2$ has 79-bit numerator vs. 95-bit denominator; at $q=729$, 6,303-bit vs. 7,933-bit). Asymptotically $\log_2 D = (5/4 + o(1))q$, so $E_q = O(2^{-3q}) < D^{-3/2}$ contradicts Krisman's `MuBLog.StatementB` at $(s, u, v) = (2, 1, 0)$, $P = \{2, 3\}$, $\epsilon = 1/2$. The generalized cutoff $i \le (3-\xi)q$ ($0 < \xi < 2$, $(1+\epsilon)(3-\xi) < 3$) works identically since $3 - \xi > 1$ ensures $w' + 2 \ge q$ eventually.
   - **Terminal scale $b 2^{e+1}$ equivalence (`w2-ex-log-ab-astra.md:36-40`):** At $b = 3, q \ge 9$, $b 2^{e+1}(v + 2^{-t}) = 2/q + 3 \cdot 2^{-4 - \lfloor \log_2 E^* \rfloor} \le 2/9 + 3/16 < 1$ (confirmed exact: $0.2222$ at $q=9$ down to $0.00274$ at $q=729$). For any open interval $(\alpha, \beta)$ of length $< 1$, $\lceil \beta \rceil - 1 - \lfloor \alpha \rfloor \in \{0, 1\}$, and for $A = \lfloor b 2^{e+1} R_j \rfloor$, $\lfloor (A + 2^{e-i})/2^{e+1-i} \rfloor = [b 2^i R_j]$ identically for both signs of $A$. Consecutive candidates $A, A+1$ change at row $i$ iff $2^{e+1-i} \mid (A + 1 + 2^{e-i}) \iff v_2(A+1) = e - i$, which excludes $A + 1 = 0$ and selects at most one row on $B_q$ (never in $W_q$ once $\lfloor D x_- \rfloor = \lfloor D x_+ \rfloor$).

2. **Exact raw readout & backward Taylor recurrence without Krisman (`w2-ex-log-ab-astra.md:42-46`):**
   - For any $i \in B_q$ ($q < i \le e < t$), $2^i C_t = T_i + V_{i,t}$, whence
     $$E_i\bigl(2^i(f - s_q) - V_{i,t}\bigr) = E_i Y_i + E_i 2^i(f - C_t) = J_i + E_i 2^i\bigl((f - X) + (X - C_t)\bigr).$$
   - Because $-2^{-t} < f - X < 0$, $0 < X - C_t = \sum_{k > t} 2^{-k}/k < 2^{-t}/(t+1)$, and $E_i 2^{i-t} \le E^* 2^{-\lfloor \log_2 E^* \rfloor - 5} < 2^{-4} = 1/16$, the signed pre-rounding error lies strictly in $(-1/16,\, 1/(16(t+1))) \subset (-1/2, 1/2)$. Half-up rounding therefore recovers the exact integer $J_i$ with zero ambiguity, zero carry-boundary risk, and zero external input.
   - Starting from $Y_e = J_e / E_e$ (note $E_e = E^*$ because $2q \le e$ restores the $3^a$ factor omitted at $q$), no pure power of $3$ lies in $(q+1, e] = [q+2, 3q-1]$, so $Y_k = 2 Y_{k-1} + 1/k$ and $Y_{k-1} = (Y_k - 1/k)/2$ holds at every step $k = e, e-1, \dots, q+2$ (including odd $k$). Reconstructing $Y_i$ as exact rationals determines $[b(Y_i - 2^i j/9)] \bmod 4$ and every half-integer tie across the entire packet $B_q$ with zero external input. Independently verified from scratch on $q = 9, 27, 81, 243$ (and at $q = 729$ entries $\ell = 738, 900$).

3. **Replacement budget and grid-settled counterexamples (`w2-ex-log-ab-astra.md:48`):**
   - Since $0 < \tau_i < 1/(i+1) \le 1/(q+2)$ on $B_q$, $0 < b\tau_i < b/(q+2) \le 3/11 < 1/2$ for $q \ge 9$, so $Q_{n,j}^{(b)} - [b Y_{i,j}] \in \{0, 1\}$. A jump requires $\{b 2^i R_j\} \in [1/2, 1/2 + b/(q+2))$. Writing $b 2^i R_j = m - 1/2 + \delta$ ($0 \le \delta < b/(q+2)$), for $1 \le r \le h$ with $4^{h+1} b \le q+2$, $\{4^r b 2^i R_j\} = 4^r \delta < 4^h b/(q+2) \le 1/4$, barring another jump for $h$ consecutive starts and bounding replacements on $M$ consecutive rows by $\lceil M/(h+1) \rceil$.
   - **Independent check of $q=27, i=28$ (entry row):** Full common-grid agreement $\lfloor D x_- \rfloor = \lfloor D x_+ \rfloor$ holds ($D = 27 \cdot 2^{34}$), yet for $b=1$ raw/genuine residues are $(2, 3)$ and for $b=3$ they are $(3, 0)$ (jump $+1$ in both).
   - **Independent check of $q=243, i=266, j=2$ (internal terminal of $W_{243}$):** Common-grid agreement holds ($D = 243 \cdot 2^{304}$), $244 < 266 \le 302$, and for both $b=1$ and $b=3$ the genuine rounded integer exceeds the raw rounded integer by $1$ (raw/genuine residues $(2, 3)$ for $b=1$ and $(3, 0)$ for $b=3$).

---

### Target 2: `4/17` clearance `7/408` & fixed simultaneous pair bound `Z/27` (§3)

1. **Sharp covering lemma & clearance constants (`w2-ex-log-ab-astra.md:52-62`):**
   - For fixed $u = \{4^n X\}$, the four ideal lifts $g_* = (u + k)/4$ project to a single point modulo $1/4$ and share common compared phase $a_* = 3g_* \equiv u - g_* \pmod 1$ with quarter offsets $b_0 = \{3u\}/4$, $c_0 = 1/4 - b_0$, and $\min(b_0, c_0) = \|3u\|/4 \ge s/4$.
   - Perturbing $g = g_* + z$ shifts the label and remainder phases to $a_* + 3z$ and $a_* - z$. Requiring distance $\ge \lambda > 0$ from both endpoints of the quarter yields
     $$\max\bigl(-(b_0 - \lambda)/3,\ -(c_0 - \lambda)\bigr) \le z \le \min\bigl((c_0 - \lambda)/3,\ b_0 - \lambda\bigr),$$
     whose length for $0 < \lambda \le \min(b_0, c_0)$ is
     $$\min\!\left(\frac{4(b_0-\lambda)}{3},\ \frac{4(c_0-\lambda)}{3},\ \frac{1/4 - 2\lambda}{3}\right).$$
   - **Converse check (crucial for sharpness):** If $\tilde L = 3g_j - m_1$ and $\tilde R = u - g_j - m_2$ both lie in $[q_0/4 + \lambda, (q_0+1)/4 - \lambda]$, then $g_* := (u + m_1 - m_2)/4$ satisfies $3g_* - m_1 = u - g_* - m_2 = \frac{1}{4}\tilde L + \frac{3}{4}\tilde R \in [q_0/4 + \lambda, (q_0+1)/4 - \lambda]$, so every match with clearance $\lambda$ arises from this unique modulo-$1/4$ interval (length $< 1/12 < 1/4$).
   - Setting $\lambda_k = s/4 - k/48$ ($k = 1, 2$): condition $1/4 - 2\lambda_k \ge 3k/36$ simplifies to $s \le 1/2 - k/12$ ($5/12$ for $k=1$, $1/3$ for $k=2$), satisfied strictly at both $s = 1/5$ and $s = 4/17$. Exact values:
     - $s = 1/5$: $\lambda_1 = 1/20 - 1/48 = 7/240$, $\lambda_2 = 1/20 - 1/24 = 1/120$.
     - $s = 4/17$: $\lambda_1 = 1/17 - 1/48 = 31/816$, $\lambda_2 = 1/17 - 1/24 = 7/408$.
   - **Sharpness of $\lambda_k$ and of multiplicity $2$:** At $u = s/3$, $b_0 = s/4 < c_0$, so the closed interval at $\lambda_k$ has exact length $k/36$. Placing a projected grid point at its lower endpoint $L_k = -(b_0 - \lambda_k)/3$ puts another at $R_k = L_k + k/36$ and only $k - 1$ points strictly inside $(L_k, R_k)$, making the $k$-th largest clearance equal to $\lambda_k$ exactly. At $\lambda = 0$, the open matching interval at $u = 4/51$ has length $4(1/17)/3 = 4/51 < 3/36 = 1/12$, so multiplicity remains $2$ (a guaranteed third match requires $s > 1/4$). Independently verified that $n \equiv 0 \bmod 3, v_0 = -1/1000 \bmod 1, u = s/3$ produces precisely the matches $j \in \{5, 7\}$ at both $s = 1/5$ and $s = 4/17$.

2. **Pigeonhole tightening from `36` to `27` (`w2-ex-log-ab-astra.md:62-70`):**
   - Two shifts $j, h$ are adjacent modulo $1/4$ iff $4(g_h - g_j) \equiv \pm 1/9 \pmod 1 \iff 4^{n+1}(h - j) \equiv \pm 1 \pmod 9$. Since $\gcd(4^{n+1}, 9) = 1$, this forces $3 \nmid (h - j)$.
   - Among all $\binom{9}{2} = 36$ unordered pairs $\{j, h\}$, the 9 pairs with $j \equiv h \pmod 3$ (three pairs each inside $\{0,3,6\}$, $\{1,4,7\}$, $\{2,5,8\}$) can **never** be projected neighbors at any $n$. The remaining $36 - 9 = 27$ unit-difference pairs are precisely the edge-disjoint union of three 9-cycles (one per residue class of $n \bmod 3$).
   - Assigning a guaranteed consecutive matching pair (clearance $\ge \lambda_2$) to each separated row therefore gives
     $$\max_{\substack{j < h \\ 3 \nmid (h-j)}} P_I(j, h; s) \ge \lceil Z_I(s)/27 \rceil.$$
   - (Splitting by $n \bmod 3$ first divides by $3$ and then by $9$ edges per cycle, recovering the same denominator $27$.)
   - **Krisman $4/17$ support subtlety & Krisman-free counts (`w2-ex-log-ab-astra.md:70-74`):** Checked that the $4/17$ fold-run approximant $(5M' + \sigma)/(15 \cdot 4^{u'})$ genuinely requires prime support $\{2, 3, 5\}$ on $X$ or the affine theorem on $5X$ over $\{2, 3\}$ (not merely $X$ on $\{2, 3\}$). Checked the Krisman-free CC-05 integral exponent $\nu_0 = \log(180)/\log(4/3) \approx 18.051 < 19 < 34$ (backed by `NormalityChecker/LogTwoLinearForms.lean`, including Mathlib's `Nat.tendsto_log_lcmUpto_div_atTop` giving $D_m \le 3^m$ eventually with zero external inputs): $3^3 = 27 > \nu_0$ and $3^6 = 729 > \nu_0^2 \approx 325.84$ confirm 3 and 6 successive full packets; for Marcovecchio's $\nu = 3.57455391$ (`External input`), $3^2 = 9 > \nu$ and $3^3 = 27 > \nu^2 \approx 12.78$ confirm 2 and 3 full packets.

---

### Target 3: Shifted raw bias & signed conditional-entropy discrepancy gaps (§4)

1. **Shifted raw bias (`w2-ex-log-ab-astra.md:78-80`):**
   - On an internal pair $(n, n+1)$ in $I \subset B_q$ ($N = 1 + \max I$, $M = |I| - 1$, $M/N \to \rho > 0$),
     $$b Y_{2n+2, j} = 4\Bigl(b 4^n X - b 4^n(s_q + j/9) - \frac{b t_{2n+2}}{4}\Bigr), \qquad 0 < \frac{b t_{2n+2}}{4} < \frac{b}{4(q+2)}.$$
   - For any arc of length $\ell$ omitting $Nv$ prefix points, good first starts confine $b x_n - b t_{2n+2}/4$ to an arc of length $b\ell + b/(4(q+2))$, so the allowed clock interval for residue $a$ has union $\le 1/4 + b\ell + b/(4(q+2))$ and intersection $\ge 1/4 - b\ell - b/(4(q+2))$. Using uniform local equidistribution of $\{b 4^n(s_q + j/9)\}$ on $I$ (proved in line 78 from base-$4^3$ normality of $S$ via Stoneham's theorem as `External input` plus uniform $O(1/q)$ tail replacement), $|F_{a,j,b} - M/4| \le b M \ell + N v + o(M) \le \max(bM, N)(\ell + v) + o(M)$. Taking $\inf(\ell + v) = 1 - D_N(X; 4)$ along a subsequence attaining $\limsup |F_{a,j,b}/M - 1/4| \ge \delta$ yields
     $$D^-(X; 4) \le 1 - \min(1/b, \rho)\delta.$$
   - On $W_q$, $M/N \to (1/8)/(5/8) = 1/5$, and $\min(1/b, 1/5) = 1/5$ for both $b = 1, 3$, giving exact gap $\delta/5$.

2. **Conditional entropy upper bound & TV coupling (`w2-ex-log-ab-astra.md:81-90`):**
   - Let $E = \mathbf{1}_{C_j = L_j}$, $p_j = \Pr(E = 1)$. By the chain rule, $H_I(C_j \mid L_j) = H_I(E \mid L_j) + H_I(C_j \mid E, L_j) \le h_2(p_j) + (1 - p_j)\log_2 3 = f(p_j)$. Since $f'(p) = \log_2((1-p)/(3p))$, $f$ increases strictly on $[0, 1/4]$ from $\log_2 3$ to $f(1/4) = \log_2 4 = 2$, so a surplus $\eta \in (0, \log_2(4/3)]$ forces $p_j \ge p_*(\eta) \in (0, 1/4]$.
   - For $1 - D_N < 1/4$, any near-extremizing arc of length $\ell$ and exception fraction $v$ ($\ell + v < 1/4$) contains a consecutive pair $(x_n, x_{n+1})$ for $N \ge 3$ (otherwise $v \ge (N-1)/(2N) > 1/4$). Their lifts $x, y \in [u, u+\ell]$ define $c = (4x - y)/3 \in [u - \ell/3,\, u + 4\ell/3]$, a radix-4 fixed point ($3c \in \mathbb{Z}$), and the convex hull of $\{c\} \cup [u, u+\ell]$ has length $\le 4\ell/3$. Comparing $C_{n,j}$ with $C_{n,j}^0 = d(c - 4^n S_j)$ leaves $(C_{n,j}^0, L_{n,j}) \to U_{\mathrm{off}}$ (verified explicitly on the 12 subdivisions of length $1/12$) and gives disagreement rate
     $$r = \Pr_I(C_{n,j} \ne C_{n,j}^0) \le \frac{16}{3}\ell + \frac{N}{|I|} v + o(1) \le \max\!\left(\frac{16}{3}, \frac{N}{|I|}\right)(\ell + v) + o(1).$$
   - Under standard total variation $d_{\mathrm{TV}}(\mu, \nu) = \sup_A |\mu(A) - \nu(A)| \le r \le 1$, any subsequence with $d_{\mathrm{TV}}(\text{table}, U_{\mathrm{off}}) \ge \sigma$ gives $D^-(X; 4) \le 1 - \sigma/\max(16/3, 1/\rho)$. When $1 - D_N \ge 1/4$, the bound holds automatically since $\sigma/\max(16/3, 1/\rho) \le 3/16 < 1/4$. Testing the diagonal gives $\sigma \ge p_j$; on $W_q$, $1/\rho = 5 < 16/3$, so a surplus $\eta$ gives gap $3 p_*(\eta)/16$ (verified exact!).

3. **Both signs of a fixed conditional-entropy margin (`w2-ex-log-ab-astra.md:90`):**
   - For **both** directions ($H(C_j \mid L_j) - H(C_j^0 \mid L_j)$ and $H(C_j^0 \mid L_j) - H(C_j \mid L_j)$), setting $E' = \mathbf{1}_{C_j \ne C_j^0}$ ($\Pr(E' = 1) = r$) gives
     $$|H(C_j \mid L_j) - H(C_j^0 \mid L_j)| \le \max\bigl(H(C_j \mid C_j^0, L_j),\, H(C_j^0 \mid C_j, L_j)\bigr) \le h_2(r) + r \log_2 3 =: g(r).$$
   - **Critical range check ($H(C \mid L) \le \log_2 4 = 2$):** The derivative $g'(r) = \log_2(3(1-r)/r)$ vanishes at $r = 3/4$, where $g$ attains its maximum $g(3/4) = h_2(3/4) + \frac{3}{4}\log_2 3 = \log_2 4 = 2$.
     - Surplus $H(C_j \mid L_j) \ge \log_2 3 + \eta$: feasible iff $\eta \le 2 - \log_2 3 = \log_2(4/3) \approx 0.4150 < 2$.
     - Deficit $H(C_j \mid L_j) \le \log_2 3 - \eta$: feasible iff $\eta \le \log_2 3 \approx 1.5850 < 2$.
   - Thus for **every** feasible deviation $\eta > 0$ of **either sign**, $g^{-1}(\eta) \in (0, 3/4)$ is uniquely defined on the increasing branch $[0, 3/4]$. Moreover, if $r \ge 3/4$ then $r > g^{-1}(\eta)$ automatically, so $g(r) \ge \eta - o(1)$ forces $r \ge g^{-1}(\eta) - o(1)$ unconditionally without needing $r \le 3/4$. Finally, for the $1 - D_N \ge 1/4$ branch, $g^{-1}(\eta)/\max(16/3, 1/\rho) < (3/4)/(16/3) = 9/64 < 1/4$, so the displayed gap $g^{-1}(\eta)/\max(16/3, 1/\rho)$ holds in all cases! (See **Minor 3** below regarding stating the feasible deficit range $\eta \le \log_2 3$ explicitly.)

4. **Direct separation-density gap (`w2-ex-log-ab-astra.md:92`):**
   - For $\ell < s \le 1/2$, no arc of length $\ell$ can contain both $x_n$ and $x_{n+1}$ when $\|x_{n+1} - x_n\| = \|3 \cdot 4^n X\| \ge s$. Each of the $\ge Z_I(s) - 1$ separated internal pairs $(n, n+1) \subset I$ therefore has an exceptional endpoint, and each exceptional point belongs to at most two internal pairs, giving $2 N v \ge Z_I(s) - 1$ and $1 - D^-(X; 4) \ge \min(s, \rho\beta/2)$. Exact.

---

### Target 4: 9-shift Cantor frequency matrices & B1 vs. B2 laws (§5)

1. **Fair Cantor family $X' = 4S + Y$ (B1, `w2-ex-log-ab-astra.md:113-124`):**
   - Verified the variance-$O(m/N)$ / Chebyshev / Borel–Cantelli / square-prefix interpolation proof that $(t_n, y_n)$ converges almost surely to $\mathrm{Leb}[0,1) \otimes \mu_Y$ on each $n \bmod 3$ class (using base-$4^3$ normality of $S$ as `External input`), and that replacing $t_n$ by $\{4^n S\}$ pushes forward to uniform distribution of $\{4^n X'\}$, hence almost-sure base-4 normality of $X'$.
   - Verified native conditional law: writing $t = (L + u)/4$, $C - L \equiv \lfloor u + 4Y \rfloor \pmod 4$ lies in $\{1, 2, 3\}$ (so $H_I(0) = 0$ identically), with $\Pr(1) = \mathbb{E}(2 - 4Y)_+ = \frac{1}{2}(1 - \mathbb{E}[Y']) = 1/4$, $\Pr(3) = 1/4$ by symmetry, and $\Pr(2) = 1/2$, giving $H(C \mid L) = H(1/4, 1/2, 1/4) = 3/2 < \log_2 3$. Both raw marginals ($b = 1, 3$) and restored marginals are uniform (restored nonzero fraction $3/4$).
   - Verified the second-difference tent identity $(1 - 4|y - z|)_+ = 4\bigl((z + 1/4 - y)_+ - 2(z - y)_+ + (z - 1/4 - y)_+\bigr)$ and the recurrence $A(x) = (A(4x-1) + A(4x-2))/8$ for $A(x) = \mathbb{E}(x - Y)_+$ (at most one of $4x-1, 4x-2$ falls in $(1/3, 2/3)$ for any $x \in (1/3, 2/3)$). Independently verified all 9 $r$-values $(0, 1/2, 5/288, 5/12, 7/36, 7/36, 5/12, 5/288, 1/2)$ by **both** an independent cycle solver and brute-force depth-10 (1,024-cylinder) Lipschitz interval enclosures! Orbit averaging over $\{4^n j \bmod 9 : n = 0, 1, 2\}$ reproduces:
     - $j = 0$: $0$;
     - $j \in \{3, 6\}$: $5/12$;
     - $j \in \{1, 2, 4, 5, 7, 8\}$: $\frac{1}{3}(1/2 + 7/36 + 5/288) = 205/864$.

2. **Digit-coupled Cantor control $X' = 4S + F(\{3S\})$ (B2, `w2-ex-log-ab-astra.md:126-144`):**
   - Verified $V = t + F(t) \stackrel{d}{=} (a_V + V')/4$ with $a_V = (1, 2, 4, 5)$, support $\subset [1/3, 5/3]$, and $Z = 4t + 3F(t) \stackrel{d}{=} (a_Z + Z')/4$ with $a_Z = (3, 7, 14, 18)$, support $\subset [1, 6]$. Checked explicitly that at most 2 first-level closed support intervals overlap at any real point for both $V$ ($[4,8]/12, [7,11]/12, [13,17]/12, [16,20]/12$) and $Z$ ($[1, 9/4], [2, 13/4], [15/4, 5], [19/4, 6]$), proving both laws are atomless and their finite CDF linear systems are $\ell^\infty$-contractions of factor $\le 1/2$ with unique rational solutions.
   - **Native entropy & raw laws:** Symmetry gives $D_V(1) = 1/2$, so conditional on $L = d$, $C = d + f_d + \lfloor V' \rfloor \bmod 4$ is uniform on two values, yielding $H(C \mid L) = 1$ bit (and $H_I(0) = 0$ identically). Independently solving $D_V$ on $\frac{1}{9}\mathbb{Z}$ and summing $d(bV + 1/8)$ reproduces exact raw vectors $(1, 4, 7, 4)/16$ ($b=1$) and $(13, 12, 11, 12)/48$ ($b=3$).
   - **Restored laws & base-4 nonnormality:** Writing $\{4^n S\} = (k + t)/3$ ($k \sim \mathrm{Unif}\{0, 1, 2\}$ independent of $t \sim \mathrm{Unif}[0, 1)$ under Stoneham normality of $S$) gives $4\{4^n S\} + F(t) = (4k + Z)/3$. Solving the $4 \times 4$ integer system for $D_Z$ by hand gives $D_Z(2) = 1/5$, $D_Z(3) = 9/20$, $D_Z(4) = 11/20$, $D_Z(5) = 4/5$. Evaluating $d(b(4k+Z)/3 + 1/8)$ via dyadic refinements gives exact restored laws
     $$(23, 20, 17, 20)/80 \quad (b=1), \qquad (29, 20, 11, 20)/80 \quad (b=3),$$
     with restored nonzero fractions $57/80$ and $51/80$. Independently cross-checked **without using the CDF linear system** via exhaustive depth-7 base-4 cylinder enclosures (all $4^7 = 16{,}384$ cylinders), which bracket every component strictly around $(23,20,17,20)/80$ and $(29,20,11,20)/80$. Since $u \mapsto (4u + F(\{3u\})) \bmod 1$ is continuous off a countable set and $(4k+Z)/3 \bmod 1$ is atomless, the Portmanteau theorem implies $\lim_{N\to\infty} N^{-1}\#\{n < N : \{4^n X'\} \in [-1/8, 1/8) \bmod 1\} = 23/80 \ne 1/4$, rigorously refuting base-4 normality of B2's digit-coupled control (in sharp contrast to B1's almost-sure base-4 normal fair-Cantor family).
   - **9-shift coupled matrix:** Independently verified the joint CDF equation $4 G(x, z) = \sum_{0 \le h < d} D_V(4z - a_{V,h}) + G(4x - d, 4z - a_{V,d})$ by solving the full reachable 130-state exact rational linear system via BFS + Gauss–Jordan elimination (without using `cyclic_affine`) **and** by bracketing all 9 values via exhaustive depth-7 (16,384-cylinder) enclosures. Both confirm the exact $r$-vector $(0, 1/2, 0, 1/3, 1/7, 1/7, 1/3, 0, 1/2)$ and the exact 9-shift orbit averages: $j = 0: 0$; $j \in \{3, 6\}: 1/3$; units $j \in \{1, 2, 4, 5, 7, 8\}: \frac{1}{3}(1/2 + 1/7 + 0) = 3/14$.

3. **Other diagnostic-matrix columns (`w2-ex-log-ab-astra.md:98-109`):**
   - Verified BA-268's $G \ge 2^r/((r+1)r^4)$ (since $\binom{r}{k} \mid \operatorname{lcm}(1,\dots,r)$ for all $0 \le k \le r$ by Kummer's valuation bound), exponential proximity $\|2^i X'\| = O(q^5 2^{-q/12})$ on $W_q$, defeat of uniform $\epsilon = 1/4$ at dyadic denominator $2^{i_0}$ (since $4/3 > 5/4$), and vanishing of all 9 shifted window hit counts (using $d(3g) \ne d(-g)$ for non-quarter $g$ and $1/(4q)$ finite-core clearance).
   - Verified $4S + 1/3$ smooth failure on $\{2, 3\}$ ($|4S + 1/3 - (4s_q + 1/3)| < 4v < (q 2^q)^{-2}$), base-4 normality (from Stoneham normality of $S$), native $H(C \mid L) = \log_2 3 - 2/3$, and 9-shift law $(0, 2/9, 2/9, 1, 2/9, 2/9, 0, 2/9, 2/9)$ (exact on $B_q$ for $q \ge 243$).

---

### Target 5: Independent Replay & AST Audit (§6)

1. **Input artifact verification:**
   - `scripts/phase60_w2_ex_log_ab_astra.py`: `26,827` bytes, pure LF, SHA-256 `6e2689f13c24f76f3b3899be485308c3e7599c14450943954bb1fd9c2b4c05df` — exact match to note table (`w2-ex-log-ab-astra.md:187`).
   - `notes/phase60/manifests/p60-ln2-same-rows-results.json`: `1,243,611` bytes, pure LF, SHA-256 `0630a959f74fb9d3bfb6fa3ad6277faaae5bb6244a00bc792475e6c3b8fa84b0` — exact match (`w2-ex-log-ab-astra.md:188`).
   - `notes/phase60/w2-ex-log-ab-astra.md`: `33,266` bytes, pure LF (`CRLF = 0`, `LF = 194`); all 12 relative repository links resolve to existing files; git baseline (`3d2f23779f8f7aca95a7f16a57007949ee0d33fb`), checkout (`28da3c13618aadf70d8c002d9a2c02e8aaaef29e`), and branch (`research/phase-60-classical-digit-distribution`) match `git log`.

2. **Independent dual-mode replay (Windows AMD64 CPython 3.13.13):**

| Mode | Exit code | Wall time | Stdout bytes | Stdout SHA-256 | Stderr bytes | Stderr SHA-256 |
|---|---:|---:|---:|---|---:|---|
| `python -I -B scripts/phase60_w2_ex_log_ab_astra.py` | 0 | 8.84 s | 11,980 | `0a22bb087886c4096f88be02a11e8f75d65fa8f0482e13b944e1b9fc1b76ba88` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `python -I -B -O scripts/phase60_w2_ex_log_ab_astra.py` | 0 | 9.03 s | 11,980 | `0a22bb087886c4096f88be02a11e8f75d65fa8f0482e13b944e1b9fc1b76ba88` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

   - Both stdout streams are byte-identical, pure 7-bit ASCII, pure LF, and match `w2-ex-log-ab-astra.md:189-190` byte-for-byte.
   - All numeric values in the §6 table (`w2-ex-log-ab-astra.md:150-161`) and accompanying prose (`163-174`) were cross-checked against captured stdout and independently recomputed from scratch (including the 540-digit $J_{738}$ and 660-digit $J_{900}$ SHA-256 digests, seeds `57280, 69440`, quotients mod 64 `20, 28`, raw/restored entry pairs `(2,3)/(2,2)` and `(0,0)/(2,3)`, and the sealed-packet window counts $Z_{W_{243}} = (20, 18)$ and $Z_{W_{729}} = (56, 52)$).

3. **Independent AST audit of `scripts/phase60_w2_ex_log_ab_astra.py`:**
   - **Imports (strictly stdlib exact modules):** `ast`, `json`, `sys`, `fractions.Fraction`, `functools.cache`, `hashlib.sha256`, `math.{gcd, isqrt, lcm, prod}`, `pathlib.Path`. Zero unapproved or floating-point math imports.
   - **Forbidden constructs:** Zero `ast.Assert`, zero `ast.Div` (covering both `/` and `/=`), zero `float`/`complex` `ast.Constant` literals, zero `float`/`complex`/`eval`/`exec`/`__import__`/`getattr`/`Decimal` names or attributes.
   - **Silent-float guards:** Audited all 16 `ast.BinOp`/`ast.AugAssign` power (`**`) nodes — every exponent is a nonnegative integer — and both `pow(...)` calls (lines 124, 438) — both are 3-argument modular integer `pow`. Audited all 130 `F(...)` constructor calls — zero non-integer constant arguments.
   - **Algorithmic soundness:** Verified `ordinary_bounds` (strict lower/upper dyadic floor enclosure of $\ln 2$), `small_log`/`log2_integer`/`log_linear` (strict outward rational/integer log brackets at scale $2^{21}$), `entropy` (exact exponentiated integer check of Fano's inequality + exact Parseval identity `4 * collision == 1 + character_energy`), `interval_floor` (exact open-interval floor), `cyclic_affine` (exact geometric cycle summation), and `cantor_interval` (rigorous open interval with $> 4000$-bit margin from `core` at $q=729$).

---

### Target 6: Evidence-Label Discipline

Checked every evidence tag across `notes/phase60/w2-ex-log-ab-astra.md`:
- **No benchmark inflation / open problems preserved:** Literal native recurrence on unbounded packets, persistent raw bias, fixed conditional-entropy deviation of either sign, positive hit density, a fixed discrepancy gap $D^-(\ln 2; 4) < 1$, normality of $\ln 2$, and base-4 occurrence benchmarks (`OB-12`, and `OB-07` for $\pi$) are never claimed proved and remain strictly `Open`. No benchmark status change is asserted.
- **External inputs & conditional separation:** Krisman (`MuBLog.theoremB` at pin `7c531763...`) is cleanly separated as `External input`, with Track A's Lean 4.34.1 replay explicitly distinguished from the paper deductions here. Marcovecchio's Theorem 1.1 is tagged `External input` at line 74. Stoneham normality of $S = \alpha_{2,3}$ is tagged `External input` at lines 78 and 113. Fixed-margin discrepancy implications are tagged `Conditional` at lines 78 and 194. All finite packet checks, counters, and hashes are tagged `Finite certificate`.
- **Peer-review caveat:** Present verbatim in line 194 (`Cross-provider review is not independent human peer review.`).
- **Identified internal label inconsistencies:** See **Minor 1** and **Minor 2** below.

---

## 3. Classified Findings

### Critical
*None (0).*

### Major
*None (0).*

### Minor

1. **Minor 1 — Lead paragraph misclassifies the Stoneham-dependent 9-shift discrepancy implication as `without external input` (`w2-ex-log-ab-astra.md:5` vs. `:78`).**
   - Line 5 opens with `**Paper proof without external input.**` and includes the sentence: *"Fixed positive raw bias or a fixed entropy deviation at **any one of the nine shifts** suffices for a discrepancy gap of the original total."*
   - However, the proof given in §4 (`w2-ex-log-ab-astra.md:78`) establishes local uniformity of the shifted clocks $4^n S_j$ ($0 \le j < 9$) by invoking **Stoneham normality of $S = \alpha_{2,3}$ as `External input`** (noting B2's direct incomplete-sum estimate only for the *native* clock $j = 0$). Furthermore, the sentence is a `Conditional` implication (as properly tagged in §4 line 78 and §6 line 194), and the preceding $q=27, i=28$ counterexample is also a `Finite certificate`.
   - *Fix:* Split that sentence out of the `Paper proof without external input` paragraph (e.g., tag it `Conditional (using Stoneham normality as External input)` — or, if intended without external input, add the brief stride-3 incomplete-sum estimate on $B_q$ or cite the repository's kernel-verified `ST-01`/`ST-08`/`ST-11` for $\alpha_{2,3}$ consistently in both line 5 and §4).

2. **Minor 2 — Closing `Evidence and review` summary and §5 prose heading omit Stoneham normality and Marcovecchio from the `External input` inventory (`w2-ex-log-ab-astra.md:109, 194`).**
   - Line 194 lists only *"The smooth logarithm leaf is **External input**"* (Krisman), omitting the two other `External input` leaves explicitly invoked inside the note: Stoneham normality of $S = \alpha_{2,3}$ (tagged `External input` in §4 line 78 and §5 line 113) and Marcovecchio's Theorem 1.1 (tagged `External input` in §3 line 74).
   - Similarly, line 109 is headed `**Paper proof, origins and smoothness.**` and asserts base-4 normality of $4S + 1/3$ (*"Its normality still follows from the normal core and the fixed orbit of $1/3$"*) without repeating the `External input` tag for the normal core (which line 113 immediately below does include).
   - *Fix:* List Krisman, Stoneham normality (for §4 shifted clocks and §5 control normality/nonnormality), and Marcovecchio (§3 packet-group counts) together in line 194's `External input` sentence, and qualify the $4S + 1/3$ normality clause in line 109 as using the Stoneham normal core (`External input`).

3. **Minor 3 — Explicit feasible range $\eta \le \log_2 3$ omitted in the two-sided entropy-deviation bound (`w2-ex-log-ab-astra.md:90`).**
   - While §4 Item 2 (line 85) carefully states the feasible upper bound $\eta \le \log_2(4/3)$ for an entropy surplus (since $H(C_j \mid L_j) \le \log_2 4 = 2$), §4 Item 3 (line 90) states the two-sided bound $g^{-1}(\eta)/\max(16/3, 1/\rho)$ for *"a fixed entropy deviation of **either sign** of size $\eta$"* without stating the feasible upper bound $\eta \le \log_2 3$ for a deficit (and noting $\log_2 3 < 2 = g(3/4)$ so $g^{-1}(\eta) \in (0, 3/4)$ is well-defined and $g^{-1}(\eta)/\max(16/3, 1/\rho) < 9/64 < 1/4$ covers the $1 - D_N \ge 1/4$ branch).
   - *Fix:* Add one parenthetical phrase in line 90 specifying feasible $\eta \le \log_2(4/3)$ for a surplus and $\eta \le \log_2 3 < 2 = g(3/4)$ for a deficit.

### Nit

1. **Nit 1 — Minor notation self-containment & open-benchmark cross-reference (`w2-ex-log-ab-astra.md:16, 107, 194`).**
   - Line 16 introduces "The genuine count $H_I(j)$" without displaying the defining formula $H_I(j) = \#\{n \in I : C_{n,j} = L_{n,j}\}$ (relying on the B1 link).
   - Table row 8 (line 107) writes $J_\ell$ before the symbol $\ell$ is introduced in §6 (whereas §§1–2 write $J_i$).
   - Line 194 accurately keeps literal native recurrence, positive density, fixed discrepancy gap, and normality `Open`, and could explicitly mention `OB-12` (the base-4 $\ln 2$ occurrence benchmark) alongside them as remaining open with zero benchmark status changes.

2. **Nit 2 — Summary counts not echoed to exchange stdout & minor loop-invariant check (`w2-ex-log-ab-astra.md:148, 154`; `scripts/phase60_w2_ex_log_ab_astra.py:470`).**
   - While `scripts/phase60_w2_ex_log_ab_astra.py` independently recomputes and asserts the per-row separation flags on $B_{243}, B_{729}$ (lines 455–459) and checks `false_hits == [(243, 422), (2187, 5168)]` (line 253), the per-window subtotals $Z_{W_{243}}(1/5, 4/17) = (20, 18)$, $Z_{W_{729}}(1/5, 4/17) = (56, 52)$, and the forward labels `2, 1, 2, 2` at `(2187, 5168)` are not printed in the exchange script's stdout (they come from the sealed Hail JSON / `phase60_hail_log.py` and were independently verified here).
   - Line 470 of `scripts/phase60_w2_ex_log_ab_astra.py` checks the loop-invariant condition `delta[1] < 0 or delta[0] > 0` on every iteration `k < size`; harmless and exact, but could be checked once outside the `k` loop if the script is ever revised.

---

## 4. Verdict

**`Accept with minor fixes`.**

The mathematical content, exact rational derivations, Cantor limiting laws, and dual-mode exact replay of `notes/phase60/w2-ex-log-ab-astra.md` and `scripts/phase60_w2_ex_log_ab_astra.py` are completely sound (0 Critical, 0 Major). No code edits or mathematical re-work are required; only three small prose/evidence-label clarifications in `notes/phase60/w2-ex-log-ab-astra.md` (Minor 1–3) are recommended before promotion.

*Cross-provider AI review is not independent human peer review.*
