# Phase 42 Wave I Cross-Provider Review & Independent Verification (`R5-Lambert-Gemini`)

- **Reviewed commit:** `d9db5692590fbd60317ca33faad6d4eddc20f701` (branch `research/phase-42-arithmetic-optimization`, base ancestor `eb33c1803a9f890a88fc9037f0f5de27de94f154` verified).
- **Reviewed deliverables (`W1-EF-Lambert-Astra`):**
  - [notes/phase42/w1-lambert-astra.md](w1-lambert-astra.md) (221 lines)
  - [scripts/phase42_lambert_astra.py](../../scripts/phase42_lambert_astra.py) (522 lines)
- **Independent verifier:** [scripts/phase42_review_lambert_gemini.py](../../scripts/phase42_review_lambert_gemini.py) (stdlib exact `int`/`Fraction`/`math` arithmetic, zero floats, own strict AST audit).
- **Epistemic disclaimer:** **Cross-provider AI review is not independent human peer review.** Nothing in this review changes any benchmark status, registry entry, or Lean verification status. Neither reviewed file was modified.

---

## 0. Overall Verdict

| Deliverable | Overall Verdict | Critical | Moderate | Minor |
|---|---|---:|---:|---:|
| `W1-EF-Lambert-Astra` (`w1-lambert-astra.md` + `phase42_lambert_astra.py`) | **Sound with repairs** | **0** | **1** | **6** |

**Executive summary.** No **Critical** defect was found. Every theorem, proof mechanism, quantifier, rounding direction, and numerical certificate across §§1–7 survived adversarial line-by-line reconstruction and independent exact-arithmetic verification. In particular:
1. The flagship critical squarefree $E^*(2)$ discrepancy breakthrough ($D^+(E^*(2); 2) \le 0.994447110 < 0.995$), width-22,000 carry recovery ($\le 0.001609059$), width-36,000 carry recovery ($\le 0.000642566$), and combined gap-word bound ($10^g 1$, $1 \le g < 432$, $\ge 7.803 \times 10^{-12}$) are all mathematically valid and independently re-certified using a finer nonuniform stick-breaking mesh (`unit=128, step_div=768, 72-bit grid`) and a completely separate **forward** probability-propagation DP (giving even tighter bounds: $D^+ \le 0.994440814$, recovery $\le 0.001591129$ / $0.000631966$, combined gaps $\ge 8.744 \times 10^{-12}$). There is **zero circularity** with `GF-253`, `GF-258`, or Granville–Soundararajan Corollary 1.
2. The intrinsic collision-entropy rate equality ($H_2(D_w)/w - H_2(R_w)/w \to 0$) is airtight, cleanly distinguishes collision entropy ($H_2$) from Shannon entropy ($H_1$), and handles arbitrary carry–residue correlations and carry bursts via uniform polynomial tail decay.
3. The ordinary popcount enclosure ($1.339112146765 \le C \le 1.339114424099$), the updated $E(4), E(8), E(16)$ discrepancy ceilings (`0.873994035096`, `0.815649731172`, `0.797087751103`), and the simultaneous rectangular-plateau exclusion ($\liminf_N \Pr_N(\min_{0 \le t < L} B_{j+t} \ge h) > 0$, refining `BA-107`) are sound with all quantifiers verified.
4. The signed binary clamping ceilings ($f_1^+(E_+(2^{15})) \le 0.502541799$, $f_1^+(E_+^*(2^{14})) \le 0.506904887$) and the coupled source-disjoint recoding savings (including $> 9.1243 \times 10^{-26}$ per octal digit of $E_+(8)$ beyond the separate-source regime of `BA-118`) are sound and independently re-certified, including a direct full recomputation from Phase 39/40 `SELECTOR_BASELINES` (yielding even tighter `0.502537394` and `0.506904886`) and an independent `artanh`-based log enclosure (yielding $> 9.7559 \times 10^{-26}$).

The single **Moderate** finding (**M-1**) is a load-bearing omitted justification in §5: the squarefree ($k = 14$) companion penalty $C_0 \approx 2.6067$ (as opposed to the general $a = 1/2$ penalty $3$) depends on all retained atoms remaining **dyadic coins** $2^{-h}$ (or $0$) after virtual clamping; this holds for mark $n = 1$ because $\min(2^{-h_1}, 2^{-h_2}) \in \{0, 2^{-1}, 2^{-2}, \dots\}$, but the note never verifies it. The six **Minor** findings (**m-1**–**m-6**) cover external-input provenance clarity, hardcoded inherited literals, exposition polish, and AST-audit completeness. None changes any stated theorem or number.

---

## 1. Replay, Numeric Hygiene, and Link Audit

| Check | Result |
|---|---|
| `python -B scripts/phase42_lambert_astra.py` | Exit code **0**; prints `Exact-arithmetic AST audit passed`, all local checks, and `All certificates passed`. |
| `python -B scripts/phase42_review_lambert_gemini.py` | Exit code **0**; passes independent zero-float AST audit and all independent exact-arithmetic verifications. |
| Independent AST inspection of `phase42_lambert_astra.py` | **0** float/complex literals, **0** true divisions (`/`), **0** calls to `float`, `complex`, `math`, `getattr`, `eval`, `exec`, or dynamic imports. (See **m-5** for hardening the script's own AST audit.) |
| Relative link & anchor check on `w1-lambert-astra.md` | **15/15** links resolve to existing files and valid heading slugs (`exists=True, anchor_ok=True`). |
| Scope & benchmark hygiene | No Lean declaration claimed; no benchmark status changed; finite certificates and paper proofs separated; explicit disclaimer on line 20 that cross-model review is not independent human peer review. |

### Claim-by-claim numerical cross-check

| Claim (`w1-lambert-astra.md`) | Astra replay (`phase42_lambert_astra.py`) | Independent verifier (`phase42_review_lambert_gemini.py`) | Status |
|---|---|---|---|
| $E^*(2)$ directed floor $d \ge 0.386953985$ (lines 55) | `386953985e-9` | `387486349e-9` (finer mesh + forward DP) | Verified |
| $D^+(E^*(2); 2) \le 0.994447110 < 0.995$ (lines 6, 55) | `994447110e-9` | `994440814e-9 <= 0.994447110` | Verified |
| Recovery error at $w = 22{,}000$: $\le 0.001609059$ (lines 10, 56) | `1609059e-9` | `1591129e-9 <= 1609059e-9` | Verified |
| Recovery error at $w = 36{,}000$: $\le 0.000642566$ (line 56) | `642566e-9` | `631966e-9 <= 642566e-9` | Verified |
| Combined $10^g 1$ ($1 \le g < 432$) $\ge 7.803 \times 10^{-12}$ (lines 10, 57) | `7803e-15` | `8744e-15 >= 7.803e-12` (incl. `terminal < 4550e-19 < 46e-17`) | Verified |
| Popcount mean $C \in [1.339112146765, 1.339114424099]$ (line 114) | exact match | `[1.339112159610, 1.339114411164]` (prime split 509) | Verified |
| $C/2 - 1/2 \in [0.169556073382, 0.169557212050]$ (line 117) | exact match | strictly inside interval | Verified |
| $D^+(E(4); 2) \le 0.873994035096$ (line 123) | `873994035096e-12` | `873994032744e-12 <= 873994035096e-12` | Verified |
| $D^+(E(8); 2) \le 0.815649731172$ (line 123) | `815649731172e-12` | `815649729734e-12 <= 815649731172e-12` | Verified |
| $D^+(E(16); 2) \le 0.797087751103$ (line 124) | `797087751103e-12` | `797087749891e-12 <= 797087751103e-12` | Verified |
| $f_1^+(E_+^*(2^{14})) \le 0.506904887$, bands `{6: 1}` (lines 143, 167) | `506904887e-9` | delta `506904887e-9`; direct full recomputation `506904886e-9` | Verified |
| $f_1^+(E_+(2^{15})) \le 0.502541799$, bands `{6: 2, 7: 24}` (lines 142, 167) | `502541799e-9` | delta `502541799e-9`; direct full recomputation `502537394e-9` | Verified |
| Coupled $E_+(8)$ ($k=3, B=8, D=100$) saving $> 9.1243 \times 10^{-26}$ (line 201) | `91243e-30 < s < 91244e-30` | coarse `> 91243e-30`; `artanh` `> 97559e-30` | Verified |
| Coupled ($k=2,1; B=8$) & ($k=3,2,1; B=4$) savings (line 201) | all 5 strict floors pass | all 5 pass under both coarse and `artanh` log bounds | Verified |

---

## 2. Detailed Line-by-Line Mathematical Audit by Scope Area

### Area 1: Critical squarefree $E^*(2)$ crossing `0.995` (§1, note lines 22–55; script lines 62–173)

1. **Integer floor tapering (note lines 26–41).** Partitioning all sources $m \ge 1$ (retained and discarded) by nominal site $u(m) = m - \omega_{\le X^{1/u}}(m)$ relative to nominal suffix $(l, r]$ and physical trial $I = (l - L, r - b]$ (length $r - l - (b - L) \ge 1$ when nominal deficit $\ge b - L + 1$):
   - Sources with $u(m) \le l$ (retained or discarded) can enter $(l - L, \infty)$ iff $u(m) \le l < u(m) + L - T(m)$, charging exactly $(L - T(m))_+$ cuts per source, mean $\sum_{k=0}^{L-1} F_k(2^q)$. With `w = 750, ls = 12`, admissible left cuts are $l \in \{0, 12, \dots, 744\}$, count $\lfloor 749/12 \rfloor + 1 = 63$.
   - Retained sources in $(l, r]$ contribute $\le 1$ each to $S_I + Y_{r-b}$ (either $0$, $1$, or $2^{-h} \le 1/2$). Discarded sources in $(0, w]$ are excluded once for the entire window at cost $w \cdot 2^{-60}$.
   - Sources with $u(m) > r$ (retained or discarded) contribute at most $Q_{\text{right}}(r) := \sum_{u(m) > r} (\mathbf{1}_{v(m) \le r-b} + \mathbf{1}_{v(m) > r-b} 2^{-(v(m) - (r-b))})$. Outside left-crossing and discard exceptions, $S_I + Y_{r-b} \le Z_{(l, r]} + Q_{\text{right}}(r)$. Whenever $Q_{\text{right}}(r) < 1$, integrality of $S_I$ and $Z_{(l, r]}$ forces $S_I + c_{r-b} = \lfloor S_I + Y_{r-b} \rfloor \le Z_{(l, r]} < |I|$.
   - Summing a single source's right-cut charge over nominal distances $d = u(m) - r \ge 1$ yields exactly $(T - b)_+ + 2^{-(b - T)_+}$. Telescoping $2^{-(b-T)_+} = 2^{-b} + \sum_{k=1}^b 2^{-(b-k+1)} \mathbf{1}_{T \ge k}$ and substituting $\Pr(T \ge k) = M_{k-1} - M_k$ gives $\Lambda_b = 2^{-b}(1 + M_0) + \frac{1}{2} M_b + \sum_{i=1}^{b-1} 2^{-(b-i+1)} M_i$ with all coefficients strictly positive (verified algebraically and exhaustively on $1 \le b \le 20, 0 \le T \le 25$). Admissible right cuts for `w = 750, rs = 25` have count $\lceil 750/25 \rceil = 30$.
2. **Stick-breaking recurrence & nonuniform mesh `motion(q)` (note lines 43–51; script lines 65–109).**
   - Re-derived the stop-loss integral equation $u M_i(u) = \int_{u-1}^u M_i(t)\,dt + \int_0^{u-1} M_{i-1}(t)\,dt$ ($u > 1, i \ge 1$) directly from $\log m = \sum_{p^e \parallel m} e \log p$ and independently cross-checked via differentiation against $M_i(u) = \log u - i + \sum_{r=0}^{i-1} F_r(u)$ ($u \ge 1$), confirming $M_i$ is non-decreasing and identically zero on $[0, i+1]$.
   - Audited both branches (`y >= prev` and `y < prev`) of `motion(q)` for both CDFs (left-endpoint step envelope, non-increasing) and stop losses (right-endpoint step envelope, non-decreasing). Partial-cell subtraction `stop_areas[-1][b] - stop_areas[j][b] - last*stops[j+1][b]` uses the exact same right-endpoint value `stops[j+1][b]` that was integrated across $[x_j, x_{j+1}]$, leaving $(x_{j+1} - y)\,\text{stops}[j+1][b] \ge \text{GRID}\int_y^{x_{j+1}} M_b(s)\,ds$. The base logarithm uses $\int_{\text{prev}}^x dt/t \le (x - \text{prev})/\text{prev}$ starting at `prev = unit = 64` (exact mesh node). Cross-checked against uniform-mesh lower/upper brackets at $q = 1, 2, 3$ and against our finer nonuniform mesh (`unit = 128, step_div = 768, 72-bit grid`).
3. **Backward DP `reflected` and dead-state isolation (note line 53; script lines 126–144).**
   - Verified that `ext = ([values[0]]*15 if left_stride == 1 else [0]*15) + values + [values[-1]]` ensures that for `left_stride > 1`, paths that underflow below `-cap` or hit $Z \ge 16$ transition to `0` and are **never** resurrected at subsequent restart cuts `pos % left_stride == 0` (the restart step `row[:-bottom] = [row[-bottom]] * (-bottom)` resets only alive negative states).
   - Verified that every DP-winning path witnesses an admissible pair $(l^*, r)$ with $l^* \in L_{\text{grid}}, r \in R_{\text{grid}}, l^* < r$ and true unclipped deficit $\sum_{t=l^*}^{r-1}(1 - Z_t) \ge \text{need}$ (taking $l^*$ as the last reset $\le r$; downward clipping at `cap` can only lower the tracked deficit).
   - Verified `WEIGHTS` uses the odd partial sum $S_{25}(-1) < e^{-1}$ rounded down. Independently re-implemented via a **forward** state-distribution DP (`forward_reflected_dp`) and verified exact consistency on brute-force small paths and full parameters.
4. **Shared guard and arc test (note line 55; script lines 152–173).**
   - Physical trials lie in $(-L, w - b] = (-6, 716]$; the shared guard is $(w - b, w + \text{extra}] = (716, 756]$ (width $40$), so every trial plus the extended suffix through $756$ lies inside $(-6, 756]$ of total length $H = w + L + \text{extra} = 762$.
   - `raw_guard(40, 10, 16)` checks $1/8 + (2a + 5)/2^{16} < 1$ at $r = 48, a = 3200$, uses the even Bonferroni upper void polynomial $\sum_{i=0}^{48} (-10)^i/i! + \delta \sum_{i=0}^{48} 10^i/i!$ with valid upper bound $\delta \ge 2(r e_0 + 2^{-(4a - 2r - 2)})$ via $k!/L^k \le 2^{-\lfloor k/2 \rfloor}$, and adds left-crossing bound $M_{30}(2^{16})$.
   - Verified all 5 inequalities inside `path_error(750, 26)` from first principles, and confirmed the 32-hit doubling-arc test gives $D^+(E^*(2); 2) \le 0.994447110$ (finer independent mesh + forward DP: $\le 0.994440814$).
5. **No circularity & external-input audit.** Section 1 uses only: (i) Mertens' prime reciprocal / weighted sums, (ii) the one-source prime-factor stick-breaking limit (Billingsley 1972 / Buchstab–Mertens), (iii) Phase 40/41 whole-path retained factorial comparison (local Gaussian inversion + log-band Bonferroni CRT), and (iv) elementary directed-window and 32-hit arc lemmas. It supersedes `GF-253` without using any output of `GF-253`, has no connection to `GF-258` (ternary rays), and makes **zero use** of Granville–Soundararajan Corollary 1. (See **m-1** for external-input labeling polish.)

---

### Area 2: Carry recovery & prescribed gap words (§1, note lines 56–57; script lines 176–181, 448–462)

1. **Carry recovery at $w = 22{,}000$ and $w = 36{,}000$ (line 56; script lines 176–181).**
   - With $L = 0$, `left_stride = 1`, no left-crossing charge occurs (sources with $u \le l$ move only left). Any nominal suffix $(l, r] \subseteq (0, w]$ with deficit $\ge b + 1$ produces a nonempty physical trial $(l, r - b] \subseteq (0, w]$ with $S_{(l, r-b]} + c_{r-b} < r - b - l$ outside the discard and right-cut union bounds.
   - By the carry telescope $S_I + c_{r-b} = \sum_{x \in I} d_x + 2 c_l + \sum_{x = l+1}^{r-b-1} c_x$, at least one carry $c_x$ with $x \in \{l, \dots, r - b - 1\} \subseteq \{0, \dots, w - 1\}$ must be $0$. A zero carry anywhere in $\{0, \dots, w - 1\}$ resets the backward carry recurrence so $c_j^{[w]} = c_j$, leaving $0 \le c_j - c_j^{[w]} \le \mathbf{1}_{\text{busy}} + 2^{-w} c_{j+w}$ and upper mean error $\le \overline{\Pr}(\text{busy}) + 2^{-w}$.
   - Verified `path_error(22000, 36)` and `path_error(36000, 37)` from first principles and independently re-certified upper mean errors `0.001591129 <= 0.001609059` ($w = 22{,}000$) and `0.000631966 <= 0.000642566` ($w = 36{,}000$).
2. **Prescribed gap words $10^g 1$, $1 \le g < 432$ (line 57; script lines 448–462).**
   - Two adjacent 216-column trials $(0, 216]$ and $(216, 432]$, each with one checked right endpoint (`rs = 216`), $q = 25, b = 45, J = 7$, deficit threshold $53 = b + J + 1$.
   - Independently re-certified the inherited Phase 41 terminal bound `terminal(7, 124, 44, 14, 45, 52) <= 4.550e-16 < 46e-17` from scratch (confirming $(Z - 124)_+ \le \binom{Z}{44}/\binom{124}{43}$, `trim(44, 14)`, and `spill(14, 45, 52)`).
   - **Carry–boundary interaction check:** On each trial, the hard terminal test + directed-window lemma certifies a `01` transition in the **exact completed binary digits** $d_j$ of $E^*(2)$ inside $\{1, \dots, 216\}$ and inside $\{217, \dots, 432\}$, respectively (not approximate or raw transitions; carries from beyond $216$ or $432$ are fully accounted for by $Y_{r-b} < 2^7$ and the exact carry identity on $(l, r-b-J] \cup (r-b-J, r]$). Because the two 216-column blocks are disjoint, if $d_{i_1} d_{i_1+1} = 01$ ($i_1 + 1 \le 216$) and $d_{i_2} d_{i_2+1} = 01$ ($i_2 \ge 217$), taking $a = \max\{k \le i_2 : d_k = 1\}$ gives an exact completed word $1 0^g 1$ with $g = i_2 - a \in [1, 429] \subset [1, 431]$, and each realized occurrence can witness at most $430 - g < 432$ starts. Zero false transitions can be counted. Exhaustively checked on all 676 valid length-10 toy words. Independent verifier gives combined lower frequency $\ge 8.744 \times 10^{-12} \ge 7.803 \times 10^{-12}$.

---

### Area 3: Squared flux (§2) and intrinsic collision-entropy equality (§3) (note lines 59–105)

1. **$L^p$ flux inequality and fair-bit dependence (§2, lines 59–91).**
   - Verified the distinct-nominal-site $L^p$ flux inequality $\sum_j |F_j|^p \le \sum_m |d_m|^p$ ($p \ge 1$) by ranking left- and right-crossers by distinct positive distances at each cut and using monotonicity of $h^p - (h-1)^p$, plus exhaustive verification for $p \in \{1, 2, 3, 4\}$ over $\{-2, \dots, 2\}^5$ (3,125 shift vectors).
   - Verified the even-$p$ centered Turán–Kubilius moment expansion with cutoff $y = (3N)^{1/(2p)}$: squarefree products of $\le p$ primes $\le y$ satisfy $D \le (3N)^{1/2}$, total divisor-floor error is $O_p(N^{-1/2}(1 + L_N)^p)$, surviving centered primes appear $\ge 2$ times giving $O_p(L_N^{p/2})$, and the lattice shift $u_m = m - t$ covers $\{1, \dots, 2N\}$ exactly with zero boundary loss for $w \le N$.
   - Verified both the TV separation exponent $p/(2p+2) \to 1/2$ and the mutual-information bound $I(B; Y) \gg \lfloor w / \lceil K L_N \rceil \rfloor$ (using independence of $B^{(r)}$ blocks, subadditivity of conditional entropy, Chebyshev at $p = 2$, central-binomial anti-concentration, and data processing for $D_{\text{KL}}$). Verified the exact missing-statistic identity (line 86) and the periodic `0, 2` counterexample (real tails $4/3, 2/3$, mean carry $1/2$, block-sum error $\le 1$).
2. **Intrinsic collision-entropy rate equality (§3, lines 92–105).**
   - **Polynomial terminal carry tails (line 94):** Verified every step at fixed $s$, fixed $r > s + 2$, $q = \lceil 2 \log_2 K \rceil$, $b = q + \lceil (r+3)\log_2 K \rceil$: Phase 40 CRT holds for all large $K$, $\eta_q$ decays super-exponentially in $K$, $(Z - K)_+ \le \binom{Z}{r}/\binom{K}{r-1} \ll_r (Z)_r / K^{r-1}$ for $K \ge 2r$, Jensen with prefix majorant $N + O(\log(N + i + 2))$ transfers $(A_j - K)_+$ to $(Y_j - K)_+$, and Markov gives $\limsup_N \Pr_N(c_j > 2K) \ll_r (\log K)^r / K^r = O_s(K^{-s})$. (See **m-4(b)** for explicitly noting the trivial $K \mapsto \lfloor(K-1)/2\rfloor$ step to $\Pr(C \ge K)$.)
   - **Slice inequality (lines 96–103):** With $D = (R + C) \bmod 2^w$, splitting $p_D = \sum_{c=0}^{K-1} v_c + v_{\text{tail}}$ where $v_c(d) = \Pr(R = (d-c)\bmod 2^w, C = c)$, Minkowski + Cauchy–Schwarz + $\|v_{\text{tail}}\|_2 \le \|v_{\text{tail}}\|_1$ + shift invariance of $\ell^2$ norm + $\sum_c a_c^2 \le (\sum_c a_c)^2$ rigorously yields $\sqrt{J(D)} \le \sqrt{K J(R)} + \Pr(C \ge K)$, and symmetrically with $R, D$ swapped. Independently verified in exact rational arithmetic on adversarial correlated $(R, C)$ laws (including deterministic $C = -R \bmod 2^w$ concentrating $D$ at $0$, and heavy carry bursts).
   - **Collision entropy ($H_2$) vs Shannon entropy ($H_1$):** No confusion anywhere. Taking $K = \lceil J(R)^{-1/(2s+1)} \rceil$ gives $J(D) \le (\sqrt{2} + C_s)^2 J(R)^{2s/(2s+1)}$, hence $|\frac{1}{w} H_2(D) - \frac{1}{w} H_2(R)| \le \frac{1}{2s+1} + \frac{\log_2 A_s}{w}$ uniformly in cluster laws (and for prefix-limit-first $\liminf$/$\limsup$ via convergent subsequences before fixing $K$). Line 104 correctly cites $H_1 \ge H_2$ (Jensen on $-\log_2$) and verifies the two-copy right-to-left conditional difference test modulo local radices.

---

### Area 4: Ordinary Lambert $E(4), E(8), E(16)$ and simultaneous plateau exclusion (§4, note lines 106–135; script lines 198–273)

1. **Euler popcount mean $C$ and arc ceilings (lines 108–127; script lines 198–273).**
   - Verified every invariant of `pop_mean()`: exact local factors with geometric-excess tail $(t + 2) p^{-t}$ (strictly $\ge (t + 1 + 1/(p-1)) p^{-t}$ for $p \ge 2$), downward rounding + `sum(n.bit_count() for n in new)` charging $< 1$ tick per active or dropped state in `new`, exact ordering of `single` before `quiet` for $503 < p \le 10^6$, exact verification of $4(p-1) + 1 \le p(p-1)$ giving local upper popcount factor $1 + p^{-2}$, and the key saving identity:
     $$\mathbb{E}[s_2(A \cdot Y)] \le \mathbb{E}[s_2(A)]\mathbb{E}[s_2(Y)] - \Pr(E_1)\,\mathbb{E}[2 s_2(A) - s_2(3A)]$$
     which is valid because $2 s_2(n) - s_2(3n) = 2 s_2(n) - s_2(2n + n) \ge 0$ pointwise for every $n \ge 1$. Verified the tail beyond $10^6$ via $\sum_{p > 10^6} p^{-2} < 1/[2(10^6 - 1)]$.
   - Independently re-ran with prime split $p \le 509$ (instead of $503$), certifying $C \in [1.339112159610, 1.339114411164] \subset [1.339112146765, 1.339114424099]$, and independently re-evaluated all Phase 40 one-sided arc tests, confirming all three discrepancy ceilings `0.873994035096`, `0.815649731172`, `0.797087751103` (with even tighter independent upper bounds).
2. **Simultaneous raw-column plateau exclusion & `BA-107` refinement (lines 129–135).**
   - Verified every quantifier: for each fixed $k \in \{2, 3, 4\}$ (in fact any $k \ge 1$) and every fixed finite pair $h, L \ge 2$:
     - $u_0 = 2^{2^L - 2}$ is squarefull (since $2^L - 2 \ge 2$), and $m = u_0 s$ ($s$ odd squarefree) has $\tau(m) = (2^L - 1) 2^{\omega(s)}$, contributing $L$ consecutive raw bits at columns $q(m) - (L-1), \dots, q(m)$.
     - Phase 34 fixed-squarefull-part matching (`notes/phase34/many-source.md` §2) supplies $\ge d_{k,h,L} N$ source-disjoint $h$-tuples with common least-bit column $q(m)$.
     - Phase 41 truncation (`notes/phase41/w1-lambert-residues-sol.md` §5) chooses a fixed $q$ (depending on $k, h, L$, before $N \to \infty$) with discard loss $< d_{k,h,L}/2$, bounds surviving $h$-tuple count $Q_N(j) \le Z_N(j)/h$, controls $\mathbb{E}_N[Q_N^2]$ via order-2 factorial comparison, and applies Cauchy–Schwarz + $(L-1)$-column shift to obtain $\liminf_N \Pr_N(\min_{0 \le t < L} B_{j+t} \ge h) > 0$.
   - Tightness of $(B_j)$ (uniformly bounded first moment) transfers positivity of every finite rectangular pattern $(h, L)$ to every stationary prefix cluster law, excluding **every** stationary witness forbidding any single $(h, L)$ (including all bounded-height raw laws and all laws with uniformly bounded double-run lengths), while honestly noting it does not exclude countable/unbounded mixtures that assign positive probability to every finite $(h, L)$ pattern. (See **m-4(c)** for one minor wording clarification on discard density per source vs per column.)

---

### Area 5: Signed binary clamping (§5), coupled octal/quaternary recoding (§6), and fixed-stretch criterion (§7)

1. **Signed binary clamping (§5, note lines 137–168; script lines 274–295, 381–446).**
   - Audited the rolling-window `one_tag(u, last, mesh)` index arithmetic (`l0 = low[j]` at $n - \text{mesh} - 1$, `l1 = low[(j+1)%size]` at $n - \text{mesh}$, subtraction of `unit` at $k = 0$ in `l1[i-1] - unit`) and independently confirmed bit-for-bit agreement with a non-rolling explicit-array implementation (`stick_breaking_uniform`) at both `mesh = 128` and `mesh = 1024`.
   - Verified `negative_rates()` (capping intermediate products at $63$) agrees bit-for-bit with Phase 40/41 `mark_bounds()[1]` (capped at $1023$) on all 26 active odd marks $\le 63$ (only the 6 primes $41, 43, 47, 53, 59, 61$ have zero mass at exponent caps $e < 32, a \le 40$).
   - Proved $x_n(h + d) \ge 2^{-d} x_n(h)$ for all odd $n \ge 1, d \ge 0, \text{cap} \in (0, 1)$, hence $\sum_j \min(x_n(q - j), x_n(q' - j)) \ge 2^{-|W - W'|} L_n$ in both directions of shift, and confirmed pointwise separation of retention failure from displacement loss without any independence assumption.
   - Proved the superlevel-set dilation lemma $S(I_{\text{old}}) - S(I_{\text{new}}(n, m)) \ge ((r_0 - r_n) + (r_0 - r_m)) \max_d k_{nm}(d)$ via layer-cake integration on $A_\lambda \cup (A_\lambda - 1)$, verified the $1/2$ symmetrization (including exact handling of diagonal $n = m$), and verified `factor > 1` + dominance of Phase 41's computed upper bound over the true old envelope.
   - **Independent direct recomputation:** Recomputed the entire companion credit directly from Phase 39/40 `SELECTOR_BASELINES` (without trusting hardcoded `502700256` / `507045813`), first reproducing the exact Phase 41 baselines `502700256` and `507045813`, then reproducing the Phase 42 delta ceilings `502541799` and `506904887`, and finally computing the direct asymmetric-spread ceilings `502537394` ($k = 15$) and `506904886` ($k = 14$), both strictly below the claimed ceilings.
   - **Moderate finding (M-1):** For squarefree $k = 14$, the note omits the check that virtual clamping $\min(x_1(q-j), x_1(q'-j))$ preserves the dyadic-coin property required by the Phase 41 penalty $C_0 \approx 2.6067$ (see Section 3 below).
   - **External-input check:** Base-2 signed clamping uses only Billingsley/stick-breaking prime-factor limit, Mertens, and Phase 36–40 local Gaussian CRT — **zero** dependence on Granville–Soundararajan Corollary 1.
2. **Coupled source-disjoint collective recoding (§6, note lines 169–201; script lines 298–379, 510–517).**
   - **Pricing & phase direction:** Independently verified via Phase 40's two-state DP that effective octal negative prices $M' = (6, 5, 3)$ with $P = (1, 2, 4)$ produce the exact same optimal costs as original $M = (6, 12, 3)$ for all $n \le 512$ and all phases, satisfy the cyclic carry inequality $v_{i+1} \le 2 v_i$, and satisfy $\text{cost}(n, i, \ell) \equiv -n \cdot 2^i \pmod{2^\ell - 1}$ (and similarly for base-4 optimal ray $P = (1, 2), M' = (2, 1)$). Verified bit/phase orientation: as physical distance $d = E - q \ge 0$ increases (moving left toward more significant bits $2^{-q} = 2^{-E} \cdot 2^d$), phase $-q \bmod \ell = (-E + d) \bmod \ell$ advances $+1 \bmod \ell$, matching `local_caps` and `cost`.
   - **Capacity DP & brute-force check:** Brute-forced all $4^6 = 4{,}096$ multiplicity vectors through length 6 for both $\ell = 2, 3$ and all phases: 0 mismatches with `local_caps_ind`. Verified `cost(4, i, ell) < 4*cost(1, i, ell)` and subinterval saving-freeness.
   - **Source-disjointness & zero double-counting:** Nominal bins partition $\mathbb{Z}$, so sources in distinct bins are disjoint; within each bin, random-order selection keeps only tuples preceding all source-intersecting competitors, giving globally **source-disjoint** profitable groups even when physical spans overlap. Independent group replacements followed by multiset normalization (carrying equal signs at nonincreasing price via $v_{i+1} \le 2 v_i$ and cancelling opposite signs) cannot double-count any carry or overlap.
   - **Both lower bounds (`second` and `bounded`):** Verified Caro–Wei $R(\mathcal{S}) \ge S^2 / (S + H)$ and bin-level Cauchy–Schwarz $\mathbb{E}[R] \ge A^2/(A + U)$ where $U$ sums strictly over $1 \le t \le n - 1$ (excluding diagonal $t = 0$ already in $A$ and non-competing disjoint pairs $t = n$). Also verified the alternative `bounded` lower bound (where an "active site" is one belonging to a retained $n$-tuple, giving combined hit product $\le X^{2\gamma}$ for $e \cup \{x\}$; see **m-3**). Note that `second` beats `bounded` in all 6 certified cases.
   - **Relation to `BA-118`:** Confirms saving $> 9.1243 \times 10^{-26}$ per octal digit of $E_+(8)$ (and $> 9.7559 \times 10^{-26}$ using our tighter `artanh` log enclosure), improving Phase 41's $2.01 \times 10^{-28}$ by $> 450\times$ and breaking outside the separate-source pricing regime of `BA-118`, while remaining $\sim 24$ orders of magnitude below the $0.118194622$ separate-source deficit (honestly marked **Open** on line 201).
3. **Bounded fixed-stretch Fourier criterion (§7, note lines 203–221).**
   - Verified $d_{\mathbb{T}}(U_{j,w}, \{2^j x\}) \le 2^{-w} |T_{j+w}|$, uniform cell mismatch bound $O_k(2^{s+h-w} + h^{-1/32})$ (with $h - 1$ safely covering closed grid boundaries for $h \ge 2$), absence of dyadic-rational atoms via Portmanteau + shift invariance, and the necessary-and-sufficient odd-frequency cluster-diameter criterion $\mathrm{diam}(K_w(t)) \to 0$ (using $T_2$-invariance $\widehat{\mu}(2t) = \widehat{\mu}(t)$, conjugation, and continuity of dyadic cylinders under atom-free cluster laws, plus the $\ell$-aligned generalization with modulus factor $\le \ell$).

---

## 3. Classified Findings and Drop-In Repairs

### Critical

*None.*

### Moderate

**M-1. Omitted dyadic-coin preservation check for the squarefree ($k = 14$) virtual clamping penalty** (`notes/phase42/w1-lambert-astra.md`, lines 146–157, 165).
- *Issue:* Section 5 (line 165) reuses the Phase 41 squarefree residual penalty $C_0 = 1 + \sum_{h=1}^{12} (2^h - 1)^{-1} + 2 \cdot 2^{-12} \approx 2.6067$ (from `notes/phase41/w1-signed-octal-binary-astra.md` line 82), rather than the general $a = 1/2$ penalty $1 + a/(1-a) + (1-a)/a = 3$. That sharper penalty $C_0$ is valid **only** when every retained atom $x_s^{\rm ret}(j)$ is a dyadic coin $2^{-h}$ (or $0$), because its proof relies on weak majorization of dyadic coins summing to $< 1$ by $(1/2, 1/4, 1/8, \dots)$. Under virtual clamping, $x_s^{\rm ret}(j) = \min(x_1(q - j), x_1(q' - j))$, which **does** preserve the set $\{0, 2^{-1}, 2^{-2}, \dots\}$ (since $x_1(h) = 2^{-h}$ for $h \ge 1$ and $0$ for $h \le 0$), so the theorem and bound `0.506904887` are completely valid; however, omitting this one-line verification leaves a load-bearing hypothesis unchecked in the proof.
- *Drop-in repair (insert at the end of line 148 of `w1-lambert-astra.md`):*
  > For the squarefree companion ($n = 1$, $a = 1/2$), every shifted load $x_1(h)$ lies in $\{0, 2^{-1}, 2^{-2}, \dots\}$, so the clamped load $\min(x_1(q-j), x_1(q'-j))$ remains a dyadic coin (or zero), preserving the Phase 41 dyadic-coin penalty $C_0$.

### Minor

**m-1. Incomplete per-section external-input provenance labeling** (`notes/phase42/w1-lambert-astra.md`, lines 15, 24, 43, 157, 201).
- *Issue:* Mertens' theorem and Billingsley's prime-factor limit are named in the §6 header (line 15) and §2 (line 69), but §1 (line 24) and §5 (line 157) inherit them via internal links without explicit `**External input**` labels in §5. More importantly, in §6 (line 201), the collective saving $> 9.1243 \times 10^{-26}$ over the actual-phase separate-source sum needs only Mertens + local Gaussian CRT, whereas comparing it to the published octal deficit `0.118194622` inherits **Granville–Soundararajan Corollary 1** (arXiv:math/9911246v1) from `GF-252` for least-bit phase equidistribution modulo 3. Conversely, §§1–5 do **not** use Granville–Soundararajan Corollary 1 at all. Making that distinction explicit prevents provenance ambiguity.
- *Drop-in repair:* In §5 line 157, add "(External inputs: Mertens estimates and Billingsley's prime-factor limit via the linked Phase 40/41 companion proof; no Halász phase twist enters base two)." In §6 line 201, after `0.118194622 per digit`, add "(that published phase-averaged budget uses Granville–Soundararajan Corollary 1 as External input via GF-252, whereas the collective saving over actual-phase separate prices uses only Mertens and the tagged CRT comparison)."

**m-2. Inherited constants are hardcoded literals in `scripts/phase42_lambert_astra.py`** (script lines 258, 338, 417, 420, 459).
- *Issue:* The script hardcodes the Phase 39 occupancy floors (`930136115537`, `811922370593`, `709211905533` at line 258), the Phase 41 signed baselines (`502700256`, `507045813` at lines 417, 420), the Phase 41 $J = 7$ terminal bound (`F(46, 10**17)` at line 459), and $e < 87/32$ (line 338) without re-asserting them inside the script (unlike `phase41_cross_track_exploitation_astra.py` line 235 and `phase40_cross_track_exploitation_astra.py` line 380). Our independent verifier re-certified every one of these values from scratch.
- *Drop-in repair:* Add an inline `assert sum(F(1, fact(i)) for i in range(10)) + F(11, 10 * fact(10)) < F(87, 32)` in `sieve_degree`, add inline comments citing the exact source file and line for `occ`, `baseline`, and `46e-17` (or import/re-assert `terminal(7, 124, 44, 14, 45, 52) < F(46, 10**17)` as Phase 41 W3 did).

**m-3. Exposition clarity in §6: "active site" definition order and effective price cyclic inequalities** (`notes/phase42/w1-lambert-astra.md`, lines 171, 199).
- *Issue:* (a) On line 199, "uses at most $n + j$ active sites in a bin" introduces "active site" two sentences before clarifying ("that extra belongs to a retained tuple, so their combined hit product is at most $X^{2\gamma}$") that an active site means specifically a site belonging to at least one retained $n$-tuple in the bin. (b) On line 171, the effective octal negative prices $(6, 5, 3)$ and base-4 prices $(1, 2), (2, 1)$ both satisfy $v_{i+1} \le 2 v_i$ cyclically (and $((1,2),(2,1), h=1)$ is the Phase 40 optimal width-2 ray); stating this explicitly makes the normalization claim on line 199 immediately transparent.
- *Drop-in repair:* On line 199, write "Call a site *active* if it belongs to at least one retained $n$-tuple in the bin (so its single-site hit product is at most $X^\gamma$); consider bins with at most $n + j$ active sites." On line 171, add "Both the effective octal prices $(1,2,4),(6,5,3)$ and the base-four optimal ray $(1,2),(2,1)$ satisfy $v_{i+1} \le 2 v_i$ cyclically."

**m-4. Three brief one-line proof steps compressed in prose** (`notes/phase42/w1-lambert-astra.md`, lines 41, 94–102, 135).
- *Issue:*
  - (a) §1 line 41: explicitly noting that truncating the right-cut geometric tail at fixed depth $K$ restricts participating sources to $(X/2, X + K + O(\log X)]$ while adding at most $2^{-K}(1 + o(1))$ before sending $K \to \infty$ after $X \to \infty$ makes the shell-to-prefix boundary argument completely self-contained.
  - (b) §3 lines 94–102: line 94 proves $\Pr(c_j > 2K) = O_s(K^{-s})$ whereas line 99 uses $\Pr(C \ge K)$ (trivial rescaling $K \mapsto \lfloor(K-1)/2\rfloor$ absorbing $2^s$ into $O_s$); also for prefix-limit-first exponents (line 102), fixing $K = \lceil L_R^{-1/(2s+1)} \rceil$ along a convergent subsequence before letting $N_k \to \infty$ avoids any $N$-dependent $K$.
  - (c) §4 line 135: "discard density smaller than half the group density" does not state whether "discard density" is per source ($\eta_q$) or per column ($\eta_q/k$; since $k \ge 2$, $\eta_q < d/2$ is even stronger), and transferring $\liminf_N \Pr_N(\min_{0 \le t < L} B_{j+t} \ge h) > 0$ to stationary cluster laws implicitly uses tightness from $\sup_N \mathbb{E}_N[B_j] < \infty$.
- *Drop-in repair:* Add one clarifying clause at each of the three locations.

**m-5. Script AST audit completeness and minor dead-code / mesh-description nits** (`scripts/phase42_lambert_astra.py`, lines 12–34, 153; `notes/phase42/w1-lambert-astra.md`, lines 51, 55, 221).
- *Issue:*
  - (a) `audit()` (lines 12–34) does not ban `getattr`, `setattr`, `round`, `Decimal`, `compile`, `__builtins__`, or augmented power `**=` (`ast.AugAssign`), and line 221 of the note omits the standard script-local AST disclaimer (CPython `fractions.py` not scanned; exact floor division `//` allowed). Manual scan confirms none of these constructs appear in the script.
  - (b) In `raw_guard` (line 153), `r = 48 if inner <= 12 else 100` has an unused `else 100` branch (since `gap_certificate` implements its own order-104 guard inline with the sharper `fact(k)/lim**k` formula rather than `raw_guard`'s `2**-(k//2)` bound; note line 55 should also note that `raw_guard` upper-bounds the Phase 40 order-48 comparison error via $k!/L^k \le 2^{-\lfloor k/2 \rfloor}$).
  - (c) Note line 51 states "The other integral uses the preceding stop-loss level, already bounded at $x$." In `motion(q)` (lines 97–102), that holds when $y \ge \text{prev}$; when $y < \text{prev}$, it uses `stops[j+1][b-1]` (already bounded at `xgrid[j+1] <= prev`). Both are valid upper bounds.
- *Drop-in repair:* Expand `audit()`'s banned set to match Phase 41's `audit_zero_float` and check `ast.AugAssign`; remove the dead `else 100` branch in `raw_guard`; add the two-case sentence at note line 51 and the script-local AST scope sentence at note line 221.

**m-6. Heading numbering nit** (`notes/phase42/w1-lambert-astra.md`, line 12).
- *Issue:* Line 12 uses `## §6 Wave I structured header` (citing the Campaign IV §6 header template) right above `## 1.` and alongside `## 6. Source-disjoint collective recoding (F2–F3)`.
- *Drop-in repair:* Retitle line 12 to `## Wave I structured header (Campaign IV §6)`.

---

## 4. Independent Verification Summary

The standalone verifier [scripts/phase42_review_lambert_gemini.py](../../scripts/phase42_review_lambert_gemini.py) ran with assertions enabled (`python -B scripts/phase42_review_lambert_gemini.py`, exit code `0`) and verified:
1. **Strict AST audit:** zero floats/complex literals, zero true divisions, zero dynamic lookups (`getattr`/`eval`/`exec`), zero augmented powers.
2. **Stick-breaking one-source law:** cross-checked uniform-mesh lower/upper CDF brackets (`mesh = 256`), exact identity $M_b(u) = \log u - b + \sum_{r<b} F_r(u)$ at $u = 2, 4, 8$, and an independent finer nonuniform mesh (`unit = 128, step_div = 768, 72-bit grid`).
3. **Critical $E^*(2)$ certificates:** independently checked all 5 `path_error` inequalities from first principles, exhaustively verified the tapered right-cut leakage identity ($1 \le b \le 20, 0 \le T \le 25$), built an independent **forward** probability-propagation DP (verifying dead-state isolation against brute-force enumeration), re-certified `terminal(7, 124, 44, 14, 45, 52) <= 4.550e-16 < 46e-17` from scratch, exhaustively verified gap-boundary enclosure on 676 valid length-10 words, and certified:
   - $D^+(E^*(2); 2) \le 0.994440814 \le 0.994447110 < 0.995$,
   - width-22,000 recovery error $\le 0.001591129 \le 0.001609059$,
   - width-36,000 recovery error $\le 0.000631966 \le 0.000642566$,
   - combined $10^g 1$ ($1 \le g < 432$) frequency $\ge 8.744 \times 10^{-12} \ge 7.803 \times 10^{-12}$.
4. **Flux & collision-entropy inequalities:** exhaustively verified the $L^p$ flux inequality ($p = 1, 2, 3, 4$) across all 3,125 shift vectors in $\{-2, \dots, 2\}^5$, the periodic `0, 2` counterexample, and the correlated collision-entropy slice inequality $\sqrt{J(D)} \le \sqrt{K J(R)} + \Pr(C \ge K)$ on adversarial joint distributions.
5. **Ordinary $E(4), E(8), E(16)$:** independently ran the Euler popcount convolution at prime split $p \le 509$ (certifying $C \in [1.339112159610, 1.339114411164]$ and pointwise $2 s_2(n) \ge s_2(3n)$), independently evaluated the one-sided arc tests (certifying `0.873994032744`, `0.815649729734`, `0.797087749891` all $\le$ Astra's ceilings), and verified the squarefull-part plateau marks for $L = 2, \dots, 6$.
6. **Signed binary clamping:** independently built non-rolling uniform CDFs (`mesh = 128, 1024`), verified exact bit-for-bit equality of all 26 active negative mark rates $\le 63$ against Phase 40/41 `mark_bounds()`, verified $x_n(h + d) \ge 2^{-d} x_n(h)$ and the superlevel-set dilation inequality directly, reproduced Phase 41 baselines `507045813` / `502700256` from `SELECTOR_BASELINES`, reproduced Phase 42 delta ceilings `506904887` / `502541799`, and certified even tighter direct full-recomputation ceilings `506904886` ($k = 14$) and `502537394` ($k = 15$).
7. **Coupled source-disjoint recoding:** verified `neg_cost` against Phase 40's two-state DP with original prices $P = (1, 2, 4), M = (6, 12, 3)$ and base-4 prices $P = (1, 2), M = (2, 1)$ through $n = 512$, verified congruence mod $B - 1$, brute-forced `local_caps` through length 6 ($4^6$ vectors), verified the Caro–Wei inequality on sample hypergraphs, explicitly verified $e < 87/32$ and $\sum_{p>97} p^{-2} < 1/192$, and certified all 6 base-8 and base-4 saving floors under both Astra's coarse `exp_sum` log bound and an independent tighter `artanh` log enclosure (including $> 9.7559 \times 10^{-26} > 9.1243 \times 10^{-26}$ for $E_+(8)$).
