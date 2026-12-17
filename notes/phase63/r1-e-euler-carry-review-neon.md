# Phase 63 Wave I Cross-Provider Skeptical Audit: W1-E-EulerCarry

- **Review lane:** `R1-E-EulerCarry-Neon`
- **Reviewer model / provider:** Gemini 4 Neon (XHigh) (Google / Antigravity harness)
- **Audited targets (read-only):**
  1. [`notes/phase63/w1-e-euler-carry-astra.md`](w1-e-euler-carry-astra.md)
  2. [`scripts/phase63_w1_e_euler_carry_astra.py`](../../scripts/phase63_w1_e_euler_carry_astra.py)
- **Repository / branch / base revision:** `eldernos/MathematicsResearch`, `research/phase-63-classical-digit-distribution`, `03e83e6d96c58511c3ecadd76b2fac546b3adad3`
- **Verdict:** **Accept with minor fixes** (`0` Critical, `0` Major, `2` Minor, `3` Nit)

Cross-provider AI review is internal review, not independent human peer review.

---

## 1. Audited Artifact Integrity & Independent Dual-Mode Replay

Both audited targets were verified read-only before and after replay for exact byte length, pure LF line endings (`0` CR bytes), and SHA-256 hashes.

| File | Bytes | CR bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase63/w1-e-euler-carry-astra.md` | 26,121 | 0 | `2bbd9c0c59d1d7e7de02baf305f3b66293b6eb0dd85c7685ae7f9e3dbb47752d` |
| `scripts/phase63_w1_e_euler_carry_astra.py` | 17,203 | 0 | `596514d56e45edf7200aff7c0070af6eea0012636cacdd259800b9017935fff1` |

### Dual-Mode Replay (Windows AMD64, Python 3.13.13)

| Command | Exit | Elapsed (ms) | Stdout bytes (CR) | Stdout SHA-256 | Stderr bytes | Stderr SHA-256 |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| `python -I -B scripts/phase63_w1_e_euler_carry_astra.py` | 0 | 7,309.5 | 999 (0) | `fff3373158dbae54fb6b20034a63d6e7dbf013b2d72f4504ab740cd6a68b22e4` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `python -I -B -O scripts/phase63_w1_e_euler_carry_astra.py` | 0 | 8,441.6 | 999 (0) | `fff3373158dbae54fb6b20034a63d6e7dbf013b2d72f4504ab740cd6a68b22e4` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

- Byte-identical stdout across `-I -B` and `-I -B -O`: **confirmed** (`True`).
- Match against the note's Verification Receipt (lines 238–242): verifier byte count/SHA-256, stdout byte count/SHA-256, and stderr byte count/SHA-256 all match bit-for-bit.
- All 10 relative markdown links and anchor fragments in the note resolve cleanly to existing files/lines/headings.

### Independent AST & Exact-Arithmetic Audit

Independent `ast.walk(ast.parse(...))` inspection of `scripts/phase63_w1_e_euler_carry_astra.py` confirmed:

- **Imports:** `ast`, `sys`, `bisect.bisect_right`, `fractions.Fraction`, `pathlib.Path` only.
- **Forbidden constructs:** `0` `ast.Div` (including `/=`), `0` `ast.Assert`, `0` `float`/`complex` constants, `0` occurrences of `float`, `complex`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `globals`, `locals`, `open`, `math`, `cmath`, `decimal`, `numpy`, `scipy`, `mpmath`.
- **Negative fixtures & failure sentinel:** All 13 negative AST fixtures in `negative_tests()` trigger `ValueError`, and the active sentinel `check(False, "sentinel")` raises `ValueError("sentinel")` under both normal and `-O` execution.
- **Exponentiation check:** All 28 `ast.Pow` nodes were inspected. The only two negative exponents are `(1 - z * z) ** (-1)` (line 54) and `(4 * k + 2 + x + y) ** (-1)` (line 304); in both places the base is a `Fraction`, so Python returns an exact `Fraction` rather than a `float` (see Nit N1 on tightening `audit()` itself).

---

## 2. Independent Mathematical Rederivation

Every mathematical claim, identity, inequality, and numerical table entry in the note was independently rederived from raw definitions.

### 2.1 Section 1: Discrepancy Coefficient, Starts, Resets, and Terminal Loss

- **First-hit propagation:** At consecutive nonhits $j, j+1 < t(u)$, $|2m_j - m_{j+1}| \le 2f_j + f_{j+1} < 3s = 1$, forcing $m_{j+1} = 2m_j$. At $t = t(u)$, propagated magnitude $|2^t e - 2^{t-u} m_u| = 2^{t-u} f_u$ lies in $[s, 2s)$ for $t > u$ and $[s, 1/2] \subset [s, 2s)$ for $t = u$, giving $s 2^{u-t(u)} \le f_u < 2s 2^{u-t(u)}$ and $t(u) < 15u/8$ for every ordinary departure. **Verified.**
- **Universal every-start wait $t(u) \le 2u + O(\log(2u))$:** Taking the first Euler convergent denominator $q_i \ge 2Q$ ($Q = 2^u$), $q_i \ge 2Q > Q$ prevents $q_i \mid Q$; coprimality $\gcd(h_i, q_i) = 1$ then forces $|Q h_i - m q_i| \ge 1$ for every $m \in \mathbb{Z}$. Combined with $|q_i e - h_i| < 1/q_{i+1} \le 1/(2Q)$, this yields $f_u \ge 1/(2q_i)$. Since $q_{l+2} \ge 2 q_l$ gives $i = O(\log(2Q))$ and $a_i = O(i+1)$ gives $q_i = O(Q \log(2Q))$, $2^{t(u)-u} < 4s q_i$ yields $t(u) \le 2u + O(\log(2u))$. **Verified.**
- **Telescoping log-ratio bound (1):** With $p_0 = \lceil X^2 \rceil$, $K = \lfloor \log_2(N/(3X^3)) \rfloor - 1 = O(X)$, departures $p_0, \dots, p_{J-1} < N-1$, and stop $p_J \ge N-1$, all $J$ steps (including seed and terminal overshoot) satisfy $\log(p_{i+1}/p_i) \le \log(15/8) + O(1/X)$ if ordinary and $\le \log 2 + O(1/X)$ if exceptional. Summing gives (1) with error $O(J/X)$. Dividing by $J$ absorbs $O(J/X)$ into $o(1)$ without requiring an upper bound $J = O(X)$, and yields $J \gg X$. **Verified.**
- **Complementation & discrepancy bound (2):** For standard extreme interval discrepancy $D_N(e; 2)$ on $x_0, \dots, x_{N-1}$, taking complements maps intervals $[a, b) \subset [0, 1)$ and their complements bijectively onto half-open circular arcs $I \subset \mathbb{R}/\mathbb{Z}$, giving the exact identity $N(1 - D_N) = \inf_I (N\ell(I) + \#\{j < N : x_j \notin I\})$.
  - $\ell \ge X^3/N \implies N\ell \ge X^3$.
  - $\ell < X^3/N$ with no adjacent pair $x_m, x_{m+1} \in I \implies$ at least $\lfloor N/2 \rfloor \ge (N-1)/2$ indices outside $I$.
  - Otherwise $x_m, x_{m+1} \in I \implies f_m = \|x_{m+1} - x_m\| \le \ell \implies f_j \le \|x_j - x_m\| + \|x_m\| \le 2\ell$ for every $x_j \in I$.
  - By subadditivity $\|2y\| \le 2\|y\|$, every $j \in [t_i - K + 1, t_i]$ has $f_j \ge s 2^{j-t_i} \ge 2s 2^{-K}$. From $2^{K+1} \le N/(3X^3) = sN/X^3$ and $\ell < X^3/N$, $2^K \ell < s/2 < s$, so $f_j > 4\ell > 2\ell$ and $x_j \notin I$.
  - For $i = 0, \dots, J-2$, $t_0 - K + 1 \ge X^2 - O(X) > 0$, $t_{i+1} - K + 1 \ge p_{i+1} - K + 1 = t_i + 1$ (disjointness), and $t_i = p_{i+1} - K < N - 1 - K$ (so $t_i + 1 < N$). Dropping the terminal block $i = J-1$ yields $N(1 - D_N) \ge \min\{X^3, (N-1)/2, K(J-1)\}$. **Verified.**
- **Conditional coefficient (3):** Under $M_N \ge \rho J - o(J)$, $O_N \ge M_N$, $K/X \to 1/\log 2$, and $(J-1)/J \to 1$, (1) and (2) yield
  $$\liminf_{N\to\infty} \frac{N(1 - D_N(e; 2))}{(\log N)^2} \ge \frac{1}{\log 2 \cdot (\rho \log(15/8) + (1 - \rho)\log 2)}.$$
  The note rightly flags that the prose after Phase 62 (E4) (`notes/phase62/w1-d1-pi-euler-sol.md`, line 98) wrote `/\log N` instead of `/(\log N)^2`, matching Phase 61 (5). Independent 80-digit `decimal` evaluation confirms $\lfloor 10^8 / (\log 2)^2 \rfloor = 208136898$ ($\rho = 0$) and $\lfloor 10^8 / (\log 2 (\frac{1}{100}\log(15/8) + \frac{99}{100}\log 2)) \rfloor = 208330873$ ($\rho = 1/100$). **Verified.**

### 2.2 Section 2: Self-Contained Proof of Euler's CF, (E1)–(E3), and Geometric Control

- **Self-contained Euler CF derivation (eliminating Phase 62's `External input`):**
  For $I_j = \frac{1}{j!}\int_0^1 [x(1-x)]^j e^x\,dx$, direct integration gives $I_0 = e - 1$ and $I_1 = 3 - e$. For $j \ge 1$, two integrations by parts (both boundary terms vanish at $0, 1$ since $j \ge 1$) together with $(1 - 2x)^2 = 1 - 4x(1-x)$ yield
  $$I_{j+1} = -\frac{1}{j!}\int_0^1 [x(1-x)]^j(1-2x)e^x\,dx = \frac{1}{j!}\int_0^1 \big(j[x(1-x)]^{j-1}(1 - 4x(1-x)) - 2[x(1-x)]^j\big)e^x\,dx = I_{j-1} - (4j+2)I_j.$$
  Induction gives $D_j e - E_j = (-1)^j I_j$, and $0 < x(1-x) \le 1/4$ on $(0,1)$ gives $0 < I_{j+1} \le I_j/(4j+4)$. Induction on the regular CF recurrence $C_i = a_i C_{i-1} + C_{i-2}$ from $C_0 = (2,1) = (V_1+V_0)/2$, $C_1 = (3,1) = V_1$ with $a_{3j-1} = 2j, a_{3j} = a_{3j+1} = 1$ gives $C_{3j-1} = (V_{j+1}-V_j)/2$, $C_{3j} = (V_{j+1}+V_j)/2$, $C_{3j+1} = V_{j+1}$, adjacent determinant $h_i q_{i+1} - h_{i+1} q_i = (-1)^{i+1}$, strict mediant nesting $J_{i+2} \subset \operatorname{int}(J_i)$ shrinking to $\lim E_j/D_j = e$, strict opposite-side bracketing, $|q_i e - h_i| < 1/q_{i+1}$, and irrationality of $e$.
  **Audit assessment of the Euler-CF external-input checklist item:** Because §2 genuinely proves Euler's CF and every Padé/convergent property used anywhere in the note from basic single-variable calculus of $e^x$, Euler's CF is **not** an unproved `External input` in this note (see Minor M2 for minor exposition polish). **Verified.**
- **(E1)–(E3) and geometric control:** Because $(c - \gamma_v, c + \gamma_v)$ is open, $I \cap (c - \gamma_v, c + \gamma_v) \ne \varnothing \iff \ell - \gamma_v < c < H + \gamma_v$ for every nonempty interval $I$ (open, half-open, closed, or singleton), giving the exact integer count (E3). For $K \ge 5$, $17^8 < 2 \cdot 16^8 \implies 2^{1/8} > 17/16 \implies (W/3)2^{1/8} > W/3 + W/48 \ge W/3 + 2/3$, admitting $c = \lceil W/3 \rceil$; for $K = 4, u \equiv 1 \pmod 8, u \ge 9, L = \lfloor 7u/8 \rfloor$, $10^8 > 2 \cdot 9^8 \implies (16/3)2^{1/8} < 160/27 < 6 - 2/27 < 6 - \gamma_v$ while $5 + \gamma_v < 16/3$. **Verified.**

### 2.3 Section 3: Signed Numerator Cutoff (5), Uniform Count (10), and $O(\log\log N)$ Barrier (11)

- **Identities and gap (4), (6), (7):**
  - $2Z = 2q(qe - p) = 2^{2n+1-u}(2^u e - m_u) = \epsilon 2^{2n+1-v} Y$, and $|Z| = 2^d (Y/W) < \frac{2}{3} 2^d < U$.
  - $E_k D_{k-1} - E_{k-1} D_k = 2\sigma$ ($\sigma = (-1)^{k-1}$), all $D_i$ odd, $\gcd(E_k, D_k) = 1$, $D_{k+1} I_k + D_k I_{k+1} = 2$.
  - For $j \ge 2$ (implied automatically by $k \ge 2$; see Nit N2), $D_j > 1$ is odd so $D_j \nmid q = 2^n$, hence when $q > 4UD_j$ ($k = j+1$), $1 \le |E_j q - D_j p| < D_j U/q + 2q/D_{j+1} < 1/4 + 2R \implies R > 3/8 > 1/4$. In both cases $1/4 \le R \le 4U$.
  - $a, b$ are odd; $2q = a D_k + b D_{k-1}$; induction gives $D_k D_{k-1}^{-1} \equiv \sigma \pmod 8$; for $n \ge 2$, $2q \equiv 0 \pmod 8 \implies b \equiv -\sigma a \pmod 8 \implies P = \sigma ab \equiv -a^2 \equiv -1 \pmod 8$.
  - $D_k I_k = 2/(4k+2+x+y)$, $2R = a + bx$, $Z = \sigma b R - \sigma R^2 D_k I_k$, $|b| < 4U + 0.8U < 5U$, $|a| < 8U + 0.8U < 9U$, $H_0 \le 9U$.
  - Algebraic expansion confirms exact cancellation of $b^2 x^2$ in (6). Under $H_0 \le k/4$ (so $k \ge 4$), denominator $(4k - 2 + z)(4k + 2 + x + y) < 20k^2 < 24k^2$; numerator has magnitude $\ge 4kH_0 - 7H_0^2 \ge \frac{9}{4} k H_0 > 1$ when $a^2 \ne b^2$, and $\ge (2 + y - z) b^2 > 1$ when $a^2 = b^2$. The upper bound in (7) holds with margin: $|2Z - P| \le \max(b^2 x, (a+bx)^2/(4k+2+x+y)) < H_0^2/(2k) \le 2H_0^2/k \le 162 U^2 / k$. **Verified** (also independently tested directly on literal $e$ departures $2 \le u \le 100$ with $n \ge 3$: 97/97 passed).
- **Cutoff (5) and (8):** Since (E1) at $v$ has width $2^v/(q_{i+4} q_{i+5}) < 2^{-7v/8}$ and contains both $Y$ and $I$, any feasible carry $c$ has $|Y - c| < \frac{5}{3} 2^{-7v/8} < 2 \cdot 2^{-7v/8}$, yielding (8). Under (5), $H_0 \le 9U < 128U \le k/4$, so (7) applies; equality $\epsilon 2^{2n+1-v} c = P$ violates the lower bound $1/(24k^2) > 1/(48k^2)$, while inequality violates the $2^{-r(c)}$ grid spacing since $162 U^2/k + 1/(48k^2) < (163/512) 2^{-r(c)} < 2^{-r(c)}$. Moreover, for every $K \ge 1, v \ge 1$, $\gamma_v < 2/3 \le W/3$ excludes $c \le 0$. **Verified.**
- **Uniform count (9)–(10):** Under $k \ge 512 U^2$ and the width bound of (5), $d \le -2$ gives $|2Z| < 1/3$ contradicting $|2Z - P| \le 162/512$ and odd $P$; $K \le d + 1$ gives $r(c) = 0$ and excludes all carries. Otherwise $T = 2^{K - d - 1} \le W$, and $0 < |\epsilon c - PT| \le AT$ ($A = 163 U^2/k < 1/3$) leaves at most $2\lfloor AT \rfloor$ residue classes modulo $8T$, each with at most $\lfloor W/(8T) \rfloor + 1$ elements in $[0, W]$, totaling at most $2AT(W/(8T) + 1) = \frac{1}{4} AW + 2AT \le \frac{9}{4} AW$. Since $\log D_j = j \log j + O(j)$, $k \sim n/\log_2 n$. (See Minor M1 on harmonizing the abstract's "uniformly in $K$" with §3's "at growing widths".) **Verified.**
- **Whole-band $O(\log\log N)$ barrier (11) & converse:** For large $N$, $W/48 > 2$ ensures an odd carry $c$ in any passing lag band. Minimizing $2\max(0, d) + \max(0, K - d - 1)$ over $d \in \mathbb{Z}$ attains $K - 1$ at $d = 0$, forcing $k \ge 256 W \asymp N/X^3$. Since $k = O(u/\log u)$ and $u < N$, first $u \gg N/X^3 \implies \log u \sim X \implies u \gg N/X^2$. Every lag-passing departure advances to $v > 15u/8 - 1 + K \ge 15u/8$, permitting at most $O(\log(X^2)) = O(\log X) = O(\log\log N) = o(J)$ such departures regardless of intervening steps. The converse ($n \ge N/(2X^a)$, $0 \le d \le (2 - a - \eta)\log_2 X$, $0 \le a < 2$, $0 < \eta < 2 - a$) gives $256 W 2^d = O(N/X^{1+a+\eta}) \ll N/X^{1+a} \ll k$. **Verified.**

### 2.4 Section 4: Shifted Sparse Controls & Original `BA-285` Exclusion

- For $r_0 = 33/32$, $h_j = \lfloor \log_{r_0} j \rfloor$, $m_j = j - h_j$, $n_j = \lfloor \frac{6}{5} r_0^{h_j} 2^{m_j} \rfloor$, and $s_j \in \{n_j, n_j + \lfloor m_j/2 \rfloor - 6, n_j + \lfloor m_j/2 \rfloor\}$ ($j \ge 170$):
  - $h_{j+1} - h_j \in \{0, 1\}$, minimum gap $\ge 100$ ($\ge 0.0312\,s_j$), $t(u) \le 2u + O(1)$, Euler label ratio $\lambda / 2^{m_j} \in [12/11 - o(1), 9/8 + o(1)]$ avoids dyadic tubes and octaval annuli $[(8/7)8^a, (7/4)8^a]$ in all three residue classes $m_j \bmod 3$.
  - On interior departures $u = s_j + K - 1$, $\nu_2(m_u) = K - 1 \implies n = s_j$, actual carry $c = 2^{K-1}$ survives the orbit's own enclosures on consecutive doublings, and $O_N = O(\log\log N) \implies M_N/J \to 0$.
  - On original `BA-285` doublings, $d = 1 - e_j \in \{0, 1\}$, $U \le 2$, $r(c) = 0$, so (5) holds eventually regardless of $K$, excluding the original power carry for literal $e$.
  - On shifted doublings ($m_{j+1} = m_j + 1$), $d = 2\lfloor m/2 \rfloor - \lfloor (m+1)/2 \rfloor + B + 1 - e_j \in [\frac{m-3}{2}+B, \frac{m}{2}+B+1]$, giving $2^{m+2B-3} \le U^2 \le 2^{m+2B+2}$ and $r(c) = 0$ eventually, while $k/2^m \in [64/55 - o(1), 6/5 + o(1)] \subset (1, 2)$. Hence $B = -6$ satisfies $512 U^2 \le 2^{m-1} < k$ (rejected by (5)), while $B = 0$ satisfies $512 U^2 \ge 2^{m+6} > k$ (escapes (5)). **Verified.**

### 2.5 Section 5 & Section 6: Finite Certificates and Wave II Handoff

- **Complete literal chains ($N = 2^{14}, 2^{19}, 2^{20}$):**
  - Independent loop verification confirms `factorial_interval(m)` matches $(A_m, m!)$ identically ($1 \le m \le 200$), and an independent non-binary-splitting Taylor calculation at $m = 8{,}000$ reproduces the $N = 2^{14}$ chain `(5400, 5399, 2700, 16385, 4037622586)` identically.
  - Nesting bound for $B_0 = 2^{20}$: $q_i \ge 2^{(i-1)/2} \implies i \le 2B_0$; $q_{l}/q_{l-1} < 2B_0 + 20$ for $l \le i+7$; intervening convergent $h_{i+6}/q_{i+6}$ or $h_{i+7}/q_{i+7}$ separates both (E1) endpoints from $e$ by $> 1/(q_{i+5} q_{i+7}) > 2^{-2B_0}(2B_0+20)^{-12} > 1/m!$, placing (E2) strictly inside both (E1) intervals for every $j \le B_0$.
  - All 56 lag-passing local edges with $K \ge 5$ in `local_edges` ($u \in \{2, 5\}$, $5 \le K \le 32$) were independently inspected and confirmed to have genuinely exceptional departures $u$, so their rejection genuinely exercises carry exclusion at $v$ with nonempty departure-clipped interval $I$.
- **Compressed Padé index bracket in `sparse()`:** $4^a a! > a^a$ (by $\log(a!) > \int_1^a \log x\,dx = a\log a - a + 1$) and $4r + 3 < 8a$ give $a^a < D_{a+1} < (8a)^a$ for $a \ge 1$. With $T_0 = 2^{m_j}$, $(m_j+3)T_0 < s_j \implies D_{T_0+1} < q \implies j_{\mathrm{P}} \ge T_0 + 1 \implies k > T_0$, and $s_j < m_j(2T_0 - 1) \implies q < (2T_0 - 1)^{2T_0 - 1} < D_{2T_0} \implies j_{\mathrm{P}} \le 2T_0 - 1 \implies k \le j_{\mathrm{P}} + 1 \le 2T_0$. The script's width margin `8*(2*old+2-v+6+2*(old_m+1)) < 7*v` suffices for $2^{2n+2-15v/8} \le 1/(48k^2)$ via $48k^2 < 64(2T_0)^2 = 2^{6+2(\text{old\_m}+1)}$. **Verified.**
- **Section 6 DP and survivor equivalence:** $F_0 = F_1 = 0$, $F_{i+2} = \max(F_{i+1}, F_i + b_i)$ computes exact maximum matching $F_J = M_N$ on the $J-1$ edges $b_0, \dots, b_{J-2}$. For $k \ge 512 U^2$ and $h = \lfloor \log_2(k/(512 U^2)) \rfloor \ge 0$, $k \ge 512 U^2 2^{r(c)} \iff r(c) \le h \iff \nu_2(c) \ge \max(0, K - d - 1 - h)$. **Verified.**

---

## 3. Evidence Discipline Audit

| Label | Usage in Note | Audit Assessment |
| --- | --- | --- |
| `Paper proof` | Abstract (lines 5, 7); §1 (line 15); §2 (lines 53, 86); §3 (lines 94, 157, 171); §4 (lines 183, 204); §6 (line 252) | Properly scoped; includes self-contained proof of Euler's CF in §2. |
| `Conditional` | §1 (line 43); §6 (line 246) | Properly separates conditional discrepancy coefficient (3) and Wave II target `100 F_J >= J - 1`. |
| `Finite certificate` | §5 (lines 215, 227, 231) | Clearly limited to the stated finite horizons/ranges; explicitly notes full runs exercise early departure-clipping rejection and no digits of $e$ at $N = 2^{16384}$ are computed. |
| `External input` | None required | Verified: Euler's CF is proved from scratch in §2 rather than assumed. |
| `Open` | Abstract (line 9); §6 (line 258) | Explicitly preserves `OB-16`, `BC-16`, and `100 M_N >= J - 1` as open; explicitly states no benchmark change follows and cross-model review is not independent human peer review. |

---

## 4. Itemized Findings

### Critical
None.

### Major
None.

### Minor

1. **M1 — Scope mismatch between Abstract ("uniformly in the width $K$") and §3 ("at growing widths") for the excluded carry share (`notes/phase63/w1-e-euler-carry-astra.md`, lines 5 and 167):**
   - Line 5 states that in the range $2^{2\max(0,d)} = o(n/\log n)$, "the excluded share of individual integer carries in the first-hit band tends to one, uniformly in the width $K$."
   - §3 line 167 proves that (10) is $o(W)$ and concludes: "The lag-passing band has length at least $W/48$, so the excluded proportion tends to one at growing widths."
   - Two small precisions are needed to make line 5 and line 167 match seamlessly:
     1. If "first-hit band" means the clipped lag-passing band $[W/3, \min(2W/3, (W/3)2^{L+1-7u/8}))$, it can contain **zero** integers at $K = 4$ (as proved in §2), so the share requires $K \ge 5$ (whereas the unclipped first-hit band $[W/3, 2W/3)$ contains at least $\max(1, \lfloor W/3 \rfloor) \ge W/6$ integers for every $K \ge 1$).
     2. To justify uniformity over **all** $K \ge 5$ (not just growing $K$) in §3 line 167, add the one-line check that the lag-passing band contains at least $\max(1, \lfloor W/48 \rfloor) \ge W/96$ integers for every $K \ge 5$ (using $c = \lceil W/3 \rceil$ from §2 for $K = 5, 6$, and $\lfloor W/48 \rfloor \ge W/96$ for $K \ge 7$), so the surviving fraction is $\le 216 A = O(U^2/k) \to 0$ uniformly in $K \ge 5$ (noting also that $2^{2\max(0,d)} = o(n/\log n)$ automatically makes $2n + 2 - 15v/8 \le -7n/4 + O(\log n)$, enforcing the second inequality of (5) uniformly in $K \ge 1$).

2. **M2 — Minor exposition compression in §2's self-contained Euler CF proof (`notes/phase63/w1-e-euler-carry-astra.md`, lines 53–62):**
   - The proof is mathematically complete and genuinely removes Euler's CF as an external input. For complete reader transparency, explicitly noting the identity $(1 - 2x)^2 = 1 - 4x(1 - x)$ in the second integration by parts, clarifying "both boundary terms vanish for the power $j+1$" as "both integrations by parts have vanishing boundary terms at $0$ and $1$ for $j \ge 1$", and adding brief historical attribution (Euler 1744; Hermite/Cohn integral proof) would make §2 self-contained at publication polish.

### Nit

1. **N1 — Static `audit()` does not forbid negative exponents in `ast.Pow` (`scripts/phase63_w1_e_euler_carry_astra.py`, lines 14–26, 54, 304):**
   - Both uses of `** -1` in the script operate on `Fraction` instances and produce exact `Fraction` values (zero floats at runtime). However, Python's `int ** (-1)` yields `float` without an `ast.Div` node, so a future edit could slip a float past `audit()`. Replacing `x**-1` with `F(1, x)` (or explicitly rejecting negative exponents / `pow` in `audit()`) would close that static-audit gap.
2. **N2 — Explicit link between $k \ge 2$, $j \ge 2$, and $n \ge 3$ (`notes/phase63/w1-e-euler-carry-astra.md`, lines 100 and 120):**
   - Line 100 assumes $n \ge 2$ and $k \ge 2$, while line 120 states "We use $j \ge 2$ throughout the test." Since $D_1 = 1$, $D_2 = 7$, and $q = 2^n$, $j = 1$ forces $q \le 4 \le 4UD_1$ and hence $k = 1$; thus $k \ge 2 \implies j \ge 2 \implies n \ge 3$ automatically. Stating this one-line fact removes any appearance of an unstated jump from $k \ge 2$ to $j \ge 2$.
3. **N3 — Over-strong hypothesis "$K \ge 5$" on candidate range (`notes/phase63/w1-e-euler-carry-astra.md`, line 110):**
   - Line 110 writes "For $K \ge 5$ all candidates lie in $[1, W]$." Since $\gamma_v < 2/3 \le W/3$ and $2W/3 + \gamma_v < 2$ at $K = 1$ (and $< W$ for all $K \ge 2$), all feasible candidates actually lie in $[1, W]$ for every $K \ge 1, v \ge 1$.

---

## 5. Verdict

**Verdict: Accept with minor fixes.**

All core mathematical theorems, the self-contained Euler CF derivation, the signed numerator cutoff (5) and gap (6)–(7), the uniform residue count (10), the $O(\log\log N)$ whole-band obstruction (11), the discrepancy coefficient (3) (including the correction of Phase 62's single-log typo), the shifted sparse controls ($B = -6, 0$), and the exact finite certificates ($N = 2^{14}, 2^{19}, 2^{20}$ and compressed $N = 2^{16384}$ replay) are mathematically sound and independently verified. Resolving Minor M1 (and optionally M2 and N1–N3) will make the manuscript and verifier completely seamless.
