# Phase 54 Independent Lean 4 Audit (`R3-Lean-Neon`)

- **Auditor:** `R3-Lean-Neon` (`gemini-4-neon`, read-only cross-provider audit of `gpt-6.2-sol`)
- **Targets audited:**
  - `NormalityChecker/Phase54ArithmeticCertificates.lean`
  - `notes/phase54/w3-lean-formalization-sol.md`
- **Verdict:** **Accept**
- **Epistemic note:** This cross-provider AI audit is **not** independent human peer review.

---

## Executive Summary

All 15 public declarations (2 public definitions and 13 public theorems) in `NormalityChecker/Phase54ArithmeticCertificates.lean` are mathematically faithful to their underlying specifications, free of forbidden tokens or non-standard axioms, non-vacuous, and independently verified read-only on Hail by `lake env leanchecker` (exit code `0`) and `#print axioms` (solely `propext`, `Classical.choice`, `Quot.sound`).

- **Critical findings:** 0
- **Major findings:** 0
- **Minor findings:** 0
- **Nits / Clarifications:** 4 (non-blocking; documented below for precision)

---

## Detailed Audit Checks

### 1. A16 Quadratic Certificate (`1118609/1000000`) & Additive 2-Basis Corollary

- **Literal parity with generator:** Replaying `python -I -B scripts/phase54_w2_ex_q_astra.py --lean` locally produced 16 `QuadraticRow` entries matching `lean16Row` (lines 29–94) and its quadrant-prefix comments **16/16 identically**. Cached integer RHS bounds in `a16MeshBounds` (lines 120–137) are kernel-checked against `trigRound ((A : ℚ) - meshError ...)` in `a16_mesh_bounds` (lines 139–145), so caching introduces zero trust surface.
- **Complete depth-4 quadrant coverage:** `quadrantFrequency` maps `Fin 4` to Fourier numerators `8, 16, 24, 32` (`f/4 ∈ {2, 4, 6, 8}`). `a16Index` is total on `(Fin 4)^4`. Independent exhaustive enumeration over all $4^4 = 256$ tuples `(q₁, q₂, q₃, q₄)` confirmed all 16 leaves (`0..15`) are reached and each tuple matches its leaf's quadrant prefix without gaps or overlaps. In Lean, `a16_sector_check` (lines 106–117) verifies this over all 256 tuples by `decide +kernel`, and `compactQuadrant` (`ClassicalDigitObstructions.lean:2043`) is total on `ℂ` with `compactQuadrant_projection`.
- **Dual algebra and test budgets:** `a16_slack` verifies `1118609 * r.a + 118609 * (r.capTotal + r.upper) + 100000000 < 1000000 * r.integralLower` (margin `100` vs. error budget `capTotal / 10^6 + 1 ≤ 2`) and `2 * r.capTotal + r.upper + 1500000 ≤ 4 * (r.a + r.capTotal + r.upper)`. `atomic_approx_dominating_1118609` verifies continuity, nonnegativity, `≤ 10^9` supremum (`r.upper + 1500000 ≤ 2.5 × 10^6 ≤ 10^9`), and `≤ 10^9` Lipschitz bound on `r.upper - V (clampTwo t)`.
- **Unrestricted additive 2-basis faithfulness:** `finite_additive_two_basis_1118609` (lines 606–675) states: for every `A : Finset ℕ` and `n : ℕ` with `∀ m ≤ n, ∃ a ∈ A, ∃ b ∈ A, a + b = m`, `((n + 1 : ℕ) : ℝ) < (500000 : ℝ) / 1118609 * ((A.card : ℝ) ^ 2 + 4 * (A.card : ℝ))`. This matches the exact unrestricted nonnegative additive 2-basis definition in `papers/candidate-q-additive-bases-v1/paper.tex` (§1, lines 60 and 73): repetitions allowed, `0 ∈ A` forced by `m = 0` and counted in `A.card`, elements `> n` permitted (`S := A.filter (· < N)` with `S.card ≤ A.card`), and small cases `n + 1 < 7` handled explicitly. `finite_additive_two_basis_1118609_coefficient` proves `500000/1118609 < 447/1000` (`500000000 < 500018223`).
- **Non-vacuity witnesses:** Lines 1156–1213 provide genuine, nonempty witnesses for approximate domination (`N = 10^15` grid + origin), exact midpoint domination (`N = 7`, empty error measure), additive 2-basis (`A = range 7`, `n = 6`), and the binary interval transfer (`a(0) = 0, a(i+1) = 1, κ = 1`).

### 2. Universal `(x, 9x)` Base-4 Recurrence

- **Digit convention:** `base4Digit x n` wraps `wordAt 4 1 x n = ⌊4^1 * shift 4 x n⌋₊ = ⌊4 * Int.fract (4^n * x)⌋₊` (`SimpleNormalityKernel.lean:65`, `Basic.lean:15`). Zero-based shift `n = 0` reads the first fractional digit after the radix point (`⌊4 * {x}⌋₊`), with recurrence `shift 4 x (n + 1) = 4 * shift 4 x n - (base4Digit x n).val` (`base4_shift_step`, lines 759–763). No off-by-one bug.
- **Recurrence predicate strength:** `Base4DigitRecurrent x d` is `∀ N : ℕ, ∃ n ≥ N, wordAt 4 1 x n = d.val` (infinitely many occurrences of `d`). `HasThreeBase4RecurrentDigits x` is `∃ a b c : Fin 4, a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ Base4DigitRecurrent x a ∧ Base4DigitRecurrent x b ∧ Base4DigitRecurrent x c` (three pairwise-distinct digits, each occurring infinitely often). No weak or vacuous existential.
- **Carry certificate & proof:** `base4Alphabet` covers all $\binom{4}{2} = 6$ two-digit alphabets (`coverTwoBase4Digits`, kernel-decided over all $2^4 = 16$ Boolean predicates). `base4Carry x n = ⟨⌊9 * shift 4 x n⌋₊, ...⟩ : Fin 9` satisfies `h_{n+1} = 4 h_n + e_n - 9 d_n` (`base4_carry_step`). `base4_carry_certificate` verifies by `decide +kernel` across all `6 × 6 × 9 = 324` triples `(a, b, h)` that `base4CarryRank` is nonincreasing along every allowed edge and that any rank-preserving edge uniquely determines `(next_carry, input_digit)` via `base4LevelEdge`. Stabilization (`Nat.find_spec`), pigeonhole on 10 consecutive carries (`Fin 10 → Fin 9`), geometric divergence `4^k δ`, and `irrational_precludes_equal_shifts` close the contradiction cleanly.
- **Unconditional constant instances:** `Real.exp 1` (via Padé `euler_mul_ne_integer`, both signs of `b` handled), `Real.pi` (via Mathlib `irrational_pi`), `Real.sqrt 2` (via Mathlib `irrational_sqrt_two`), and `goldenRatio = (1 + √5)/2` (via `(Nat.Prime 5).irrational_sqrt`). All four are completely unconditional.

### 3. Euler's Ternary `7/2` Rounding-Up Floor & `H ≤ n - 2` for `2`s

- **Congruence obstruction:** `ternary_odd_coordinate_mod_four` (lines 916–956) uses `den_ratio_mod_eight j` (`D (j+1) ≡ (-1)^j D j [ZMOD 8]`, `ComplementaryRadixBounds.lean:850`) to show that for odd `a, b` with `2 * 3^n = a D (j+1) + b D j`, `(-1)^j * a * b ≡ 1 [ZMOD 4]`. For even `a, b`, `(-1)^j * a * b ≡ 0 [ZMOD 4]`. Combined with `euler_smooth23_floor_five_halves` (`5/2 - 1/4 = 9/4`) and `pade_general_half_integer` (`U = 4`), any counterexample to `3^n (p - 3^n e) > 7/2 - ε` forces `-7 < z < -4` (`z ∈ {-6, -5}`), contradicting `z % 4 ∈ {0, 1}`.
- **Ternary digit convention parity:** `euler_ternary_two_run_le_sub_two` (lines 1030–1058) uses `∀ i < H, wordAt 3 1 (Real.exp 1) (n + i) = 2` and `constant_ternary_word` from `ComplementaryRadixBounds.lean:2150`, matching the exact zero-based greedy ternary convention of `euler_ternary_window_has_transition` (`ComplementaryRadixBounds.lean:2215`). For `n ≥ 2` and `H ≥ n - 1`, `L = n - 1` consecutive `2`s yield `3^n * (1 - {3^n e}) ≤ 3 < 13/4 = 7/2 - 1/4`, contradicting `euler_ternary_upper_floor_seven_halves`.
- **Rounding-up distance corollary:** `euler_ternary_round_up_dist_floor_seven_halves` (lines 1062–1073) specializes `p = ⌊3^n e⌋ + 1` when `1/2 ≤ shift 3 (Real.exp 1) n`, where `distInt (3^n e) = 1 - {3^n e}`.

### 4. Forbidden-Token & Hygiene Scan

- Local Python AST/regex scan of `NormalityChecker/Phase54ArithmeticCertificates.lean` (1241 lines, LF only, 0 CRLF):
  - Zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe`, `partial`, `opaque`, `trustCompiler`, `macro`, `elab`, `extern`, `csimp`.
  - Four locally scoped `set_option maxRecDepth 4096 in` / `set_option maxHeartbeats 0 in` annotations, restricted strictly to the four `decide +kernel` finite-certificate checks (`a16_difference_checks`, `a16_residual_checks`, `a16_neg_residual_checks`, `base4_carry_certificate`).

---

## Findings

No **Critical**, **Major**, or **Minor** defects were found. Four non-blocking **Nits** are recorded for completeness:

1. **[Nit] Asymptotic vs. pointwise non-vacuity of conditional Euler ternary corollaries:** `euler_ternary_upper_floor_seven_halves` is unconditionally non-vacuous at *every* `n` (witnessed by `p = ⌊3^n e⌋ + 1`, line 1218). By contrast, `euler_ternary_round_up_dist_floor_seven_halves` and `euler_ternary_two_run_le_sub_two` have pointwise witnesses at `n = 0` (lines 1227, 1231) and `H = 0` at every `n`; whether `{3^n e} ≥ 1/2` (equivalently, `wordAt 3 1 e n = 2`, since `0.1111..._3 = 1/2` and `e` is irrational) holds for infinitely many `n` is open. Both the Lean statements and `w3-lean-formalization-sol.md` (line 42) state this accurately without overclaiming.
2. **[Nit] Negative-`x` convention in `base4_three_recurrent_or_nine_mul`:** `wordAt 4 1 x n` reads the fractional-part expansion of `{x} = x - ⌊x⌋ ∈ [0, 1)` rather than the signed expansion of `-|x|`. For irrational `x < 0`, the two digit streams are related by the bijection `d ↦ 3 - d` on `Fin 4`, so `HasThreeBase4RecurrentDigits x` is invariant under the choice of convention.
3. **[Nit] Axiom-audit declaration count in `w3-lean-formalization-sol.md` (line 54):** The note states `#print axioms` was run on "28 declarations, including all 13 public theorems and both public definitions." Direct inspection of the compiled module header confirms there are **15** public declarations in total (13 public theorems + 2 public definitions); the extra 13 checked by the author are private/auxiliary declarations. All 15 public declarations were independently verified below.
4. **[Nit] Scoped kernel-budget options:** `maxRecDepth 4096` and `maxHeartbeats 0` are used on four private `decide +kernel` proofs. They are properly scoped with `in` and replayed cleanly by standalone `leanchecker`.

---

## Theorem-by-Theorem Faithfulness & Non-Vacuity Table

All 15 public declarations exported by `NormalityChecker.Phase54ArithmeticCertificates` (enumerated directly from the compiled module environment on Hail):

| # | Public Declaration | Line | Kind | Faithfulness | Non-Vacuity | Axioms (Hail `#print axioms`) |
|---|---|---|---|---|---|---|
| 1 | `atomic_approx_dominating_1118609` | 370 | `theorem` | Faithful to A16 approximate convolution dual (`1118609/1000000`, `10^9` sup/Lip, `10⁻⁶` tolerance) | Genuine (`N = 10^15` midpoint+origin witness, L1156) | `propext`, `Classical.choice`, `Quot.sound` |
| 2 | `binaryOnes_eventually_strict_1118609_of_interval` | 444 | `theorem` | Faithful quantitative interval-to-`binaryOnes` transfer for `a 0 = 0, a ≥ 0, κ > 0` | Genuine (`a(i+1) = 1, κ = 1` witness, L1191) | `propext`, `Classical.choice`, `Quot.sound` |
| 3 | `atomic_midpoint_dominating_1118609` | 553 | `theorem` | Faithful exact midpoint-grid A16 dual (`N ≥ 7`, error term `4 * ∑ v_i`) | Genuine (`N = 7`, `err = ∅` witness, L1173) | `propext`, `Classical.choice`, `Quot.sound` |
| 4 | `finite_additive_two_basis_1118609` | 606 | `theorem` | Faithful to `paper.tex` unrestricted nonnegative additive 2-basis (`n + 1 < (500000/1118609)(|A|^2 + 4|A|)`) for all `n : ℕ` | Genuine (`A = range 7, n = 6` witness, L1181) | `propext`, `Classical.choice`, `Quot.sound` |
| 5 | `finite_additive_two_basis_1118609_coefficient` | 677 | `theorem` | Exact rational inequality `500000/1118609 < 447/1000` | Unconditional (closed inequality) | `propext`, `Classical.choice`, `Quot.sound` |
| 6 | `Base4DigitRecurrent` | 686 | `def` | Exact infinite recurrence (`∀ N, ∃ n ≥ N, wordAt 4 1 x n = d.val`) | Realized by instances #9–#12 | `propext`, `Classical.choice`, `Quot.sound` |
| 7 | `HasThreeBase4RecurrentDigits` | 690 | `def` | Exact pairwise-distinct 3-digit recurrence on `Fin 4` | Realized by instances #9–#12 | `propext`, `Classical.choice`, `Quot.sound` |
| 8 | `base4_three_recurrent_or_nine_mul` | 817 | `theorem` | Faithful universal `(x, 9x)` base-4 carry theorem for every `Irrational x` | Genuine (`Real.sqrt 2` witness, L1215) | `propext`, `Classical.choice`, `Quot.sound` |
| 9 | `base4_three_recurrent_e_or_nine_mul` | 877 | `theorem` | Unconditional instantiation at `Real.exp 1` | Unconditional | `propext`, `Classical.choice`, `Quot.sound` |
| 10 | `base4_three_recurrent_pi_or_nine_mul` | 898 | `theorem` | Unconditional instantiation at `Real.pi` | Unconditional | `propext`, `Classical.choice`, `Quot.sound` |
| 11 | `base4_three_recurrent_sqrt_two_or_nine_mul` | 902 | `theorem` | Unconditional instantiation at `Real.sqrt 2` | Unconditional | `propext`, `Classical.choice`, `Quot.sound` |
| 12 | `base4_three_recurrent_golden_ratio_or_nine_mul` | 906 | `theorem` | Unconditional instantiation at `goldenRatio = (1 + √5)/2` | Unconditional | `propext`, `Classical.choice`, `Quot.sound` |
| 13 | `euler_ternary_upper_floor_seven_halves` | 960 | `theorem` | Faithful upper-side ternary floor `3^n(p - 3^n e) > 7/2 - ε` for all `p > 3^n e` | Unconditionally non-vacuous at every `n` (`p = ⌊3^n e⌋ + 1`, L1218) | `propext`, `Classical.choice`, `Quot.sound` |
| 14 | `euler_ternary_two_run_le_sub_two` | 1030 | `theorem` | Faithful greedy ternary `2`-run cap `H ≤ n - 2` matching `ComplementaryRadixBounds` | Pointwise `n = 0, H = 1` (L1231) and `H = 0` for all `n`; see Nit 1 | `propext`, `Classical.choice`, `Quot.sound` |
| 15 | `euler_ternary_round_up_dist_floor_seven_halves` | 1062 | `theorem` | Faithful rounding-up distance floor (`1/2 ≤ {3^n e} → 3^n ‖3^n e‖ > 7/2 - ε`) | Pointwise `n = 0` (`{e} ≥ 1/2`, L1227); see Nit 1 | `propext`, `Classical.choice`, `Quot.sound` |

---

## Hail Read-Only Verification Receipt

All commands on Hail (`~/phase38-full-gate`) were strictly read-only; no files on Hail were modified.

- **Checkout base commit (`git rev-parse HEAD`):** `32ce9883496669e1594c01d1efb2aee69c071e50`
- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` (Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` in `lake-manifest.json`)
- **SHA-256 parity (`NormalityChecker/Phase54ArithmeticCertificates.lean`):**
  - Local (`Get-FileHash -Algorithm SHA256`): `7707e99747292995e99de6cdcf639498b1ac55276f2d2dfe9e32061641fd369b`
  - Hail (`sha256sum`): `7707e99747292995e99de6cdcf639498b1ac55276f2d2dfe9e32061641fd369b`
  - **Match:** Exact.
- **Standalone kernel replay (`lake env leanchecker NormalityChecker.Phase54ArithmeticCertificates`):**
  - **Exit code:** `0`
  - **Timing:** `real 10m41.777s`, `user 10m34.073s`, `sys 0m7.599s`
- **Axiom & public-export audit (`lake env lean --stdin`, read-only):**
  - **Exit code:** `0`
  - **Public declarations discovered in module header:** 15 (13 public theorems + 2 public definitions, all listed in the table above)
  - **Axioms observed across all 15 public declarations:** `[propext, Classical.choice, Quot.sound]` only (zero `sorryAx`, zero `Lean.ofReduceBool`, zero custom axioms).
