# Phase 59 Cross-Provider Skeptical Review: Track E (`R1-E-DirectPiE-Neon`)

- **Reviewer role:** Phase 59 `R1-E-DirectPiE-Neon` cross-provider skeptical reviewer
- **Branch / HEAD audited:** `research/phase-59-classical-digit-distribution` @ `2a5b64e0506d4ee2f386bba8f797b2d068c5f722` (mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`)
- **Audited files:**
  - `notes/phase59/w1-e-direct-pie-astra.md`
  - `scripts/phase59_w1_e_direct_pie_astra.py`
- **Verdict:** **Accept with minor fixes**

All main mathematical theorems, sharp constants, external-input attributions, open-problem boundaries, and finite replay certificates in `notes/phase59/w1-e-direct-pie-astra.md` survive independent re-derivation and exact local replay with **zero Critical and zero Major defects**. One minor discrepancy (`M-1`) is flagged where `log_handoff()` tests equation (8)'s lower bound using the looser upper-bound error constant `12` instead of the proved constant `9` (independently confirmed to hold with ample margin), alongside three small polish nits (`N-1`–`N-3`).

> **Review caveat:** This report is an automated cross-provider AI audit. Cross-provider AI review is **not** independent human peer review.

---

## Findings Summary

| Severity | Count | IDs | Summary |
|---|---:|---|---|
| **Critical** | 0 | — | None |
| **Major** | 0 | — | None |
| **Minor** | 1 | `M-1` | `log_handoff()` checks eq. (8)'s lower bound with constant `12` instead of `9` |
| **Nit** | 3 | `N-1`, `N-2`, `N-3` | `pi_test()` checks `1/(15(n+1)^2)` instead of `1/(64(n+1)^2)`; implicit `$T > 1$` in eq. (5) for non-integer `$d$`; base-3 wording for `$3^j$` and parenthesization of `$E_n^{-1}(E_n(c'_n - c_n))$` |

---

## 1. Audit of Euler's $e$ (Sections 1–4)

### 1.1 Scale law, doubling exclusion, and sharpness of $\kappa < (\log 2)/2$

Independently re-derived and verified every step:

1. **Ordinary CF triple & Padé denominators:** From $D_0 = D_1 = 1$, $D_{m+1} = (4m+2)D_m + D_{m-1}$ and Euler's ordinary CF $[2; 1, 2, 1, 1, 4, 1, 1, 6, \ldots]$ (`External input`: Euler E71), induction confirms $(q_{3m-1}, q_{3m}, q_{3m+1}) = ((D_{m+1}-D_m)/2, (D_{m+1}+D_m)/2, D_{m+1})$ for all $m \ge 1$. For $m \ge 1$, $4m+2 < D_{m+1}/D_m \le 4m+3$ (equality at $m=1$), yielding $\log D_m = f(m) + O(\log(2m))$ where $f(x) = x\log x + (\log 4 - 1)x$. Uniformly over $\lambda \in \{m, m+1, m+2\}$ of either selected column $q_k \le b^{\alpha u} < q_{k+1}$ ($A = \alpha\log b$), $Au = f(\lambda) + O(\log(2\lambda))$ (eq. (1)), hence $\lambda \gg_{b,\delta} X^2/\log X$ along the chain and $p_J = O_b(N)$.
2. **Uniform upper waiting envelope (eq. (2)):** Davis (1978, Theorem 1; `External input`) gives $t(p) \le 2p + O_b(\log(2p))$ at $q = a b^p$. Since $p_m < N$ for $m < J$ and $K \le X/\log b$, each step satisfies $p_{m+1} \le 2p_m + C_b X$. Iterating $r$ times gives $p_{i+r} \le 2^r p_i + (2^r - 1)C_b X < 2^r(p_i + C_b X)$ uniformly for all $r \ge 1$ (fixed or unbounded).
3. **Doubling-scale exclusion (eq. (3)):** With $|\lambda - T| \le \kappa T/\log T$ and $0 \le \kappa < (\log 2)/2$, Taylor expansion of $f$ ($f'(x) = \log x + \log 4$, $f''(x) = 1/x$) gives $|A p_i - f(T)| \le (\kappa + \varepsilon_N) T$ with a uniform $\varepsilon_N \to 0$ whenever $T \to \infty$ uniformly. For large $N$, $g_N(x) = f(x) - (\kappa + \varepsilon_N)x$ is strictly increasing on $[1, \infty)$. Using the exact identity
   $$f(2^r T) - 2^r f(T) = (r \log 2)\, 2^r T,$$
   the assumption $T' \ge 2^r T$ implies via $g_N(T') \ge g_N(2^r T)$ and (2) that
   $$r\log 2 \le 2\kappa + 2\varepsilon_N + \frac{A C_b X}{T}.$$
   Crucially, $2^r$ cancels completely from every term, and $T \gg_{b,\delta} X^2/\log X$ forces $X/T = O_{b,\delta}(\log X / X) \to 0$ uniformly, contradicting $r \ge 1$ and $2\kappa < \log 2$ for all large $N$ — simultaneously for fixed and unbounded $r$.
4. **Sharpness of $\kappa < (\log 2)/2$:** At $\lambda_1 = T + \kappa T/\log T$ and $\lambda_2 = 2T - 2\kappa T/\log(2T)$, Taylor expansion yields
   $$f(\lambda_2) - 2f(\lambda_1) = 2T(\log 2 - 2\kappa) - 2T\kappa\log 4\left(\frac{1}{\log T} + \frac{1}{\log(2T)}\right) + O_\kappa\!\left(\frac{T}{\log^2 T}\right),$$
   confirming the exact formula in §2. At $\kappa = (\log 2)/2$ the leading term vanishes and the second-order term is $\sim -4(\log 2)^2 T/\log T < 0$, dominating the $O(\log T)$ column/rounding errors and breaking the one-step scale obstruction. Confirmed in `scale_tests()` at `width in (1, 2, 8)` ($\kappa \in \{(\log 2)/4, (\log 2)/2, 2\log 2\}$) for $j = 6,\dots,11$.
5. **Unbounded odd cofactors:** The window $|\lambda - 2^j| \le \kappa 2^j/\log(2^j)$ places no bound on the odd part of $\lambda$. For example, $\lambda = 2^k(2^k+1) = 2^{2k} + 2^k$ enters every fixed $\kappa > 0$ tube around $2^{2k}$ for large $k$ with both 2-part $2^k \to \infty$ and odd cofactor $2^k+1 \to \infty$, realized by $v_2(q_{3\lambda-1}) = 2 + v_2(\lambda(\lambda+2)) = k+3$ ($k \ge 2$). Even odd $\lambda = 2^j+1$ lies in the tube.

### 1.2 Share caps ($1/3$, $1/4$, bounded multipliers) and vanishing share on extremal subsequences

1. **One-third cap for $2^j$:** On marked interior arrivals ($1 \le i < J$, both $p_{i-1}$ and $p_i$ exceptional), a gap $r \in \{1, 2\}$ forces $r$ exceptional steps ($p_i \to p_{i+1}$ for $r=1$; $p_i \to p_{i+1}$ and $p_{i+1} \to p_{i+2}$ by outgoing/incoming flags for $r=2$), yielding $p_{i+r} > (2-\delta)^r p_i$. Since $T'/T = (p_{i+r}/p_i)(1 + o(1))$ for fixed $r$, eq. (4) gives $(2-\delta)^r - o(1) \le T'/T < 2^r$. For $0 < \delta < 2 - \sqrt{2}$, $2-\delta > \sqrt{2} > 1$ and $(2-\delta)^2 > 2$, excluding both $r=1$ (no $2^a \in (1,2)$) and $r=2$ (no $2^a \in (2,4)$). Consecutive marks have gap $\ge 3$, giving $\limsup M/J \le 1/3$.
2. **One-quarter cap for $3^j$ ($0 < \delta < 2-\sqrt{3}$):** Here $(2-\delta)^2 > 3$. Gaps $r=1$ fail (4) as above; both $r=2$ and $r=3$ contain two distinct exceptional steps ($i$ and $i+r-1$, with intervening shifts nondecreasing when $r=3$), forcing $3 < (2-\delta)^2 - o(1) \le 3^{j'-j} < 2^r \le 8$, which contains no power of $3$. Gap $\ge 4$ gives $\limsup M/J \le 1/4$.
3. **Bounded multipliers $1 \le d \le H$ for $\ell \in \{3, 5\}$ at $\delta = 1/(5H)$:** Any $T'/T = d'\ell^a/d \in [1, 5]$ has reduced denominator $\le d \le H$ if $a \ge 0$, and $\le d\ell^{-a} \le d' \le H$ (since $T'/T \ge 1$) if $a < 0$. Hence $T'/T < 2^r \implies T'/T \le 2^r - 1/H$. At $\delta = 1/(5H) \le 1/5 < 2 - \sqrt{2}$, $(2-\delta) = 2 - 1/(5H) > 2 - 1/H$ and $(2-\delta)^2 = 4 - 4/(5H) + 1/(25H^2) > 4 - 1/H$, excluding both $r=1,2$ and giving $\limsup M/J \le 1/3$ uniformly in $H$.
4. **Vanishing share along optimal leading-constant subsequences (eq. (5)):** Dropping both exception flags, let $1 \le i_1 < \dots < i_M \le J-1$ be all interior indices falling in $\bigcup_{d \in D} \{|\lambda - d 2^j| \le \kappa d 2^j/\log(d 2^j)\}$ (assigning one center $T_m = d_m 2^{j_m} > 1$ per index). Because eq. (3) holds strictly ($T_{m+1} < 2^{r_m} T_m$, even when $T_{m+1} = T_m$ at $r_m = 1$) on the discrete ratio set $\{d'/d \cdot 2^a\}$, every consecutive gap satisfies the **error-free** bound $r_m \log 2 - \log(T_{m+1}/T_m) \ge \gamma > 0$, where $\gamma$ is the least positive residue of $\log d - \log d' \pmod{\log 2}$ over all ordered pairs (with $0$ represented by $\log 2$). Telescoping $M-1$ gaps loses no accumulated $o(1)$ error:
   $$\log(T_M/T_1) \le (i_M - i_1)\log 2 - (M-1)\gamma.$$
   Converting $\log(T_M/T_1)$ to $\log(p_{i_M}/p_{i_1})$ adds $\log(\log T_M / \log T_1) + O(1) = O(\log X)$ **once** for the entire sum (since $\log T_1 \ge \Omega(\log X)$ and $\log T_M \le X + O(1)$). Bounding $0 \to i_1$ and $i_M \to J$ by (2) and using $\log(p_J/p_0) = X - O(\log X)$ proves eq. (5): $X \le J\log 2 - (M-1)\gamma + O_{b,\delta,\kappa,D}(\log X)$ (and (2) alone covers $M \le 1$). Combining (5) with the inherited Phase 56/57 short-arc packing lower bound $\min(K(J-1), X^3, (N-1)/2)$ and $K/X \to 1/\log b$ confirms the `Conditional` coefficient $1/(\log b\,(\log 2 - \rho\gamma))$ when $\liminf M/J \ge \rho$ ($\rho\gamma < \log 2$), and unconditionally yields $M/J \to 0$ on every sequence attaining $1/(\log b\,\log 2)$.

### 1.3 45-offset carry exclusion around the 9 guarded edges (Section 4)

- **BA-264 provenance:** Independently replayed `scripts/phase57_w2_ex_euler_disc_sol.py` (`test_controls()`) and confirmed all six genuine adjacent-exception edges are identically `((6571, 13147), (6592, 13161), (6594, 13176), (6588, 13190), (6599, 13206), (6609, 13221))` with $N = 3^{40}$, $p_0 = 1932$, $K = 27$.
- **BA-259 derivation:** Verified $40\log 3 = 80\,\mathrm{arctanh}(1/2)$ enclosure certifying $p_0 = 1932, K = 27$; verified $\nu_{10} = 1128 < 1932 < 2159 = \nu_{11} - 1$, tail displacement $< 2 \cdot 3^{-2}/(1 - 3^{-2}) = 1/4$ at $\ge 2$ places before a spike, $2 x_{\nu_{j+1}-1} \in (2/3, 3/4) \subset (1/2, 3/4)$ giving first hit $\nu_{j+1}-1$ and edges $(\nu_j + 26, \nu_{j+1} + 26)$ for $j = 11, 12, 13$. Verified that `9 * 3**v < 3**(2*(next_spike - v))` is exact for $\frac{9}{4} 3^{v - \text{next\_spike}} < \frac{3}{4} 3^{-v/2}$, certifying strict $\delta = 1/2$ exceptional flags at all 6 endpoints.
- **Denominator-range veto & `EulerPrefix`:** Verified `factorial_block` + tail bound $\frac{n+2}{(n+1)^2} < \frac{1}{n}$ isolates 18,000 exact trits of $e$, and `EulerPrefix.phase(u)` rigorously encloses $2\cdot 3^u e$ at 18 trits ($\text{den} = 3^{18} = 387420489$). Verified $|Qh - mq| \ge q\|Qe\| - Q/q$ for $|e - h/q| < 1/q^2$, strict monotonicity of $\eta q - Q/q$, and $2\eta q_*^2 > B q_* + 2Q$ with $q_* = 4096\max(B, \lfloor\sqrt Q\rfloor+1)$ across all $9 \times 5 = 45$ offsets $u' \in [u-2, u+2]$ (minimum certified $\|Qe\| \ge 612388/387420489$), simultaneously covering every balance scale $\alpha \in (1/\sqrt{2}, 1)$ as well as independent reconstruction at $\alpha = 3/4$ (`2*abs(z) > B`).
- **Actual Euler chain:** Verified 96 jumps from $p_0 = 1932, K = 27$ ending at shift $4580$, max wait $2$, $0$ signed boxes passing, with $B/(2q) + Q/(qv) < 1/2$ (`B*v + 2*Q < q*v`) verified at every jump.

---

## 2. Audit of Circle Constant $\pi$ and Wave II Handoff (Section 5 & Handoff)

### 2.1 BBP coefficient/tail bounds, exact mod-16 test (6), and $\log N/\log(7.104) - O(1)$ lower bound

Independently re-derived every inequality:

1. **BBP bounds:** Decomposing $c_k = (\frac{4}{8k+1} - \frac{4}{8k+4}) + (\frac{1}{8k+4} - \frac{1}{8k+5}) + (\frac{1}{8k+4} - \frac{1}{8k+6})$ gives $0 < c_k < \frac{12+1+2}{64k^2} = \frac{15}{64k^2}$ for $k \ge 1$. Geometric summation gives $0 < \tau_n < \frac{15}{64(n+1)^2} \cdot \frac{1}{15} = \frac{1}{64(n+1)^2}$ for $n \ge 0$, and $\sum_{j \ge 1} j^{-2} < 2$ gives $\sum_{k \ge 1} c_k < 15/32$ and $\sum_{n \ge 0} \tau_n < 1/32$.
2. **Odd lcm and eq. (6):** Combining $-\frac{2}{8k+4} - \frac{1}{8k+6} = -\frac{3k+2}{(2k+1)(4k+3)}$ shows every reduced denominator $\operatorname{den}(c_k)$ and hence $E_n = \operatorname{lcm}_{k \le n}\operatorname{den}(c_k)$ is odd. Thus $h_n = H_n - r_n \in (-1/2, 1/2)$ strictly, and for all $n \ge 0$,
   $$|r_{n+1} - 16 r_n| = |16 h_n - h_{n+1} + c_{n+1}| < 8 + \frac{1}{2} + \frac{15}{64} < 9 \implies |r_{n+1} - 16 r_n| \le 8,$$
   so $|r_{n+1} - 16 r_n| = \operatorname{dist}(r_{n+1}, 16\mathbb{Z})$ (including at $\pm 8$). Writing $E_n r_n = A_n - [A_n]_{E_n}$ and using $A_n = 16 E_n H_{n-1} + E_n c_n \equiv E_n c_n \pmod{16}$ gives eq. (6): $r_n \equiv E_n^{-1}(E_n c_n - [A_n]_{E_n}) \pmod{16}$.
3. **Unconditional lower bound $C_N \ge \log N/\log(7.104) - O(1)$:** If $1 \le n < m$ are consecutive active rows ($r_k \equiv 0 \pmod{16}$ for $n < k < m$), then $|r_k - 16 r_{k-1}| \le 8$ and $16 \mid (r_k - 16 r_{k-1})$ force $r_k = 16 r_{k-1}$, so $r_{m-1} = 16^{m-1-n} r_n$. Accounting explicitly for **both** the BBP head rounding error $|h_{m-1}| < 1/2$ and the positive BBP tail $\tau_{m-1} < 1/(64 m^2) \le 1/256$ (for $m \ge 2$):
   $$\left|\pi - \frac{r_n}{16^n}\right| = \left|\pi - \frac{r_{m-1}}{16^{m-1}}\right| = \frac{|h_{m-1} + \tau_{m-1}|}{16^{m-1}} \le 16^{1-m}\!\left(\frac{1}{2} + \tau_{m-1}\right) < 16^{1-m}.$$
   Irrationality of $\pi$ forces infinitely many active rows and reduced denominators $q_n \to \infty$ (indeed $r_n \not\equiv 0 \pmod{16} \implies q_n \ge 16^n/8$) with $q_n \le 16^n$. By Zeilberger–Zudilin (2020; `External input`), $\mu(\pi) \le 7.103205334137\ldots < 7.103205334138 < 7.104 = 888/125 = \nu$, so eventually $16^{1-m} > q_n^{-\nu} \ge 16^{-\nu n}$, i.e., $m < \nu n + 1$. Rewriting as $n_{k+1} + (\nu-1)^{-1} < \nu(n_k + (\nu-1)^{-1})$ and iterating gives $N < n_{t+1} < \nu^t (n_1 + (\nu-1)^{-1})$, hence
   $$C_N \ge \frac{\log N}{\log(7.104)} - O(1).$$

### 2.2 Double-exponential BA-269 sparse control vs. literal $\pi$

- Under the inherited Phase 58 BA-269 packet rule ($[a, b)$ with $b = \lfloor 3a/2 \rfloor$, $M_a = \prod_{b < p \le 3a} p \mid E_{a-1}$, $V_n = 16^{n-a}\lfloor M_a 16^a(y-\pi)+1/2\rfloor/M_a$), every prefix coefficient lcm equals $E_n$ and every single-slot prime principal part ($3n < p \le 4n$) is preserved verbatim for **any** fixed real target $y$.
- For $y = 3 + \sum_{j \ge 0} 16^{-2^{2^j}}$ (or after copying a prescribed finite $\pi$-prefix and shifting the sparse tail), absolute summability $\sum_{k \ge 1} |c'_k| < \infty$ (equivalently Phase 58 eq. (8) plus $\tau_n \to 0$) gives $16^n y - H'_n \to 0$, while $\{16^n y\} \le 1/15$ eventually. Hence $H'_n + 1/2 - \lfloor 16^n y \rfloor = \{16^n y\} - (16^n y - H'_n) + 1/2 \in (0, 1)$ eventually, forcing $\lfloor H'_n + 1/2 \rfloor = \lfloor 16^n y \rfloor$ and therefore $r'_n \bmod 16 = d_n(y)$ exactly.
- Counting $2^{2^j} \le N$ yields $C'_N = \log_2\log_2 N + O(1)$ (vs. $\log_2 N + O(1)$ for the original $2^j$ target), cleanly separating the coefficient-lcm + single-slot-prime data retained by BA-269 from the unconditional $\log N/\log(7.104) - O(1)$ recurrence for $\pi$.
- Verified `sparse_bbp()` and `atan_interval()` soundness: outward integer rounding + alternating-series tail `(2*terms+1)*power > scale` certifies `lo/scale < pi < hi/scale`; `sparse_hi = sparse + Fraction(2, 16**512)` rigorously bounds both omitted tails ($\sum_{j \ge 9} 16^{-2^j}$ and $\sum_{j \ge 4} 16^{-2^{2^j}}$); rows $24\dots 107$ confirm exact `native_lcm == other_lcm`, 943 prime incidences, and `79` native / `2` BA-269 / `0` double-exponential active rows (independently checked native residues $r_{32} \equiv 5$, $r_{64} \equiv 9 \pmod{16}$, confirming why BA-269 has `79` differing rows).

### 2.3 Wave II Handoff (eqs. (7)–(8)) and Open-Problem Discipline

- **Eq. (7):** Triangle bounds on $|16h_n - h_{n+1} + c_{n+1}|$ summed over $0 \le n < N$ give $15T_N + |h_0| - |h_N| - \sum c_{n+1} \le W_N \le 17T_N - |h_0| + |h_N| + \sum c_{n+1}$. With $|T_N - S_N| < 1/32$, $|h_N| < 1/2$, $\sum c_{n+1} < 15/32$, the exact offsets are $15/32 + 16/32 + 15/32 = 46/32 < 3/2$ (lower) and $17/32 + 16/32 + 15/32 = 48/32 = 3/2$ (upper), confirming $15S_N - 3/2 < W_N < 17S_N + 3/2$. Using $C_N \le W_N \le 8 C_N$ and $D_{4N}(\pi; 2) \le 1 - S_N/(4N)$ confirms $\limsup C_N/N > 0 \iff D^-(\pi; 2) < 1$ and quantitatively $D^-(\pi; 2) \le 1 - \rho/68$ ($4 \times 17 = 68$).
- **Eq. (8):** For $L_n = \sum_{k=1}^{2n} 2^{2n-k}/k$, $R_n = \lfloor 3L_n + 1/2 \rfloor$, checked $3d_{n+1} < 1/2$ holds for all $n \ge 9$ ($3d_{10} = 177/380 < 1/2$, while $3d_9 = 53/102 > 1/2$). Even if $\eta_n = 3L_n - R_n$ attains $-1/2$, strict $\eta_n, \eta_{n+1} < 1/2$ yields $-5/2 < 4\eta_n - \eta_{n+1} + 3d_{n+1} < 3$, so $|R_{n+1} - 4R_n| \le 2$ unconditionally. With $3d_{n+1} < 9/(2s)$ and $3(4^n\log 2 - L_n) < 3/(2s)$, the exact error coefficients are $9/2 + 9/2 = 9$ (lower) and $15/2 + 9/2 = 12$ (upper), confirming eq. (8) and the $D^-(\log 2; 4) < 1$ handoff reduction on windows with $t - s \asymp s$.
- **Open-problem & evidence-label hygiene:** Confirmed throughout that positive upper density of nonzero residues (6), $D^-(\pi; 2) < 1$, $D^-(\log 2; 4) < 1$, `BC-08`, `BC-16`, `OB-07`, and `OB-16` remain explicitly **Open**, finite statistics are scoped strictly as finite measurements, and `External input`, `Paper proof`, `Conditional`, `Finite certificate`, and `Open` labels are cleanly separated.

---

## 3. Independent Exact Verifier Replay & AST Audit

Executed locally on Windows (never WSL) under CPython `3.13.13 | packaged by Anaconda, Inc. | [MSC v.1942 64 bit (AMD64)]`:

- `python -I -B scripts/phase59_w1_e_direct_pie_astra.py` — exit `0`, stderr `0` bytes, stdout `631` bytes (ASCII, LF-only, no CR).
- `python -I -B -O scripts/phase59_w1_e_direct_pie_astra.py` — exit `0`, stderr `0` bytes, stdout `631` bytes, byte-identical to `-I -B` mode.
- Script bytes verified unchanged before and after both executions (`14,266` bytes).

| Artifact | Size | Note SHA-256 | Independent Replay SHA-256 | Match |
|---|---:|---|---|---|
| `scripts/phase59_w1_e_direct_pie_astra.py` | 14,266 B | `9e261b2e874f3cd82f96b506db1a9284f91c7beed32a7a5c2ba88e28124ad8e5` | `9e261b2e874f3cd82f96b506db1a9284f91c7beed32a7a5c2ba88e28124ad8e5` | Exact |
| Stdout (`-I -B` and `-I -B -O`) | 631 B | `5d9bfda6de2c7643f2b5a8d63475a14bdfb8028a21edc28d6554cdbb51c748d9` | `5d9bfda6de2c7643f2b5a8d63475a14bdfb8028a21edc28d6554cdbb51c748d9` | Exact |
| Stderr (`-I -B` and `-I -B -O`) | 0 B | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact |

**Independent AST audit:** Walked `ast.parse(script_bytes)` independently of the script's self-audit:
- `ast.Div`: **0**
- `ast.Assert`: **0**
- `float` / `complex` constants, `Name`, `Attribute`, or `alias` nodes: **0**
- All imports exact/non-floating: `ast`, `bisect.bisect_right`, `fractions.Fraction`, `math.{isqrt, lcm, prod}`, `pathlib.Path`, `sys`.
- All 40 `ast.Pow` expressions use non-negative integer exponents; `pow` is called only as 3-argument modular inverse `pow(common, -1, 16)`.

---

## 4. Classified Findings

### Minor

- **`M-1` (`scripts/phase59_w1_e_direct_pie_astra.py:348-349` vs. `notes/phase59/w1-e-direct-pie-astra.md:193-197`):** Equation (8) states the asymmetric window estimate $3S - \frac{1}{2} - 9(t-s)/s \le W \le 5S + \frac{1}{2} + 12(t-s)/s$, and line 197 reports that the $2\,\mathrm{arctanh}(1/3)$ enclosure "checks (8) there." In `log_handoff()`, however, a single `error = Fraction(1, 2) + Fraction(12 * 29, 122)` is used on both sides (`3*upper - error <= weight <= 5*lower + error`), checking the looser constant `12` rather than `9` on the left-hand side. Independent check confirms the exact eq. (8) lower bound `3*upper - (Fraction(1, 2) + Fraction(9 * 29, 122)) ≈ 21.583 <= 34 = weight` holds with margin $> 12.4$. *Suggested fix:* Split into `lo_err = Fraction(1, 2) + Fraction(9 * 29, 122)` and `hi_err = Fraction(1, 2) + Fraction(12 * 29, 122)` (and refresh the replay SHA-256 receipts if modified).

### Nit

- **`N-1` (`scripts/phase59_w1_e_direct_pie_astra.py:306-308` vs. `notes/phase59/w1-e-direct-pie-astra.md:140`):** Section 5 sharpens the BBP tail bound to $0 < \tau_n < 1/[64(n+1)^2]$ (used to obtain $\sum_{n \ge 0} \tau_n < 1/32$ and the $3/2$ constant in eq. (7)), while `pi_test()` checks the older Phase 58 constant `15*(n+1)**2` instead of `64*(n+1)**2`. Tightening `15` to `64` aligns the finite check directly with §5.
- **`N-2` (`notes/phase59/w1-e-direct-pie-astra.md:100`):** For eq. (5), line 100 specifies "any finite nonempty set of positive multipliers $d$ and centers $T = d 2^j$, with the same width hypothesis." Because "the same width hypothesis" inherits $T > 1$ from §2 (line 64), the proof is valid for arbitrary finite $D \subset (0, \infty)$; writing "$T = d 2^j > 1$" explicitly avoids any reader hesitation when $d < 1/2$.
- **`N-3` (`notes/phase59/w1-e-direct-pie-astra.md:11, 150`):** (a) Line 11 states the $3^j$ one-quarter share cap "In base three", whereas the §3 index-spacing proof (line 98) is base-independent for all $b \ge 2$ (base 3 is only needed for the 3-adic valuation interpretation). (b) Line 150 writes `$E_n^{-1} E_n (c'_n - c_n)$ modulo 16`; explicit grouping `$E_n^{-1}\big(E_n(c'_n - c_n)\big)$` makes immediately visible that $E_n(c'_n - c_n)$ is an integer before modular inversion.
