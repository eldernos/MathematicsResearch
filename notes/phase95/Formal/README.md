# Reusable Lean 4 Formalization of Order-Free Partner Counting, Permutation Scheduling, and Laurent Support

**Phase 95 Package H · Kernel-verified.** The two Lean 4.36 modules [`NormalityChecker/Phase95OrderIndex.lean`](../../../NormalityChecker/Phase95OrderIndex.lean) and [`NormalityChecker/Phase95Scheduler.lean`](../../../NormalityChecker/Phase95Scheduler.lean) provide a reusable, self-contained kernel-verified formalization of:
1. **Priority 1 — Package A (`notes/phase95/Index/README.md`):** Order-free trial-index functionals (`J_PE, J_E, J_PS, J_S`) and passing-prefix length `J - 1`, natural-order agreement with Phase 93 `firstBadBase` and `baseRange`, prefix retention for arbitrary injective lists, single-row separation, the **order-free oriented near-pair lemma** (Equation (6)), the **sharp absolute-width bound** `j |z - c| ≤ 8 K c / (c - 1) ≤ 16 K` and cleared integer-power enclosures (Equation (7)), the finite smaller-partner count `|P_b| ≤ (1 + 32 K) K^2 r^2 ≤ C_K r^2` (`C_K = (1 + 64 K) K^2`) and exact symmetry-and-diagonal conversion `|P| = 2 ∑_{b ∈ B} |P_b| - m ≤ 2 (1 + 64 K) K^2 m N^2` (Equation (8)), the substantive `3^(j - 1)` reverse-direction larger-partner counterexample and concrete witness suite, the **finite normalized variance bound** (Equation (9)), Chebyshev tail bound, strict-star-failure multiplicity `≥ m a / 3`, the **unconditional order-free A1 lower trial-index law**, and the **two-sided A1 trial-index convergence law** with the single-base §3 tapered test isolated cleanly in `UpperTaperTestHypothesis`.
2. **Priority 2 — Packages B1 & B2 (`notes/phase95/Order/README.md`):** An **executable constructive request-and-filler permutation scheduler** (`leastUnusedBase`, `schedStep`, `schedPrefix`, `schedOutput`, `fillerCount`) with no duplicate outputs, exact fresh-vs.-reused-target collision dichotomy, inductive filler coverage `[2, h + 1]`, surjectivity onto `ℤ_{≥ 2}`, linear inverse bound `pos(b) ≤ 2 (b - 1)`, general cap preservation and pigeonhole cap necessity `g(j) ≥ j + 1` / `C ≥ 2`, **single-stream and simultaneous multi-stream polynomial-cap (`b_j ≤ 2 j^d`) schedulers** (`singlePolySched_master`, `multiPolySched_master`) cleanly separated from discrepancy-failure predicate transfer (`trialIndex_singlePolySched_le_deadline`), necessary-cost comparisons `F ≤ L J` and `J ≤ π(F)`, the `[17, 17]` (`d = 2`) reused-target collision trace, and **B1's concentrated-block to strict star-discrepancy transfer explicitly charging the zeroth observation `x`** (`D_N^⋆(x; b) ≥ 1 - 1 / N - 1 / j`), cleared integer tolerance criterion, B1 `2 j - 3` stage permutation (`b1StageSched_master`), and sharp `x = 19 / 24, b = 9, N = 4` zeroth-charge control.
3. **Priority 3 — Package C1 (`notes/phase95/Hidden/README.md`):** Exact finite-support Laurent-support equivalences over `ℤ` (`Finsupp ℤ ℤ`) and `ℚ` (`Finsupp ℤ ℚ` / `Finset ℤ`), non-affineness of exclusions of cardinality `≥ 2`, downward-closed simplicial power families and minimal-exclusion antichain reconstruction (`minimalExclusions_spec`, `ineligible_iff_hits_prescribed_laurent_spaces`), concrete `V = {1, 2, 3}` hidden-triple and `V = {-2, -1, 1, 2, 3}` union-vs.-joint-span controls, and the real `zpow`-tuple `JointUniform b` obstruction bridge + zero/duplicate-exponent controls, cleanly separated from GF-676 real-existence.

- **Replay and kernel audit receipt:** [`Replay.md`](Replay.md) (**500** total declarations audited across both modules, including **156** user-visible public declarations across **148** source-level public declarations: **68** in `Phase95OrderIndex` and **80** in `Phase95Scheduler`).
- **Base commit:** `76e855a872779cce7d218b7ae7ef26040db4c1df`
- **Axioms / warnings / `sorry` / `native_decide`:** Only standard Lean 4 axioms `[propext, Classical.choice, Quot.sound]`; `0` compiler warnings under `-DwarningAsError=true`, `0` `sorry`, `0` `axiom`, `0` `native_decide`, and `0` `Lean.ofReduceBool`, verified on **Hail** via `lake env leanchecker -v` and `Lean.collectAxioms`.

---

## 1. Evidence Scope and Boundaries

| Artifact / Result Layer | Evidence Label | Scope and Explicit Non-Claims |
| --- | --- | --- |
| [`Phase95OrderIndex.lean`](../../../NormalityChecker/Phase95OrderIndex.lean), [`Phase95Scheduler.lean`](../../../NormalityChecker/Phase95Scheduler.lean), [`Replay.md`](Replay.md) | **Kernel-verified** | Machine-checked in Lean 4.36 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) on Hail from `[propext, Classical.choice, Quot.sound]` only. Upgrade Package A's oriented partner geometry, absolute-width bound, near-pair count, normalized variance (Equations (6)–(9)), unconditional order-free lower law, and conditional two-sided transfer, Package B1–B2's executable permutation schedulers and zeroth-sample star transfer, and Package C1's Laurent-support classification and `JointUniform` bridge to kernel-verified theorems. |
| [Package A (`Index/README.md`)](../Index/README.md) | **Lean-supported paper proof** (**Kernel-verified** on §§1–2, 4–5 and conditional §3→§5 transfer) | `Phase95OrderIndex` kernel-verifies all finite counting/variance lemmas (Equations (6)–(9)), the `3^(j - 1)` reverse counterexample, the full order-free §2 lower law, and the §5 Borel–Cantelli upper law given `UpperTaperTestHypothesis`. Instantiating the single-base §3 tapered Fejér convolution and Stirling/binomial-mode constants `(H-U1)–(H-U3)` and adaptive measurable-selector reductions (§6) remain paper proofs in `Index/README.md`. Implies zero conclusions about any classical benchmark constant (`BC-01`–`BC-50`) and zero effective onset `N_*(x, ε, λ)`. |
| [Packages B1 & B2 (`Order/README.md`)](../Order/README.md) | **Lean-supported paper proof** (**Kernel-verified** on all constructive schedulers, necessary cost, and B1 concentration→star transfer) | `Phase95Scheduler` §§1–3 kernel-verify the executable schedulers (`schedOutput`, `singlePolySched`, `multiPolySched`, `b1StageSched`), polynomial cap `b_j ≤ 2 j^d`, deadline bounds, necessary cost, and zeroth-sample concentration transfer `D_N^⋆ ≥ 1 - 1/N - 1/j`. Effective Weyl polynomial-box density for irrational orbits (B1 existence) and natural-order attainment + irrational sorted-sample termination (B2 attainment on almost every `x`) remain paper proofs in `Order/README.md`. Reordering trial bases for a computable real `x` implies nothing about its ordinary base-`2` or natural-order digits and alters zero benchmark statuses. |
| [Package C1 (`Hidden/README.md`)](../Hidden/README.md) | **Lean-supported paper proof** (**Kernel-verified** on the complete algebraic Laurent-support classification & `JointUniform` failure bridge) | `Phase95Scheduler` §4 kernel-verifies `laurent_support_equiv_int`, `laurent_support_equiv_rat`, `minimalExclusions_spec`, `ineligible_iff_hits_prescribed_laurent_spaces`, concrete `V = {1, 2, 3}` and `V = {-2, -1, 1, 2, 3}` controls, and `not_jointUniform_zpow_of_excluded_subset`. Constructing the real witness `x > 0` via the GF-676 effective finite-union box selector remains an external/prior-phase paper step as audited in `Hidden/README.md`. |
| [`Index/verify.py`](../Index/verify.py), [`Order/verify.py`](../Order/verify.py), [`Hidden/verify.py`](../Hidden/verify.py) | **Finite certificate** | Finite rational/integer checks only; finite measurements and finite certificates never establish infinite discrepancy limits, measure tail bounds, or benchmark status changes. |

Cross-model review and automated checking are not independent human peer review.

---

## 2. Acyclic Build-Unit Placement and Package Isolation

To preserve strict Wave 2 worktree isolation for Package I integration, **no existing repository files** (`lakefile.toml`, `Audit.lean`, `docs/data/lean-units.toml`, `NormalityChecker.lean`, `NormalityLogSeries.lean`, `NormalityChecker/Phase93*`, `NormalityChecker/Phase94*`) were modified in Package H. Only the five Package H files (`NormalityChecker/Phase95OrderIndex.lean`, `NormalityChecker/Phase95Scheduler.lean`, `notes/phase95/Formal/.gitattributes`, `notes/phase95/Formal/README.md`, `notes/phase95/Formal/Replay.md`) were created.

Both new modules follow Lean 4.36's `module` / `public import` / `@[expose] public section` / `set_option autoImplicit false` convention and live in namespace `NormalityChecker.Phase95Order`:

1. `NormalityChecker.Phase95OrderIndex` imports only `NormalityChecker.Phase94FourierRange` (unit `NormalityLogSeries`).
2. `NormalityChecker.Phase95Scheduler` imports only `NormalityChecker.Phase95OrderIndex`, `Mathlib.Data.Finsupp.Basic`, and `Mathlib.Data.Finsupp.SMul`.

Because `NormalityLogSeries` already has `imports = ["NormalityCore"]` in `docs/data/lean-units.toml`, both `NormalityChecker.Phase95OrderIndex` and `NormalityChecker.Phase95Scheduler` drop directly into `NormalityLogSeries` during Package I `python3 scripts/lean_units.py sync` with zero new cross-unit edges and zero dependency cycles.

---

## 3. Exact List of Remaining Analytic Hypotheses (Zero Hidden Circularity)

Every theorem in `Phase95OrderIndex` and `Phase95Scheduler` states all hypotheses explicitly, with zero hidden assumptions of the target conclusion:

1. **Package A (`Phase95OrderIndex`) — Single-Base Tapered Upper Test `UpperTaperTestHypothesis ε lam lam'` (used ONLY in `ae_subexponential_orderFree_twoSided_trialIndex_law`; NOT used in any of Equations (6)–(9) or in the unconditional lower law `ae_subexponential_orderFree_lower_trialIndex_law`):**
   - For fixed `I(ε) < lam' < lam`, asserts the existence of `0 < δ < 1`, degree `K ≥ 1`, and `N₀ : ℕ` such that for `N ≥ N₀` (`s = ⌊δ N⌋₊ ≥ 1`, `r = N - s ≥ 1`), there exist base-independent coefficients `α : (Fin r → ℤ) → ℂ` satisfying:
     - **(H-U1) Real `[0, 1]`-valued expansion & `(6 K)^N` `ℓ¹` bound:** for `b > K`, `Im(W_b(x)) = 0`, `0 ≤ Re(W_b(x)) ≤ 1`, and `∑_{h ∈ [-K, K]^r} ‖α_h‖ ≤ (6 K)^N`;
     - **(H-U2) Single-base passing-leakage bound (A1 §3 Equation (4)):** for `b > K`, `starDiscrepancy b x N ≤ ε → Re(W_b(x)) ≤ exp(-2 lam N)`;
     - **(H-U3) Single-base constant-coefficient lower bound (A1 §3 Equation (5)):** `Im(α_0) = 0`, `Re(α_0) ≤ 1`, and `exp(-lam' N) ≤ Re(α_0)`.
   - **Non-circularity check:** `UpperTaperTestHypothesis` mentions **no** base pairs `(b, c)`, **no** partner sets `P_b` or `P`, **no** base lists `L`, **no** probability measures `μ`, **no** Fourier coefficients `μ̂(ξ)`, and **no** variance bounds. All cross-base coupling, prefix retention (`B` of bases `≥ M_N / 2`), oriented smaller-partner counting (`|P| ≤ 2 C_K m N^2`), far-pair/near-pair covariance splitting, normalized variance Equation (9), Chebyshev, and Borel–Cantelli rational squeezing are proved unconditionally in `Phase95OrderIndex`.

2. **Package B1 (`Phase95Scheduler` §3) — Polynomial Weyl Orbit-Box Hitting & Certified Enclosure Termination:**
   - `Phase95Scheduler` proves unconditionally that *whenever* a base `b` satisfies `shift b x i < 1 / j` for `1 ≤ i < L` (`1 ≤ N ≤ L`, `2 ≤ j`), then `1 - 1 / N - 1 / j ≤ starDiscrepancy b x N` (explicitly charging the zeroth observation `shift b x 0 = {x}`), and that `b1StageSched hits` is an executable bijection onto `ℤ_{≥ 2}` achieving `starTrialIndex ≤ 2 j - 3` at every stage where `hits j` concentrates `[1, 2^j)`.
   - Proving that for every irrational `x` and stage `j ≥ 2` there *exists* an integer base `b ≥ 2` with `shift b x i < 1 / j` (`1 ≤ i < 2^j`) via Weyl equidistribution of `(m^i x)_{1 ≤ i < 2^j}` in `𝕋^(2^j - 1)` and that rational isolating intervals certify strict `< 1 / j` away from `0` remains in the paper proof of `Order/README.md` §B1.

3. **Package B2 (`Phase95Scheduler` §§1–2) — Certified Discrepancy Finder Termination & Natural-Rate Attainment:**
   - `singlePolySched_master` and `multiPolySched_master` run constructively on **arbitrary** total target streams `targets : ℕ → ℕ` (`targets N ≥ 2`) **without** assuming that `targets N` fails discrepancy, while `trialIndex_singlePolySched_le_deadline` requires `ε < D N (targets N)` only at the tested length `N`.
   - Termination of the exact irrational sorted-sample star-discrepancy calculator (which relies on `{b^i x} ≠ {b^m x}` and `{b^i x} ∉ ℚ \ {0}` for irrational `x`) and subexponential natural-order upper-rate attainment `F_S(x; N, ε) ≤ exp((I(ε) + o(1)) N)` (supplying `R_d(t_N) ≤ exp((I(ε)/d + o(1)) N)`) remain in the paper proof of `Order/README.md` §B2 (combined with Package A).

4. **Package C1 (`Phase95Scheduler` §4) — GF-676 Real-Existence Selector:**
   - `laurent_support_equiv_int`, `laurent_support_equiv_rat`, `minimalExclusions_spec`, `ineligible_iff_hits_prescribed_laurent_spaces`, and `not_jointUniform_zpow_of_excluded_subset` prove the complete algebraic equivalence between downward-closed power families `K` on `V ⊂ ℤ \ {0}` and avoidance of `⋃_{T ∈ prescribedExclusions V K} (ℤ · e_0 + ℤ · v_T)`, plus the real `JointUniform b` failure implication when `¬ NormalIn b (∑_{k ∈ T} x^k)`.
   - The analytic existence of a positive real `x > 0` that is simultaneously `JointUniform b` on every subset avoiding the prescribed 2D Laurent spaces while failing `NormalIn b` on every `f_T(x) = ∑_{k ∈ T} x^k` (`T ∈ prescribedExclusions V K`) comes from GF-676 (`notes/phase94/Smooth/README.md`) as audited in `Hidden/README.md`.

---
## 4. Complete Source-Level Public Declaration Inventory (148 Public Declarations)

### 4.1 [`NormalityChecker/Phase95OrderIndex.lean`](../../../NormalityChecker/Phase95OrderIndex.lean) (68 Public Declarations)

#### §1. Order-Free Trial-Index Functionals, Passing-Prefix Length & Prefix Retention (29 declarations)

| Lean Declaration | Kind | Package A Reference & Mathematical Role |
| --- | --- | --- |
| `trialIndex` | `def` | Least 1-based trial index `j ≥ 1` failing `D N (L j) ≤ ε`, or `⊤` if all trials pass (`Index/README.md` §1). |
| `persistentTrialIndex` | `def` | Least 1-based trial index `j ≥ 1` failing `D M (L j) ≤ ε` for some `M ≥ N`, or `⊤` (`Index/README.md` §1). |
| `passingPrefixLen` | `def` | Passing-prefix length `J - 1` (`0` when `J = 1`, `⊤` when `J = ⊤`). |
| `extremeTrialIndex` | `abbrev` | Instantaneous extreme trial index `J_E` (`D_N(x; L_j) > ε`). |
| `starTrialIndex` | `abbrev` | Instantaneous star trial index `J_S` (`D_N^⋆(x; L_j) > ε`). |
| `persistentExtremeTrialIndex` | `abbrev` | Persistent extreme trial index `J_PE` (`∃ M ≥ N, D_M(x; L_j) > ε`). |
| `persistentStarTrialIndex` | `abbrev` | Persistent star trial index `J_PS` (`∃ M ≥ N, D_M^⋆(x; L_j) > ε`). |
| `naturalBaseList` | `def` | Natural base list `L_nat(j) = j + 1` (`j = 1 ↦ 2, j = 2 ↦ 3, ...`). |
| `passingPrefixLen_one` | `theorem` | `passingPrefixLen 1 = 0`. |
| `passingPrefixLen_top` | `theorem` | `passingPrefixLen ⊤ = ⊤`. |
| `passingPrefixLen_natCast` | `theorem` | `passingPrefixLen (j : ℕ∞) = ((j - 1 : ℕ) : ℕ∞)`. |
| `one_le_trialIndex` | `theorem` | Lower bound `1 ≤ trialIndex D L N ε`. |
| `one_le_persistentTrialIndex` | `theorem` | Lower bound `1 ≤ persistentTrialIndex D L N ε`. |
| `natCast_lt_trialIndex_iff` | `theorem` | Exact finite-prefix passage `(M : ℕ∞) < trialIndex D L N ε ↔ ∀ 1 ≤ j ≤ M, D N (L j) ≤ ε`. |
| `trialIndex_le_natCast_iff` | `theorem` | Exact finite-prefix failure `trialIndex D L N ε ≤ (M : ℕ∞) ↔ ∃ 1 ≤ j ≤ M, ε < D N (L j)`. |
| `natCast_lt_persistentTrialIndex_iff` | `theorem` | Persistent prefix passage `(M : ℕ∞) < persistentTrialIndex D L N ε ↔ ∀ 1 ≤ j ≤ M, ∀ n ≥ N, D n (L j) ≤ ε`. |
| `persistentTrialIndex_le_natCast_iff` | `theorem` | Persistent prefix failure characterization. |
| `trialIndex_mono_eps` | `theorem` | Monotonicity in tolerance `ε₁ ≤ ε₂ → trialIndex D L N ε₁ ≤ trialIndex D L N ε₂`. |
| `persistentTrialIndex_mono_eps` | `theorem` | Monotonicity of `persistentTrialIndex` in tolerance `ε`. |
| `persistentTrialIndex_mono_N` | `theorem` | Monotonicity of `persistentTrialIndex` in starting length `N₁ ≤ N₂`. |
| `persistentTrialIndex_le_trialIndex` | `theorem` | Dominance `persistentTrialIndex D L N ε ≤ trialIndex D L N ε`. |
| `trialIndex_antitone_discrepancy` | `theorem` | Order reversal in the discrepancy functional `D₁ ≤ D₂ → trialIndex D₂ ≤ trialIndex D₁`. |
| `persistentTrialIndex_antitone_discrepancy` | `theorem` | Order reversal of `persistentTrialIndex` in `D₁ ≤ D₂`. |
| `four_trialIndices_chain` | `theorem` | **Complete four-index ordering:** `J_PE ≤ J_E ≤ J_S` and `J_PE ≤ J_PS ≤ J_S` (`Index/README.md` §1). |
| `trialIndex_naturalBaseList_add_one` | `theorem` | Exact Phase 93 natural-order bridge `trialIndex D naturalBaseList N ε + 1 = firstBadBase D N ε`. |
| `persistentTrialIndex_naturalBaseList_add_one` | `theorem` | Persistent natural-order bridge `persistentTrialIndex D naturalBaseList N ε + 1 = persistentFirstBadBase D N ε`. |
| `passingPrefixLen_naturalBaseList_add_one` | `theorem` | Passing-prefix bridge `passingPrefixLen (trialIndex D naturalBaseList N ε) + 1 = baseRange D N ε`. |
| `index_vs_base_vs_running_max_control` | `theorem` | **Control:** separates `J - 1 = 1`, `J = 2`, failing base `L 2 = 3`, and prefix maximum `max_{j ≤ 2} L j = 100`. |
| `card_retained_large_bases_ge` | `theorem` | **Prefix retention (`Index/README.md` §3):** among `M` distinct bases `≥ 2`, retaining bases `≥ M / 2` leaves `B` with `M - M / 2 ≤ B.card` (`M / 2 ≤ (B.card : ℝ)` and `M - M / 2 + 2 ≤ B.card` for `M ≥ 4`). |

#### §2. Single-Row Separation, Oriented Near-Pair Lemma, Absolute Width & Total Pair Count (19 declarations)

| Lean Declaration | Kind | Package A Reference & Mathematical Role |
| --- | --- | --- |
| `one_nonzero_row_abs_ge_pow` | `theorem` | **One-row separation (`Index/README.md` §4):** when `K < H ≤ b, c`, `2 ≤ H`, `1 ≤ s`, and one row is `0` while the other is nonzero, `|ξ_b(h) + ξ_c(l)| ≥ H^s > H^(s - 1)`. |
| `IsNearBasePair` | `def` | Near base-pair predicate: two **nonzero** rows in `freqBox r K` with `|ξ_b(h) + ξ_c(l)| < H^(s - 1)`. |
| `decidableIsNearBasePair` | `instance` | Computable `Decidable` instance for `IsNearBasePair s r K H b c`. |
| `nearPairFinset` | `def` | Total ordered near-pair set `P = {(b, c) ∈ B × B : IsNearBasePair s r K H b c}`. |
| `smallerNearPartners` | `def` | Smaller-or-equal partner set `P_b = {c ∈ B : c ≤ b ∧ IsNearBasePair s r K H b c}`. |
| `nearPartnerConstant` | `def` | Near-partner constant `C_K = (1 + 64 * K) * K ^ 2` (`Index/README.md` §4). |
| `mem_nearPairFinset_iff` | `theorem` | Membership characterization in `nearPairFinset`. |
| `isNearBasePair_iff` | `theorem` | Unpacked characterization of `IsNearBasePair`. |
| `isNearBasePair_comm` | `theorem` | Symmetry `IsNearBasePair s r K H b c ↔ IsNearBasePair s r K H c b`. |
| `isNearBasePair_self` | `theorem` | Diagonal nearness `IsNearBasePair s r K H b b` for `1 ≤ r, K, H` via `(h, -h)`. |
| `oriented_near_pair_leading_bounds` | `theorem` | **Order-free oriented near-pair lemma (`Index/README.md` §4 Eq. (6)):** for `1 ≤ K`, `4 K + 2 ≤ H ≤ c ≤ b`, `1 ≤ s`, opposite leading signs `h_i * l_j < 0`, residual budget `2 c H^(s - 1) ≤ b^i + c^j`, `|u b^i - v c^j| ≤ (2 K / (c - 1))(b^i + c^j)`, and cleared ratio `|u b^i - v c^j| * (c - 1) ≤ 8 K min(u b^i, v c^j)` with **no bound on `b / c`**. |
| `partnerCenter` | `def` | Explicit `j`-th root center `z = ((u b^i) / v)^(1 / j)`. |
| `partnerCenter_pos_and_pow` | `theorem` | Positivity `0 < z` and exact power identity `v z^j = u b^i`. |
| `abs_width_of_ratio_bound` | `theorem` | **Sharp algebraic absolute-width bound (`Index/README.md` §4 Eq. (7)):** `j |z - c| ≤ 8 K c / (c - 1) ≤ 16 K` and `|z - c| ≤ 16 K / j`. |
| `oriented_partner_abs_width_le` | `theorem` | Combined oriented partner width `j |z - c| ≤ 16 K` and cleared integer-power enclosure `v * max(0, j c - 16 K)^j ≤ u b^i j^j ≤ v * (j c + 16 K)^j`. |
| `oriented_partner_pair_diameter_le` | `theorem` | Root-free fiber diameter `j * (c₂ - c₁) ≤ 32 * K` for two smaller partners in the same `(i, j, u, v)` fiber. |
| `card_smallerNearPartners_le` | `theorem` | **Finite smaller-partner bound (`Index/README.md` §4 Eq. (8) part 1):** `|P_b| ≤ (1 + 32 K) K^2 r^2 ≤ C_K r^2`. |
| `card_nearPairFinset_eq_two_sum_sub` | `theorem` | **Exact symmetry-and-diagonal conversion (`Index/README.md` §4 Eq. (8)):** `|P| + |B| = 2 ∑_{b ∈ B} |P_b|` (`|P| = 2 ∑_{b ∈ B} |P_b| - |B|`). |
| `card_nearPairFinset_le` | `theorem` | **Total ordered near-pair bound (`Index/README.md` §4 Eq. (8) part 2):** `|P| ≤ 2 C_K m r^2 ≤ 2 (1 + 64 K) K^2 m N^2`. |

#### §3. Substantive Concrete Instantiated Witnesses & Reverse-Count `3^(j - 1)` Counterexample (5 declarations)

| Lean Declaration | Kind | Package A Reference & Mathematical Role |
| --- | --- | --- |
| `reversePartnerInt` | `def` | Integer `10^j + ∑_{l < j - 1} d_l 10^(l + 1)` for `d ∈ {-1, 0, 1}^(j - 1)`. |
| `reversePartnerSet` | `def` | Finite set of `3^(j - 1)` distinct larger bases `b > 10` cancelling `c = 10` (`K = s = 1`). |
| `reverse_larger_partners_exponential` | `theorem` | **Reverse-direction `3^(j - 1)` counterexample (`Index/README.md` §§4, 9):** for every `j ≥ 2`, `(reversePartnerSet j).card = 3^(j - 1)` and every `b ∈ reversePartnerSet j` satisfies `10 < b` and exact zero-sum `IsNearBasePair 1 j 1 10 b 10`. |
| `reverse_larger_partners_j10_exceeds_cap` | `theorem` | Concrete `j = 10` (`N = 11`) check: `19683 > 65 * 11^2 = 7865` (`Index/verify.py`). |
| `concrete_near_pair_witness_controls` | `theorem` | **Concrete witness & negative-control suite (`Index/verify.py` §9):** exact `(16, 8)`, near-only non-exact `(11, 6)` (`35 < 36` with zero exact cancellations), strict-cutoff boundary `10 = L` exclusion, and shared `t = 0` failure. |

#### §4. Retained Upper Polynomials, Variance Bound (9), Chebyshev & Order-Free Trial-Index Laws (15 declarations)

| Lean Declaration | Kind | Package A Reference & Mathematical Role |
| --- | --- | --- |
| `retainedUpperPoly` | `def` | Retained-block upper test `W_b(x) = ∑_{h ∈ [-K, K]^r} α_h e(ξ_b(h) x)` (`Index/README.md` §3). |
| `retainedUpperL1` | `def` | Coefficient `ℓ¹` sum `A_1 = ∑_{h ∈ [-K, K]^r} ‖α_h‖`. |
| `retainedUpperL1_nonneg` | `theorem` | `0 ≤ retainedUpperL1 r K α`. |
| `norm_const_le_retainedUpperL1` | `theorem` | `‖α 0‖ ≤ retainedUpperL1 r K α`. |
| `norm_retainedUpperPoly_le` | `theorem` | Uniform pointwise bound `‖W_b(x)‖ ≤ retainedUpperL1 r K α`. |
| `continuous_retainedUpperPoly` | `theorem` | Continuity of `retainedUpperPoly`. |
| `integrable_retainedUpperPoly` | `theorem` | Bochner integrability of `retainedUpperPoly` under any finite Borel measure `μ`. |
| `norm_integral_retainedUpperPoly_sub_const_le` | `theorem` | Single-base expectation deviation `|𝔼 W_b - Re(α_0)| ≤ A_1 * T_L` at threshold `L = H^(s - 1)`. |
| `abs_covariance_retainedUpperPoly_far_le` | `theorem` | **Far-pair covariance bound (`Index/README.md` §5):** `|𝔼(W_b W_c) - a^2| ≤ E` and `|Cov(W_b, W_c)| ≤ 3 E` for every far pair `(b, c) ∉ P` (covering both one-row and two-row terms at `L = H^(s - 1)`). |
| `covariance_retainedUpperPoly_near_le` | `theorem` | **Near-pair covariance bound (`Index/README.md` §5):** `Cov(W_b, W_c) ≤ 5 a / 4` when `W_b, W_c ∈ [0, 1]` and `E ≤ a / 4` (including diagonals). |
| `normalized_variance_retainedUpperSum_le` | `theorem` | **Normalized variance Equation (9) & Chebyshev (`Index/README.md` §5):** `(3/4) m a ≤ 𝔼 S`, `Var(S) / (𝔼 S)^2 ≤ 40 C_K N^2 / (9 m a) + 16 E / (3 a^2)`, and `μ{S < m a / 2} ≤ 40 C_K N^2 / (m a) + 48 E / a^2`. |
| `card_strict_star_failures_ge_of_sum_ge` | `theorem` | Deterministic passing-leakage to strict star failure (`∃ b ∈ B, D_N^⋆(x; b) > ε` when `L_pass < a / 2`, and `#{b ∈ B : D_N^⋆ > ε} ≥ m a / 3` when `L_pass ≤ a / 6`). |
| `ae_subexponential_orderFree_lower_trialIndex_law` | `theorem` | **Unconditional order-free A1 lower trial-index law (`Index/README.md` §2):** under `∀ A > 0` subexponential decay, for **any** base list `L j ≥ 2` (even non-injective), one Borel set `Ω` (`μ Ω = 1`) has `AbsoluteNormal x`, eventual `⌈e^(lam N)⌉₊ < J(N, ε)`, and `I(ε) ≤ liminf N⁻¹ log J(N, ε)` for all `ε ∈ (0, 1)` and all four indices. |
| `UpperTaperTestHypothesis` | `structure` | Explicit single-base §3 tapered upper test hypothesis `(H-U1)–(H-U3)` (zero cross-base/measure circularity). |
| `ae_subexponential_orderFree_twoSided_trialIndex_law` | `theorem` | **Two-sided order-free A1 trial-index convergence law (`Index/README.md` §§2–5):** for any injective list `L` of bases `≥ 2`, `N⁻¹ log J_x(N, ε) → I(ε)` across all `ε ∈ (0, 1)` and all four trial indices on one Borel set `Ω` (`μ Ω = 1`). |

---

### 4.2 [`NormalityChecker/Phase95Scheduler.lean`](../../../NormalityChecker/Phase95Scheduler.lean) (80 Public Declarations)

#### §1. Executable Request-and-Filler Permutation Scheduler (30 declarations)

| Lean Declaration | Kind | Package B2 Reference & Mathematical Role |
| --- | --- | --- |
| `sdiff_icc_nonempty` | `theorem` | Pigeonhole nonemptiness `((Icc 2 (S.card + 2)) \ S).Nonempty` enabling computable `leastUnusedBase S`. |
| `leastUnusedBase` | `def` | Computable least integer base `b ≥ 2` outside `S : Finset ℕ` (`Order/README.md` §B2). |
| `leastUnusedBase_spec` | `theorem` | `2 ≤ leastUnusedBase S ≤ S.card + 2`, `∉ S`, and minimality over `b ≥ 2`. |
| `schedStep` | `def` | Single-step emitter: `t` if `q j = some t` with `2 ≤ t` and `t ∉ S`, else `leastUnusedBase S`. |
| `schedPrefix` | `def` | Executable prefix list `[b_1, ..., b_j]` emitted through slot `j`. |
| `schedSet` | `def` | Emitted prefix set `S_j = (schedPrefix q j).toFinset`. |
| `schedOutput` | `def` | 1-based output base `b_j` (`0` at `j = 0`). |
| `isFillerStep` | `def` | Boolean indicator of whether slot `j` took the least-unused filler branch. |
| `fillerCount` | `def` | Number of filler steps executed across slots `1, ..., j`. |
| `schedStep_spec` | `theorem` | `2 ≤ schedStep q j S` and `schedStep q j S ∉ S`. |
| `schedSet_zero` | `theorem` | `schedSet q 0 = ∅`. |
| `schedOutput_succ` | `theorem` | `schedOutput q (j + 1) = schedStep q (j + 1) (schedSet q j)`. |
| `schedSet_succ` | `theorem` | `schedSet q (j + 1) = insert (schedOutput q (j + 1)) (schedSet q j)`. |
| `schedPrefix_length_and_nodup` | `theorem` | `(schedPrefix q j).length = j` and `(schedPrefix q j).Nodup`. |
| `card_schedSet` | `theorem` | `(schedSet q j).card = j`. |
| `schedSet_mono` | `theorem` | Prefix-set monotonicity `i ≤ j → schedSet q i ⊆ schedSet q j`. |
| `two_le_schedOutput` | `theorem` | `1 ≤ j → 2 ≤ schedOutput q j`. |
| `schedOutput_notMem_prev` | `theorem` | Freshness `schedOutput q j ∉ schedSet q (j - 1)` for `1 ≤ j`. |
| `schedOutput_mem_schedSet` | `theorem` | `1 ≤ i ≤ j → schedOutput q i ∈ schedSet q j`. |
| `mem_schedSet_iff_exists_pos` | `theorem` | `b ∈ schedSet q j ↔ ∃ 1 ≤ pos ≤ j, schedOutput q pos = b`. |
| `schedOutput_injective` | `theorem` | **No duplicate outputs:** `schedOutput q` is injective on `j ≥ 1` for every `q`. |
| `schedOutput_fresh_and_reused_branches` | `theorem` | **Fresh vs. reused-target collision dichotomy (`Order/README.md` interface items 1–2):** fresh `t ∉ S_{j-1}` emits `t`, collision `t ∈ S_{j-1}` emits `leastUnusedBase S_{j-1} ≠ t`, and `t ∈ S_j` (`∃ pos ≤ j, b_{pos} = t`) in both branches. |
| `schedOutput_eq_leastUnusedBase_of_isFillerStep` | `theorem` | Characterization of filler-branch output. |
| `fillerCount_zero` | `theorem` | `fillerCount q 0 = 0`. |
| `fillerCount_succ` | `theorem` | Step recurrence for `fillerCount`. |
| `filler_coverage_icc` | `theorem` | **Inductive filler coverage (`Order/README.md` interface item 2):** `Icc 2 (fillerCount q j + 1) ⊆ schedSet q j`. |
| `surjective_schedOutput_of_unbounded_fillers` | `theorem` | Bijection onto `{b : ℕ | 2 ≤ b}` whenever `fillerCount q` is unbounded. |
| `odd_blank_fillerCount_and_inverse_bound` | `theorem` | Odd-slots-blank density `fillerCount q j ≥ (j + 1) / 2` and linear inverse bound `pos(b) ≤ 2 (b - 1)`. |
| `schedOutput_le_cap` | `theorem` | General cap preservation `schedOutput q j ≤ g(j)` whenever `g(j) ≥ j + 1` bounds present requests. |
| `cap_feasibility_lower_bound` | `theorem` | **Pigeonhole cap necessity (`Order/README.md` §B2):** every prefix `1..j` of any injective base list hits `≥ j + 1`; hence `g(j) ≥ j + 1` for nondecreasing caps and `C ≥ 2` for `C j^d`. |

#### §2. B2 Single-Stream & Multi-Stream Polynomial-Cap (`b_j ≤ 2 j^d`) Schedulers, Necessary Cost & Controls (22 declarations)

| Lean Declaration | Kind | Package B2 Reference & Mathematical Role |
| --- | --- | --- |
| `intCeilRoot` | `def` | Executable integer ceiling `d`-th root `R_d(t) = min {r ≥ 1 : t ≤ r^d}`. |
| `intCeilRoot_spec` | `theorem` | `1 ≤ R_d(t)`, `t ≤ R_d(t)^d`, and `(R_d(t) - 1)^d < t`. |
| `singleDeadlines` | `def` | Single-stream even deadline recurrence `m_0 = 0`, `m_N = max(m_{N-1} + 2, 2 R_d(t_N))`. |
| `singleDeadlines_properties` | `theorem` | Parity `2 ∣ m_N`, `2 N ≤ m_N`, step `m_N + 2 ≤ m_{N+1}`, and `t_N ≤ (m_N / 2)^d`. |
| `singleDeadlines_strictMono` | `theorem` | Strict monotonicity of `singleDeadlines d targets`. |
| `singleDeadlines_eq_sup_and_running_max` | `theorem` | Exact unrolled formula `m_N = max_{1 ≤ i ≤ N} (2 R_d(t_i) + 2 (N - i)) ≤ 2 N + 2 max_{1 ≤ i ≤ N} R_d(t_i)`. |
| `singleStreamReq` | `def` | Bounded-lookahead (`N ≤ j / 2`) executable request stream for single-stream B2 scheduling. |
| `singlePolySched` | `def` | Executable single-stream B2 permutation `b_j`. |
| `singlePolySched_master` | `theorem` | **B2 Single-Stream Master Theorem (`Order/README.md` §B2 & interface item 3):** bijection `{j ≥ 1} → {b ≥ 2}`, `pos(b) ≤ 2(b - 1)`, polynomial cap `b_j ≤ 2 j^d`, and deadline `∃ pos ≤ m_N, b_{pos} = targets N` on **any** sequence `targets N ≥ 2`. |
| `trialIndex_singlePolySched_le_deadline` | `theorem` | **Separated failure-predicate transfer:** `ε < D N (targets N) → trialIndex D (singlePolySched d targets) N ε ≤ m_N`. |
| `twoVal` | `def` | Constructive 2-adic valuation (`0` on odd numbers). |
| `twoVal_odd` | `theorem` | `twoVal (2 * m + 1) = 0`. |
| `twoVal_pow_two_mul_odd` | `theorem` | Disjointness invariant `twoVal (2^k * (2 * h + 1)) = k`. |
| `nextStreamSlot` | `def` | Next slot `≥ req` in `P_k = {2^k (2 h + 1)}`. |
| `nextStreamSlot_spec` | `theorem` | Membership in `P_k`, lower bound `req ≤ s`, and gap `s < max req (2^k) + 2^(k + 1)`. |
| `multiDeadlines` | `def` | Multi-stream progression deadlines `m_{k, N} ∈ P_k`. |
| `multiDeadlines_properties` | `theorem` | `twoVal m_{k, N} = k`, strict growth, `2 R_d(t_{k, N}) ≤ m_{k, N}`, and running-max bound `m_{k, N} ≤ N 2^(k + 1) + 2 max_{i ≤ N} R_d(t_{k, i})`. |
| `multiStreamReq` | `def` | Executable 2-adic router multiplexing countably many streams `k ≥ 1` with zero collisions. |
| `multiPolySched` | `def` | Executable simultaneous multi-tolerance B2 permutation. |
| `multiPolySched_master` | `theorem` | **B2 Multi-Stream Master Theorem (`Order/README.md` §B2):** bijection onto `{b ≥ 2}`, `pos(b) ≤ 2(b - 1)`, `b_j ≤ 2 j^d`, and simultaneous deadline compliance across all `k, N ≥ 1`. |
| `necessary_cost_comparison` | `theorem` | **Necessary cost (`Order/README.md` §B2):** in any permutation `L` of `{b ≥ 2}`, finite `firstBadBase = F` implies finite `trialIndex = J` with `F ≤ L J` and `J ≤ π(F)`. |
| `reused_target_17_17_d2_control` | `theorem` | **Concrete `[17, 17]` (`d = 2`) collision trace (`Order/verify.py`):** `R_2(17) = 5, m_1 = 10, m_2 = 12`, prefix `[2..10, 17, 11, 12]`, fresh `b_10 = 17` vs. collision filler `b_12 = 12`. |

#### §3. B1 Concentrated-Block to Strict Star-Discrepancy Transfer (Charging Zeroth Sample `x`) (8 declarations)

| Lean Declaration | Kind | Package B1 Reference & Mathematical Role |
| --- | --- | --- |
| `starDiscrepancy_ge_of_concentrated_tail` | `theorem` | **Concentrated-tail transfer (`Order/README.md` §B1 & interface item 4):** `shift b x i < w` for positive times `1 ≤ i < L` (`1 ≤ N ≤ L`, `0 ≤ w ≤ 1`, zeroth sample `x` unrestricted) implies `1 - 1 / N - w ≤ D_N^⋆(x; b) ≤ D_N(x; b)`. |
| `starDiscrepancy_ge_of_stage_concentration` | `theorem` | Stage-`j` specialization `1 - 1 / N - 1 / j ≤ D_N^⋆(x; b)` (`2 ≤ j`). |
| `rat_tol_lt_concentration_bound_iff` | `theorem` | Exact cleared-denominator integer criterion `a / c < 1 - 1 / N - 1 / j ↔ a N j < c (j (N - 1) - N)`. |
| `strict_star_failure_and_trialIndex_of_stage_concentration` | `theorem` | Direct transfer from stage-`j` concentration + cleared integer criterion to strict star failure and all four trial indices `≤ pos`. |
| `b1StageReq` | `def` | B1 odd-slot (`2 j - 3`) request stream leaving even slots blank for fillers. |
| `b1StageSched` | `def` | Executable B1 two-slot-per-stage permutation. |
| `b1StageSched_master` | `theorem` | **B1 Stage Permutation Master Theorem (`Order/README.md` §B1):** bijection onto `{b ≥ 2}` achieving `starTrialIndex ≤ 2 j - 3` whenever `hits j` concentrates `[1, 2^j)` below `1 / j`. |
| `zeroth_charge_19_div_24_and_equality_controls` | `theorem` | **Sharp negative controls (`Order/verify.py`):** at `x = 19 / 24, b = 9, N = 4`, `D_4^⋆ = 5 / 8 < 3 / 4` (refuting omission of the zeroth-sample `1 / N` charge while satisfying `1 / 2 ≤ 5 / 8`); at `x = 1 / 4, b = 3, N = 2`, `D_2^⋆ = 1 / 4` passes at `ε = 1 / 4`. |

#### §4. Priority 3 — Package C1 Exact Laurent-Support Equivalence, Minimal Exclusions & Bridge (20 declarations)

| Lean Declaration | Kind | Package C1 Reference & Mathematical Role |
| --- | --- | --- |
| `laurentUnitℤ` | `def` | Unit Laurent basis vector `e_j = Finsupp.single j 1 ∈ (ℤ →₀ ℤ)`. |
| `laurentSumVecℤ` | `def` | Sum Laurent vector `v_T = ∑_{j ∈ T} e_j ∈ (ℤ →₀ ℤ)` (`f_T(t) = ∑_{j ∈ T} t^j`). |
| `laurentUnitℚ` | `def` | Unit Laurent basis vector `e_j ∈ (ℤ →₀ ℚ)`. |
| `laurentSumVecℚ` | `def` | Sum Laurent vector `v_T ∈ (ℤ →₀ ℚ)`. |
| `laurentSumVecℤ_apply` | `theorem` | Coordinate evaluation `laurentSumVecℤ T k = if k ∈ T then 1 else 0`. |
| `laurentSumVecℚ_apply` | `theorem` | Coordinate evaluation `laurentSumVecℚ T k = if k ∈ T then 1 else 0`. |
| `support_laurentSumVecℤ` | `theorem` | `(laurentSumVecℤ T).support = T`. |
| `laurent_support_equiv_int` | `theorem` | **Exact C1 `Finsupp ℤ ℤ` Laurent-support equivalence (`Hidden/README.md`):** for `0 ∉ S, T` (`T ≠ ∅`), `(∃ a c : ℤ, ∃ w ≠ 0, w.support ⊆ S ∧ w = a • e_0 + c • v_T) ↔ T ⊆ S`. |
| `laurent_support_equiv_rat` | `theorem` | **Exact C1 `Finset ℤ` / `ℚ` Laurent-support equivalence (`Hidden/README.md`):** `(∃ q a c, (∃ k ∈ S, q k ≠ 0) ∧ ∑_{k ∈ S} q_k e_k = a e_0 + c v_T) ↔ T ⊆ S`. |
| `laurentSumVecℚ_not_affine_of_two_le_card` | `theorem` | Non-affineness: `0 ∉ T` and `2 ≤ T.card` imply `v_T ∉ ℚ · e_0 + ℚ · e_1` (including negative powers). |
| `IsEligiblePowerFamily` | `def` | Downward-closed simplicial family `K` on `V ⊂ ℤ \ {0}` containing `∅` and all singletons `{k}`. |
| `minimalExclusions` | `def` | Inclusion-minimal excluded subsets `A = {T ⊆ V : T ∉ K ∧ ∀ U ⊂ T, U ∈ K}`. |
| `prescribedExclusions` | `def` | `minimalExclusions V K` if nonempty, else one unused degree-`≥ 2` singleton `{m}`. |
| `minimalExclusions_spec` | `theorem` | Every `T ∈ A` has `0 ∉ T, 2 ≤ T.card`; `A` is an antichain; `S ∉ K ↔ ∃ T ∈ A, T ⊆ S`. |
| `ineligible_iff_hits_prescribed_laurent_spaces` | `theorem` | **C1 Multi-Space Union Classification Theorem (`Hidden/README.md`):** for `S ⊆ V`, `S ∉ K ↔ ∃ T ∈ prescribedExclusions V K` hit by a nonzero `w ∈ (ℤ →₀ ℤ)` supported in `S`. |
| `c1_triple_1_2_3_control` | `theorem` | Concrete `V = {1, 2, 3}` triple control: every pair avoids `ℤ · e_0 + ℤ · (e_1 + e_2 + e_3)`, while `{1, 2, 3}` hits it. |
| `c1_five_exponent_overlap_span_contrast` | `theorem` | **Union vs. joint-span contrast (`Hidden/README.md` "Examples"):** on `V = {-2, -1, 1, 2, 3}`, `S = {-1, 1, 2}` avoids each `ℤ · e_0 + ℤ · v_{T_i}` (`i = 1, 2, 3`) individually yet supports `w = v_{T_2} - v_{T_1} ≠ 0` in their sum. |
| `not_jointUniform_zpow_of_excluded_subset` | `theorem` | **Real `zpow`-tuple `JointUniform b` bridge:** `T ⊆ image e` (injective `e`, `T ≠ ∅`) and `¬ NormalIn b (∑_{k ∈ T} x^k)` imply `¬ JointUniform b (fun i => x^(e i))`. |
| `not_jointUniform_zpow_of_zero_exp` | `theorem` | Invalid-vertex control (1): exponent `0` (`x^0 = 1 ∈ ℚ` for `x ≠ 0`) fails `JointUniform b` in every base `b ≥ 2`. |
| `not_jointUniform_zpow_of_duplicate_exp` | `theorem` | Invalid-vertex control (2): duplicate exponent `e i₁ = e i₂` (`i₁ ≠ i₂`) fails `JointUniform b` in every base `b ≥ 2`. |
