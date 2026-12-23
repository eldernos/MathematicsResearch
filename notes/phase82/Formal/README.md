# Phase 82 · Formalization Companion (`G3`)

This companion indexes all **98** public declarations proved in Lean 4 during Phase 82 across three new modules in the `NormalityLogSeries` build unit:

1. [`NormalityChecker/Phase82MovingWindow.lean`](../../../NormalityChecker/Phase82MovingWindow.lean) — **24** public declarations (moving-endpoint rounding, fixed-interval second-moment energy, real-frequency dilation, Dirichlet residue mesh, nonstationary/stationary integrals, quadrature variation, and linear-denominator reduction for LS-28 §3 and Package B §3). Independently audited **PASS WITH MINOR NOTES** in [`reviews/phase82/G3a-lean-review.md`](../../../reviews/phase82/G3a-lean-review.md).
2. [`NormalityChecker/Phase82ExposureMartingale.lean`](../../../NormalityChecker/Phase82ExposureMartingale.lean) — **54** public declarations (Part I: finite permutation exposure bijection, stabilizer/fibre counts, conditional uniformity, averaged phase-mean bound, and sampling-loss inequality for LS-29 §3; Part II: bounded-difference real and complex Azuma–Hoeffding proved from scratch on Mathlib's `SubGaussian` MGF tail, progression-splitting filtration, and the exact shell failure bound (5.2) for LS-29 §5). Independently audited **PASS WITH MINOR NOTES** in [`reviews/phase82/G3b-lean-review.md`](../../../reviews/phase82/G3b-lean-review.md).
3. [`NormalityChecker/Phase82Extensions.lean`](../../../NormalityChecker/Phase82Extensions.lean) — **20** public declarations (Part A: infinite binary subsum injectivity, odd tail bound, two-label block separation, and buffered orientation uniqueness for Package A §§2, 5.2; Part B: frozen-slope Taylor remainder, projected-label $\eta/4$ gap, vector column mode, and quintic Hermite $C^2$ pole-cutoff jets for Package B §§2, 4, 6.1; Part C: sharp rational sampling-loss hierarchy, chunk squared-norm lag decomposition, and prefix-to-complete-chunk reduction for Package C §§2, 3, 5). Independently audited **PASS WITH MINOR NOTES** in [`reviews/phase82/G3c-lean-review.md`](../../../reviews/phase82/G3c-lean-review.md).

**Evidence scope and boundaries.** Every declaration listed below is **Kernel-verified** in Lean 4 (`Lean 4.36.0`, `Lake 5.0.0`, compiled with `-DwarningAsError=true` on Hail, zero `sorry`/`admit`/`axiom`/`native_decide`, depending exclusively on subsets of `[propext, Classical.choice, Quot.sound]`). The prose arguments connecting these formal building blocks to the infinite asymptotic normality, transcendence, and algebraic-independence theorems remain **Paper proof** (or **Lean-supported paper proof** where the named formal steps are imported). Cross-model review is not independent human peer review.

---

## 1. Module summary and Hail audit provenance

| Module | Build unit | Lines | Public decls | Independent audit | Axiom footprint | First unformalized estimate in chain |
| --- | --- | ---: | ---: | --- | --- | --- |
| [`Phase82MovingWindow.lean`](../../../NormalityChecker/Phase82MovingWindow.lean) | `NormalityLogSeries` | 946 | 24 | [`G3a-lean-review.md`](../../../reviews/phase82/G3a-lean-review.md) (`PASS WITH MINOR NOTES`) | `[propext, Classical.choice, Quot.sound]` | Identifying retained safe starts with `m ≥ N` (`x ≥ N + r + 2K + 1`), dividing by `wN`, optimizing `ε, J = ⌈K^{1/8}⌉`, and taking the shell-wide finite-list maximum |
| [`Phase82ExposureMartingale.lean`](../../../NormalityChecker/Phase82ExposureMartingale.lean) | `NormalityLogSeries` | 1,243 | 54 | [`G3b-lean-review.md`](../../../reviews/phase82/G3b-lean-review.md) (`PASS WITH MINOR NOTES`) | `[propext, Classical.choice, Quot.sound]` (`classFiltration`: `[propext, Quot.sound]`) | Constructing the infinite product probability space over shells, instantiating the concrete shell cuts and net/restriction counts, identifying `condExp` via block independence, and applying Borel–Cantelli |
| [`Phase82Extensions.lean`](../../../NormalityChecker/Phase82Extensions.lean) | `NormalityLogSeries` | 421 | 20 | [`G3c-lean-review.md`](../../../reviews/phase82/G3c-lean-review.md) (`PASS WITH MINOR NOTES`) | `[propext, Classical.choice, Quot.sound]` | Package A: countable localization + `2^{-n_r}` orientation measure; Package B: global `C^2` gluing of `f_ρ`, moving-block + martingale assembly, and degree descent; Package C: exponential-moment progression iteration under `(S′)` |

---

## 2. Theorem-to-prose crosswalk: `NormalityChecker.Phase82MovingWindow` (24 declarations)

Matches [LS-28 §3](../../phase81/Selector/README.md#3-common-moving-block-lemma), [Package B §3](../Nonlinear/README.md#3-real-frequency-moving-blocks-b3-deterministic-paper-proof), and the unified sequel manuscript's common moving-block section.

| # | Lean declaration | Prose / manuscript anchor | Key assumptions | Downstream step using it | What remains on paper |
| --- | --- | --- | --- | --- | --- |
| 1 | `round_interval` | LS-28 §3 "Moving endpoints" | `a ≤ b ≤ K`, `0 < J`, `‖z i‖ ≤ 1` on `i < K` | `moving_sum_le` | Choice `J = ⌈K^{1/8}⌉` |
| 2 | `moving_sum_le` | LS-28 §3 `(J+1)²` grid + Cauchy–Schwarz | `a n ≤ b n ≤ K`, `‖z n i‖ ≤ 1`, `0 < J` | `moving_lacunary_le` | None (self-contained reduction) |
| 3 | `energy` (def) | LS-28 §3 fixed-interval `|p(t)|²` | Finite set `s`, frequencies `f`, parameter `t` | #4–#22 | — |
| 4 | `energy_le` | Trivial `|p(t)|² ≤ |s|²` bound | None | `mesh_sum_le`, `mesh_integral_le` | None |
| 5 | `energy_eq_cos` | Cosine-difference expansion of `|p(t)|²` | None | `integral_energy_int` | None |
| 6 | `integral_energy_int` | Exact unit-period orthogonality `∫_a^b |p|² = |s|(b−a)` | `f` integer-valued and injective on `s`; `a, b : ℤ` | `integral_energy_scale_le` | None |
| 7 | `energy_lipschitz` | Global Lipschitz constant `4π|s|∑|f i|` for `|p|²` | None | `mesh_sum_le` | None |
| 8 | `integral_energy_scale` | Oriented real dilation `s = ξt` (`ξ ≠ 0`) | `ξ ≠ 0` | `integral_energy_scale_le`, `nonstationary_integral_le` | None |
| 9 | `integral_energy_scale_le` | Package B §3 `(b−a + 2/|ξ|)|s|` integral bound (both signs of `ξ`) | `a ≤ b`, `ξ ≠ 0`, `f` distinct integers on `s` | `nonstationary_integral_le` | Absorbing `b−a ≤ 9` into `(9 + 2/|ξ|)K` |
| 10 | `exists_mesh_step` | LS-28 §3 Dirichlet residue mesh (sharper `(α+2)/√N` vs prose `(α+4)/√N`) | `0 < α`, `1 ≤ N` | `fixed_sum_le` | Prose `(α+4)/√N` is a valid weaker consequence |
| 11 | `mesh_remainder` | Exact Phase 80 cut remainder `2·fract((c+A·x/N)/2) = x−r−windowBase r x` | `0 < N`, `0 < q` | `fixed_sum_le` | Linking `x = αn` to base `b` via `α = log_3 b` |
| 12 | `stationary_width` | Width `≤ 18ε` of `{v ∈ [1,3] : |B − 1/v| ≤ ε}` | `u, v ∈ [1,3]` | `stationary_count`, `mesh_integral_le` | None |
| 13 | `stationary_count` | Count `≤ 18ε/Δ + 1` of arithmetic-progression samples in stationary band | `0 < Δ`, `0 ≤ ε` | Standalone diagnostic / prose check | None |
| 14 | `meshParameter` (def) | Parameter `T_{c,A}(v) = 3^{2·fract((c+Av)/2)} / v` | Total (`v ≥ 1` where applied) | #15, #17–#21 | — |
| 15 | `meshParameter_lipschitz` | Smooth-cell Lipschitz `9(log 3·|A| + 1)|u − v|` | Same floor cell, `1 ≤ u, v` | `mesh_sum_le` | None |
| 16 | `quadrature_le` | Riemann-sum vs integral bound from variation majorant `V` | Progression in `[1,3]`, `0 ≤ Δ`, variation bound | `mesh_sum_le` | None |
| 17 | `mesh_sum_le` | Full residue-class Riemann sum with resets (`|A|+2`) and final sample | `0 < Δ`, progression in `[1,3]` | `fixed_sum_le` | None |
| 18 | `nonstationary_integral_le` | Single-branch change of variables `∫ E(ξf)(T) ≤ |s|(9+2/|ξ|)·3/δ` | Closed-branch floor, `|g| ≥ δ > 0`, `ξ ≠ 0`, distinct integer `f` | `mesh_integral_le` | None |
| 19 | `mesh_integral_le` | Uniform `[1,3]` integral `72|s|(9+2/|ξ|)/ε + 18ε|s|²` (branch count cancels) | `0 < ε ≤ 1`, `ξ ≠ 0`, distinct integer `f` | `fixed_sum_le` | Optimizing `ε = K^{-1/2}` |
| 20 | `shellParameter` (def) | Exact shell parameter `3^{x−r−windowBase r x}/(x/N)` | Total (`x ≥ N` where applied) | #21–#24 | — |
| 21 | `fixed_sum_le` | Fixed-interval second moment summed over arbitrary kept starts `S` | `0 < α`, `1 ≤ N`, `αn/N ∈ [1,3]` on `S`, `0 < ε ≤ 1`, `ξ ≠ 0` | `moving_lacunary_le` | Identifying kept safe starts `S ⊆ 𝒩_r(b)` |
| 22 | `moving_lacunary_le` | Combined moving-endpoint lacunary sum bound for frequencies `ξ·9^i` | `a n ≤ b n ≤ K`, `0 < J`, `0 < ε ≤ 1`, `ξ ≠ 0`, `1 ≤ N`, `0 < α` | LS-28 §3 eq. (1) and Package B §3 eq. (2) | Choosing `ε = K^{-1/2}`, `J = ⌈K^{1/8}⌉`, dividing by `w`, and bounding `|S| ≤ 4N+1` |
| 23 | `denominator_error` | Single-term linear-denominator replacement `1/m → 1/x` (real `d`) | `1 ≤ N ≤ x`, `N ≤ m`, `|x − m| ≤ r + 2K + 2`, `m = windowBase r x − (2i+1)` | `denominator_sum_error` | Proving `m ≥ N` on safe starts `x ≥ N + r + 2K + 1` (charging `O_b(r+K)` early starts) |
| 24 | `denominator_sum_error` | Summed linear-denominator replacement `≤ 108π|d|(r+2K+2)/N · 9^K/8` | Same as #23 on each `i ∈ s ⊆ [0,K)` | Connecting `M_n(d)` to `moving_lacunary_le` at `ξ = 6d` | Requiring `d ≠ 0` and dividing by `w` |

*Audit notes recorded from [`G3a-lean-review.md`](../../../reviews/phase82/G3a-lean-review.md):* (i) `exists_mesh_step` proves the sharper Dirichlet constant `(α+2)/√N` (which implies the prose `(α+4)/√N`); (ii) the hypothesis `N ≤ m` in `denominator_error` requires the safe-start lower trim `x ≥ N + r + 2K + 1` (not merely `lowerCut ≥ 3^r/2`), dropping `O_b(r+K)` starts per shell.

---

## 3. Theorem-to-prose crosswalk: `NormalityChecker.Phase82ExposureMartingale` (54 declarations)

Matches [LS-29 §§3, 5, 8.2](../../phase81/Partitions/README.md) and the unified sequel manuscript's permutation-exposure and progression-martingale sections.

### 3.1 Part I — Finite permutation exposure and sampling bound (39 declarations)

| Group (lines) | Lean declarations | Prose / manuscript anchor | Key assumptions | Downstream step using it | What remains on paper |
| --- | --- | --- | --- | --- | --- |
| Exposure & extensions (145–178) | `exposure`, `freeSlots`, `exposure_injective`, `freeSlots_exposure`, `exists_perm_exposure_eq` | LS-29 §3 exposure map `σ ↦ σ|_{A^c}` | Finite `Fin w`, subset `A` of hidden labels | Fibre and stabilizer counts | Identification with inverse slot-to-label convention `shellLabel` (measure-preserving) |
| Stabilizer & fibre (181–220) | `stab`, `card_stab`, `fibre`, `card_fibre` | LS-29 Lemma 3.1(ii): exact `s!` extensions per exposure (`s = |A|`) | None | `sum_perm_exposure`, `card_injections_mul` | None |
| Target-set fibres (223–285) | `exists_perm_image_eq`, `imageFibre`, `card_imageFibre_eq`, `card_imageFibre` | LS-29 Lemma 3.1(i): exact `s!(w−s)!` permutations per free-slot subset `S` | `|S| = |A|` | `sum_perm_image`, `sum_phase_eq` | None |
| Injection sums (288–374) | `injections`, `card_freeSlots`, `sum_perm_image`, `sum_perm_exposure`, `sum_injections`, `card_injections_mul` | LS-29 §8.2: `s! · |injections| = w!` and double-sum reindexing | None | `sum_phase_eq`, `norm_avg_phase_sq_le` | None |
| Conditional uniformity (381–462) | `apply_mem_freeSlots`, `mem_fibre`, `swap_mul_mem_fibre`, `card_fibre_apply`, `sum_fibre_apply` | LS-29 Lemma 3.1(iii) symmetry: `(s−1)!` fibre extensions send `ℓ* ∈ A` to each free slot | `ℓ* ∈ A` | `sum_fibre_phase` | None |
| Phase factorization (469–537) | `phase`, `slotPhase`, `exposedFactor`, `norm_slotPhase`, `norm_exposedFactor`, `phase_eq`, `sum_fibre_phase` | LS-29 Lemma 3.1(iii): unit exposed factor pulls out, leaving `s⁻¹ ∑_{m ∈ S} e((c_{ℓ*}−a)φ_m)` | `c` agrees with `a` on `A \ {ℓ*}`, `ℓ* ∈ A` | `sum_phase_eq` | Re-expressing `φ_m = 2π h b^n a_m` (Lean absorbs `2π` into `φ`) |
| Averaged unit second moment (548–629) | `avg_normSq_perm`, `loss_core`, `avg_normSq_perm_le`, `sq_avg_norm_powersetCard_le` | LS-29 Prop 3.2 & Prop 3.3: exact `|μ|² + ((w−s)/(s(w−1)))(1−|μ|²)`, Cauchy–Schwarz | `2 ≤ w`, `1 ≤ s ≤ w`, `w ≤ (2H+1)f`, `s = f+1` | `norm_avg_phase_sq_le` | None (uses Phase 81 `avg_normSq_powersetCard` and `sampling_loss_lt`) |
| Averaged phase mean (635–722) | `sum_phase_eq`, `norm_avg_phase_sq_le` | LS-29 Prop 3.3: average over exposures *before* taking modulus | Same as above + `c` agrees with `a` on `A \ {ℓ*}` | `norm_avg_phase_le` | None |
| Pigeonhole & final bound (728–772) | `exists_exposure_data`, `norm_avg_phase_le` | LS-29 Prop 3.3: `‖avg phase‖ ≤ ‖avg slotPhase(d)‖ + √((2H+1)/w)` with `1 ≤ |d| ≤ 2H` | `2 ≤ w`, `|c i| ≤ H`, `c` nonconstant | LS-29 §5 (5.1) conditional-mean bound | Note: exported quantifier is `∀ φ ∃ d` (proof picks `d` from `c` alone); taking `max_{1 ≤ d ≤ 2H}` stays on paper |

### 3.2 Part II — Bounded-difference Azuma–Hoeffding and progression shell bound (15 declarations)

| Group (lines) | Lean declarations | Prose / manuscript anchor | Key assumptions | Downstream step using it | What remains on paper |
| --- | --- | --- | --- | --- | --- |
| Conditional subgaussian MGF (790–834) | `hasCondSubgaussianMGF_of_bdd_condExp_zero`, `hasSubgaussianMGF_of_abs_le` | Hoeffding's lemma for centered bounded increments `|X| ≤ M` (`c = M²`) | Standard Borel space, `|X| ≤ M` a.e., `E[X | m] = 0` | `azuma_real` | None (proved directly on Mathlib `SubGaussian`) |
| Real & complex Azuma (843–956) | `azuma_real`, `azuma_real_abs`, `azuma_complex` | Complex bounded-difference martingale tail `4 exp(−x²/(4nM²))` | Adaptedness, `|X_i| ≤ M`, centered increments, `0 ≤ x` | `class_azuma` | None (zero external Azuma axiom!) |
| Lower-cut centering (966–1013) | `centered`, `classFiltration`, `integrable_of_norm_le_one`, `centered_norm_le`, `condExp_centered`, `integral_centered` | LS-29 §5: `D_n = Z_n − E[Z_n | ℱ_{l_n}]`, `‖D_n‖ ≤ 2`, shifted filtration `ℱ_{l_{ρ+S(k+1)}}` | `‖Z_n‖ ≤ 1`, adaptedness to `u`, monotone `l` | `class_azuma` | Constructing concrete `ℱ_t` on the infinite product space of shell permutations |
| Single residue class (1018–1047) | `class_azuma` | Progression martingale bound along `j = ρ + Sk` | Nesting `u(j) ≤ l(j+S)` for all `j` | `shell_failure_bound` | Checking concrete cut nesting (`Phase80SelectorWindow.windowBase_cut_nesting`) + padding shell suffix |
| Prefix splitting (1056–1111) | `exists_class_prefix_of_norm_le` | Splitting any prefix `∑_{n<t}` into `S` residue classes with threshold `ε/S` | `0 < S`, `0 < ε` | `shell_failure_bound` | None |
| Shell failure bounds (1124–1237) | `shell_failure_bound`, `shell_failure_bound_paper` | LS-29 §5 eq. (5.2): `4(4N+1) exp(H_r + w ln(2H+1) − ε²N/(1024K))` | `K > 0`, `4N+1 ≤ 8Kc`, `cK ≤ N`, `|Λ| ≤ exp(H_r)(2H+1)^w`, `0 < ε` | LS-29 Theorem 5.1 Borel–Cantelli | Concrete net/restriction index `Λ`, `4N+1` capacity padding, `E[Z_n | ℱ_{l_n}]` identification, and Borel–Cantelli |

---

## 4. Theorem-to-prose crosswalk: `NormalityChecker.Phase82Extensions` (20 declarations)

Matches [Package A](../Independence/README.md), [Package B](../Nonlinear/README.md), and [Package C](../Costs/README.md).

### 4.1 Part A — Infinite binary uniqueness, block separation, and buffered orientations (9 declarations)

| # | Lean declaration | Prose / manuscript anchor | Key assumptions | Downstream step using it | What remains on paper |
| --- | --- | --- | --- | --- | --- |
| 1 | `oddWeight` (def) | `a_{2k+1} = 2/((2k+1)3^{2k+1})` | None | #2–#6 | — |
| 2 | `selectedTerm` (def) | Indicator-weighted term `if b k then oddWeight k else 0` | None | #3–#6 | — |
| 3 | `binarySubsum` (def) | Infinite subsum `∑' k, selectedTerm b k` (`tsum`, provably summable) | None | #5–#6 | — |
| 4 | `odd_tail_le` | Package A Lemma 2.1 tail bound `≤ a_{2k+1}/8` (weak form) | None (all `b : ℕ → Bool`, all `k`) | `first_mismatch_gap` | Strict `< a_m/8` and upper bound `9a_m/8` stay on paper |
| 5 | `first_mismatch_gap` | Package A Lemma 2.1 lower gap `7a_m/8 ≤ |U(b) − U(b′)|` | First differing index `k` | `binary_subsum_injective`, A3 orientation separation | Upper gap `9a_m/8` stays on paper |
| 6 | `binary_subsum_injective` | Package A Lemma 2.1 (A0): injectivity of `U` on `{0,1}^ℕ` | None | A1, A2, A4b homeomorphism | Continuity & Cantor-space homeomorphism stay on paper |
| 7 | `block_separation_le` | Package A §3 (A1): `s(w−s)/(w(w−1)) ≤ w/(4(w−1)) ≤ 1/2` | `2 ≤ w` (real `s`) | A1 multi-block `2^{-n}` bound | Product over independent blocks & countable target union |
| 8 | `block_separation_boundary` | Package A §3 table boundary identities (`s=0`, `s=w`, `w=2, s=1`) | None | Documentation check | None |
| 9 | `buffered_orientation_unique` | Package A §5.2 step (4) (A3): at most one orientation satisfies `|P(x+t_i z)| ≤ ε` | Convex `B`, `D_z P ≥ η` on `B`, `|t_i − t_j| ≥ Δ`, `2ε < ηΔ` | A3 `2^{-n_r}` conditional bound + `(2H+1)^{dw_r}` union | Setting `ε = Gε_r`, verifying `2Gε_r < ηΔ_r`, and countable localization |

### 4.2 Part B — Frozen Taylor error, vector-label gap, column mode, and Hermite pole cutoff (5 declarations)

| # | Lean declaration | Prose / manuscript anchor | Key assumptions | Downstream step using it | What remains on paper |
| --- | --- | --- | --- | --- | --- |
| 10 | `frozen_taylor` | Package B §2 (B2): `|P(L+D) − P(L) − DP(R)D| ≤ T(‖L−R‖‖D‖ + ‖D‖²/2)` | Convex `B`, `R, L, L+D ∈ B`, `DP` is `T`-Lipschitz on `B` | Package B §2 exact-intercept linearization | Bounding `‖L−R‖, ‖D‖` by ternary tails & verifying `T` from Hessian norm |
| 11 | `projected_label_gap` | Package B §4 (B3b): `|g(u−v)| ≥ η/2 ⇒ ∃ a ∈ {u,v}, |g(a−c)| ≥ η/4 ∧ a ≠ c` | Additive `g : V → ℝ`, `0 < η` | Package B §4 witness-pair selection (fixes LS-29 zero-projection trap) | Selecting first passing label among `{u,v}` and running exposure bound |
| 12 | `exists_column_mode` | Package B §4 vector pigeonhole: modal column `c ∈ [-H,H]^d` has `w ≤ (2H+1)^d f` | `|col i j| ≤ H` | Package B §4 sampling loss `(2H+1)^{d/2}/√w` | Lexicographic tie-breaking (measurability/adaptedness) stays on paper |
| 13 | `hermite` (def) | Package B §6.1 odd quintic `h_ρ(s) = 12s/ρ² − 48s³/ρ⁴ + 64s⁵/ρ⁶` | Total (`ρ > 0` where used) | `hermite_boundary` | — |
| 14 | `hermite_boundary` | Package B §6.1: `h_ρ`, `h_ρ′`, `h_ρ″` match `1/s`, `−1/s²`, `2/s³` at `s = ±ρ/2` | `0 < ρ` | Package B §6.1 & §7 rational regularization `f_ρ = P · g_ρ(Q)` | Global `C²` gluing on `ℝ`, box derivative bounds `(G, T)`, and degree descent |

### 4.3 Part C — Sharp sampling loss, chunk lag expansion, and prefix reduction (6 declarations)

| # | Lean declaration | Prose / manuscript anchor | Key assumptions | Downstream step using it | What remains on paper |
| --- | --- | --- | --- | --- | --- |
| 15 | `sampling_loss_sharp_le` | Package C §2.1 eq. (2.3): sharp rational sampling hierarchy | `2 ≤ w`, `w ≤ (2H+1)f`, `f + 1 ≤ w` | `sampling_gamma_bounds` | Note: more general than Costs §5 (works even at `H = 0`) |
| 16 | `sampling_gamma_bounds` | Package C §2.1 `0 ≤ γ ≤ A < 2H/(w+2H+1) < 2H/w < (2H+1)/w` at `f = ⌈w/(2H+1)⌉` | `2 ≤ w`, `1 ≤ H` | Package C §2.1 Lemma 2.1 | Identifying `γ` with the permutation second moment |
| 17 | `sampling_loss_single_exception` | Package C §2.1 zero loss when `f + 1 = w` (single exceptional label) | `f + 1 = w` | Package C §2.1 & §2.3 control | None |
| 18 | `chunk_normSq_pairs` | Package C §3.1: `‖∑_{n ∈ [p, p+K)} z_n‖² = ∑ ‖z_n‖² + 2 Re ∑_{n < k} z_n conj(z_k)` | None | `chunk_normSq_lag_sum` | None |
| 19 | `chunk_normSq_lag_sum` | Package C §3.1: lag reindexing `1 ≤ j < K`, `p ≤ n < p+K−j` | None | Package C Lemma 3.1(1) chunk variance `V_P` | Taking conditional expectations `E[· | ℱ_{l_p}]` and swapping lag/chunk sums |
| 20 | `prefix_norm_le_complete_chunks` | Package C §3.2: uniform prefix bound `≤ ∑ complete chunks + (K−1)` | `1 ≤ K`, `t ≤ M`, `‖z_n‖ ≤ 1` | Package C Theorem 3.2 all-prefix reduction | Exponential-moment iteration along the 9 chunk progressions (`chunk_progression_cut_nesting` and `exp_chord_le_of_mem_Icc` remain on paper) |
