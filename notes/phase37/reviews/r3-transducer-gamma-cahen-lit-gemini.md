# Phase 37 · Independent Cross-Provider Adversarial Review (R3)

**Reviewer:** Gemini 4 Neon (High) · **Author under review:** Claude Sonnet 5.5 (`W1-AC-Sonnet`, `W1-FG-Sonnet`, `W1-M-Sonnet`)
**Date:** 2026-12-01 · **Reviewed branch HEAD:** `cb0ae59`
**Evidence disclaimer:** *Cross-provider AI review is NOT independent human peer review.* Nothing in this review modifies `docs/registry/`, `docs/benchmarks/`, `README.md`, `site/`, or any reviewed note or script.

---

## Executive Verdict Summary

| Target | Files Reviewed | Script Replay | Critical | Moderate | Minor | Verdict |
|---|---|---|---:|---:|---:|---|
| `W1-AC-Sonnet` | [`w1-signed-transducer-sonnet.md`](../w1-signed-transducer-sonnet.md), [`phase37_signed_transducer_sonnet.py`](../../scripts/phase37_signed_transducer_sonnet.py) | Exit `0` (`exact=33184`, `encl=202`, `finite=13`, `ALL CHECKS PASSED`) | 1 | 1 | 2 | **Revise before integration** (T5 fixed-`W` overclaim; Part E union-vs-intersection check) |
| `W1-FG-Sonnet` | [`w1-gamma-cahen-sonnet.md`](../w1-gamma-cahen-sonnet.md), [`phase37_gamma_cahen_sonnet.py`](../../scripts/phase37_gamma_cahen_sonnet.py) | Exit `0` (`ALL CHECKS PASSED`) | 0 | 3 | 2 | **Revise before integration** (F1.2 one-sided vs two-sided equivalence; F1.3 non-outward decimal truncation; F3.4 undefined `height(w)` / missing `M+2` factor; mandatory Vacca priority cross-reference) |
| `W1-M-Sonnet` | [`w1-literature-priority-sonnet.md`](../w1-literature-priority-sonnet.md), [`phase37_literature_sonnet.py`](../../scripts/phase37_literature_sonnet.py) | Exit `0` (`F1=[]`, `F2a=True`, `F2b=True`, `D2=True`, `mpmath=True`, `sympy=True`) | 0 | 0 | 3 | **Accept with minor edits** (factor-of-2 exponent slip in §3.4; missing exit assertions in script; cross-reference update for R2) |

All three verification scripts run cleanly to exit `0` with zero failures. The underlying core mathematics of all three notes is strong—in particular, the unconditional `Z = P - M` column-parity identity, the Poisson-limit model enclosures for `1 ≤ k ≤ 77`, the all-`m` 2-adic valuation proof for `R_m`, the prime-shell/top-shell denominator obstructions, the Farey-neighbor Cahen/Sylvester resonance proofs, the Vacca identity (now kernel-verified in `NormalityChecker/SignedBorrowClosure.lean`), and the GGPY/Kalisch/priority audits are mathematically sound after the repairs documented below.

---

## 1. Audit of `W1-AC-Sonnet` (Signed Transducer & Poisson-Limit Digit Law)

### 1.1 First-principles verification of sound results

1. **Theorem 1 (`Z = P - M` disjoint-support decomposition):** Verified. For `m = 2^a r` (`r` odd), `c_+(m) = Σ_{t|m} (-1)^{t-1} = (1 - a) τ(r)`, which vanishes at `a = 1` (`m ≡ 2 mod 4`), equals `+τ(m)` at `a = 0`, and equals `-(a - 1)τ(r) = -τ(m/4)` for `a ≥ 2`. The supports of `P` (odd `m`) and `M = E(Q^4)` (`4 | m`) are disjoint, and `c_+(m) = τ(m) - 2τ(m/2) 1_{2|m}`.
2. **Theorem 2 (exact column-parity identity):** Verified unconditionally. Every source `m` with `c_+(m) ≠ 0` satisfies `|c_+(m)| ≤ τ(m) ≤ m < 2^m ≤ 2^{km}` for all `m, k ≥ 1`, so `q(m) = km - v_2(|c_+(m)|) ≥ 1` and `q(m) → ∞` (making every `R_j` a finite integer sum supported on `j ≥ 1`). Writing `2^j Z = Σ_{i≤j} R_i 2^{j-i} + T_j` gives `⌊2^j Z⌋ ≡ R_j + ι_j (mod 2)`, hence `d_j = ⌊2^j Z⌋ - 2⌊2^{j-1} Z⌋ ≡ R_j + ι_j (mod 2)` and `f_1(Z; N) = 1/2 - (1/(2N)) Σ_{j=1}^N (-1)^{R_j + ι_j}`. Writing `T_j = ι_j + u_j` (`u_j ∈ [0, 1)`) in `T_{j-1} = (R_j + T_j)/2` gives `ι_{j-1} = ⌊(R_j + ι_j)/2⌋` identically (and Python's arithmetic right shift `>>` implements exact floor division for negative integers as well).
3. **Theorem 3 (Poisson-limit closed form and sign-antisymmetry):** Verified. Since every mark `U` is odd, `R_0 ≡ N_+ + N_- (mod 2)` where `N_+ + N_- ~ Pois(Λ_+ + Λ_-)` with `Λ_+ + Λ_- = 3/(4k)`, so `E[(-1)^{R_0}] = e^{-2(Λ_+ + Λ_-)} = e^{-3/(2k)}`. Independence of `R_0` and `ι = ⌊T⌋` yields `f_1^{Poi}(k) = (1 - e^{-3/(2k)} g_k)/2`. The proof of `P(T ∈ ℤ) = 0` via shift monotonicity `{T_0 ∈ ℤ} ⊆ {T_1 ∈ ℤ}`, stationarity, Kolmogorov's 0–1 law, and `0 < P(R_1 odd) < 1` is completely rigorous. Sign reversal sends `T ↦ -T` and `⌊-T⌋ = -⌊T⌋ - 1` a.s., giving `g_k ↦ -g_k` and `f_1^{Poi} ↦ 1 - f_1^{Poi}`.
4. **Section 4 (certified model enclosures `f_1^{Poi}(k) ≤ 0.481163 < 1/2` for `1 ≤ k ≤ 77`):** Verified.
   - `build_marks` and `moment_bounds`: exact multiplicative convolution up to `B_MARK = 127` for `p ≤ 20000`, tail bound `P(U_{>PC} ≠ 1) ≤ Σ_{p>PC} 1/p^2 < 1/PC`, `E[odd(e_p+1)^3] ≤ 1 + 28/p^2` for `p > 1000`, geometric tail factor `5/2` for `p ≤ 1000` (ratio `< 0.515 < 0.6`), and `exp(x) ≤ 1 + x + x^2` on `[0, 1]` are all rigorous.
   - `panjer` and `r_law`: exact compound-Poisson recursion `n p_n = λ Σ_j j m_j p_{n-j}` and union bound `P(R ≠ R') ≤ Λ_+ ε_+ + Λ_- ε_- + P(R'_+ > L or R'_- > L) = δ_c` are valid.
   - `chain_step` and Kronecker packing: `[-L, L]` (`L = 127`) is strictly invariant under `x ↦ ⌊(x + r)/2⌋` for `r ∈ [-L, L]`. Independent check of `sum(vhi)/ONE` at `k = 1, 77, 200` gives `≤ 1.000113` (`max` entry 96 bits), so convolution entries stay `< 255 · 2^{192} < 2^{200} ≪ 2^{208}` (`WB = 26` bytes), giving `> 8` bits of overflow headroom.
   - Coalescence & TV budget: starting gap `Δ_0 ≤ 2L = 254` contracts deterministically via `Δ_{t+1} ≤ ⌈Δ_t/2⌉` to `Δ_8 ≤ 1` in `J = 8` steps, then persists with probability `≤ p*` per step, giving `TV(ν_1 (K')^n, ν_2 (K')^n) ≤ (p*)^{n-8} = γ_n`. For the tail bound `η`, `{|⌊T⌋| > L} = {T ≥ L+1 or T < -L} ⊆ {|T| > L}` holds even at the negative floor boundary; Jensen's inequality on `T = Σ_{x≥1} 2^{-x} R_x` gives `E|T|^3 ≤ E|R|^3 ≤ E[(R_+ + R_-)^3] = κ_3 + 3κ_2 κ_1 + κ_1^3`. Coupling `π` with its projection onto `[-L, L]` yields `TV(π, π^{(n)}) ≤ n δ_c + η + γ_n`, so the script's `err_pi = n δ_c + 2η + 2γ_n` is conservatively valid, as is `err_f = err_pi + δ_c`.
5. **Section 7 (`E_+(8)` common-clock identities):** Verified in the model. From `⌊2^j Z⌋ = ⌊2^j P⌋ - ⌊2^j M⌋ - I'_j` with `I'_j = 1_{{2^j P} < {2^j M}}`, telescoping `d_j(Z) = d_j(P) - d_j(M) + 2 I'_{j-1} - I'_j` gives `f_1(Z) = f_1(P) - f_1(M) + ⟨I'⟩` and `K_Y - K_X + ⟨I⟩ = f_1(Z) - C/6`. The note honestly flags that these remain unproved for the actual orbit.

### 1.2 Findings for `W1-AC-Sonnet`

#### [Critical] AC-1 — Fixed-window `H_win(k)` leaves a positive tail/coalescence floor and cannot prove `f_1(N) → f_1^{Poi}(k)` or zero oscillation (Corollary T5 / Proposition 5)

- **Location:** [`w1-signed-transducer-sonnet.md`](../w1-signed-transducer-sonnet.md) §0 row T5 (line 15) and §5 Proposition 5 (lines 123–131).
- **Issue:** First-principles verification confirms that Proposition 5's inequality
  ```math
  |f_1(N) - f_1^{\mathrm{Poi}}(k)| \le 2\varepsilon_N + \eta_N + \eta + 2(\gamma_W + W\delta_c)
  ```
  is **exact** (every factor—including `2ε_N` from applying total variation separately to `φ` and `ψ`, and `2(γ_W + Wδ_c)` from applying `E[ψ(R*)]` on both the actual-orbit and model sides—is verified). **However**, Corollary T5 (line 15) states:
  > If the windowed Poisson hypothesis `H_win(k)` (§5) holds for stretch `k`, then `f_1(E_+(2^k); N) → f_1^{Poi}(k) < 1/2`, so `E_+(2^k)` is not simply normal in base 2 and `limsup f_1 - liminf f_1 = 0`.
  In §5, `H_win(k)` is defined at a single **fixed** window length `W = n(k)` (e.g. `W = 38` at `k = 3`, `W = 502` at `k = 77`) and fixed box `L = 127`. At fixed `(W, L)`, the error terms `η(L) > 0`, `γ_W > 0`, `W δ_c > 0`, and `limsup_N η_N(L)` do **not** vanish as `N → ∞` even when `ε_N → 0`. Consequently, fixed-window `H_win(k)` with sufficiently small `ε_N, η_N` implies **only** `limsup_{N→∞} f_1(E_+(2^k); N) < 1/2` (simple nonnormality), and does **not** imply `f_1(N) → f_1^{Poi}(k)` or `limsup f_1 - liminf f_1 = 0`.
- **Concrete mathematical repair:** Split T5 into two properly matched conditional statements:
  1. **T5a (Fixed-window simple nonnormality):** Fix `W = n(k)` and `L = 127`. If `H_win(k)` holds with `2 limsup_N ε_N + limsup_N η_N < 1/2 - f_1^{Poi}(k) - η - 2(γ_W + W δ_c)` (using the certified upper bound for `f_1^{Poi}(k)` from §4), then `limsup_{N→∞} f_1(E_+(2^k); N) < 1/2`, so `E_+(2^k)` is not simply normal in base 2.
  2. **T5b (Exact limit and zero oscillation):** Replace fixed-window `H_win(k)` by the all-window hypothesis `H_Poi(k)`: (i) for every fixed `W ≥ 1`, `ε_N(W) → 0` as `N → ∞`, and (ii) uniform tail tightness `lim_{L→∞} limsup_{N→∞} η_N(L) = 0`. Avoid the clipped-law truncation `W δ_c` on the model side by noting that the *unclipped* carry map also contracts gaps via `Δ_{t+1} ≤ ⌈Δ_t/2⌉` with persistence probability `≤ p_true^* := (1 + e^{-3/(2k)})/2 < 1`, giving `E[ψ(R*)] ≤ (p_true^*)^{W - ⌈log_2(2L)⌉}`. Thus for every fixed `L ≥ 1` and `W ≥ ⌈log_2(2L)⌉`,
     ```math
     \limsup_{N\to\infty} |f_1(N) - f_1^{\mathrm{Poi}}(k)| \le \limsup_{N\to\infty} \eta_N(L) + \eta(L) + 2(p_{\mathrm{true}}^*)^{W - \lceil\log_2(2L)\rceil}.
     ```
     Sending `W → ∞` first (for fixed `L`) and then `L → ∞` proves `lim_{N→∞} f_1(N) = f_1^{Poi}(k)` and `limsup f_1 - liminf f_1 = 0`.

#### [Moderate] AC-2 — Part E coupling relaxation checks the union rather than the intersection over the uncertainty box, omits `±δ_c`, and overstates the scope of the relaxation

- **Location:** [`phase37_signed_transducer_sonnet.py`](../../scripts/phase37_signed_transducer_sonnet.py) lines 721–729; [`w1-signed-transducer-sonnet.md`](../w1-signed-transducer-sonnet.md) §6 (line 137).
- **Issue:**
  1. Given true parity marginals `a = P(R odd)` and `b = P(ι odd)`, the transportation-polytope range of `f_1 = P(R + ι odd)` is `[|a - b|, min(a + b, 2 - a - b)]`. To certify that `1/2` lies in this range for the *true* `(a, b) ∈ [a_lo, a_hi] × [b_lo, b_hi]`, one must check the **intersection** (worst case) over the box—i.e., `max_{(a,b)} |a - b| < 1/2 < min_{(a,b)} min(a + b, 2 - a - b)`—not the **union** `rl = max(0, a_lo - b_hi, b_lo - a_hi)` and `rh = min(a_hi + b_hi, 2 - a_lo - b_lo)` checked on lines 725–729. Moreover, `a_lo3, a_hi3` come from the clipped law `c3.mu` (`R'`) without adding `±δ_c` to enclose `P(R odd)`.
  2. In §6 (line 137), concluding "so no certificate exists without independence" from the `2 × 2` parity-marginal relaxation is slightly stronger than what Part E verifies, because that `2 × 2` relaxation also drops the carry-transition stationarity constraint `⌊(R + ι)/2⌋ =_d ι`.
- **Concrete mathematical repair:**
  1. Set `a_lo_true = max(Fr(0), a_lo3 - c3.delta_c)` and `a_hi_true = min(Fr(1), a_hi3 + c3.delta_c)`, and certify the inner (intersection) interval:
     `inner_lo = max(a_hi_true - b_lo3, b_hi3 - a_lo_true)` and `inner_hi = min(a_lo_true + b_lo3, 2 - a_hi_true - b_hi3)`, asserting `inner_lo < Fr(1, 2) < inner_hi`. At `k = 3`, `a ≈ 0.1967`, `b ∈ [0.3461, 0.3532]`, `δ_c < 10^{-4}`, giving `inner_lo ≈ 0.157 < 1/2 < 0.542 ≈ inner_hi`, so the mathematical claim holds with wide margin.
  2. To substantiate the stronger statement that dropping independence still allows `f_1 = 1/2` even when keeping the full marginal `R ~ μ_true` and full stationarity `⌊(R + ι)/2⌋ =_d ι`, note that `(R = 0, ι = 0) ↦ (ι' = 0, d = 0)` and `(R = 0, ι = -1) ↦ (ι' = -1, d = 1)` are two fixed points of the carry recursion; since `P(R = 0) = e^{-3/(4k)} > 1/2` for all `k ≥ 2`, shifting mass on `{R = 0}` between `ι = 0` and `ι = -1` spans `f_1 = 1/2` while preserving both the exact law of `R` and stationarity of `ι`.

#### [Minor] AC-3 — Part F `classify()` prunes small upper-bound masses without adding them back into `un_hi`

- **Location:** [`phase37_signed_transducer_sonnet.py`](../../scripts/phase37_signed_transducer_sonnet.py) lines 506–512.
- **Issue:** Line 507 filters out states with `v[1] <= 1 << (S - 40)` under the comment `# prune negligible masses by lumping them into an explicit bound later`, but never accumulates the pruned mass or adds it to `un_hi` on line 511. For `dn_lo` and `dp_lo` (lower bounds), pruning is conservative; for `un_hi` (an upper bound labelled `[encl]`), silently dropping positive mass is not strictly outward. (Total discarded mass is `≲ 10^{-5}`, far below the 3-decimal display, and `classify()` is not used in the T4 `certify()` proof.)
- **Repair:** Maintain a running upper bound `pruned_hi` accumulating `v[1]` for every pruned state (scaled by `ceil(sum(hi_mu)/ONE)` on subsequent steps, or simply keeping `sum(hi_mu)` factored) and add `pruned_hi` to `un_hi`.

#### [Minor] AC-4 — Typo, implicit well-definedness of `q(m)`, and already-resolved BA-72 note

- **Location:** [`w1-signed-transducer-sonnet.md`](../w1-signed-transducer-sonnet.md) lines 20, 37, 43.
- **Details:**
  - Line 37: `For m = 2a·r (r odd, a ≥ 1)` should be `m = 2^a·r`.
  - Line 43: Add the one-line justification `|c_+(m)| ≤ τ(m) ≤ m < 2^m ≤ 2^{km}` showing `q(m) ≥ 1` and `q(m) → ∞` (so `R_j` is a finite integer sum supported on `j ≥ 1`).
  - Line 20: The coordinator flag about `BA-72` in `notes/phase36/README.md` was accurate at base commit `2a17ac2` and was already repaired to `BA-23` in Stage 0 (`e3efa59`).

---

## 2. Audit of `W1-FG-Sonnet` (Euler–Mascheroni `γ` & Cahen/Sylvester Arithmetic)

### 2.1 First-principles verification of sound results

1. **Sondow & Sondow–Zudilin identities and decay formulas (F1.0, F1.0′, F1.1, F1.3 formulas):** Verified. Lemma F1.1(i)–(ii) is proved rigorously (and verified on 16,128 rational test points). The asymptotic formulas for `τ` in Corollary F1.3—`ln 2 / (2 ln 2 + 2)` for Sondow, `(3 ln 3 - (7/2) ln 2)/(1 + ln 2)` for SZ `m = 2^n`, and `(5/2) ln 2 / (1 + 2 ln 2)` for SZ `m = 2^{n+1}`—are algebraically exact (see FG-2 below for the decimal-formatting bug in their printed intervals). The SZ quality `ν = (4 ln 2 - 1)/(1 + 2 ln 2) ≈ 0.7428` is also verified.
2. **All-`m` 2-adic valuation theorem (Theorems F2.2 and F3.2):** Completely verified and rigorous!
   - `v_2(H_{2^m}) = -m` by the strict ultrametric inequality (`j = 2^m` is the unique term of minimal 2-adic valuation), so `v_2(X_m) = 0` (`X_m = 2^m H_{2^m} ∈ ℤ_{(2)}^×`) for all `m ≥ 0`.
   - For all `m ≥ 1`, splitting `H_{2^{m+1}}` into even and odd indices gives `Δ_m := X_{m+1} - X_m = 2^{m+1} Σ_{j odd < 2^{m+1}} 1/j`. Pairing `j` with `2^{m+1} - j` (`2^{m-1}` disjoint pairs for `m ≥ 1`) gives `Σ_{j odd < 2^{m+1}} 1/j = 2^{m+1} Σ_{j odd < 2^m} 1/(j(2^{m+1} - j)) ∈ 2^{m+1} ℤ_{(2)}`, so `v_2(Δ_m) ≥ 2m + 2` for all `m ≥ 1`. (Note the restriction `m ≥ 1` is genuinely necessary: at `m = 0`, `v_2(X_1 - X_0) = v_2(2) = 1 < 2`.)
   - Rewriting `2^{m+1} R_m = 2(m+1) X_m - m X_{m+1} = (m+2) X_m - m Δ_m`, we have `v_2((m+2) X_m) = v_2(m+2) ≤ log_2(m+2) < 2m + 2 ≤ v_2(m Δ_m)` for **every `m ≥ 1`** (including `m ≡ 2 mod 4`), so `v_2(R_m) = v_2(m+2) - m - 1` unconditionally for all `m ≥ 1` (and by direct check `v_2(R_0) = 0 = v_2(2) - 0 - 1` at `m = 0` as well). This completely resolves `W1-M-Sonnet`'s open `m ≡ 2 mod 4` case of Conjecture R2.
3. **Euler–Maclaurin expansion of `R_m` (Theorem F3.1):** Every coefficient (`(m+2)/2^{m+2}`, `-(3m+4)/(48·4^m)`, `+(15m+16)/(1920·16^m)`) and remainder bound `|ε_m| < (m+1)/(200·64^m)` (actually `< (m+1)/(252·64^m)` since the two Euler–Maclaurin remainders have the same sign) is verified.
4. **Prime-shell denominator theorem (Theorem F3.3):** Verified for all `m ≥ 6`. Since `p > 2^{m-1}` implies `p^2 > 2^{2m-2} ≥ 2^{m+1}` (for `m ≥ 3`), every prime `p ∈ (2^{m-1}, 2^{m+1}]` appears only to the first power in `H_{2^m}` and `H_{2^{m+1}}`. For `p ∈ (2^m, 2^{m+1}]`, the pole is `-m/p` with `0 < m < 2^m < p`. For `p ∈ (2^{m-1}, 2^m]`, `a = ⌊2^m/p⌋ = 1` and `b = ⌊2^{m+1}/p⌋ ∈ {2, 3}`, yielding polar coefficients `(2 - m)/(2p)` or `(6 - 5m)/(6p)`. For `m ≥ 6`, `p > 2^{m-1} ≥ 32 > 6` (so `gcd(p, 6) = 1`) and both `0 < m - 2 < 2^{m-1} < p` and `0 < 5m - 6 < 2^{m-1} < p` hold, giving `v_p(R_m) = -1` for every prime in `(2^{m-1}, 2^{m+1}]`. Thus `ln den(R_m) ≥ θ(2^{m+1}) - θ(2^{m-1}) = (3/2 + o(1)) 2^m`.
5. **Mandatory Priority Cross-Reference (`W1-M-Sonnet` & `SignedBorrowClosure.lean`):**
   - `W1-FG-Sonnet` (§0 line 23, §F3 line 169) reports that web searches found no prior source for `R_m`.
   - **Cross-reference:** `W1-M-Sonnet` (Proposition R1) proved—and commit `1f0bb43` ([`NormalityChecker/SignedBorrowClosure.lean`](../../NormalityChecker/SignedBorrowClosure.lean), `vacca_harmonic_identity`) has now **kernel-verified**—the exact rational identity
     ```math
     R_m = (m+1)H_{2^m} - m H_{2^{m+1}} = V(2^{m+1}-1) + \frac{m+2}{2^{m+1}},
     ```
     where `V(N) = Σ_{k=1}^N (-1)^k ⌊log_2 k⌋ / k` is **Vacca's (1909–10) partial sum**.
   - **Required scope discipline:** Track F must claim **zero novelty for `R_m` itself** (or its convergence to `γ`). The genuinely unlocated arithmetic content contributed by `W1-FG-Sonnet` is strictly the all-`m` 2-adic valuation theorem (Theorems F2.2 and F3.2) and the prime-shell / top-shell denominator obstructions (Theorems F3.3 and F3.4).
6. **Track G (Cahen/Sylvester proofs, Lemma G.0 through Proposition G.5):** Core proofs verified from first principles.
   - `D_{k-1} D_k = s_k - 1`, `D_k = D_{k-2} s_{k-1} = D_{k-2}(D_{k-1} D_{k-2} + 1)`, and the Farey-neighbor identity `N_k D_{k-1} - N_{k-1} D_k = D_k D_{k-1}(C_k - C_{k-1}) = (-1)^k` are exact (and immediately imply `gcd(N_k, D_k) = 1`). Congruence `N_k D_i ≡ (-1)^{i+1} (mod s_i)` (`i < k`, `k - i` odd) is verified (the proof on line 224 is valid, though needlessly roundabout since `A_i = D_i` directly by parity).
   - Theorem G.1: `|C - a/X| < b^{-(u+t)}`, `|C_k - a/X| = j/(D_k X)` (`j ≥ 1` when `D_k ∤ X`), and alternating tail `|C - C_k| < 1/(D_k D_{k+1}) ≤ 1/(2 D_k X)` yield `(2j - 1) b^t < 2(b^d - 1) D_k`, and minimality `D_k < 2X` (for `k ≥ 2`) recovers `t < u + 2 log_b(2(b^d - 1))`.
   - Proposition G.4 & G.5: `c_k = (2^{k+2} - 4)/3` (`k` even) or `(2^{k+2} - 2)/3` (`k` odd) satisfies `c_{k+1} ∈ {2c_k, 2c_k + 2}` and `ln D_{k-1}/ln D_k → 1/2`. The ratio `R_k = D_{k+1}/D_k^2` satisfies `R_k R_{k-1} = s_k/(s_k - 1) = 1 + 1/(s_k - 1)`, proving `log_b D_{k+1} = 2 log_b D_k + O(1)` and the doubling-chain barrier `u_{i+1}/u_i → 2` (transition rate `log_2 N - O(1)`).

### 2.2 Findings for `W1-FG-Sonnet`

#### [Moderate] FG-1 — Theorem F1.2 conflates a contrapositive with a converse and falsely claims equivalence ("up to the boundary") between Sondow/SZ escape and two-sided `‖u_n γ‖ ≥ θ`

- **Location:** [`w1-gamma-cahen-sonnet.md`](../w1-gamma-cahen-sonnet.md) headline table F1.2 (line 9) and Theorem F1.2 (lines 61–74).
- **Issue:** Lemma F1.1 proves:
  - (i) `‖z‖ ≥ θ ⇒ {δ - z} > θ`, and
  - (ii) `{δ - z} ≤ θ ⇒ ‖z‖ < θ`.
  Statement (ii) is the **contrapositive** of (i), not its converse. Theorem F1.2 then asserts:
  > Consequently Sondow's condition "`{ln S_n} > 2^{-n}` infinitely often" is, up to the boundary, the restricted-denominator statement `|γ - a/u_n| ≥ 2^{-n}/u_n` for all `a ∈ ℤ`, for infinitely many `n`.
  This equivalence is **false** in the reverse direction. The exact failure region of Sondow's escape condition is the **one-sided** interval
  ```math
  \{\delta_n - u_n \gamma\} \le \theta_n \iff u_n \gamma \bmod 1 \in [\delta_n - \theta_n,\; \delta_n] \quad (\text{measure } \theta_n),
  ```
  whereas `‖u_n γ‖ < θ_n` is the **two-sided** interval `(-θ_n, θ_n)` of measure `2 θ_n`. For every `u_n γ mod 1 ∈ (δ_n, θ_n)` (nearly half of the ball `‖u_n γ‖ < θ_n`; e.g., `θ = 0.25, δ = 0.01, z = 0.05` gives `‖z‖ = 0.05 < 0.25` yet `{δ - z} = 0.96 > 0.25`), Sondow's escape condition `{ln S_n} > θ_n` **holds** even though `‖u_n γ‖ ≥ θ_n` **fails**. (By contrast, the binary-window remark on line 88 correctly uses only the valid sufficiency and contrapositive directions.)
- **Concrete mathematical repair:** Rewrite the headline table and Theorem F1.2 to distinguish the two statements explicitly:
  - **Sufficiency (Lemma F1.1):** `‖u_n γ‖ ≥ θ_n` is *sufficient* for `{ln S_n} > θ_n` (equivalently, failure `{ln S_n} ≤ θ_n` forces `‖u_n γ‖ < θ_n`).
  - **Exact Diophantine equivalence:** `{ln S_n} > θ_n` is equivalent to the **one-sided** restricted-denominator exclusion
    ```math
    u_n \gamma \bmod 1 \notin [\delta_n - \theta_n,\; \delta_n], \qquad \text{i.e., }\; \gamma \notin \bigcup_{a \in \mathbb{Z}} \Big[\frac{a - \theta_n + \delta_n}{u_n},\; \frac{a + \delta_n}{u_n}\Big].
    ```
  Also note explicitly for SZ `m = 2^n` that Lemma F1.1's hypothesis `θ_{n,m} ≤ 1/2` requires `n ≥ 2` (at `n = 1`, `θ_{1,2} = 6 · 128/729 > 1`).

#### [Moderate] FG-2 — Published decimal enclosures in Corollary F1.3 (and script sections B4/B5/C2b) are mathematically false because `dec()` truncates upper endpoints downward

- **Location:** [`w1-gamma-cahen-sonnet.md`](../w1-gamma-cahen-sonnet.md) lines 80–82; [`scripts/phase37_gamma_cahen_sonnet.py`](../../scripts/phase37_gamma_cahen_sonnet.py) lines 45–52, 419, 431, 593.
- **Issue:** `dec(fr, digits)` truncates toward zero. Applying `dec()` to upper endpoints of valid rational intervals produces **inward-rounded** decimal intervals that exclude the true values:
  - Sondow `τ = ln 2 / (2 ln 2 + 2) = 0.2046919454...`, printed as `∈ [0.2046, 0.2046]` (false; nearest 4-decimal value is `0.2047`);
  - SZ `m = 2^n`: `τ = (3 ln 3 - (7/2) ln 2)/(1 + ln 2) = 0.5137307282...`, printed as `∈ [0.5137, 0.5137]` (false);
  - SZ `m = 2^{n+1}`: `τ = (5/2) ln 2 / (1 + 2 ln 2) = 0.7261752698...`, printed as `∈ [0.7261, 0.7261]` (false);
  - Script B4: `ν_∞ = (4 ln 2 - 2)/(2 ln 2 + 2) = 0.2281516726...`, printed as `in [0.2281, 0.2281]` (false); similarly B5 `I_59/I_60 in [16.2701, 16.2701]`.
  The underlying 200-bit `Fraction` intervals in the script are sound; only decimal printing broke outward rounding.
- **Concrete mathematical repair:** Add an outward upward-rounding decimal formatter `dec_up(fr, digits)` (using `-((-fr.numerator * 10**digits) // fr.denominator)`) and use `(dec_dn, dec_up)` for every printed enclosure. Update Corollary F1.3 to `∈ [0.2046, 0.2047]` (or `[0.204691, 0.204692]`), `∈ [0.5137, 0.5138]` (`[0.513730, 0.513731]`), and `∈ [0.7261, 0.7262]` (`[0.726175, 0.726176]`).

#### [Moderate] FG-3 — Theorem F3.4 leaves `height(w)` undefined and drops a weight-count factor in the denominator lower bound

- **Location:** [`w1-gamma-cahen-sonnet.md`](../w1-gamma-cahen-sonnet.md) §F3 Theorem F3.4 (line 152).
- **Issue:** Theorem F3.4 states:
  > Hence `ln den(Φ) ≥ θ(2^M) - θ(2^{M-1}) - ln height(w) = (1/2 - o(1)) 2^M` whenever `ln height(w) = o(2^M)`.
  The quantity `height(w)` is never defined. The primes `p ∈ (2^{M-1}, 2^M]` excluded by the hypothesis are those dividing `P_bad := |num(w_M)| · lcm_{0≤j≤M} den(w_j)`. Under standard coordinate max-height `H_max(w) := max_{0≤j≤M} max(|num(w_j)|, den(w_j))`, one only has `P_bad ≤ H_max(w)^{M+2}`, so the lower bound is `θ(2^M) - θ(2^{M-1}) - (M+2) ln H_max(w)` and the asymptotic `(1/2 - o(1)) 2^M` requires `M ln H_max(w) = o(2^M)` (not `ln H_max(w) = o(2^M)`). Even under projective common-denominator height `H_proj(w) = max(D, max_j |D w_j|)` with `D = lcm_j den(w_j)`, `P_bad ≤ H_proj(w)^2` introduces a factor of `2`.
- **Concrete mathematical repair:** Either define `height(w) := |num(w_M)| · lcm_{0≤j≤M} den(w_j)` explicitly in Theorem F3.4, or adopt `H_max(w)` and state the exact bound `ln den(Φ) ≥ θ(2^M) - θ(2^{M-1}) - (M + 2) ln H_max(w) = (1/2 - o(1)) 2^M` whenever `ln H_max(w) = o(2^M / M)`.

#### [Minor] FG-4 — Imprecise phrasing of the role of `2 j D_{k-1} < D_k` in Proposition G.2 and Corollary G.3

- **Location:** [`w1-gamma-cahen-sonnet.md`](../w1-gamma-cahen-sonnet.md) §G lines 236, 246.
- **Issue:** Proposition G.2 states: "If moreover `2 j D_{k-1} < D_k`, the congruence is an equality: `X = q D_k + ε j D_{k-1}` with `ε = ±1` and `q ∈ ℤ`." By definition of congruence, `X ≡ ±j D_{k-1} (mod D_k)` *always* implies `X = q D_k + ε j D_{k-1}` for some `q ∈ ℤ` without assuming `2 j D_{k-1} < D_k`. What `2 j D_{k-1} < D_k` actually delivers (and is needed in G.3–G.4) is:
  1. `j < D_k / 2` (which also forces `j` in G.3 to equal `j_min = D_k ‖X C_k‖`, whereas line 246's proof remarks loosely that `j ≥ j_min`);
  2. uniqueness of `(q, ε)` with `q = round(X / D_k)`;
  3. `k ≥ 3` (since `j ≥ 1` and `2 D_{k-1} < D_k` fails for `k = 1, 2`), hence `X > D_k / 2` by minimality of `k` and therefore `q ≥ 1` (needed to take `ln q` in G.4);
  4. `j D_{k-1} / (q D_k) < 1/2`, which justifies `|ln(1 + ε j D_{k-1}/(q D_k))| < 2 j D_{k-1}/(q D_k)` in Proposition G.4.
- **Repair:** Replace the final sentence of Proposition G.2 with these exact consequences, and explicitly record `q ≥ 1` and `j D_{k-1}/(q D_k) < 1/2` in Corollary G.3 / Proposition G.4.

#### [Minor] FG-5 — Minor threshold mismatch (`m ≥ 7` vs `m ≥ 6`), overlapping vs non-overlapping `L`-normality, and Vacca priority cross-reference

- **Location:** [`phase37_gamma_cahen_sonnet.py`](../../scripts/phase37_gamma_cahen_sonnet.py) line 690; [`w1-gamma-cahen-sonnet.md`](../w1-gamma-cahen-sonnet.md) lines 23, 169, 211.
- **Details:**
  - Script line 690 asserts `not bad` for `m >= 7`, while Theorem F3.3 proves `m ≥ 6` (and the exception list `[(2, [3]), (5, [19])]` confirms `m = 6` has zero exceptions). Change `m >= 7` to `m >= 6` in the script.
  - Line 211 (F6): Note that a rational with a de Bruijn cycle of order `L` as its period is *overlapping* `L`-normal (sliding window); non-overlapping `L`-normality (simple normality in base `b^L`) holds additionally iff `gcd(L, b^L) = 1` (e.g., `23/255` has `gcd(3, 8) = 1`, whereas `1/5 = 0.(0011)_2` is overlapping 2-normal but not simply normal in base 4).
  - Lines 23 & 169: Update the priority statement to cross-reference `W1-M-Sonnet` Proposition R1 and `SignedBorrowClosure.lean` (`vacca_harmonic_identity`), assigning zero novelty to `R_m` itself.

---

## 3. Audit of `W1-M-Sonnet` (External Literature, Kalisch Replay, Vacca Identity & Priority)

### 3.1 First-principles verification of sound results

1. **GGPY mismatch analysis (`BA-73` / Track D2, §2):** Verified. The six-point hypothesis table (H1–H6) accurately isolates why GGPY's printed theorems do not deliver the D2 marked diagonal: existence/short-interval existence without uniform lower-bound counts on the thin `N/log N` sub-family (H1), fixed linear-form coefficients and fixed CRT moduli vs growing bank cofactors of size `N^c` and width `≍ √(log log N)` (H2–H3), two-of-three unspecified pairs vs `≥ 3` prescribed adjacent sites (H4), and total-prime-count `E_2` vs bank-cutoff rough-part prime count (H5). Both two-site designs (`6m+1, 8m+1, 9m+1` and `3m+2, 20m+13, 26m+17`) were verified algebraically and for admissibility.
2. **Kalisch et al. `arXiv:2610.13919v1` replay (§3.2):** Verified. Full script replay (`QUICK=False`, `mpmath=True`, `sympy=True`) confirmed:
   - symbolic `M(n)^T · Dual(n) = I_3` and `det M(n) = (n+1)^6`;
   - integer sequences `p(n), q(n)` for `0 ≤ n ≤ 400`, with `log_10|p/q - γ| = -100.92` and `δ = -0.9447` at `n = 400` (consistent with `δ → -1`, hence no irrationality proof);
   - dual-system ratio convergence to `10^{-100.39}` at depth `400`;
   - Proposition 1 Meijer-`G` identity to `< 10^{-60}` for `p = 2, 3, 4`.
   Properly labelled as an unrefereed preprint (`External input`) with `r ≥ 4` unproved (`Conjecture 1`) and the printed `r = 3` trajectory gauge-equivalent to Rivoal.
3. **Vacca identity (Proposition R1, §3.4):** Verified from first principles. For `N ≥ 1`, `Σ_{n≤N} (-1)^n/n = H_{⌊N/2⌋} - H_N`, so block sums `B_ν = 2 h_ν - h_{ν+1} - h_{ν-1}` (`h_ν = H_{2^ν - 1}`) telescope via Abel summation `Σ_{ν=1}^m ν(d_{ν-1} - d_ν) = (m+1)h_m - m h_{m+1}` (`d_ν = h_{ν+1} - h_ν`, `h_0 = 0`). Restoring `h_ν = H_{2^ν} - 2^{-ν}` yields `R_m = V(2^{m+1} - 1) + (m+2)/2^{m+1}` for all `m ≥ 0`. Independently kernel-verified in [`NormalityChecker/SignedBorrowClosure.lean`](../../NormalityChecker/SignedBorrowClosure.lean) (`vacca_harmonic_identity`).
4. **Priority-risk flags and tier discipline (§1, §4, §5):** Well-calibrated and disciplined. Strict separation of tiers (`P`, `A`, `S`, `M`), explicit flagging of Manai `2508.09319` (Candidate C), Campbell `2605.24160` (Candidate A), GF-34 internal overlap (Candidate B), Davison–Shallit 1991 / Sondow 2020 / Duverney–Shiokawa 2020 and Davis 1978 check (Candidate E), and explicit non-claim on unretrieved Dot/OpenAI sources are all sound.

### 3.2 Findings for `W1-M-Sonnet`

#### [Minor] M-1 — Factor-of-2 exponent slip for `lcm(1, …, 2^{m+1})` in §3.4

- **Location:** [`w1-literature-priority-sonnet.md`](../w1-literature-priority-sonnet.md) §3.4 line 151.
- **Issue:** Line 151 writes: "the denominators have size `e^{2^m(1+o(1))}` (lcm of `1, …, 2^{m+1}`)". By the Prime Number Theorem, `lcm(1, …, 2^{m+1}) = e^{ψ(2^{m+1})} = e^{(2 + o(1)) 2^m}`, and by `W1-FG-Sonnet` Theorem F3.3 `ln den(R_m) ∈ [(3/2 + o(1)) 2^m, (2 + o(1)) 2^m]`. The qualitative conclusion (no irrationality information) is unaffected and even stronger.
- **Repair:** Replace `e^{2^m(1+o(1))}` with `e^{(2+o(1))2^m}` (or `[e^{(3/2+o(1))2^m}, e^{(2+o(1))2^m}]` citing `W1-FG-Sonnet` Theorem F3.3).

#### [Minor] M-2 — `phase37_literature_sonnet.py` exits `0` even if checks fail

- **Location:** [`scripts/phase37_literature_sonnet.py`](../../scripts/phase37_literature_sonnet.py) lines 358–367.
- **Issue:** `main()` prints `SUMMARY: F1 mismatches=...; F2a=...; F2b integers=...; D2 design identities=...` without asserting that the returned flags pass (or that `F2c`/`F2d` residuals meet their thresholds), so a silent regression would still exit `0`. (Also `admissible_forms()` on line 305 assumes `gcd(a_i, b_i) = 1` for primes `p > pmax = 60`, which holds for both tested designs since `max a_i = 26 < 60`.)
- **Repair:** Add `assert not bad and a and b and d` (and residual assertions for `F2c`/`F2d` when `HAVE_MP` is true) in `main()`.

#### [Minor] M-3 — Cross-reference status update for Conjecture R2 and Proposition R1

- **Location:** [`w1-literature-priority-sonnet.md`](../w1-literature-priority-sonnet.md) lines 9, 153–155, 266.
- **Note (not an error in the wave-concurrent note):** Proposition R1 is now kernel-verified as `NormalityChecker.SignedBorrowClosure.vacca_harmonic_identity` (commit `1f0bb43`), and Conjecture R2's open case `m ≡ 2 (mod 4)` is now proved unconditionally for all `m ≥ 1` by `W1-FG-Sonnet` Theorem F3.2. Downstream synthesis should record both upgrades.

---

## 4. Independent Replay Log

All three scripts were executed verbatim in this worktree (`cb0ae59`, Windows Python 3.13):

1. `python -B scripts/phase37_signed_transducer_sonnet.py` → **exit 0** (`CHECK COUNTERS: exact=33184 encl=202 finite=13`, `ALL CHECKS PASSED`; `max_{1≤k≤77} f_1^{Poi}(k) ≤ 0.481163`, margin `≥ 0.018837`).
2. `python -B scripts/phase37_gamma_cahen_sonnet.py` → **exit 0** (`ALL CHECKS PASSED`; Sondow `n ≤ 200`, SZ `n ≤ 9` / `n ≤ 8`, dyadic `m ≤ 14`, Cahen `9319` shift pairs, doubling chains verified).
3. `python -B scripts/phase37_literature_sonnet.py` → **exit 0** (`QUICK=False, mpmath=True, sympy=True`; `SUMMARY: F1 mismatches=[]; F2a=True; F2b integers=True; D2 design identities=True`; Proposition 1 residuals `< 10^{-60}` for `p = 2, 3, 4`).
