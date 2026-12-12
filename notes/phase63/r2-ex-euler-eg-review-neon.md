# Phase 63 Wave II Cross-Provider Skeptical Audit (`R2-Ex-EulerEG-Neon`)

Cross-provider AI review is internal review, not independent human peer review.

## Metadata and Verdict

| Field | Value |
| --- | --- |
| Review ID / Role | `R2-Ex-EulerEG-Neon` (Wave II Cross-Provider Skeptical Audit) |
| Reviewer Model / Harness | Gemini 4 Neon (XHigh), Antigravity / T3 Code |
| Audited Deliverable / Author | `W2-Ex-EulerEG` (`Sol xhigh`) |
| Repository / Branch | `eldernos/MathematicsResearch`, branch `research/phase-63-classical-digit-distribution` |
| Baseline Git Revision | `03e83e6d96c58511c3ecadd76b2fac546b3adad3` |
| Audited Target 1 | `notes/phase63/w2-ex-euler-eg-sol.md` (`28,810` bytes, `0` CR bytes, SHA-256 `4d36c093ec2a2222d13136d1bf6a50b275191d820697e4250b8217ff13491aed`) |
| Audited Target 2 | `scripts/phase63_w2_ex_euler_eg_sol.py` (`17,048` bytes, `0` CR bytes, SHA-256 `18f5d3ec034b85396fc5c36581fc63d2fe45428a2e1a22e994ec1ad3afcc5c46`) |
| Lean Baseline Audited Against | `NormalityChecker/ComplementaryRadixBounds.lean` (`euler_smooth23_floor_five_halves` at line 2089; Lean `v4.36.0`) |
| **Verdict** | **Accept with minor fixes** |

## Summary Assessment

Every mathematical derivation, asymptotic estimate, sparse-control comparison, and finite exact verification in `W2-Ex-EulerEG` holds up under independent rederivation from raw inputs. The standalone Python certificate replays cleanly on both Hail Linux (`x86_64`, CPython `3.14.4`) and local Windows (`CPython 3.13.13`), matching the reported `333`-byte UTF-8 LF stdout SHA-256 `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0` byte-for-byte on Hail with zero stderr, pure LF source files, and a clean exact-arithmetic AST.

No **Critical** or **Major** mathematical or soundness defects were found. Three **Minor** issues should be fixed before Wave III consumption: (1) three of the four proposed Wave III Lean 4 declarations use the reserved Lean 4 keyword `λ` as a variable/binder name and fail to parse under Lean `v4.36.0`; (2) Section 1 places the unformalized explicit witness extraction (`C, G, J, Q` and its monotonicity proof) inside the `**Kernel-verified.**` paragraph alongside the existential Lean theorem `euler_smooth23_floor_five_halves`; and (3) `{c : ℤ}` is implicit in the two Euler Lean signatures despite appearing in no hypothesis, forcing explicit `(c := c)` at forward call sites.

---

## Itemized Findings

### Critical

- None.

### Major

- None.

### Minor

1. **M1 — Reserved keyword `λ` breaks Lean 4.36.0 parsing in three Wave III handoff signatures (`notes/phase63/w2-ex-euler-eg-sol.md`, lines 199, 204, 207, 209, 224, 229).**
   - `missCost` declares `(λ : ℝ)`, `windowDeficit_ge_missCost_of_le` declares `{λ : ℕ → ℝ}`, and `eulerAffine_windowDeficit_smooth23` declares `let λ := ...`.
   - In Lean 4 (`leanprover/lean4:v4.36.0`), `λ` is a reserved keyword (Unicode alias for `fun`), not a valid identifier. Direct compilation on Hail with `lake env lean --stdin` fails with:
     - `error: unexpected token 'λ'; expected '_' or identifier` (binder position),
     - `error: unexpected token 'λ'; expected '(', ':=', '[', 'rec', '{', '|', '⦃' or term` (`let` position).
   - **Required fix:** Rename `λ` to a valid Lean 4 identifier such as `lam` (or `c` / `f`) across `missCost`, `windowDeficit_ge_missCost_of_le`, and `eulerAffine_windowDeficit_smooth23`. Once renamed, all four signatures typecheck cleanly against Lean `v4.36.0` and `NormalityChecker.ComplementaryRadixBounds`.

2. **M2 — Evidence-label boundary in Section 1 bundles an unformalized explicit witness into `Kernel-verified` (`notes/phase63/w2-ex-euler-eg-sol.md`, lines 15–21).**
   - Line 15 opens with `**Kernel-verified.**` and accurately describes `euler_smooth23_floor_five_halves` (`NormalityChecker/ComplementaryRadixBounds.lean:2089`), which proves only an existential `∃ Q : ℕ, ...` using nonconstructive `exists_nat_gt` and `eventually_atTop.mp (tendsto_pow_const_div_const_pow_of_one_lt ...)`.
   - Lines 16–21 remain inside that same `**Kernel-verified.**` paragraph while presenting the explicit witness formulas $C = \lfloor 576/\epsilon \rfloor + 1$, $G \ge 5$ with $64 s (G+1)^4 < 2^{G+1}$, $J = \max(s+1, C, G)$, $Q = \max(7, D_{J+1})$ and the elementary monotonicity argument $(7/6)^4 < 2$. While that witness extraction is mathematically valid (verified line-by-line against Lean lines 2092–2148), it is not itself a kernel-verified Lean declaration.
   - **Required fix:** Split lines 16–21 into a separate `**Lean-supported paper proof.**` (or `**Paper proof.**`) paragraph so that `**Kernel-verified.**` covers strictly the existing Lean declaration.

3. **M3 — Uninferable implicit parameter `{c : ℤ}` in Wave III Euler signatures (`notes/phase63/w2-ex-euler-eg-sol.md`, lines 214, 222).**
   - In both `eulerAffine_scaledDist_smooth23` and `eulerAffine_windowDeficit_smooth23`, `c` is declared implicit in `{a c : ℤ}` even though `c` appears in none of the hypotheses (`hb`, `hsmooth`, `ha`, `hd`, `hε`, `hε'`). In forward `obtain ⟨Q, hQ⟩ := eulerAffine_scaledDist_smooth23 ...` steps (as directly encountered during our Hail Lean check), Lean cannot infer `c` and requires `(c := c)`.
   - **Recommended fix:** Make `c` explicit (e.g., `{a : ℤ} (c : ℤ)` or `(a c : ℤ)`), matching the explicit cofactor style of `euler_smooth23_floor_five_halves (s : ℕ)`.

### Nit

1. **N1 — Abstract phrasing "in any window" (`notes/phase63/w2-ex-euler-eg-sol.md`, line 3).**
   - The abstract states that the smooth-23 floor gives an explicit finite lower bound "in any window," whereas the nontrivial bound (2) in Section 2 requires start $m \ge P(s, b, \epsilon)$ and window length $N$ admitting some $K \ge 1$ under guard $(G)$ ($2K < N-1$ and $(b^{K+1}-1)K < (b-1)N$, so $N > \max(3, b+1)$). Tightening the abstract phrase to "in any guarded window beyond the cutoff" avoids overbroad reading.

2. **N2 — Undefined symbol $I_k$ in Section 1 (`notes/phase63/w2-ex-euler-eg-sol.md`, lines 44, 50).**
   - $I_k$ is used in $y_k = I_{k+1}/I_k$ and $D_k I_k = 2/(4k+2+x_k+y_k)$ without an inline definition. Adding a one-line definition $I_k = (-1)^k (D_k e - E_k) = \frac{1}{k!}\int_0^1 t^k(1-t)^k e^t\,dt > 0$ (matching `padeMoment k / k.factorial` in `NormalityChecker/ClassicalDigitObstructions.lean:168`) makes Section 1 self-contained.

3. **N3 — Non-ASCII stdout byte divergence on Windows (`scripts/phase63_w2_ex_euler_eg_sol.py`, line 395).**
   - Line 395 prints `signed Padé windows` (`U+00E9`) on default text stdout. On Hail Linux (UTF-8 + LF), stdout is exactly `333` LF bytes with SHA-256 `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0`. On Windows under `python -I -B` (`-I` ignores `PYTHONUTF8`), stdout defaults to `cp1252` (`\xe9`) + CRLF (`337` bytes, `5` CR bytes, SHA-256 `f8cd7c03d2dd40480414ea7c76a11e7e0188ea8efb4b6a2d5b2ea5eed9e671b5`), matching `333` bytes and `bc0a3dc...` only after transcoding `cp1252` to UTF-8 and `\r\n` to `\n`. Section 7 accurately attributes its table to Hail; using ASCII `Pade` (or forcing UTF-8/LF stdout if cross-OS byte equality is desired) would eliminate platform encoding sensitivity.

4. **N4 — Single-parity check of signed Padé identity (`scripts/phase63_w2_ex_euler_eg_sol.py`, line 300).**
   - `verify_signed_identity(columns, 35, q, pa, bracket)` exercises only the odd index $j = 35$ ($\sigma = +1$). Adding an even index (e.g., $j = 34$, $\sigma = -1$) would exercise both signs in the finite script; we independently verified both parities for $k \in \{2, 3, 10, 11, 34, 35\}$.

---

## 1. Independent Mathematical Rederivation

### 1.1 Shared Denominator, Explicit Witness, Signed Padé Identity, and Base-10 Exclusion (§1)

- **Cofactor and denominator transfer (verified exact):** For $b = 2^i 3^j \ge 2$, $x = (ae + c)/d$ ($a, c \in \mathbb{Z}$, $a \ne 0$, $d \in \mathbb{N}_{>0}$), $v_p = (b-1)b^p$, $s = |a|(b-1) \ge 1$, and $q_p = |a| v_p = s b^p = s 2^{ip} 3^{jp}$:
  $$\operatorname{sgn}(a)\,d\,(v_p x - k_p) = |a| v_p e + \operatorname{sgn}(a) c v_p - \operatorname{sgn}(a) d k_p = q_p e - P_a,$$
  with $P_a = \operatorname{sgn}(a)(d k_p - c v_p) \equiv -\operatorname{sgn}(a) c v_p \pmod d$. Since $A_p = b^p \|v_p x\| = b^p |v_p x - k_p|$ and $s b^p = q_p$,
  $$d s A_p = d |a|(b-1) b^p |v_p x - k_p| = q_p |q_p e - P_a| \ge q_p \|q_p e\|.$$
  No cofactor or $d$-scaling error enters: for $p \ge P(s, b, \epsilon) = \min\{p : s b^p \ge Q(s, \epsilon)\}$ and $0 < \epsilon < 5/2$, `euler_smooth23_floor_five_halves` gives $A_p > \lambda_\epsilon = (5/2 - \epsilon)/(ds) > 0$.
- **Base-10 exclusion (verified):** $10^p = 2^p 5^p$ has unbounded $5$-adic valuation as $p$ grows, whereas every instantiation of `euler_smooth23_floor_five_halves` fixes a single cofactor $s$ with bounded $5$-adic valuation. Base $10$ is properly excluded from the arithmetic transfer while kept inside the purely geometric bounds.
- **Explicit witness from `euler_smooth23_floor_five_halves` (verified sound, see M2 for labeling):** In `NormalityChecker/ComplementaryRadixBounds.lean:2092–2148`, `pade_general_half_integer` produces $j \ge J = \max(s+1, C, G)$ and invokes `hG` only at $k = j + 1 \ge G + 1$. Since $(k+1)^4 / 2^{k+1} < k^4 / 2^k \iff (1 + 1/k)^4 < 2$ holds for all integers $k \ge 6$ (`(7/6)^4 = 2401/1296 < 2`, while `(6/5)^4 = 1296/625 > 2`), requiring $G \ge 5$ and $64 s (G+1)^4 < 2^{G+1}$ guarantees $64 s (j+1)^4 < 2^{j+1}$ for all $j \ge J \ge G$. Likewise $C = \lfloor 576/\epsilon \rfloor + 1 > 576/\epsilon$ gives $576/(j+1) < 576/C < \epsilon$, $J \ge s + 1$ discharges `smooth_padé_nonzero`, and $Q = \max(7, D_{J+1})$ discharges `7 ≤ q` and `D (J + 1) ≤ q`.
- **Signed Padé identity (verified algebraically for all $k \ge 2$):** From $E_k D_{k-1} - E_{k-1} D_k = 2 \sigma$ ($\sigma = (-1)^{k-1}$), $D_k e - E_k = -\sigma I_k$, $D_{k+1} I_k + D_k I_{k+1} = 2$, $x_k = D_{k-1}/D_k = (4k-2+z_k)^{-1}$ ($k \ge 2$), $y_k = I_{k+1}/I_k$, and $2 r = 2 q_p / D_k = U + V x_k$, we independently rederived:
  $$2\sigma Z - U V = V(2r - U) - \frac{1}{2}(2r)^2 (D_k I_k) = V^2 x_k - \frac{(U + V x_k)^2}{4k+2+x_k+y_k} = \frac{(4k+2+y_k)V^2 - (4k-2+z_k)U^2 - 2UV}{(4k-2+z_k)(4k+2+x_k+y_k)}.$$
  Also verified that $\lambda_p^{\rm signed}$ is valid whenever both endpoints of $[L, H] \ni e$ fall in the same nearest-integer cell for $v_p (az+c)/d$ (convexity/monotonicity of affine maps keeps all interior points in $[k_p - 1/2, k_p + 1/2)$).

### 1.2 Finite Integer Profile, Phase Gain $\Phi_b(\theta)$, and Proportional Windows (§2)

- **Closed-arc identity and span lift (verified from scratch):** Sorting $0 \le y_0 \le \dots \le y_{N-1} < 1$, extreme interval discrepancy satisfies $N D = \max_j (j + 1 - N y_j) - \min_j (j - N y_j)$ (even with duplicates), and is attained by a closed circular arc of length $\ell \in [0, 1)$ with $W = M + N\ell$. Under $W < K$ and $(G)$ ($2K < N-1$, $(b^{K+1}-1)K < (b-1)N$), we have $M \le K-1$, $\ell < K/N$, $2M < N-1$ (forcing an adjacent hit pair $(q, q+1)$ and at least $3$ hits), $h + r \le M$, $t - p = N - 1 - h - r \ge N - 1 - M > 0$, and $g \le M - h - r + 1 \le K$. Lifting hits $y_n \in [\alpha, \alpha + \ell]$ and translating by $c/(b-1)$ where $c = b y_q - y_{q+1} \in \mathbb{Z}$ gives $(b-1)(b^d w_n - w_{n+d}) = (b^d - 1) z' + (b-1) b^d u - b(b^d - 1) z - (b-1) v$ with $z', u, z, v \in [0, \ell]$. The positive and negative coefficients each sum to $b^{d+1} - 1$, so $|b^d w_n - w_{n+d}| \le \frac{b^{d+1}-1}{b-1}\ell \le \frac{b^{g+1}-1}{b-1}\ell < 1$ under $(G)$, forcing $b^d w_n - w_{n+d} = 0$ along consecutive hits and hence $w_t = b^{t-p} w_p$ and $A_p(b^{t-p}-1) \le b^p(b-1)\ell$. Equations (1) and (2) follow immediately.
- **Phase term $\Phi_b(\theta)$ and gain over Wave I G (verified exact):** Writing $F_N(j) = j + C_N b^{-2j}$ with $C_N = \frac{\lambda N b^{N-m}}{b(b-1)}$, the term in (2) equals $F_N(j) - C_N b^{-(N-1+j)}$ with correction at most $C_N b^{1-N} = \frac{\lambda N}{(b-1)b^m}$. The continuous minimizer of $F_N$ is $x_* = z_N + a_\lambda$ with $F_N(x_*) = z_N + H_\lambda$, and for $j = \lfloor x_* \rfloor + i$ ($i \in \{0, 1\}$, $\theta = \{x_*\}$),
  $$F_N(j) - F_N(x_*) = i - \theta + \frac{b^{-2(i-\theta)} - 1}{2\ln b},$$
  giving $\Phi_b(\theta) = \min_{i \in \{0,1\}} [i - \theta + (b^{-2(i-\theta)} - 1)/(2\ln b)]$. Strict convexity gives $\Phi_b(0) = 0$ and $\Phi_b(\theta) > 0$ for $\theta \in (0, 1)$ (maximum $\approx 0.16885$ at $b=2$, $0.25801$ at $b=3$, $0.38548$ at $b=6$). Uniform continuity of $1$-periodic $\Phi_b$ plus continuity of $a_\lambda, H_\lambda$ establishes (4); since $\frac{1}{2}\log_b T \to \infty$ with vanishing step size, $\{\frac{1}{2}\log_b T + a_{\lambda_*}\}$ is dense in $[0, 1)$, producing subsequences with a fixed positive gain over $H_{\lambda_*}$ while preserving the additive liminf constant $H_{\lambda_*}$.
- **Proportional windows (verified):** With $m = \lceil \alpha T \rceil$, $N = \lceil \beta T \rceil - m$:
  - $\beta = 2\alpha \implies N - m \in \{-1, 0\}$ identically.
  - $\beta > 2\alpha \implies K = \lfloor \log_b N - \log_b \log_b N - 2 \rfloor$ satisfies $K b^{K+1} \le (\log_b N) \cdot \frac{N}{b \log_b N} = \frac{N}{b} < (b-1)N$, while $N - m = (\beta - 2\alpha)T + O(1)$ drives every $j < K$ profile term exponentially above $K$, yielding $W(m, N) \ge K$ eventually.
  - $\beta < 2\alpha \implies$ the $j = 0$ term is $O(N b^{N-m}) \to 0$.
- **Existing binary $9/2$ floor:** Confirmed kernel-verified in `NormalityChecker/ComplementaryRadixBounds.lean:1255` (`euler_dyadic_floor_nine_halves`).

### 1.3 Bounded-Centered Binary G Witness, Prefix Coefficient $1/4$, and Phase 53 Log-Star Strengthening (§3–§4)

- **Bounded-centered G witness (5) and E first hit (6) (verified exact):** For $b = 2, x = e$ and $B_T \le H$, taking $K = \lfloor \frac{3}{4}\log_2 T \rfloor$ puts $W_T < K$ for large $T \ge T_0(H)$, and the span inequality yields
  $$A_p \le \frac{2^{2h+1+r} u}{T(1 - 2^{-(t-p)})} \le \frac{2^{2H+1}}{1 - 2^{-(t-p)}} \cdot 2^{-(M-h)} \cdot u 2^{-2u}$$
  (using $h + r \le M \implies -2(M-h)+r \le -(M-h)$ and $W_T = \frac{1}{2}\log_2 T + B_T \le \frac{1}{2}\log_2 T + H$). Together with the positive floor $A_p \ge c_0 > 0$, this bounds $A_p \le C_H$, $M - h = O_H(1)$, and $u = O_H(1)$, whence $h = \frac{1}{2}\log_2 T + O_H(1)$.
- **First hit beyond $2T$ and reduced exponent (verified exact):** Whenever $\|2^p e\| < 1/3$, doubling preserves $\|2^{p+r} e\| = 2^r \|2^p e\|$ while $\le 1/4$ and jumps into $(1/3, 1/2)$ on the next step if in $(1/4, 1/3)$, giving $\frac{1}{3} \le 2^{\tau(p) - p}\|2^p e\| < \frac{2}{3}$, i.e., $\tau(p) = 2p - \log_2 A_p + O(1) = 2T + \log_2 T + O_H(1) > 2T$ eventually. Reducing $P_p = 2^g P_n$ ($P_n$ odd, $n = p - g$) gives $Z_p = 4^g Z_n$, $n \to \infty$ by irrationality of $e$, $g = O_H(1)$ by the positive floor at $n$, and $\tau(n) = \tau(p)$ since intermediate distances are $\le \|2^p e\| < 1/3$. Similarly, any E departing index $u \ge p$ whose nearest integer scales from $P_p$ satisfies $|2^j e - 2^{j-p} P_p| \le 1/4 < 1/3$ for $p \le j < u$, yielding $\tau(u) = \tau(p) > 2T$ and restart $v = \tau + K_{\rm E} > 2T$.
- **Whole-band E cutoff count (verified):** Since $\log_2 D_k \sim k \log_2 k$, $k_{\rm E} = O(u / \log u)$, so $k_{\rm E} \ge 256 W_{\rm E} \asymp 2T / X^3$ ($X = \ln(2T)$) forces $u \gg 2T / X^2$; steps multiplying $u$ by $\ge 15/8$ up to $2T$ fit at most $\log_{15/8}(O(X^2)) = O(\log\log T)$ times.
- **Prefix summation and $1/4$ coefficient (verified exact):** Any minimizing arc $A$ on $[0, N)$ partitions its misses and $N\ell$ additively over disjoint subwindows and leftover indices, proving $W(0, N) \ge \sum_r W(m_r, N_r)$. Summing $[2^j, 2^{j+1})$ for $0 \le j < k = \lfloor \log_2 N \rfloor$ gives
  $$W(0, N) \ge \sum_{j=0}^{k-1} W_{2^j} \ge \frac{\log_b 2}{4} k(k-1) - O(k) = \frac{(\ln N)^2}{4 \ln 2 \ln b} - O(\ln N),$$
  recovering $\frac{1}{4}(\log_2 N)^2$ in base $2$ (one quarter of E's coefficient $1$).
  - *Non-blocking remark (not an error in the note):* Section 4 specifically sums doubling windows $[2^j, 2^{j+1})$. Tiling $[1, N)$ with proportional windows of ratio $\gamma = \beta/\alpha > 2$ and applying Section 2's $W(m, N) \ge \log_b N - O(\log\log N)$ approaches $\frac{1}{2}(\log_2 N)^2$ as $\gamma \downarrow 2$ — twice the doubling-window sum, though still half of E's $1$.
- **Phase 53 log-star strengthening (verified exact):** By (5), $T \mapsto p(T) = T + \frac{1}{2}\log_2 T + O_H(1)$ has multiplicity $O_H(1)$ (as $T + \frac{1}{2}\log_2 T$ has step $> 1$). Combining with the exponential-gap count (`euler_bounded_scaled_exp_gap` in `NormalityChecker/ComplementaryRadixBounds.lean:1777`), $\#\{0 \le j < k : B_{2^j} \le H\} \le \#\{1 \le T \le 2^k : B_T \le H\} = O_H(1 + \log^*(2^k)) = O_H(1 + \log^* k) = o(k)$. Since $B_{2^j}$ is bounded below, $\liminf_{k\to\infty} k^{-1}\sum_{j<k} B_{2^j} \ge H$ for every real $H$, so $k^{-1}\sum_{j<k} B_{2^j} \to +\infty$. Writing $k = \log_2 N - \phi$ ($\phi \in [0, 1)$),
  $$\frac{W(0, N) - \tfrac{1}{4}(\log_2 N)^2}{\log_2 N} \ge \frac{k}{\log_2 N}\left(\frac{1}{k}\sum_{j=0}^{k-1} B_{2^j}\right) - \frac{2\phi + 1}{4} + \frac{\phi(\phi+1)}{4\log_2 N} \longrightarrow +\infty.$$
  And the excess profile $B_T = \sqrt{\log_2 T}$ indeed has finitely many starts below any $H$ while summing to $O(k^{3/2}) = o(k^2)$ on dyadic windows.

### 1.4 Shifted Sparse Control $x_0$ ($B = 0$) (§5)

- **Recurrence and block floor (verified exact):** For $r_0 = 33/32$, $h_j = \lfloor \log_{r_0} j \rfloor$, $m_j = j - h_j$, $n_j = \lfloor (6/5) r_0^{h_j} 2^{m_j} \rfloor$, $s_j = n_j + \lfloor m_j / 2 \rfloor$, and $x_0 = \sum_{j \ge 170} 2^{-s_j}$:
  - Gaps satisfy $s_{j+1} - s_j \ge 3$ for all $j \ge 170$ (at $j=170$, $h_{170}=166$, $m_{170}=4$, $n_{170}$ has 12 bits).
  - For $s_j \le p \le s_{j+1}-2$, $\{2^p x_0\} \in [2^{p-s_{j+1}}, \frac{8}{7} 2^{p-s_{j+1}}] \subset (0, 2/7)$, so $A_p \ge 2^{2p - s_{j+1}} \ge 2^{2 s_j - s_{j+1}}$. At $p = s_{j+1}-1$, $\{2^p x_0\} \in (1/2, 4/7)$, so $\|2^p x_0\| > 3/7 > 1/3$ and $2^{s_{j+1}-1}/3 \ge 2^{2 s_j - s_{j+1}}$ since $2(s_{j+1}-s_j)-1 \ge 5$.
  - On doublings ($h_{j+1} = h_j$), $m_{j+1} = m_j + 1$, $n_{j+1} = 2 n_j + e_j$ ($e_j \in \{0, 1\}$), and $2 s_j - s_{j+1} = 2\lfloor m_j/2 \rfloor - \lfloor (m_j+1)/2 \rfloor - e_j \in [(m_j-5)/2, m_j/2]$. On resets ($h_{j+1} = h_j + 1$), $m_{j+1} = m_j$, $s_{j+1}/s_j \to 33/32$, and $2 s_j - s_{j+1} \sim \frac{31}{32} s_j$.
  - Since $s_j \asymp j \cdot 2^{m_j}$ and $\log_2 s_j \sim j$, $2^{m_j/2} \asymp \sqrt{s_j / \log_2 s_j}$, and $p \asymp s_j$ uniformly on $[s_j, s_{j+1})$, giving $A_p(x_0; 2) \ge c_1 \sqrt{p / \log_2 p} \to +\infty$ (sharp on doubling spikes $p = s_j$, while keeping restricted approximation exponent $2$).
- **Doubling-window matching bounds (verified exact):** Feeding $\lambda = c_2 \sqrt{T / \log_2 T}$ and $K = \lfloor (7/8)\log_2 T \rfloor$ into (2) gives continuous minimizer $x_* = \frac{1}{2}\log_2 T + \frac{1}{4}\log_2 T - \frac{1}{4}\log_2\log_2 T + O(1) < K$ and $W_T(x_0; 2) \ge \frac{3}{4}\log_2 T - \frac{1}{4}\log_2\log_2 T - O(1)$. Conversely, at a doubling spike $p = s_j$ with $h = \lceil \frac{1}{2}\log_2(p A_p) \rceil$ and $T = p - h$, the upper tail arc of length $\ell = (2^{T-1-h}-1) A_p / 2^{T+h} < A_p / (2 \cdot 2^{2h}) \le 1/(2p)$ has $T \ell < 1/2$, proving $W_T \le h + 1/2 = \frac{3}{4}\log_2 T - \frac{1}{4}\log_2\log_2 T + O(1)$.
- **Escape from E's cutoff (verified exact):** At $p = s_j$ and $u = s_j + K_{\rm E} - 1$, $P_u = 2^{K_{\rm E}-1} P_{s_j}$ with $P_{s_j}$ odd, so reduced exponent is $p = s_j$, first hit is $\tau = s_{j+1} - 1$, carry is $c = 2^{K_{\rm E}-1}$, and $d_{\rm E} = 2 s_j - s_{j+1} + 1$. Checking all four $(m_j \bmod 2, e_j)$ cases on doublings gives $\min d_{\rm E} = (m_j - 3)/2 \ge 0$ (achieved for $m_j$ odd, $e_j = 1$), so carry-grid exponent $r(c) = 0$ and first threshold $512 \cdot 2^{2 d_{\rm E}} \ge 2^{9 + m_j - 3} = 2^{m_j + 6}$. Meanwhile, elementary bounds on $D_k$ yield $\log_2 D_{2^m + 1} < (m + 3) 2^m$ and $\log_2 D_{2^{m+1}} > m(2^{m+1} - 1)$ (using $4(k-1)/e \ge k/2$ for $k \ge 2$), while $s_j / 2^{m_j} \in (\frac{64}{55} j - 1, \frac{6}{5} j + o(1))$ with $m_j \sim j$. Thus $D_{2^{m_j} + 1} < 2^{s_j} < D_{2^{m_j + 1}}$ eventually, trapping the selected Padé index $k_{\rm E}$ strictly inside $(2^{m_j}, 2^{m_j+1})$, at least a factor of $32$ below $512 \cdot 2^{2 d_{\rm E}}$. Hence $x_0$ escapes E's sufficient cutoff while clearing every fixed positive floor on $A_p$ (including the smooth-23 floor).

### 1.5 Wave III Lean 4 Signature Audit (§6)

Audited against `NormalityChecker/ComplementaryRadixBounds.lean` (`euler_smooth23_floor_five_halves`, line 2089) using Lean `v4.36.0` on Hail (`lake env lean --stdin`, zero workspace modifications):

- **Verbatim syntax test:** Fails to parse on `missCost`, `windowDeficit_ge_missCost_of_le`, and `eulerAffine_windowDeficit_smooth23` due to reserved keyword `λ` (**M1**).
- **Renamed (`λ` → `lam`) faithfulness, non-vacuity, and axiom check:**
  - All four declarations typecheck cleanly.
  - `N - 1 - j` in `missCost` never truncates under `0 < K`, `2 * K < N - 1`, and `j < K` (since $N \ge 2K + 2 \ge 4$ and $N - 1 - j \ge K + 2 \ge 3$); denominators `((b : ℝ) - 1) * (b : ℝ) ^ (m + h)` are strictly positive for `2 ≤ b`.
  - Base $10$ is genuinely excluded by `hsmooth : b = 2 ^ i * 3 ^ j`; `i = j = 0` is excluded by `hb : 2 ≤ b`.
  - Independently constructed a complete, zero-`sorry` Lean 4 proof of `eulerAffine_scaledDist_smooth23` directly from `NormalityChecker.ComplementaryRadixBounds.euler_smooth23_floor_five_halves` (using local `distInt` witnesses since `distInt_eq_abs_integer` at line 2079 is `private`, exactly as noted in §6 item 2) and verified via `#print axioms`:
    ```text
    'eulerAffine_scaledDist_smooth23' depends on axioms: [propext, Classical.choice, Quot.sound]
    ```
  - Independently verified that `eulerAffine_windowDeficit_smooth23` reduces cleanly (with `hε' : ε < 5 / 2` supplying `0 ≤ lam` for denominator monotonicity in `h ≤ j'`) to `eulerAffine_scaledDist_smooth23` + `windowDeficit_ge_missCost_of_le`, while surfacing the uninferable implicit `{c : ℤ}` (**M3**).
  - Zero external mathematical premises are used or hidden in any signature.

---

## 2. Independent Dual-Mode Replay, Line-Ending, and AST Audit

### 2.1 File Integrity and Pure-LF Check

| File | Bytes | CR Bytes | SHA-256 | Matches Note |
| --- | ---: | ---: | --- | --- |
| `notes/phase63/w2-ex-euler-eg-sol.md` | `28,810` | `0` | `4d36c093ec2a2222d13136d1bf6a50b275191d820697e4250b8217ff13491aed` | N/A (self) |
| `scripts/phase63_w2_ex_euler_eg_sol.py` | `17,048` | `0` | `18f5d3ec034b85396fc5c36581fc63d2fe45428a2e1a22e994ec1ad3afcc5c46` | Exact match (§7) |

### 2.2 Dual-Mode Replay (`-I -B` and `-I -B -O`)

1. **Hail Linux (`x86_64`, CPython `3.14.4`, streamed read-only to anonymous `memfd`):**
   - `python3 -I -B`: exit `0`, stderr `0` bytes, stdout `333` bytes (`0` CR bytes), SHA-256 `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0`.
   - `python3 -I -B -O`: exit `0`, stderr `0` bytes, stdout `333` bytes (`0` CR bytes), SHA-256 `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0`.
   - Byte-identical across modes: `True`. Exact match to `w2-ex-euler-eg-sol.md` §7.
2. **Local Windows (`AMD64`, CPython `3.13.13`):**
   - `python -I -B scripts/phase63_w2_ex_euler_eg_sol.py`: exit `0`, stderr `0` bytes, stdout `337` bytes (`cp1252` + `5` CR bytes), SHA-256 `f8cd7c03d2dd40480414ea7c76a11e7e0188ea8efb4b6a2d5b2ea5eed9e671b5`.
   - `python -I -B -O scripts/phase63_w2_ex_euler_eg_sol.py`: exit `0`, stderr `0` bytes, stdout `337` bytes (`cp1252` + `5` CR bytes), SHA-256 `f8cd7c03d2dd40480414ea7c76a11e7e0188ea8efb4b6a2d5b2ea5eed9e671b5`.
   - Byte-identical across modes: `True`. Decoding `cp1252` and normalizing `\r\n` to `\n` in UTF-8 produces exactly `333` bytes with SHA-256 `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0` (see **N3**).

### 2.3 Independent AST and Certificate Logic Audit

Independent AST traversal of `scripts/phase63_w2_ex_euler_eg_sol.py` confirmed:

- **Imports:** Only stdlib `ast`, `fractions.Fraction as F`, and `pathlib.Path`.
- **Inexact / banned constructs:** `0` `float` constants or calls, `0` `complex` constants or calls, `0` `ast.Div` (`/` or `/=`), `0` `ast.Assert`, `0` `ast.Pow` (`**` or `**=`), `0` dynamic execution or reflection calls (`eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `open`, `Fraction.from_float`).
- **Exponentiation guard:** Single `pow(base, exponent)` call at line 46 inside `power()`, which actively enforces `type(exponent) is int and exponent >= 0`.
- **Negative fixtures and active failure paths:** All 19 embedded AST negative fixtures fail as expected, and both `power(2, -1)` and `require(False, "sentinel")` actively raise `ValueError`.
- **Mathematical soundness of finite checks:**
  - `e_bracket(target)` maintains $S_j = \sum_{r=0}^j 1/r! < e < S_j + 1/(j \cdot j!)$ rigorously.
  - `bounds_at` checks both nearest-integer cell invariance and strict endpoint sign agreement (`(q * left - e_k) * (q * right - e_k) > 0` and `errors[0] * errors[1] > 0`), validating endpoint minimization of $\|qz\|$ and $|qz - P_a|$ without zero-crossing gaps.
  - `check_euler` verifies orbit-cell and strict orbit-order preservation across `[left, right]`, making `linear_deficit` a finite minimum of affine functions (hence concave on `[left, right]`), so `min(map(linear_deficit, ends)) >= profile(...)` rigorously certifies the real number $(ae+c)/d$.
  - `check_sparse` tail enclosure `tail = 1 / (4 * 2^{s_{178} - p})` strictly dominates the true omitted tail $\le \frac{1}{7} \cdot 2^{-(s_{178} - p)}$; independent recomputation confirmed `1389` doubling steps for $j \ge 1024$ and `87` resets for $171 \le j \le 2440$.

---

## 3. Evidence Discipline Check

- Strict separation is maintained across `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, and `Open`, with one localized boundary fix needed (**M2**: separating the unformalized explicit witness formula in §1 lines 16–21 from the `Kernel-verified` statement of `euler_smooth23_floor_five_halves`).
- Section 4 properly isolates the positive-share E improvement under `**Conditional.**` and the literal matching inequality $100 M_N \ge J - 1$ under `**Open.**`.
- Section 6 properly disclaims any new Lean build or kernel replay and explicitly records `**External input.** The above Euler applications use no external mathematical premise.`
- Section 7 properly notes that finite domains provide no asymptotic coverage on their own.
- Front matter (line 5) explicitly states that cross-model review is not independent human peer review.
