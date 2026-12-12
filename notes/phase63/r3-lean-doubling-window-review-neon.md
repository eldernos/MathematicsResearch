# Phase 63 Wave III Cross-Provider Hail Lean 4 Audit (`R3-Lean-DoublingWindow-Neon`)

**Reviewer:** Gemini 4 Neon (xhigh) — cross-provider read-only audit of Sol's Wave III Lean 4 formalization.  
**Evidence discipline:** Cross-provider AI review is internal review, not independent human peer review. Kernel replay and `#print axioms` certify logical validity inside Lean's kernel under standard axioms; semantic faithfulness against the paper statements was judged by line-by-line inspection and should be re-checked by human referees.

**Audited targets (read-only; unmodified locally and on Hail):**
1. `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean` (1,560 lines, 75,890 bytes, 0 CR bytes, SHA-256 `4e4e0200f9293450ff88abfa7fa6b812a2169531bf3b76fa2e3ce2058a3bbae3`)
2. `notes/phase63/w3-lean-doubling-window-sol.md` (215 lines, 12,658 bytes, 0 CR bytes, SHA-256 `2d6f776e6189da27c115ad89f0c094b84416aa5b606346fb394571329199cb00`)

**Paper & repo baselines compared:**
- `notes/phase63/w1-g-doubling-window-sol.md`
- `notes/phase63/w2-ex-euler-eg-sol.md`
- `NormalityChecker/SharpTranslation.lean`, `NormalityChecker/BinaryDiscrepancy.lean`, `NormalityChecker/SimpleNormalityKernel.lean`, `NormalityChecker/ComplementaryRadixBounds.lean`, `NormalityChecker/Phase62MultiBaseDiscrepancy.lean`

---

## Verdict: **Accept**

Both audited Wave III deliverables are clean, faithful, non-vacuous, and independently verified on Hail:
- Local and Hail copies of `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean` match byte-for-byte (`75,890` bytes, `0` CR bytes, SHA-256 `4e4e0200f9293450ff88abfa7fa6b812a2169531bf3b76fa2e3ce2058a3bbae3`), and all direct project imports plus `lean-toolchain`, `lake-manifest.json`, and `lakefile.toml` match after LF normalization.
- Independent read-only Hail replay under `flock /tmp/p63-lake.lock` passes `lake env leanchecker NormalityChecker.Phase63DoublingWindowDiscrepancy` (exit 0, 0 stdout bytes, 0 stderr bytes) and direct read-only source elaboration `lake env lean NormalityChecker/Phase63DoublingWindowDiscrepancy.lean` (exit 0, 0 warnings, 0 errors, 0 stdout/stderr bytes).
- Every one of the 66 constants in namespace `NormalityChecker.Phase63DoublingWindowDiscrepancy` (54 public source declarations + 12 generated public declarations), as well as the upstream arithmetic input `NormalityChecker.ComplementaryRadixBounds.euler_smooth23_floor_five_halves`, depends exclusively on a subset of `{propext, Classical.choice, Quot.sound}`.
- Zero forbidden tokens (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `LC.mk`, `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler`, `import all`, `set_option`, `opaque`, `csimp`).
- Every public definition matches the repository's canonical extreme interval discrepancy (`windowDeficit` agrees with `SharpTranslation.sampleDisc` and `Phase62MultiBaseDiscrepancy.normalizedGap` at `m = 0`) and the paper formulas in `w1-g-doubling-window-sol.md` and `w2-ex-euler-eg-sol.md`, with no hidden shortcuts, tautologies, vacuous hypotheses, or smuggled external inputs. Base 10 is cleanly excluded by `hsmooth : b = 2 ^ i * 3 ^ j`.

There are **0 Critical** and **0 Major** findings. Two non-blocking **Minor** items document mandatory Wave IV integration and evidence-boundary discipline, and four **Nits** note optional polish.

---

## 1. Independent Read-Only Hail Replay, Hashes & Hygiene Audit

### 1.1 Environment, Toolchain & File Integrity

| Item | Local (`C:\Users\chaos\MathematicsResearch`) | Hail (`~/phase38-full-gate`) | Match |
| --- | --- | --- | --- |
| Git branch / `HEAD` | `research/phase-63-classical-digit-distribution` / `03e83e6d96c58511c3ecadd76b2fac546b3adad3` | `063adf6c1a58aeb3a56ecfaf7587659876b9ebe2` (tracked worktree clean before & after audit) | Matches receipt |
| `lean-toolchain` | `leanprover/lean4:v4.36.0` (LF SHA-256 `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`) | `leanprover/lean4:v4.36.0` (raw/LF SHA-256 `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`) | Exact (LF) |
| `lake env lean --version` | — | `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` | Matches receipt |
| `Phase63DoublingWindowDiscrepancy.lean` | 75,890 bytes, **0 CR**, SHA-256 `4e4e0200f9293450ff88abfa7fa6b812a2169531bf3b76fa2e3ce2058a3bbae3` | 75,890 bytes, **0 CR**, SHA-256 `4e4e0200f9293450ff88abfa7fa6b812a2169531bf3b76fa2e3ce2058a3bbae3` | Exact (byte-for-byte) |
| `notes/phase63/w3-lean-doubling-window-sol.md` | 12,658 bytes, **0 CR**, SHA-256 `2d6f776e6189da27c115ad89f0c094b84416aa5b606346fb394571329199cb00` | — | Pure LF verified |
| `NormalityChecker/SharpTranslation.lean` | LF SHA-256 `62ea5bffaaf271b6fe8ee91895560701452ed0d06e049ddbc822ab4a34409f95` | Raw/LF SHA-256 `62ea5bffaaf271b6fe8ee91895560701452ed0d06e049ddbc822ab4a34409f95` | Exact (LF) |
| `NormalityChecker/ComplementaryRadixBounds.lean` | 0 CR, SHA-256 `d998f919a25cec8d69dc93f38a6a8582f9ca76c7281e395ea03a17de5bb83646` | 0 CR, SHA-256 `d998f919a25cec8d69dc93f38a6a8582f9ca76c7281e395ea03a17de5bb83646` | Exact (byte-for-byte) |
| `NormalityChecker/BinaryDiscrepancy.lean` | LF SHA-256 `06ed9c7eed4fb428d92d295846e12cc25ab26ef8ed6a9ba4e3eff5750cf33066` | Raw/LF SHA-256 `06ed9c7eed4fb428d92d295846e12cc25ab26ef8ed6a9ba4e3eff5750cf33066` | Exact (LF) |
| `NormalityChecker/Basic.lean` | LF SHA-256 `14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325` | Raw/LF SHA-256 `14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325` | Exact (LF) |
| `NormalityChecker/SimpleNormalityKernel.lean` | LF SHA-256 `bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75` | Raw/LF SHA-256 `bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75` | Exact (LF) |
| `lake-manifest.json` | LF SHA-256 `aa7e89e9b70777b6a02b6991832c040ce062934b74a8377b6e2d7586e8de6a13` | Raw/LF SHA-256 `aa7e89e9b70777b6a02b6991832c040ce062934b74a8377b6e2d7586e8de6a13` | Exact (LF) |
| `lakefile.toml` | LF SHA-256 `a482316895e1df65e7e4670ed1f5a22e26bb1f7885f1d820eb55585b3c73b189` | Raw/LF SHA-256 `a482316895e1df65e7e4670ed1f5a22e26bb1f7885f1d820eb55585b3c73b189` | Exact (LF) |

Freshness check on Hail:
- `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean`: mtime `2026-12-12 13:15:41.837378184 -0600` (75,890 bytes)
- `.lake/build/lib/lean/NormalityChecker/Phase63DoublingWindowDiscrepancy.olean`: mtime `2026-12-12 13:15:49.699565533 -0600` (114,256 bytes)
- `.lake/build/lib/lean/NormalityChecker/Phase63DoublingWindowDiscrepancy.olean.private`: mtime `2026-12-12 13:15:49.828568607 -0600` (4,857,144 bytes)

### 1.2 Independent Hail Execution Log (all Lean commands wrapped in `flock /tmp/p63-lake.lock`)

| Command (in `~/phase38-full-gate`) | Exit | Stdout bytes | Stderr bytes | Elapsed ns | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| `lake env leanchecker NormalityChecker.Phase63DoublingWindowDiscrepancy` | 0 | 0 | 0 | 5,978,501,001 | Kernel replay passed cleanly |
| `lake env lean NormalityChecker/Phase63DoublingWindowDiscrepancy.lean` (read-only, no `-o`) | 0 | 0 | 0 | 6,747,361,867 | Full source elaboration & kernel check: 0 warnings, 0 errors |
| `lake env lean --stdin` (MetaM environment scan + `Lean.collectAxioms` across all constants in namespace + upstream `euler_smooth23_floor_five_halves`) | 0 | — | 0 | 3,575,256,610 | `TOTAL_ENV_CONSTANTS=66`, `UNION_AXIOMS=[Classical.choice, Quot.sound, propext]`, `BAD_COUNT=0` |
| `lake env lean --stdin` (literal `#print axioms` on all 54 public source decls + upstream `euler_smooth23_floor_five_halves`) | 0 | 7,784 | 0 | 2,647,815,961 | `PRINTED_DECLS=55`, `NONSTANDARD=0` |
| `lake env lean --stdin` (independent bridge & non-vacuity checks against `Phase62MultiBaseDiscrepancy` and `SharpTranslation`) | 0 (Lean) | — | 0 (Lean) | — | `ALL_INDEPENDENT_AUDIT_CHECKS_PASSED` (see §2.3) |

### 1.3 Forbidden-Token Scan

Whole-word regex scan (`\b...\b`) and raw substring scan of `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean`:
- **Whole-word hits (`0` for every token):** `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `LC.mk`, `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler`, `import all`.
- **Substring hits:** only `admit` (1 hit, English word `"admits"` in the docstring on line 1386: `/-- Every positive affine cut-off admits a window... -/`). Zero hits in code or comments for `set_option`, `opaque`, `macro`, `elab`, `syntax`, `csimp`, or any unsoundness/escape mechanism.

---

## 2. Definition Faithfulness & Anti-Vacuity Audit

### 2.1 Public Definitions (13/13 audited line-by-line)

| # | Line | Definition | Faithfulness check against repo & W1-G / W2-EX |
| ---: | ---: | --- | --- |
| 1 | L20 | `windowDisc b x m N` | `radixDiscrepancy b ((b : ℝ) ^ m * x) N`. Matches `w1-g` §7 verbatim. `windowDisc_eq_sampleDisc` proves equality to `SharpTranslation.sampleDisc (fun i => shift b x (m + i)) N` via `pow_add`, so it is genuinely $D_{[m, m+N)}(x; b)$ over the `N` shifted fractional parts $\{b^m x\}, \dots, \{b^{m+N-1} x\}$ counting repeated values by index. |
| 2 | L23 | `windowDeficit b x m N` | `(N : ℝ) * (1 - windowDisc b x m N)`. Matches $W(m, N) = N(1 - D_{[m, m+N)}(x; b))$ verbatim. At `m = 0`, `windowDeficit_zero_start` gives `(N : ℝ) * (1 - radixDiscrepancy b x N)`, matching `SharpTranslation.sampleDisc` and `Phase62MultiBaseDiscrepancy.normalizedGap b x N = windowDeficit b x 0 N / (Real.log N)^2` (independently verified in Lean). |
| 3 | L26 | `scaledDist b x p` | `(b : ℝ) ^ p * distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)`. Upstream `SimpleNormalityKernel.distInt y = min (Int.fract y) (1 - Int.fract y)` is the true nearest-integer distance $\|y\|$ (certified by `near_iff_distInt_le`), so this is exact $A_p = b^p \|b^p(b-1)x\|$. |
| 4 | L29 | `doublingCenter b x T` | `windowDeficit b x T T - Real.log (T : ℝ) / (2 * Real.log (b : ℝ))`. Exact $B_T = W_T - \frac{1}{2}\log_b T$. Every theorem using it enforces `2 ≤ b` and either `0 < T` or `atTop`, preventing any `Real.log 0` / division-by-zero junk-value pathology. |
| 5 | L32 | `sharpCoeff b` | `(b : ℝ) * ((b : ℝ) - 1) / (2 * Real.exp 1 * Real.log (b : ℝ))`. Exact $C_b = \frac{b(b-1)}{2 e \ln b}$ from `w1-g` (6). |
| 6 | L35 | `missCost b m N h j lam` | `(j : ℝ) + lam * (N : ℝ) * ((b : ℝ) ^ (N - 1 - j) - 1) / (((b : ℝ) - 1) * (b : ℝ) ^ (m + h))`. Exact match to `w2-ex` (1) and §6 handoff. Under the finite-profile hypotheses `j < K` and `2 * K < N - 1`, `N - 1 - j ≥ K + 1 ≥ 2`, so natural subtraction never truncates. |
| 7 | L39 | `eulerAffine a c d` | `((a : ℝ) * Real.exp 1 + (c : ℝ)) / (d : ℝ)`. Exact $(ae + c)/d$. Every theorem using it requires `a ≠ 0` and `0 < d`. |
| 8 | L72 | `hits b x m N a l` | `(range N).filter (fun i => Int.fract (shift b x (m + i) - a) ≤ l)`. Exact closed directed circular arc $J(a, \ell)$ on index set `range N`, counting multiplicity at distinct indices and handling wrapping and singleton arcs (`l = 0`). |
| 9 | L76 | `misses b x m N a l` | `N - (hits b x m N a l).card`. Exact miss count $M(J)$; never underflows because `hits ⊆ range N`. |
| 10 | L809 | `proportionalScaledDist b x kap p` | `Real.exp ((kap - 1) * (p : ℝ) * Real.log (b : ℝ)) * distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)`. Exact $A_p^{(\rho)} = b^{(\kappa - 1)p} \delta_p$ for `b ≥ 2`; reduces to `scaledDist b x p` at `kap = 2` (`proportionalScaledDist_two`). |
| 11 | L813 | `proportionalCenter b x kap m N` | `windowDeficit b x m N - Real.log (N : ℝ) / (kap * Real.log (b : ℝ))`. Exact $B_T^{(\rho)} = W(m, N) - \frac{\log_b N}{\kappa}$ from `w1-g` §6; definitionally equal to `doublingCenter b x T` at `kap = 2, m = N = T`. |
| 12 | L816 | `proportionalCoeff b kap` | `(b : ℝ) * ((b : ℝ) - 1) / (kap * Real.exp 1 * Real.log (b : ℝ))`. Exact $\frac{b(b-1)}{\kappa e \ln b}$ from `w1-g` (12); definitionally equal to `sharpCoeff b` at `kap = 2`. |
| 13 | L1311 | `eulerCenter b a d` | `Real.log (5 * Real.exp 1 * Real.log (b : ℝ) / ((d : ℝ) * (a.natAbs : ℝ) * (b : ℝ) * ((b : ℝ) - 1)^2)) / (2 * Real.log (b : ℝ))`. Exact $H_{b,a,d} = \frac{1}{2}\log_b\bigl(\frac{5 e \ln b}{d |a| b (b - 1)^2}\bigr)$ from `w1-g` (10) and §7. |

### 2.2 Public Theorems (41/41 audited for faithfulness & non-vacuity)

- **Window identities & bounds (L42–L195):**
  - `windowDisc_eq_sampleDisc`, `windowDisc_zero_start`, `windowDeficit_zero_start`, `windowDeficit_nonneg`, `windowDeficit_le_length`: unconditional exact identities and `[0, N]` bounds.
  - `windowDeficit_le_closedArcCost` (`0 ≤ l`, `l < 1`) and `exists_minimizingClosedArc` (`0 < N`): prove the exact closed-arc identity $W(m, N) = \min_J (M(J) + N \ell(J))$ attained by sample endpoints (including `i = j` / `l = 0`, wrapping arcs, and repeated sample values), bridged via `SharpTranslation.arc_le` and `SharpTranslation.interval_eq_arc_excess`.
- **Forward tail-span bounds (L232–L353):**
  - `scaledDist_nonneg`, `windowDeficit_le_tailSpan` (`2 ≤ b`, `h < N`), `windowDeficit_le_offset_bound_sharp` (`2 ≤ b`, `h < T`), `windowDeficit_le_offset_bound` (`2 ≤ b`, `h < T`): unconditional upper bounds matching `w1-g` (5), handling both `L < 1` (arc projection) and `L ≥ 1` (`W ≤ N ≤ N L`), as well as both signs of the nearest-integer error.
- **Inverse finite rigidity & miss-cost profile (L414–L630):**
  - `closedArc_span` (`2 ≤ b`, `0 ≤ l`, `2 * M < N - 1`, `(b^(M+2) - 1) * l < b - 1`): faithfully implements the adjacent-hit lift, geometric integer sum `(b^q - 1) = (b - 1) * J`, strong-induction chain `w i = b^(i-s) * w s` over consecutive temporal hits (gap $\le M + 1$), and first-to-last span bound $A_{m+s}(b^{t-s} - 1) \le b^{m+s}(b-1)\ell$. Notice `hguard` is the sharper gap-bounded guard from `w2-ex` §6 (weaker hypothesis than `w1-g`'s `(b^(M+1) + 1) b l < 1`), and already forces `l < 1/(b+1) < 1` and `N ≥ 2`.
  - `windowDeficit_ge_missCost_of_le`: signature matches `w2-ex` §6 character-for-character. Every hypothesis (`2 ≤ b`, `0 < K`, `2 * K < N - 1`, `((b^(K+1)-1)*K) < (b-1)*N`, pointwise `lam` floor, `L ≤ K`, `L ≤ missCost ...`) is jointly satisfiable (e.g., `K = 1, N = b + 2`, as directly witnessed by `eulerAffine_finite_profile_nonvacuous`).
- **Affine Euler smooth-23 transfer & finite profile (L655–L730, L1388–L1427):**
  - `eulerAffine_scaledDist_smooth23` and `eulerAffine_windowDeficit_smooth23`: signatures match `w2-ex` §6 character-for-character. Built directly on upstream `ComplementaryRadixBounds.euler_smooth23_floor_five_halves` at `s = a.natAbs * (b - 1)`, with `affine_distance_le` handling both `a > 0` and `a < 0` and arbitrary `c : ℤ`, `d > 0`. Zero external inputs are smuggled in.
  - `eulerAffine_finite_profile_nonvacuous`: proves joint non-vacuity of `eulerAffine_windowDeficit_smooth23` by instantiating it at `K = 1`, `N = b + 2`, `L = min 1 (missCost b m N 0 0 lam) > 0` (see Nit N1 regarding `∃ Q` vs `∀ Q` in the public type).
- **Disjoint subwindow prefix superadditivity & binary `1/4` corollary (L751–L807, L1484–L1541):**
  - `windowDeficit_prefix_ge_sum_disjoint`: clean partition superadditivity over arbitrary finite pairwise disjoint `Ico (m i) (m i + N i) ⊆ Ico 0 P`, handling `P = 0`, empty `I`, and zero-length subwindows.
  - `windowDeficit_binary_prefix_of_doubling_floor` and `euler_binary_prefix_quarter`: sum disjoint dyadic doubling windows `[2^(k₀+i), 2^(k₀+i+1))` to obtain `(1/4 - η) * (log_2 P)^2 ≤ windowDeficit 2 (Real.exp 1) 0 P` eventually for every `η > 0`, matching `w2-ex` (7) at `b = 2`.
- **Proportional-window transfer & doubling-window floor (L847–L1146):**
  - `closedArc_proportional_bound` (`1 ≤ kap`) and `closedArc_doubling_bound`: retain the exact finite span factor `1 - (b^(t-s))⁻¹` on the LHS while optimizing `U * exp(-(kap * log b) * U) ≤ 1 / (kap * e * log b)` via `Real.add_one_le_exp`.
  - `floor_to_proportional_eventually` (`1 < kap`, `m → ∞`, `N → ∞`, `(kap - 1) m - N ≤ D` eventually) and `floor_to_proportional_ceil_eventually` (`0 < α < β`, `D = β / α`): eliminate all geometric guards via `eventual_arc_guards` (`r = 1 - 1/kap > 0`). Independently verified non-vacuous in Lean for `b = 2, α = 1, β = 2, x = Real.exp 1`.
  - `floor_to_doubling_eventually` and `floor_to_doubling_log`: match `w1-g` §7 verbatim (`D = 0` via `floor_to_proportional_eventually`).
- **Doubling-window liminf trichotomy (L1149–L1302):**
  - `doublingCenter_frequently_le_of_scaledDist_frequently_le`: introduces a free real shift `J` and `h = ⌈log p / (2 log b) + J⌉₊`, cleanly covering `c = 0` and exact-zero distances without `log 0` case splits.
  - `scaledDist_liminf_zero_iff_doublingCenter_liminf_negInf`: exact equivalence $\liminf A_p = 0 \iff \liminf B_T = -\infty$ (valid because `0 ≤ scaledDist b x p` globally). Non-vacuous: both sides hold at `x = 0` (independently verified in Lean) and fail at `b = 2, x = Real.exp 1`.
  - `scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf`: exact equivalence $\liminf A_p = +\infty \iff \liminf B_T = +\infty$. Non-vacuous: both sides hold at `b = 2, x = 1/3` (independently verified in Lean via `3 ∤ 2^p ⇒ distInt(2^p/3) ≥ 1/3`) and fail at `x = 0`.
  - `scaledDist_liminf_finite_pos_iff_doublingCenter_liminf_finite`: exact equivalence $0 < \liminf A_p < +\infty \iff -\infty < \liminf B_T < +\infty$, obtained cleanly by negating the two endpoint regimes; the three regimes form a mutually exclusive, exhaustive partition of all real `x`, and the middle regime is inhabited by the lacunary series $\sum_j b^{-2^j}$ (`w1-g` §6, $\sigma = 0, \kappa = 2$).
- **Euler smooth-23 instantiations & terminating control (L1316–L1385, L1430–L1435, L1544–L1559):**
  - `eulerAffine_doublingCenter_eventually_smooth23` and `euler_doublingCenter_eventually_smooth23`: exact smooth-23 centered lower bound `eulerCenter b a d - η ≤ doublingCenter b (eulerAffine a c d) T` eventually for every `η > 0`.
  - Concrete bare-Euler instantiations in all 7 smooth-23 bases `2, 3, 4, 6, 8, 9, 12` (`euler_doublingCenter_base_{two,three,four,six,eight,nine,twelve}`) plus signed affine composite example `eulerAffine_neg_two_add_three_over_five_base_six` (`(-2e + 3)/5` in base 6): zero hypotheses beyond `0 < η`, zero external inputs. Base 10 is cleanly excluded because `5 ∣ 10` makes `hsmooth : 10 = 2 ^ i * 3 ^ j` impossible (independently proved in Lean).
  - `windowDeficit_eq_zero_of_scaledDist_eq_zero` and `binary_half_windowDeficit`: exact zero-deficit witness for `x = 1/2` in base 2 on `[1, 1 + N)`.

### 2.3 Independent Lean Cross-Checks Executed on Hail

An in-memory `lake env lean --stdin` script on Hail (under `flock /tmp/p63-lake.lock`, writing zero files) independently proved all five audit assertions with zero `sorry`:
1. `Phase62MultiBaseDiscrepancy.normalizedGap b x N = windowDeficit b x 0 N / (Real.log (N : ℝ)) ^ 2`.
2. `windowDeficit b x 0 N = (N : ℝ) * (1 - SharpTranslation.sampleDisc (shift b x) N)`.
3. `¬ ∃ i j : ℕ, 10 = 2 ^ i * 3 ^ j` (clean base-10 exclusion).
4. Concrete witnesses for Regime 1 (`b = 2, x = 0`) and Regime 3 (`b = 2, x = 1/3`) of the doubling trichotomy.
5. Concrete instantiation of `floor_to_proportional_ceil_eventually` at `b = 2, α = 1, β = 2, x = Real.exp 1`.

---

## 3. Itemized Findings

### Critical
None.

### Major
None.

### Minor (Non-Blocking for Wave III; Required at Wave IV Integration)

- **M1. Module not yet wired into `NormalityChecker.lean` or `Audit.lean`.**  
  As expected for an isolated Wave III lane, `NormalityChecker.lean` does not yet `public import NormalityChecker.Phase63DoublingWindowDiscrepancy`, and `Audit.lean` does not yet contain `#print axioms` entries for its declarations.  
  *Action at Wave IV:* add `public import NormalityChecker.Phase63DoublingWindowDiscrepancy` to `NormalityChecker.lean`, add `#print axioms` lines to `Audit.lean`, and rerun the full Hail gate (`lake build`, `Audit.lean`, `leanchecker`, `scripts/verify.sh`, and `readme_theorems.lean`).

- **M2. Strict evidence-label boundary for unformalized W1-G / W2-EX paper claims.**  
  Both `Phase63DoublingWindowDiscrepancy.lean` and `notes/phase63/w3-lean-doubling-window-sol.md` are completely accurate about what is kernel-verified. When registering Phase 63 results in Wave IV (`docs/registry/`, `README.md`, manuscript), the following paper claims from `w1-g-doubling-window-sol.md` and `w2-ex-euler-eg-sol.md` are **not** formalized in this module and must remain `Paper proof`, `Lean-supported paper proof`, `Finite certificate`, or `External input` (never `Kernel-verified`):
  - Bare-binary Euler `9/2` doubling constant $H = \frac{1}{2}\log_2(9 e \ln 2 / 2)$ (`w1-g` §4; Lean uses the uniform smooth-23 `5/2` floor at base 2).
  - Binary bounded-centered doubling-start count $\#\{1 \le T \le N : B_T \le H\} = O_H(1 + \log^* N)$ (`w1-g` §5) and the resulting super-logarithmic prefix improvement $(W(0, N) - \frac{1}{4}(\log_2 N)^2)/\log_2 N \to +\infty$ (`w2-ex` §4).
  - Full proportional-window upper direction / trichotomy, restricted exponent $\mu_{b,b-1}(x)$ critical/subcritical/supercritical constructions, and external irrationality-measure comparisons for $\pi$ and $\ln 2$ (`w1-g` §6).
  - Periodic integer-grid phase refinement $\Phi_b(\{\frac{1}{2}\log_b T + a_{\lambda_*}\})$ (`w2-ex` §2 (3)–(4)), explicit Padé cutoff formula $Q = \max(7, D_{J+1})$ and signed Padé identity (`w2-ex` §1), Track E restart separation $\tau(p) > 2T$ (`w2-ex` §3), and the shifted sparse binary control $x_0$ (`w2-ex` §5).

### Nits

- **N1. Existential `Q` quantifier in `eulerAffine_finite_profile_nonvacuous` (L1388–L1427).**  
  In the proof body, `Q` is genuinely obtained from `eulerAffine_windowDeficit_smooth23` and applied at `m` with `Q ≤ a.natAbs * (b - 1) * b ^ m`, `K = 1`, `N = b + 2`, `0 < L ≤ windowDeficit ...`. However, in the public theorem type `∃ Q m N K : ℕ, ∃ L : ℝ, Q ≤ ... ∧ ...`, `Q` is not tied to the universal cutoff predicate of `eulerAffine_windowDeficit_smooth23` (so `Q = 0` would satisfy that one conjunct in the bare type, though `0 < L ≤ windowDeficit` remains non-trivial). Stating `∀ Q : ℕ, ∃ m N K : ℕ, ∃ L : ℝ, ...` (or bundling `(∀ m N K L, ...) ∧ (∃ m N K L, ... ∧ 0 < L)`) would make non-vacuity past every cutoff manifest from the type alone.
- **N2. Unused positivity hypothesis `_hc : 0 < c` in `floor_to_proportional_eventually` (L1010).**  
  Because `0 < proportionalCoeff b kap * Real.exp (...) < c` already forces `0 < c`, `_hc` is unused in the proof. Keeping it for signature uniformity with `floor_to_doubling_eventually` is harmless.
- **N3. Universal ceiling rounding bound `D = β / α` in `floor_to_proportional_ceil_eventually` (L1064–L1100).**  
  The ceiling specialization plugs the worst-case rounding bound $D = \beta / \alpha$ into `floor_to_proportional_eventually` (which is sharp in general and harmless since `floor_to_doubling_eventually` uses `D = 0` directly; rational pairs with $\alpha = 1$ have $\Delta_T \le 0$ and can invoke `floor_to_proportional_eventually` with `D = 0` if sharper constants are needed).
- **N4. Minor prose clarity in `notes/phase63/w3-lean-doubling-window-sol.md`.**  
  The receipt note accurately records every verified artifact, command, hash, and all 66 declarations; adding one sentence noting explicitly that `hsmooth : b = 2 ^ i * 3 ^ j` excludes base 10 (and every radix with a prime factor $\ge 5$) and that `NormalityChecker.lean` / `Audit.lean` registration is deferred to Wave IV would make it even more self-contained.

---

## 4. Complete Axiom Audit Table (All 66 Public & Generated Constants + Upstream Input)

Independently verified on Hail (`~/phase38-full-gate`, Lean `4.36.0`) by both `Lean.collectAxioms` over the full imported environment and literal `#print axioms` via `lake env lean --stdin`. Every declaration depends **only** on a subset of `{propext, Classical.choice, Quot.sound}`.

### 4.1 Source Declarations (54/54 in source order)

| # | Line | Kind | Declaration (`NormalityChecker.Phase63DoublingWindowDiscrepancy.*`) | Axioms |
| ---: | ---: | --- | --- | --- |
| 1 | L20 | `def` | `windowDisc` | `propext`, `Classical.choice`, `Quot.sound` |
| 2 | L23 | `def` | `windowDeficit` | `propext`, `Classical.choice`, `Quot.sound` |
| 3 | L26 | `def` | `scaledDist` | `propext`, `Classical.choice`, `Quot.sound` |
| 4 | L29 | `def` | `doublingCenter` | `propext`, `Classical.choice`, `Quot.sound` |
| 5 | L32 | `def` | `sharpCoeff` | `propext`, `Classical.choice`, `Quot.sound` |
| 6 | L35 | `def` | `missCost` | `propext`, `Classical.choice`, `Quot.sound` |
| 7 | L39 | `def` | `eulerAffine` | `propext`, `Classical.choice`, `Quot.sound` |
| 8 | L42 | `theorem` | `windowDisc_eq_sampleDisc` | `propext`, `Classical.choice`, `Quot.sound` |
| 9 | L52 | `theorem` | `windowDisc_zero_start` | `propext`, `Classical.choice`, `Quot.sound` |
| 10 | L56 | `theorem` | `windowDeficit_zero_start` | `propext`, `Classical.choice`, `Quot.sound` |
| 11 | L60 | `theorem` | `windowDeficit_nonneg` | `propext`, `Classical.choice`, `Quot.sound` |
| 12 | L65 | `theorem` | `windowDeficit_le_length` | `propext`, `Classical.choice`, `Quot.sound` |
| 13 | L72 | `def` | `hits` | `propext`, `Classical.choice`, `Quot.sound` |
| 14 | L76 | `def` | `misses` | `propext`, `Classical.choice`, `Quot.sound` |
| 15 | L92 | `theorem` | `windowDeficit_le_closedArcCost` | `propext`, `Classical.choice`, `Quot.sound` |
| 16 | L131 | `theorem` | `exists_minimizingClosedArc` | `propext`, `Classical.choice`, `Quot.sound` |
| 17 | L232 | `theorem` | `scaledDist_nonneg` | `propext`, `Classical.choice`, `Quot.sound` |
| 18 | L239 | `theorem` | `windowDeficit_le_tailSpan` | `propext`, `Classical.choice`, `Quot.sound` |
| 19 | L323 | `theorem` | `windowDeficit_le_offset_bound_sharp` | `propext`, `Classical.choice`, `Quot.sound` |
| 20 | L337 | `theorem` | `windowDeficit_le_offset_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| 21 | L414 | `theorem` | `closedArc_span` | `propext`, `Classical.choice`, `Quot.sound` |
| 22 | L580 | `theorem` | `windowDeficit_ge_missCost_of_le` | `propext`, `Classical.choice`, `Quot.sound` |
| 23 | L655 | `theorem` | `eulerAffine_scaledDist_smooth23` | `propext`, `Classical.choice`, `Quot.sound` |
| 24 | L698 | `theorem` | `eulerAffine_windowDeficit_smooth23` | `propext`, `Classical.choice`, `Quot.sound` |
| 25 | L751 | `theorem` | `windowDeficit_prefix_ge_sum_disjoint` | `propext`, `Classical.choice`, `Quot.sound` |
| 26 | L809 | `def` | `proportionalScaledDist` | `propext`, `Classical.choice`, `Quot.sound` |
| 27 | L813 | `def` | `proportionalCenter` | `propext`, `Classical.choice`, `Quot.sound` |
| 28 | L816 | `def` | `proportionalCoeff` | `propext`, `Classical.choice`, `Quot.sound` |
| 29 | L847 | `theorem` | `closedArc_proportional_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| 30 | L924 | `theorem` | `closedArc_doubling_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| 31 | L1009 | `theorem` | `floor_to_proportional_eventually` | `propext`, `Classical.choice`, `Quot.sound` |
| 32 | L1064 | `theorem` | `floor_to_proportional_ceil_eventually` | `propext`, `Classical.choice`, `Quot.sound` |
| 33 | L1108 | `theorem` | `floor_to_doubling_eventually` | `propext`, `Classical.choice`, `Quot.sound` |
| 34 | L1140 | `theorem` | `floor_to_doubling_log` | `propext`, `Classical.choice`, `Quot.sound` |
| 35 | L1149 | `theorem` | `doublingCenter_frequently_le_of_scaledDist_frequently_le` | `propext`, `Classical.choice`, `Quot.sound` |
| 36 | L1219 | `theorem` | `scaledDist_liminf_zero_iff_doublingCenter_liminf_negInf` | `propext`, `Classical.choice`, `Quot.sound` |
| 37 | L1247 | `theorem` | `scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf` | `propext`, `Classical.choice`, `Quot.sound` |
| 38 | L1272 | `theorem` | `scaledDist_liminf_finite_pos_iff_doublingCenter_liminf_finite` | `propext`, `Classical.choice`, `Quot.sound` |
| 39 | L1311 | `def` | `eulerCenter` | `propext`, `Classical.choice`, `Quot.sound` |
| 40 | L1316 | `theorem` | `eulerAffine_doublingCenter_eventually_smooth23` | `propext`, `Classical.choice`, `Quot.sound` |
| 41 | L1352 | `theorem` | `euler_doublingCenter_eventually_smooth23` | `propext`, `Classical.choice`, `Quot.sound` |
| 42 | L1358 | `theorem` | `euler_doublingCenter_base_two` | `propext`, `Classical.choice`, `Quot.sound` |
| 43 | L1362 | `theorem` | `euler_doublingCenter_base_three` | `propext`, `Classical.choice`, `Quot.sound` |
| 44 | L1366 | `theorem` | `euler_doublingCenter_base_four` | `propext`, `Classical.choice`, `Quot.sound` |
| 45 | L1370 | `theorem` | `euler_doublingCenter_base_six` | `propext`, `Classical.choice`, `Quot.sound` |
| 46 | L1374 | `theorem` | `euler_doublingCenter_base_eight` | `propext`, `Classical.choice`, `Quot.sound` |
| 47 | L1378 | `theorem` | `euler_doublingCenter_base_nine` | `propext`, `Classical.choice`, `Quot.sound` |
| 48 | L1382 | `theorem` | `euler_doublingCenter_base_twelve` | `propext`, `Classical.choice`, `Quot.sound` |
| 49 | L1388 | `theorem` | `eulerAffine_finite_profile_nonvacuous` | `propext`, `Classical.choice`, `Quot.sound` |
| 50 | L1430 | `theorem` | `eulerAffine_neg_two_add_three_over_five_base_six` | `propext`, `Classical.choice`, `Quot.sound` |
| 51 | L1484 | `theorem` | `windowDeficit_binary_prefix_of_doubling_floor` | `propext`, `Classical.choice`, `Quot.sound` |
| 52 | L1522 | `theorem` | `euler_binary_prefix_quarter` | `propext`, `Classical.choice`, `Quot.sound` |
| 53 | L1544 | `theorem` | `windowDeficit_eq_zero_of_scaledDist_eq_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| 54 | L1556 | `theorem` | `binary_half_windowDeficit` | `propext`, `Classical.choice`, `Quot.sound` |

### 4.2 Generated Public Declarations (12/12) & Upstream Arithmetic Dependency

| # | Constant | Axioms |
| ---: | --- | --- |
| 55 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.doublingCenter._proof_1` | `propext` |
| 56 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerCenter._proof_1` | `propext` |
| 57 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 58 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerCenter.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 59 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.hits.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 60 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.missCost.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 61 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.misses.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 62 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.proportionalCoeff.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 63 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 64 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.sharpCoeff.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 65 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| 66 | `NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDisc.eq_1` | `propext`, `Classical.choice`, `Quot.sound` |
| Upstream | `NormalityChecker.ComplementaryRadixBounds.euler_smooth23_floor_five_halves` | `propext`, `Classical.choice`, `Quot.sound` |

---

*Cross-provider AI review is internal review, not independent human peer review.*
