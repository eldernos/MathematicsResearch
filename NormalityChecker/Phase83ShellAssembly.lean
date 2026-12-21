module

public import NormalityChecker.Phase82MovingWindow
public import NormalityChecker.Phase82ExposureMartingale
public import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
public import Mathlib.Analysis.SpecificLimits.Normed
public import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Phase 83 · Package G3a · From finite shell bounds to the common probability-one event

Assembly layer above `Phase82MovingWindow` (LS-28 §3, deterministic) and
`Phase82ExposureMartingale` (LS-29 §5, Azuma). The Azuma inequality is not re-proved.

## Part A · Deterministic shell rate (LS-28 §3 (1))
* `shellStarts`, `safeStarts`, `card_shellStarts_le`, `card_unsafe_le`, `safe_slot_ge`:
  the starts `N ≤ α n < 3N`, at most `4N + 1` of them for `α ≥ 1/2`; the safe starts
  `α n ≥ N + r + 2K + 1` (at most `(r + 2K + 1)/α + 1` starts are excluded), on which every
  retained slot is `≥ N`, as `denominator_error` requires.
* `shell_block_mean_le`: with `ε = K^{-1/2}`, `J = ⌈K^{1/8}⌉`, `|D| 9^K ≤ √N`, blocks of width
  `w ≥ K/5` in `[0, K)`: `∑_{safe n} M_n(D) ≤ shellConst α · N / K^{1/8}`. It combines
  `moving_lacunary_le` (at `ξ = 6D`) with `denominator_sum_error` and divides by `w`.
* `shell_total_le`: the whole shell, dropped starts charged `1`.

## Part B · Borel–Cantelli over a countable family
* `ae_eventually_notMem_of_summable`, `ae_forall_eventually_notMem`.
* `Schedule`, `shellFailureBound`, `summable_shellFailureBound`: under (S) the bound (5.2)
  of LS-29 is summable for every `ε > 0` and every `H`.
* `ae_eventually_shell_centered_small`: `shell_failure_bound_paper` for every test and every
  shell gives one probability-one event on which all centred shell prefix sums are `< ε N`
  eventually, for all tests and all `ε > 0`.

## Part C · Shell prefixes to every prefix
* `tendsto_prefix_avg_of_shell_prefix_small`: uniform shell-prefix bounds `≤ ε 3^r`
  (including the incomplete top shell) give `M⁻¹ ∑_{n<M} Z n → 0`.
* `ae_tendsto_prefix_avg`, `ae_tendsto_prefix_avg_of_azuma`: the common-event versions.

## Part D · `shell_rate_div_tendsto`, `shell_total_eventually_small`.

Not proved here (paper hypotheses): the infinite product probability space and the concrete
net/restriction index `Λ`; the identification `‖E[Z_n | 𝒢_{l n}]‖ ≤ |M_n(-1)|` (hypothesis
`hmean`); the choice of the retained blocks and the upper trim; the passage from net points
to all points of `C`; the finite-list maximum over frequencies.
-/

@[expose] public section

set_option autoImplicit false

open Finset MeasureTheory Filter Topology
open NormalityChecker NormalityChecker.Phase80SelectorWindow NormalityChecker.Phase82MovingWindow

namespace NormalityChecker.Phase83ShellAssembly

/-! ## Part A · Shell starts, safe starts and the retained slots -/

/-- The starts `n` of the shell `N ≤ α n < 3 N`. -/
noncomputable def shellStarts (α N : ℝ) : Finset ℕ := Ico ⌈N / α⌉₊ ⌈3 * N / α⌉₊

/-- The safe starts: those with `α n ≥ N + r + 2K + 1`. -/
noncomputable def safeStarts (α N : ℝ) (r K : ℕ) : Finset ℕ :=
  (shellStarts α N).filter (fun n : ℕ => N + r + 2 * K + 1 ≤ α * n)

/-- The `i`-th retained odd slot `B(x) - (2 i + 1)` below the window base. -/
noncomputable def slotValue (r : ℕ) (x : ℝ) (i : ℕ) : ℝ :=
  (windowBase r x : ℝ) - (2 * (i : ℝ) + 1)

/-- The block mean `M_n(D) = w⁻¹ ‖∑_{i ∈ [a n, b n)} e(2 D 3^{x - m_i} / m_i)‖` at the start
`x = α n`, where `m_i = slotValue r x i`. -/
noncomputable def blockMean (r : ℕ) (α D : ℝ) (w : ℕ) (a b : ℕ → ℕ) (n : ℕ) : ℝ :=
  (w : ℝ)⁻¹ * ‖∑ i ∈ Ico (a n) (b n),
    phase (2 * D * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) / slotValue r (α * n) i)‖

/-- The explicit constant of the shell rate. -/
noncomputable def shellConst (α : ℝ) : ℝ := 7000 + 5 * √(45 * (1700 + 450 * α) / α)

theorem card_Ico_ceil_le {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) :
    ((Ico ⌈a⌉₊ ⌈b⌉₊).card : ℝ) ≤ b - a + 1 := by
  rw [Nat.card_Ico]
  have h1 : a ≤ ⌈a⌉₊ := Nat.le_ceil a
  have h2 : (⌈b⌉₊ : ℝ) < b + 1 := Nat.ceil_lt_add_one (ha.trans hab)
  rcases le_total ⌈a⌉₊ ⌈b⌉₊ with h | h
  · rw [Nat.cast_sub h]; linarith
  · rw [Nat.sub_eq_zero_of_le h, Nat.cast_zero]; linarith

theorem mem_shellStarts {α N : ℝ} (hα : 0 < α) (hN : 0 < N) {n : ℕ} (hn : n ∈ shellStarts α N) :
    α * n / N ∈ Set.Icc (1 : ℝ) 3 := by
  unfold shellStarts at hn
  obtain ⟨h1, h2⟩ := mem_Ico.mp hn
  have h1' : N / α ≤ n := (Nat.le_ceil _).trans (by exact_mod_cast h1)
  have h2' : (n : ℝ) < 3 * N / α := Nat.lt_ceil.mp h2
  rw [div_le_iff₀ hα] at h1'
  rw [lt_div_iff₀ hα] at h2'
  constructor
  · rw [le_div_iff₀ hN]; linarith
  · rw [div_le_iff₀ hN]; linarith

/-- A shell has at most `4 N + 1` starts (`α ≥ 1/2`). -/
theorem card_shellStarts_le {α N : ℝ} (hα : 1 / 2 ≤ α) (hN : 1 ≤ N) :
    ((shellStarts α N).card : ℝ) ≤ 4 * N + 1 := by
  have hα0 : 0 < α := by linarith
  have hle : N / α ≤ 3 * N / α := div_le_div_of_nonneg_right (by linarith) hα0.le
  have h := card_Ico_ceil_le (a := N / α) (b := 3 * N / α) (by positivity) hle
  refine h.trans ?_
  have e : 3 * N / α - N / α = 2 * N / α := by ring
  have h2 : 2 * N / α ≤ 4 * N := by rw [div_le_iff₀ hα0]; nlinarith
  linarith

/-- **Safe-start exclusion count.** At most `(r + 2K + 1)/α + 1` starts of the shell violate
`α n ≥ N + r + 2K + 1`. -/
theorem card_unsafe_le {α N : ℝ} (hα : 0 < α) (hN : 0 < N) (r K : ℕ) :
    (((shellStarts α N).filter (fun n : ℕ => ¬ (N + r + 2 * K + 1 ≤ α * n))).card : ℝ) ≤
      (r + 2 * K + 1) / α + 1 := by
  have hr : (0 : ℝ) ≤ r := Nat.cast_nonneg r
  have hK : (0 : ℝ) ≤ K := Nat.cast_nonneg K
  have hsub : (shellStarts α N).filter (fun n : ℕ => ¬ (N + r + 2 * K + 1 ≤ α * n)) ⊆
      Ico ⌈N / α⌉₊ ⌈(N + r + 2 * K + 1) / α⌉₊ := by
    intro n hn
    rw [mem_filter] at hn
    obtain ⟨hn1, hn2⟩ := hn
    refine mem_Ico.mpr ⟨(mem_Ico.mp hn1).1, ?_⟩
    apply Nat.lt_ceil.mpr
    rw [lt_div_iff₀ hα]
    have hn2' := not_le.mp hn2
    linarith
  have hle : N / α ≤ (N + r + 2 * K + 1) / α := div_le_div_of_nonneg_right (by linarith) hα.le
  have h := card_Ico_ceil_le (a := N / α) (b := (N + r + 2 * K + 1) / α) (by positivity) hle
  calc _ ≤ ((Ico ⌈N / α⌉₊ ⌈(N + r + 2 * K + 1) / α⌉₊).card : ℝ) := by
        exact_mod_cast card_le_card hsub
    _ ≤ _ := h.trans_eq (by field_simp; ring)

/-- The retained slots of a safe start are at least `N`. -/
theorem safe_slot_ge {r K i : ℕ} (hi : i < K) {N x : ℝ} (hx : N + r + 2 * K + 1 ≤ x) :
    N ≤ slotValue r x i := by
  have h := Int.lt_floor_add_one ((x - r) / 2)
  have hi' : (i : ℝ) + 1 ≤ K := by exact_mod_cast hi
  unfold slotValue windowBase
  push_cast
  linarith

theorem nat_le_sqrt_three_pow (r : ℕ) : (r : ℝ) ≤ √((3 : ℝ) ^ r) := by
  have h : r ^ 2 ≤ 3 ^ r := by
    induction r with
    | zero => simp
    | succ n ih =>
      rcases Nat.lt_or_ge n 2 with hn | hn
      · interval_cases n <;> norm_num
      · calc (n + 1) ^ 2 ≤ 3 * n ^ 2 := by nlinarith
          _ ≤ 3 * 3 ^ n := by omega
          _ = 3 ^ (n + 1) := by ring
  refine le_trans (le_abs_self _) (Real.abs_le_sqrt ?_)
  exact_mod_cast h

private theorem ceil_term_le {K J : ℕ} {q : ℝ} (hq1 : 1 ≤ q) (hq8 : q ^ 8 = K) (hJq : q ≤ J)
    (hJ : 0 < J) : 2 * (((K + J - 1) / J : ℕ) : ℝ) ≤ 4 * q ^ 7 := by
  have hJR : (0 : ℝ) < J := by exact_mod_cast hJ
  have h1 : (((K + J - 1) / J : ℕ) : ℝ) ≤ ((K + J - 1 : ℕ) : ℝ) / J := Nat.cast_div_le
  have h2 : ((K + J - 1 : ℕ) : ℝ) ≤ K + J := by
    have : K + J - 1 ≤ K + J := Nat.sub_le _ _
    exact_mod_cast this
  have h3 : ((K : ℝ) + J) / J ≤ q ^ 7 + 1 := by
    rw [add_div, div_self hJR.ne']
    have : (K : ℝ) / J ≤ q ^ 7 := by
      rw [div_le_iff₀ hJR, ← hq8]
      calc q ^ 8 = q ^ 7 * q := by ring
        _ ≤ q ^ 7 * J := by gcongr
    linarith
  have h4 : ((K + J - 1 : ℕ) : ℝ) / J ≤ ((K : ℝ) + J) / J :=
    div_le_div_of_nonneg_right h2 hJR.le
  have h5 : (1 : ℝ) ≤ q ^ 7 := one_le_pow₀ hq1
  linarith

private theorem inner_le {α N q : ℝ} {K : ℕ} {D : ℤ} (hα : 0 < α) (hN : 1 ≤ N) (hq1 : 1 ≤ q)
    (hq8 : q ^ 8 = K) (hD : D ≠ 0) (hDK : |(D : ℝ)| * 9 ^ K ≤ √N) :
    72 * (K : ℝ) * (9 + 2 / |6 * (D : ℝ)|) / (q ^ 4)⁻¹ + 18 * (q ^ 4)⁻¹ * (K : ℝ) ^ 2 +
      (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * (D : ℝ)| * (9 ^ K / 8))) +
        2 * (K : ℝ) ^ 2) ≤ q ^ 12 * (1700 + 450 * α) := by
  have hD1 : (1 : ℝ) ≤ |(D : ℝ)| := by
    have : (1 : ℤ) ≤ |D| := Int.one_le_abs hD
    have h2 : ((1 : ℤ) : ℝ) ≤ ((|D| : ℤ) : ℝ) := by exact_mod_cast this
    simpa [Int.cast_abs] using h2
  have hq0 : 0 < q := by linarith
  have hKq : (K : ℝ) = q ^ 8 := hq8.symm
  have habs : |6 * (D : ℝ)| = 6 * |(D : ℝ)| := by rw [abs_mul]; norm_num
  have hξ1 : 6 ≤ |6 * (D : ℝ)| := by rw [habs]; linarith
  have hsN : 1 ≤ √N := Real.one_le_sqrt.mpr hN
  have hsN0 : 0 < √N := by linarith
  have hK9 : (K : ℝ) ≤ 9 ^ K := by exact_mod_cast (Nat.lt_pow_self (by norm_num : 1 < 9)).le
  have hKs : (K : ℝ) ≤ √N := by
    have h9 : (0 : ℝ) ≤ 9 ^ K := by positivity
    nlinarith
  have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
  have hq4 : (0 : ℝ) < q ^ 4 := by positivity
  have hq12 : q ^ 8 ≤ q ^ 12 := pow_le_pow_right₀ hq1 (by norm_num)
  -- first term
  have t1 : 72 * (K : ℝ) * (9 + 2 / |6 * (D : ℝ)|) / (q ^ 4)⁻¹ ≤ 720 * q ^ 12 := by
    rw [div_inv_eq_mul]
    have h2 : 2 / |6 * (D : ℝ)| ≤ 1 := by
      rw [div_le_one (by linarith)]; linarith
    have h3 : (9 + 2 / |6 * (D : ℝ)|) ≤ 10 := by linarith
    calc 72 * (K : ℝ) * (9 + 2 / |6 * (D : ℝ)|) * q ^ 4
        ≤ 72 * (K : ℝ) * 10 * q ^ 4 := by gcongr
      _ = 720 * q ^ 12 := by rw [hKq]; ring
  have t2 : 18 * (q ^ 4)⁻¹ * (K : ℝ) ^ 2 = 18 * q ^ 12 := by
    rw [hKq]; field_simp
  have t3 : (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * (D : ℝ)| * (9 ^ K / 8))) +
        2 * (K : ℝ) ^ 2) ≤ 434 * (α + 2) * q ^ 12 := by
    have hP : 36 * (4 * Real.pi * K * (|6 * (D : ℝ)| * (9 ^ K / 8))) + 2 * (K : ℝ) ^ 2 ≤
        434 * K * √N := by
      have e : 36 * (4 * Real.pi * K * (|6 * (D : ℝ)| * (9 ^ K / 8))) =
          108 * Real.pi * K * (|(D : ℝ)| * 9 ^ K) := by rw [habs]; ring
      rw [e]
      have h1 : 108 * Real.pi * K * (|(D : ℝ)| * 9 ^ K) ≤ 432 * K * √N := by
        have hpi := Real.pi_le_four
        have : 108 * Real.pi * K ≤ 432 * K := by nlinarith
        calc 108 * Real.pi * K * (|(D : ℝ)| * 9 ^ K) ≤ 432 * K * (|(D : ℝ)| * 9 ^ K) := by
              gcongr
          _ ≤ 432 * K * √N := by gcongr
      have h2 : 2 * (K : ℝ) ^ 2 ≤ 2 * K * √N := by nlinarith
      linarith
    calc (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * (D : ℝ)| * (9 ^ K / 8))) +
          2 * (K : ℝ) ^ 2) ≤ (α + 2) / √N * (434 * K * √N) := by gcongr
      _ = 434 * (α + 2) * K := by field_simp
      _ ≤ 434 * (α + 2) * q ^ 12 := by rw [hKq]; gcongr
  nlinarith

private theorem sqrt_term_le {c N α q J C inner : ℝ} (hα : 0 < α) (hN : 1 ≤ N) (hq : 1 ≤ q)
    (hc : c ≤ 5 * N) (hJ0 : 0 ≤ J + 1) (hJ : J + 1 ≤ 3 * q)
    (hi0 : 0 ≤ inner) (hi : inner ≤ q ^ 12 * C) :
    √(c * (J + 1) ^ 2 * (N / α * inner)) ≤ N * q ^ 7 * √(45 * C / α) := by
  have hN0 : 0 < N := by linarith
  have hq0 : 0 < q := by linarith
  have h1 : c * (J + 1) ^ 2 * (N / α * inner) ≤ (N * q ^ 7) ^ 2 * (45 * C / α) := by
    have hJ2 : (J + 1) ^ 2 ≤ (3 * q) ^ 2 := by gcongr
    have hX : N / α * inner ≤ N / α * (q ^ 12 * C) := by gcongr
    calc c * (J + 1) ^ 2 * (N / α * inner) ≤ (5 * N) * (3 * q) ^ 2 * (N / α * (q ^ 12 * C)) := by
          gcongr
      _ = (N * q ^ 7) ^ 2 * (45 * C / α) := by field_simp; ring
  calc √(c * (J + 1) ^ 2 * (N / α * inner)) ≤ √((N * q ^ 7) ^ 2 * (45 * C / α)) :=
        Real.sqrt_le_sqrt h1
    _ = N * q ^ 7 * √(45 * C / α) := by
        rw [Real.sqrt_mul (by positivity), Real.sqrt_sq (by positivity)]

/-- **Deterministic shell rate.** Let `N = 3^r`, `α ≥ 1/2`, `D ≠ 0` an integer with
`|D| 9^K ≤ √N`, and suppose that each safe start of the shell `N ≤ α n < 3 N` carries a block
`[a n, a n + w) ⊆ [0, K)` with `K ≤ 5 w`. With `ε = K^{-1/2}` and `J = ⌈K^{1/8}⌉` in the
moving-window bound, the sum over the safe starts of the block means is at most
`shellConst α · N / K^{1/8}`: the paper's rate `O_b(N K^{-1/8})`. -/
theorem shell_block_mean_le {r K w : ℕ} {N α : ℝ} (hN : N = (3 : ℝ) ^ r) (hα : 1 / 2 ≤ α)
    (hK : 1 ≤ K) (hw : 0 < w) (hKw : K ≤ 5 * w) {D : ℤ} (hD : D ≠ 0)
    (hDK : |(D : ℝ)| * 9 ^ K ≤ √N) (a b : ℕ → ℕ)
    (hab : ∀ n ∈ safeStarts α N r K, b n = a n + w ∧ b n ≤ K) :
    ∑ n ∈ safeStarts α N r K, blockMean r α D w a b n ≤
      shellConst α * N / (K : ℝ) ^ (1 / 8 : ℝ) := by
  have hα0 : 0 < α := by linarith
  have hN1 : 1 ≤ N := by rw [hN]; exact one_le_pow₀ (by norm_num)
  have hN0 : 0 < N := by linarith
  set S := safeStarts α N r K with hS
  have hSshell : ∀ n ∈ S, n ∈ shellStarts α N := fun n hn => (mem_filter.mp hn).1
  have hSsafe : ∀ n ∈ S, N + r + 2 * K + 1 ≤ α * n := fun n hn => (mem_filter.mp hn).2
  have hScard : (S.card : ℝ) ≤ 5 * N := by
    have h1 : (S.card : ℝ) ≤ (shellStarts α N).card := by
      exact_mod_cast card_le_card (filter_subset _ _)
    linarith [card_shellStarts_le hα hN1]
  set q : ℝ := (K : ℝ) ^ (1 / 8 : ℝ) with hq
  have hq1 : 1 ≤ q := Real.one_le_rpow (by exact_mod_cast hK) (by norm_num)
  have hq0 : 0 < q := by linarith
  have hq8 : q ^ 8 = K := by
    rw [hq, ← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]; norm_num
  set J : ℕ := ⌈q⌉₊ with hJ
  have hJq : q ≤ J := Nat.le_ceil q
  have hJq' : (J : ℝ) < q + 1 := Nat.ceil_lt_add_one (by linarith)
  have hJ0 : 0 < J := Nat.ceil_pos.mpr (by linarith)
  have hε0 : 0 < (q ^ 4)⁻¹ := by positivity
  have hε1 : (q ^ 4)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ (one_le_pow₀ hq1)
  have hξ : (6 : ℝ) * D ≠ 0 := mul_ne_zero (by norm_num) (by exact_mod_cast hD)
  have hS3 : ∀ n ∈ S, α * n / N ∈ Set.Icc (1 : ℝ) 3 :=
    fun n hn => mem_shellStarts hα0 hN0 (hSshell n hn)
  have hab' : ∀ n ∈ S, a n ≤ b n := fun n hn => by rw [(hab n hn).1]; omega
  have hlin := moving_lacunary_le (ξ := 6 * (D : ℝ)) hξ hε0 hε1 hα0 hN1 r S hS3 hJ0 a b hab'
    (fun n hn => (hab n hn).2)
  have hlin' : ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (6 * (D : ℝ) * 9 ^ i * shellParameter r N (α * n))‖ ≤
      N * q ^ 7 * (20 + √(45 * (1700 + 450 * α) / α)) := by
    refine hlin.trans ?_
    have hA : (S.card : ℝ) * (2 * (((K + J - 1) / J : ℕ) : ℝ)) ≤ 5 * N * (4 * q ^ 7) :=
      mul_le_mul hScard (ceil_term_le hq1 hq8 hJq hJ0) (by positivity) (by positivity)
    have hB := sqrt_term_le (c := (S.card : ℝ)) (N := N) (α := α) (q := q) (J := J)
      (C := 1700 + 450 * α) hα0 hN1 hq1 hScard (by positivity)
      (by linarith)
      (inner := 72 * (K : ℝ) * (9 + 2 / |6 * (D : ℝ)|) / (q ^ 4)⁻¹ +
        18 * (q ^ 4)⁻¹ * (K : ℝ) ^ 2 +
        (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * (D : ℝ)| * (9 ^ K / 8))) +
          2 * (K : ℝ) ^ 2)) (by positivity) (inner_le hα0 hN1 hq1 hq8 hD hDK)
    nlinarith
  have hden : ∀ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (2 * (D : ℝ) * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
        slotValue r (α * n) i)‖ ≤
      ‖∑ i ∈ Ico (a n) (b n), phase (6 * (D : ℝ) * 9 ^ i * shellParameter r N (α * n))‖ +
        108 * Real.pi * |(D : ℝ)| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) := by
    intro n hn
    have hx := hSsafe n hn
    have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg r
    have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
    exact denominator_sum_error hN (by linarith) (Ico (a n) (b n))
      (fun i hi => mem_range.mpr ((mem_Ico.mp hi).2.trans_le (hab n hn).2))
      (fun i => slotValue r (α * n) i)
      (fun i hi => safe_slot_ge (lt_of_lt_of_le (mem_Ico.mp hi).2 (hab n hn).2) hx)
      (fun i _ => rfl) (D : ℝ)
  have hsN : 1 ≤ √N := Real.one_le_sqrt.mpr hN1
  have hD1 : (1 : ℝ) ≤ |(D : ℝ)| := by
    have : (1 : ℤ) ≤ |D| := Int.one_le_abs hD
    have h2 : ((1 : ℤ) : ℝ) ≤ ((|D| : ℤ) : ℝ) := by exact_mod_cast this
    simpa [Int.cast_abs] using h2
  have hK9 : (K : ℝ) ≤ 9 ^ K := by exact_mod_cast (Nat.lt_pow_self (by norm_num : 1 < 9)).le
  have hKs : (K : ℝ) ≤ √N := by
    have h9 : (0 : ℝ) ≤ 9 ^ K := by positivity
    nlinarith
  have hrs : (r : ℝ) ≤ √N := by rw [hN]; exact nat_le_sqrt_three_pow r
  have herr1 : 108 * Real.pi * |(D : ℝ)| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) ≤ 270 := by
    have hsqN : √N * √N = N := Real.mul_self_sqrt hN0.le
    have hY : (r : ℝ) + 2 * K + 2 ≤ 5 * √N := by linarith
    have h1 : 108 * Real.pi * |(D : ℝ)| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) =
        27 / 2 * Real.pi * (|(D : ℝ)| * 9 ^ K) * (r + 2 * K + 2) / N := by
      field_simp
      ring
    rw [h1, div_le_iff₀ hN0]
    have hpi := Real.pi_le_four
    calc 27 / 2 * Real.pi * (|(D : ℝ)| * 9 ^ K) * (r + 2 * K + 2)
        ≤ 27 / 2 * 4 * √N * (5 * √N) := by gcongr
      _ = 270 * N := by linear_combination 270 * hsqN
  have hsumle : ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (2 * (D : ℝ) * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
        slotValue r (α * n) i)‖ ≤
      N * q ^ 7 * (20 + √(45 * (1700 + 450 * α) / α)) + 1350 * N := by
    calc _ ≤ ∑ n ∈ S, (‖∑ i ∈ Ico (a n) (b n),
          phase (6 * (D : ℝ) * 9 ^ i * shellParameter r N (α * n))‖ +
          108 * Real.pi * |(D : ℝ)| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8)) :=
          sum_le_sum hden
      _ = ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
          phase (6 * (D : ℝ) * 9 ^ i * shellParameter r N (α * n))‖ +
          S.card * (108 * Real.pi * |(D : ℝ)| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8)) := by
          rw [sum_add_distrib, sum_const, nsmul_eq_mul]
      _ ≤ _ := by
          refine add_le_add hlin' ?_
          calc (S.card : ℝ) * _ ≤ (5 * N) * 270 :=
                mul_le_mul hScard herr1 (by positivity) (by positivity)
            _ = 1350 * N := by ring
  have hmean : ∑ n ∈ S, blockMean r α D w a b n = (w : ℝ)⁻¹ * ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (2 * (D : ℝ) * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
        slotValue r (α * n) i)‖ := by
    unfold blockMean
    rw [← mul_sum]
  have hwR : (0 : ℝ) < w := by exact_mod_cast hw
  have hwinv : (w : ℝ)⁻¹ ≤ 5 / q ^ 8 := by
    rw [inv_eq_one_div, div_le_div_iff₀ hwR (by positivity)]
    have : (K : ℝ) ≤ 5 * w := by exact_mod_cast hKw
    linarith
  have hR : 0 ≤ √(45 * (1700 + 450 * α) / α) := Real.sqrt_nonneg _
  have hqq : N * q ≤ N * q ^ 8 := by
    have : q ≤ q ^ 8 := le_self_pow₀ hq1 (by norm_num)
    gcongr
  rw [hmean]
  calc (w : ℝ)⁻¹ * ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
        phase (2 * (D : ℝ) * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
          slotValue r (α * n) i)‖
      ≤ (5 / q ^ 8) * (N * q ^ 7 * (20 + √(45 * (1700 + 450 * α) / α)) + 1350 * N) :=
        mul_le_mul hwinv hsumle (sum_nonneg (fun n _ => norm_nonneg _)) (by positivity)
    _ ≤ shellConst α * N / q := by
        unfold shellConst
        rw [div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) hq0]
        nlinarith [hqq, mul_nonneg hR hN0.le]

/-- **Whole shell, dropped starts charged one.** If the observations `M n` agree with the block
means on the safe starts and satisfy `M n ≤ 1` on the others, the total over the shell
`N ≤ α n < 3 N` is at most the rate plus the explicit exclusion count `(r + 2K + 1)/α + 1`. -/
theorem shell_total_le {r K w : ℕ} {N α : ℝ} (hN : N = (3 : ℝ) ^ r) (hα : 1 / 2 ≤ α)
    (hK : 1 ≤ K) (hw : 0 < w) (hKw : K ≤ 5 * w) {D : ℤ} (hD : D ≠ 0)
    (hDK : |(D : ℝ)| * 9 ^ K ≤ √N) (a b : ℕ → ℕ)
    (hab : ∀ n ∈ safeStarts α N r K, b n = a n + w ∧ b n ≤ K) (M : ℕ → ℝ)
    (hM : ∀ n ∈ safeStarts α N r K, M n = blockMean r α D w a b n)
    (hM1 : ∀ n ∈ shellStarts α N, n ∉ safeStarts α N r K → M n ≤ 1) :
    ∑ n ∈ shellStarts α N, M n ≤
      shellConst α * N / (K : ℝ) ^ (1 / 8 : ℝ) + ((r + 2 * K + 1) / α + 1) := by
  have hα0 : 0 < α := by linarith
  have hN0 : 0 < N := by rw [hN]; positivity
  have hsplit := sum_filter_add_sum_filter_not (shellStarts α N)
    (fun n : ℕ => N + r + 2 * K + 1 ≤ α * n) M
  have h1 : ∑ n ∈ safeStarts α N r K, M n ≤ shellConst α * N / (K : ℝ) ^ (1 / 8 : ℝ) := by
    rw [sum_congr rfl hM]
    exact shell_block_mean_le hN hα hK hw hKw hD hDK a b hab
  have h2 : ∑ n ∈ (shellStarts α N).filter (fun n : ℕ => ¬ (N + r + 2 * K + 1 ≤ α * n)), M n ≤
      (r + 2 * K + 1) / α + 1 := by
    calc _ ≤ ∑ _n ∈ (shellStarts α N).filter (fun n : ℕ => ¬ (N + r + 2 * K + 1 ≤ α * n)), (1 : ℝ) :=
          sum_le_sum (fun n hn => hM1 n (mem_filter.mp hn).1 (fun h => (mem_filter.mp hn).2
            (mem_filter.mp h).2))
      _ = _ := by rw [sum_const, nsmul_eq_mul, mul_one]
      _ ≤ _ := card_unsafe_le hα0 hN0 r K
  have e : safeStarts α N r K = (shellStarts α N).filter (fun n : ℕ => N + r + 2 * K + 1 ≤ α * n) :=
    rfl
  rw [← hsplit]
  rw [e] at h1
  linarith

/-! ## Part B · Borel–Cantelli: one probability-one event for all tests -/

section BorelCantelli

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω}

/-- **Borel–Cantelli in real form.** If the bad events `E r` have probabilities bounded by a
summable sequence, then almost surely only finitely many of them occur. -/
theorem ae_eventually_notMem_of_summable [IsFiniteMeasure μ] {E : ℕ → Set Ω} {p : ℕ → ℝ}
    (hE : ∀ r, μ.real (E r) ≤ p r) (hp : Summable p) :
    ∀ᵐ ω ∂μ, ∀ᶠ r in atTop, ω ∉ E r := by
  apply ae_eventually_notMem
  have hp0 : ∀ r, 0 ≤ p r := fun r => measureReal_nonneg.trans (hE r)
  have h1 : ∀ r, μ (E r) ≤ ENNReal.ofReal (p r) := by
    intro r
    rw [← ofReal_measureReal (measure_ne_top μ (E r))]
    exact ENNReal.ofReal_le_ofReal (hE r)
  refine ne_top_of_le_ne_top ?_ (tsum_le_tsum h1)
  rw [← ENNReal.ofReal_tsum_of_nonneg hp0 hp]
  exact ENNReal.ofReal_ne_top

/-- **One common event for a countable family of tests.** Over a countable index (bases,
nonzero frequencies, rational tolerances, test parameters) the almost-sure statements of
`ae_eventually_notMem_of_summable` hold simultaneously. -/
theorem ae_forall_eventually_notMem [IsFiniteMeasure μ] {ι : Type*} [Countable ι]
    {E : ι → ℕ → Set Ω} {p : ι → ℕ → ℝ} (hE : ∀ i r, μ.real (E i r) ≤ p i r)
    (hp : ∀ i, Summable (p i)) : ∀ᵐ ω ∂μ, ∀ i, ∀ᶠ r in atTop, ω ∉ E i r :=
  ae_all_iff.mpr fun i => ae_eventually_notMem_of_summable (hE i) (hp i)

end BorelCantelli

/-! ## Part B′ · Summability of the shell failure bounds under the schedule (S) -/

/-- The schedule (S) of `LS-28` §2: block lengths `K_r ≥ 1`, block widths `w_r ≤ K_r` and net
log-sizes `H_r ≥ 0` with `K_r ≤ r/4` eventually and `K_r (H_r + log N + 1)/N → 0`, where
`N = 3^r`. The divergence `K_r → ∞` is not needed for summability. -/
structure Schedule where
  K : ℕ → ℕ
  Hr : ℕ → ℝ
  w : ℕ → ℕ
  K_pos : ∀ r, 0 < K r
  w_le : ∀ r, w r ≤ K r
  Hr_nonneg : ∀ r, 0 ≤ Hr r
  K_le : ∀ᶠ r : ℕ in atTop, 4 * K r ≤ r
  entropy : Tendsto
    (fun r : ℕ => (K r : ℝ) * (Hr r + Real.log ((3 : ℝ) ^ r) + 1) / (3 : ℝ) ^ r) atTop (𝓝 0)

/-- The shell failure bound (5.2) of `LS-29` §5 at shell `r`, tolerance `ε` and coefficient
bound `H`, with `N = 3^r`: `4 (4N + 1) exp(H_r + w ln(2H+1) - ε² N/(1024 K))`. -/
noncomputable def shellFailureBound (s : Schedule) (H : ℕ) (ε : ℝ) (r : ℕ) : ℝ :=
  4 * (4 * (3 : ℝ) ^ r + 1) *
    Real.exp (s.Hr r + s.w r * Real.log (2 * H + 1) - ε ^ 2 * (3 : ℝ) ^ r / (1024 * s.K r))

/-- **Summability under (S).** For every `ε > 0` and every `H`, the shell failure bounds are
summable, hence Borel–Cantelli applies. -/
theorem summable_shellFailureBound (s : Schedule) (H : ℕ) {ε : ℝ} (hε : 0 < ε) :
    Summable (shellFailureBound s H ε) := by
  set c0 : ℝ := Real.log (2 * H + 1) with hc0
  have hH0 : (0 : ℝ) ≤ H := Nat.cast_nonneg H
  have hc0nn : 0 ≤ c0 := Real.log_nonneg (by linarith)
  set δ : ℝ := ε ^ 2 / (2048 * (19 + c0 / 4)) with hδ
  have hδpos : 0 < δ := by positivity
  have hδe : δ * (2048 * (19 + c0 / 4)) = ε ^ 2 := by
    rw [hδ]; field_simp
  have hE1 := s.entropy.eventually (gt_mem_nhds hδpos)
  have hE3 := (tendsto_pow_const_div_const_pow_of_one_lt 2 (by norm_num : (1 : ℝ) < 3)).eventually
    (gt_mem_nhds (by positivity : 0 < ε ^ 2 / 512))
  have hlog3 : (1 : ℝ) ≤ Real.log 3 := by
    rw [Real.le_log_iff_exp_le (by norm_num)]
    exact Real.exp_one_lt_three.le
  have hsum : Summable (fun r : ℕ => Real.exp (-1) ^ r) :=
    summable_geometric_of_lt_one (by positivity) (by
      rw [← Real.exp_zero]; exact Real.exp_lt_exp.mpr (by norm_num))
  refine Summable.of_norm_bounded_eventually_nat hsum ?_
  filter_upwards [hE1, s.K_le, hE3] with r h1 h2 h3
  set N : ℝ := (3 : ℝ) ^ r with hN
  have hN0 : 0 < N := by positivity
  have hN1 : 1 ≤ N := one_le_pow₀ (by norm_num)
  have hK0 : (0 : ℝ) < s.K r := by exact_mod_cast s.K_pos r
  have hKr : 4 * (s.K r : ℝ) ≤ r := by exact_mod_cast h2
  have hw : (s.w r : ℝ) ≤ s.K r := by exact_mod_cast s.w_le r
  set K : ℝ := (s.K r : ℝ) with hK
  have hnn := s.Hr_nonneg r
  have hlogN : (r : ℝ) ≤ Real.log N := by
    rw [hN, Real.log_pow]; nlinarith [Nat.cast_nonneg (α := ℝ) r]
  have hA : K * (s.Hr r + Real.log N + 1) < δ * N := by
    rw [div_lt_iff₀ hN0] at h1; exact h1
  have hlogN0 : 0 ≤ Real.log N := Real.log_nonneg hN1
  have hKlog : K * (Real.log N + 1) ≤ δ * N := by
    nlinarith [mul_le_mul_of_nonneg_left hnn hK0.le]
  have hK1 : K ≤ δ * N := by nlinarith
  have hK2 : K * K ≤ δ * N / 4 := by
    have h4 : K * K ≤ K * (r / 4) := by gcongr; linarith
    have h5 : K * (r / 4) ≤ K * (Real.log N / 4) := by gcongr
    nlinarith
  have hL : K * (19 + Real.log N + s.Hr r + s.w r * c0) ≤ ε ^ 2 * N / 2048 := by
    have h6 : K * ((s.w r : ℝ) * c0) ≤ c0 * (K * K) := by
      calc K * ((s.w r : ℝ) * c0) ≤ K * (K * c0) := by gcongr
        _ = c0 * (K * K) := by ring
    have h7 : c0 * (K * K) ≤ c0 * (δ * N / 4) := mul_le_mul_of_nonneg_left hK2 hc0nn
    have h8 : δ * N * (19 + c0 / 4) = ε ^ 2 * N / 2048 := by
      rw [← hδe]; ring
    nlinarith
  have hY1 : 19 + Real.log N + s.Hr r + s.w r * c0 ≤ ε ^ 2 * N / (2048 * K) := by
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  have hY2 : (r : ℝ) ≤ ε ^ 2 * N / (2048 * K) := by
    rw [le_div_iff₀ (by positivity)]
    rw [div_lt_iff₀ hN0] at h3
    nlinarith [Nat.cast_nonneg (α := ℝ) r]
  have hY : ε ^ 2 * N / (1024 * K) = 2 * (ε ^ 2 * N / (2048 * K)) := by
    field_simp; ring
  have hpos : 0 ≤ shellFailureBound s H ε r := by unfold shellFailureBound; positivity
  rw [Real.norm_of_nonneg hpos]
  have hc : 4 * (4 * N + 1) ≤ Real.exp 19 * N := by
    have := Real.add_one_le_exp (19 : ℝ)
    nlinarith
  have e1 : Real.exp (-1) ^ r = Real.exp (-(r : ℝ)) := by
    rw [← Real.exp_nat_mul]; ring_nf
  rw [e1]
  unfold shellFailureBound
  calc 4 * (4 * N + 1) * Real.exp (s.Hr r + s.w r * c0 - ε ^ 2 * N / (1024 * K))
      ≤ (Real.exp 19 * N) * Real.exp (s.Hr r + s.w r * c0 - ε ^ 2 * N / (1024 * K)) := by
        gcongr
    _ = Real.exp (19 + Real.log N + (s.Hr r + s.w r * c0 - ε ^ 2 * N / (1024 * K))) := by
        rw [Real.exp_add, Real.exp_add, Real.exp_log hN0]
    _ ≤ Real.exp (-(r : ℝ)) := by
        rw [Real.exp_le_exp, hY]
        linarith

/-! ## Part B″ · Concentration to a common probability-one event -/

section CommonEvent

open NormalityChecker.Phase82ExposureMartingale

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω]
  {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- **From the Azuma shell bound to one probability-one event.** For a countable family `i`
of tests (a base and a frequency, say), each with its own schedule (S), cuts `l, u`, finite
index types `Λ i r` of net points and restrictions, and observations `Z`, assume the
structural hypotheses of `shell_failure_bound_paper` for every `i` and `r`. Then, on a single
event of probability one, simultaneously for all `i` and all `ε > 0`, for all large `r`,
every net point `j` and every prefix `t ≤ 4N+1` of the shell, the centred sum has modulus
`< ε N` with `N = 3^r`. -/
theorem ae_eventually_shell_centered_small {ι : Type*} [Countable ι] (𝒢 : Filtration ℕ mΩ)
    (Λ : ι → ℕ → Type) [∀ i r, Fintype (Λ i r)]
    (Z : ∀ i r, Λ i r → ℕ → Ω → ℂ) (l u : ι → ℕ → ℕ → ℕ) (sch : ι → Schedule)
    (H : ι → ℕ) (c netSize : ι → ℕ → ℕ)
    (hl : ∀ i r, Monotone (l i r))
    (hnest : ∀ i r n, u i r n ≤ l i r (n + 8 * (sch i).K r))
    (hZm : ∀ i r j n, StronglyMeasurable[𝒢 (u i r n)] (Z i r j n))
    (hZb : ∀ i r j n ω, ‖Z i r j n ω‖ ≤ 1)
    (hc : ∀ i r, 4 * 3 ^ r + 1 ≤ 8 * (sch i).K r * c i r)
    (hcN : ∀ i r, (c i r : ℝ) * (sch i).K r ≤ ((3 ^ r : ℕ) : ℝ))
    (hΛ : ∀ i r, Fintype.card (Λ i r) ≤ netSize i r * (2 * H i + 1) ^ (sch i).w r)
    (hnet : ∀ i r, (netSize i r : ℝ) ≤ Real.exp ((sch i).Hr r)) :
    ∀ᵐ ω ∂μ, ∀ i, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop, ∀ j : Λ i r, ∀ t ≤ 4 * 3 ^ r + 1,
      ‖∑ n ∈ range t, centered μ 𝒢 (l i r) (Z i r j) n ω‖ < ε * (3 : ℝ) ^ r := by
  classical
  let E : ι × ℕ → ℕ → Set Ω := fun q r =>
    {ω | ∃ j : Λ q.1 r, ∃ t ≤ 4 * 3 ^ r + 1, (1 / ((q.2 : ℝ) + 1)) * ((3 ^ r : ℕ) : ℝ) ≤
      ‖∑ n ∈ range t, centered μ 𝒢 (l q.1 r) (Z q.1 r j) n ω‖}
  have hb : ∀ q r, μ.real (E q r) ≤
      shellFailureBound (sch q.1) (H q.1) (1 / ((q.2 : ℝ) + 1)) r := by
    intro q r
    have hk : (0 : ℝ) < 1 / ((q.2 : ℝ) + 1) := by positivity
    have h := shell_failure_bound_paper (μ := μ) 𝒢 (Z q.1 r) (l q.1 r) (u q.1 r)
      ((sch q.1).K r) (3 ^ r) (c q.1 r) (netSize q.1 r) ((sch q.1).w r) (H q.1)
      ((sch q.1).Hr r) ((sch q.1).K_pos r) (hl q.1 r) (hnest q.1 r) (hZm q.1 r) (hZb q.1 r)
      (hc q.1 r) (hcN q.1 r) (hΛ q.1 r) (hnet q.1 r) hk
    refine h.trans_eq ?_
    unfold shellFailureBound
    push_cast
    rfl
  have hsum : ∀ q : ι × ℕ,
      Summable (shellFailureBound (sch q.1) (H q.1) (1 / ((q.2 : ℝ) + 1))) :=
    fun q => summable_shellFailureBound _ _ (by positivity)
  have hae := ae_forall_eventually_notMem (μ := μ) hb hsum
  filter_upwards [hae] with ω hω i ε hε
  obtain ⟨k, hk⟩ := exists_nat_one_div_lt hε
  filter_upwards [hω (i, k)] with r hr j t ht
  by_contra hcon
  apply hr
  refine ⟨j, t, ht, ?_⟩
  have hcast : ((3 ^ r : ℕ) : ℝ) = (3 : ℝ) ^ r := by push_cast; rfl
  rw [hcast]
  exact (mul_le_mul_of_nonneg_right hk.le (by positivity)).trans (not_lt.mp hcon)

end CommonEvent

/-! ## Part C · From shell prefixes to all prefixes -/

/-- The first start `⌈3^r/α⌉` of the shell `3^r ≤ α n < 3^{r+1}`. -/
noncomputable def shellCut (α : ℝ) (r : ℕ) : ℕ := ⌈(3 : ℝ) ^ r / α⌉₊

theorem shellStarts_eq (α : ℝ) (r : ℕ) :
    shellStarts α ((3 : ℝ) ^ r) = Ico (shellCut α r) (shellCut α (r + 1)) := by
  have h : 3 * (3 : ℝ) ^ r = 3 ^ (r + 1) := by ring
  simp only [shellStarts, shellCut, h]

/-- The shell `r` has at most `4 · 3^r + 1` starts (`α ≥ 1/2`). -/
theorem shellCut_succ_sub_le {α : ℝ} (hα : 1 / 2 ≤ α) (r : ℕ) :
    shellCut α (r + 1) - shellCut α r ≤ 4 * 3 ^ r + 1 := by
  have h := card_shellStarts_le hα (one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 3) : (1 : ℝ) ≤ 3 ^ r)
  rw [shellStarts_eq, Nat.card_Ico] at h
  exact_mod_cast h

/-- **Shell prefixes to all prefixes.** Suppose that for every `ε > 0` there is `r₀` such that
for every shell `r ≥ r₀` and every prefix of that shell, the partial sum of `Z` over the
prefix has modulus at most `ε 3^r`. Then the ordinary averages `M⁻¹ ∑_{n<M} Z n` tend to `0`.
The proof telescopes the complete shells (a geometric sum `∑_{r<R} 3^r ≤ 3^R / 2`), treats the
top shell as an incomplete prefix and uses `3^R ≤ α M` for the shell containing `M`. -/
theorem tendsto_prefix_avg_of_shell_prefix_small {α : ℝ} (hα : 0 < α) (Z : ℕ → ℂ)
    (h : ∀ ε : ℝ, 0 < ε → ∃ r0 : ℕ, ∀ r ≥ r0, ∀ t ≤ shellCut α (r + 1) - shellCut α r,
      ‖∑ n ∈ range t, Z (shellCut α r + n)‖ ≤ ε * (3 : ℝ) ^ r) :
    Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ range M, Z n) atTop (𝓝 0) := by
  have hc_mono : Monotone (shellCut α) := fun r s hrs =>
    Nat.ceil_mono (div_le_div_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hrs) hα.le)
  have hcut_ge : ∀ r, (3 : ℝ) ^ r ≤ α * shellCut α r := fun r => by
    have h1 := Nat.le_ceil ((3 : ℝ) ^ r / α)
    rw [div_le_iff₀ hα] at h1
    unfold shellCut
    linarith
  have hsplit : ∀ a M, a ≤ M →
      ∑ n ∈ range M, Z n = ∑ n ∈ range a, Z n + ∑ n ∈ range (M - a), Z (a + n) := by
    intro a M haM
    rw [← Finset.sum_range_add Z, Nat.add_sub_cancel' haM]
  rw [Metric.tendsto_atTop]
  intro δ hδ
  obtain ⟨r0, hr0⟩ := h (δ / (3 * α)) (by positivity)
  set ε : ℝ := δ / (3 * α) with hε
  have hε0 : 0 < ε := by positivity
  set A : ℝ := ‖∑ n ∈ range (shellCut α r0), Z n‖ with hA
  have hA0 : 0 ≤ A := norm_nonneg _
  have hinv : ∀ R, r0 ≤ R →
      ‖∑ n ∈ range (shellCut α R), Z n‖ ≤ A + ε * ((3 : ℝ) ^ R - 3 ^ r0) / 2 := by
    intro R hR
    induction R, hR using Nat.le_induction with
    | base => simpa using hA.le
    | succ R hR ih =>
      rw [hsplit (shellCut α R) _ (hc_mono (Nat.le_succ R))]
      calc _ ≤ ‖∑ n ∈ range (shellCut α R), Z n‖ +
            ‖∑ n ∈ range (shellCut α (R + 1) - shellCut α R), Z (shellCut α R + n)‖ :=
            norm_add_le _ _
        _ ≤ (A + ε * ((3 : ℝ) ^ R - 3 ^ r0) / 2) + ε * (3 : ℝ) ^ R :=
            add_le_add ih (hr0 R hR _ le_rfl)
        _ = A + ε * ((3 : ℝ) ^ (R + 1) - 3 ^ r0) / 2 := by ring
  have hexists : ∀ M, shellCut α r0 ≤ M →
      ∃ R, r0 ≤ R ∧ shellCut α R ≤ M ∧ M < shellCut α (R + 1) := by
    intro M hM
    have hex : ∃ R, M < shellCut α (R + 1) := by
      obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (α * ((M : ℝ) + 1)) (by norm_num : (1 : ℝ) < 3)
      refine ⟨n, ?_⟩
      have h3 : (3 : ℝ) ^ n ≤ 3 ^ (n + 1) := pow_le_pow_right₀ (by norm_num) (Nat.le_succ n)
      have h4 := hcut_ge (n + 1)
      have h5 : α * ((M : ℝ) + 1) < α * shellCut α (n + 1) := by linarith
      have h6 := lt_of_mul_lt_mul_left h5 hα.le
      exact_mod_cast (by linarith : (M : ℝ) < shellCut α (n + 1))
    refine ⟨Nat.find hex, ?_, ?_, Nat.find_spec hex⟩
    · by_contra hlt
      have hlt' : Nat.find hex + 1 ≤ r0 := by omega
      have := hc_mono hlt'
      have := Nat.find_spec hex
      omega
    · rcases hf : Nat.find hex with _ | R'
      · have := hc_mono (Nat.zero_le r0)
        omega
      · have := Nat.find_min hex (show R' < Nat.find hex by omega)
        omega
  have hbound : ∀ M, shellCut α r0 ≤ M →
      ‖∑ n ∈ range M, Z n‖ ≤ A + 3 / 2 * ε * (α * M) := by
    intro M hM
    obtain ⟨R, hR, hRM, hMR⟩ := hexists M hM
    rw [hsplit (shellCut α R) M hRM]
    have hp := hr0 R hR (M - shellCut α R) (by omega)
    have hi := hinv R hR
    have h3 : (3 : ℝ) ^ R ≤ α * M :=
      (hcut_ge R).trans (mul_le_mul_of_nonneg_left (by exact_mod_cast hRM) hα.le)
    have h30 : (0 : ℝ) < 3 ^ r0 := by positivity
    calc _ ≤ ‖∑ n ∈ range (shellCut α R), Z n‖ +
          ‖∑ n ∈ range (M - shellCut α R), Z (shellCut α R + n)‖ := norm_add_le _ _
      _ ≤ (A + ε * ((3 : ℝ) ^ R - 3 ^ r0) / 2) + ε * (3 : ℝ) ^ R := add_le_add hi hp
      _ ≤ A + 3 / 2 * ε * (α * M) := by nlinarith [mul_pos hε0 h30, mul_le_mul_of_nonneg_left h3 hε0.le]
  refine ⟨max (shellCut α r0) (⌈2 * A / δ⌉₊ + 1), fun M hM => ?_⟩
  have hM1 : shellCut α r0 ≤ M := (le_max_left _ _).trans hM
  have hM2 : 2 * A / δ < (M : ℝ) := by
    have h1 : ⌈2 * A / δ⌉₊ + 1 ≤ M := (le_max_right _ _).trans hM
    have h2 := Nat.le_ceil (2 * A / δ)
    have h3 : ((⌈2 * A / δ⌉₊ : ℕ) : ℝ) + 1 ≤ M := by exact_mod_cast h1
    linarith
  have hMpos : (0 : ℝ) < M := lt_of_le_of_lt (div_nonneg (by linarith) hδ.le) hM2
  rw [dist_zero_right, norm_mul, norm_inv, Complex.norm_natCast]
  have hb := hbound M hM1
  have e : (M : ℝ)⁻¹ * (A + 3 / 2 * ε * (α * M)) = A / M + 3 / 2 * ε * α := by
    field_simp
  have e2 : 3 / 2 * ε * α = δ / 2 := by
    rw [hε]; field_simp
  have hAM : A / M < δ / 2 := by
    rw [div_lt_iff₀ hMpos]
    rw [div_lt_iff₀ hδ] at hM2
    linarith
  calc (M : ℝ)⁻¹ * ‖∑ n ∈ range M, Z n‖ ≤ (M : ℝ)⁻¹ * (A + 3 / 2 * ε * (α * M)) := by gcongr
    _ = A / M + δ / 2 := by rw [e, e2]
    _ < δ := by linarith

/-- **Common event for the prefix averages.** If, almost surely and simultaneously for a
family `i` of tests, the shell prefix sums are eventually below `ε 3^r` for every `ε > 0`,
then almost surely all prefix averages of all tests tend to zero. -/
theorem ae_tendsto_prefix_avg {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω}
    {ι : Type*} (α : ι → ℝ) (hα : ∀ i, 0 < α i) (W : ι → ℕ → Ω → ℂ)
    (h : ∀ᵐ ω ∂μ, ∀ i, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop,
      ∀ t ≤ shellCut (α i) (r + 1) - shellCut (α i) r,
        ‖∑ n ∈ range t, W i (shellCut (α i) r + n) ω‖ ≤ ε * (3 : ℝ) ^ r) :
    ∀ᵐ ω ∂μ, ∀ i, Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ range M, W i n ω) atTop (𝓝 0) := by
  filter_upwards [h] with ω hω i
  refine tendsto_prefix_avg_of_shell_prefix_small (hα i) (fun n => W i n ω) fun ε hε => ?_
  obtain ⟨r0, hr0⟩ := eventually_atTop.mp (hω i ε hε)
  exact ⟨r0, hr0⟩

section Assembly

open NormalityChecker.Phase82ExposureMartingale

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω]
  {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- **From concentration to every prefix average, on one probability-one event.**
Take the structural hypotheses of `ae_eventually_shell_centered_small`, a distinguished net
index `j0 i r` whose observations read the global sequence `W i` on the actual starts of
shell `r` (`hW`), and the *conditional-mean control* on those actual starts: almost surely,
for every test `i` and every `ε > 0`, eventually
`∑_{n < shellCut (α i) (r+1) - shellCut (α i) r} ‖E[Z_n | 𝒢_{l n}]‖ ≤ ε 3^r`.
(On paper this is `|A_n| ≤ |M_n(-1)|` together with the shell rate `shell_total_le`; it is
**not** proved here.)
Then, on a single event of probability one, for every test `i` the averages
`M⁻¹ ∑_{n<M} W i n` tend to zero. -/
theorem ae_tendsto_prefix_avg_of_azuma {ι : Type*} [Countable ι] (𝒢 : Filtration ℕ mΩ)
    (Λ : ι → ℕ → Type) [∀ i r, Fintype (Λ i r)]
    (Z : ∀ i r, Λ i r → ℕ → Ω → ℂ) (l u : ι → ℕ → ℕ → ℕ) (sch : ι → Schedule)
    (H : ι → ℕ) (c netSize : ι → ℕ → ℕ)
    (hl : ∀ i r, Monotone (l i r))
    (hnest : ∀ i r n, u i r n ≤ l i r (n + 8 * (sch i).K r))
    (hZm : ∀ i r j n, StronglyMeasurable[𝒢 (u i r n)] (Z i r j n))
    (hZb : ∀ i r j n ω, ‖Z i r j n ω‖ ≤ 1)
    (hc : ∀ i r, 4 * 3 ^ r + 1 ≤ 8 * (sch i).K r * c i r)
    (hcN : ∀ i r, (c i r : ℝ) * (sch i).K r ≤ ((3 ^ r : ℕ) : ℝ))
    (hΛ : ∀ i r, Fintype.card (Λ i r) ≤ netSize i r * (2 * H i + 1) ^ (sch i).w r)
    (hnet : ∀ i r, (netSize i r : ℝ) ≤ Real.exp ((sch i).Hr r))
    (α : ι → ℝ) (hα : ∀ i, 1 / 2 ≤ α i) (j0 : ∀ i r, Λ i r) (W : ι → ℕ → Ω → ℂ)
    (hW : ∀ i r n ω, n < shellCut (α i) (r + 1) - shellCut (α i) r →
      Z i r (j0 i r) n ω = W i (shellCut (α i) r + n) ω)
    (hmean : ∀ᵐ ω ∂μ, ∀ i, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop,
      ∑ n ∈ range (shellCut (α i) (r + 1) - shellCut (α i) r),
        ‖(μ[Z i r (j0 i r) n | 𝒢 (l i r n)]) ω‖ ≤ ε * (3 : ℝ) ^ r) :
    ∀ᵐ ω ∂μ, ∀ i,
      Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ range M, W i n ω) atTop (𝓝 0) := by
  have h1 := ae_eventually_shell_centered_small (μ := μ) 𝒢 Λ Z l u sch H c netSize hl hnest hZm
    hZb hc hcN hΛ hnet
  refine ae_tendsto_prefix_avg α (fun i => by linarith [hα i]) W ?_
  filter_upwards [h1, hmean] with ω hc1 hm i ε hε
  filter_upwards [hc1 i (ε / 2) (by positivity), hm i (ε / 2) (by positivity)] with r hr1 hr2 t ht
  have ht' : t ≤ 4 * 3 ^ r + 1 := ht.trans (shellCut_succ_sub_le (hα i) r)
  have hsplit : ∑ n ∈ range t, W i (shellCut (α i) r + n) ω =
      ∑ n ∈ range t, centered μ 𝒢 (l i r) (Z i r (j0 i r)) n ω +
        ∑ n ∈ range t, (μ[Z i r (j0 i r) n | 𝒢 (l i r n)]) ω := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun n hn => ?_
    have hn' : n < shellCut (α i) (r + 1) - shellCut (α i) r :=
      lt_of_lt_of_le (mem_range.mp hn) ht
    rw [← hW i r n ω hn']
    unfold centered
    ring
  have hmean_t : ‖∑ n ∈ range t, (μ[Z i r (j0 i r) n | 𝒢 (l i r n)]) ω‖ ≤
      ∑ n ∈ range (shellCut (α i) (r + 1) - shellCut (α i) r),
        ‖(μ[Z i r (j0 i r) n | 𝒢 (l i r n)]) ω‖ :=
    (norm_sum_le _ _).trans
      (sum_le_sum_of_subset_of_nonneg (range_mono ht) (fun _ _ _ => norm_nonneg _))
  rw [hsplit]
  calc _ ≤ ‖∑ n ∈ range t, centered μ 𝒢 (l i r) (Z i r (j0 i r)) n ω‖ +
        ‖∑ n ∈ range t, (μ[Z i r (j0 i r) n | 𝒢 (l i r n)]) ω‖ := norm_add_le _ _
    _ ≤ ε / 2 * (3 : ℝ) ^ r + ε / 2 * (3 : ℝ) ^ r :=
        add_le_add (hr1 (j0 i r) t ht').le (hmean_t.trans hr2)
    _ = ε * (3 : ℝ) ^ r := by ring

end Assembly

/-! ## Part D · The exclusion and rate terms are `o(N)` -/

/-- **The shell rate and the exclusion count are `o(N)`.** If `K_r → ∞` and `K_r ≤ r/4`
eventually, then `(shellConst α · N / K_r^{1/8} + (r + 2K_r + 1)/α + 1) / N → 0` for `N = 3^r`. -/
theorem shell_rate_div_tendsto {α : ℝ} (hα : 0 < α) {K : ℕ → ℕ}
    (hK : Tendsto K atTop atTop) (hKr : ∀ᶠ r : ℕ in atTop, 4 * K r ≤ r) :
    Tendsto (fun r : ℕ => (shellConst α * (3 : ℝ) ^ r / (K r : ℝ) ^ (1 / 8 : ℝ) +
      (((r : ℝ) + 2 * K r + 1) / α + 1)) / (3 : ℝ) ^ r) atTop (𝓝 0) := by
  have h1 : Tendsto (fun r : ℕ => shellConst α * ((K r : ℝ) ^ (1 / 8 : ℝ))⁻¹) atTop (𝓝 0) := by
    have h := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 8)).comp
      (tendsto_natCast_atTop_atTop.comp hK)
    simpa using (h.inv_tendsto_atTop).const_mul (shellConst α)
  have h2 : Tendsto (fun r : ℕ => (r : ℝ) ^ 1 / (3 : ℝ) ^ r) atTop (𝓝 0) :=
    tendsto_pow_const_div_const_pow_of_one_lt 1 (by norm_num)
  have h3 : Tendsto (fun r : ℕ => (r : ℝ) ^ 0 / (3 : ℝ) ^ r) atTop (𝓝 0) :=
    tendsto_pow_const_div_const_pow_of_one_lt 0 (by norm_num)
  have hup : Tendsto (fun r : ℕ => shellConst α * ((K r : ℝ) ^ (1 / 8 : ℝ))⁻¹ +
      (2 / α * ((r : ℝ) ^ 1 / (3 : ℝ) ^ r) + (1 / α + 1) * ((r : ℝ) ^ 0 / (3 : ℝ) ^ r)))
      atTop (𝓝 0) := by
    simpa using h1.add ((h2.const_mul (2 / α)).add (h3.const_mul (1 / α + 1)))
  refine squeeze_zero' ?_ ?_ hup
  · have hsc : 0 ≤ shellConst α := by unfold shellConst; positivity
    exact Eventually.of_forall fun r =>
      div_nonneg (add_nonneg (div_nonneg (mul_nonneg hsc (by positivity)) (by positivity))
        (by positivity)) (by positivity)
  · filter_upwards [hKr] with r hr
    have hN0 : (0 : ℝ) < 3 ^ r := by positivity
    have hr' : 2 * (K r : ℝ) ≤ r := by
      have : 2 * K r ≤ r := by omega
      exact_mod_cast this
    rw [← sub_nonneg]
    have e : shellConst α * ((K r : ℝ) ^ (1 / 8 : ℝ))⁻¹ +
        (2 / α * ((r : ℝ) ^ 1 / (3 : ℝ) ^ r) + (1 / α + 1) * ((r : ℝ) ^ 0 / (3 : ℝ) ^ r)) -
        (shellConst α * (3 : ℝ) ^ r / (K r : ℝ) ^ (1 / 8 : ℝ) +
          (((r : ℝ) + 2 * K r + 1) / α + 1)) / (3 : ℝ) ^ r =
        ((2 * r + 1) / α + 1 - (((r : ℝ) + 2 * K r + 1) / α + 1)) / (3 : ℝ) ^ r := by
      field_simp
      ring
    rw [e]
    apply div_nonneg _ hN0.le
    have : (r : ℝ) + 2 * K r + 1 ≤ 2 * r + 1 := by linarith
    have := div_le_div_of_nonneg_right this hα.le
    linarith

/-- **Shell totals are eventually `o(N)`.** Along a schedule with `K_r → ∞` and eventually
`K_r ≤ r/4`, `1 ≤ K_r ≤ 5 w_r`, and `|D| 9^{K_r} ≤ √(3^r)` (compatible with positive
`Schedule.K_pos` and arbitrary nonzero `D` when `4 K_r` stays strictly below `r`), any
observations that eventually equal the block means on safe starts and are at most one
elsewhere have shell totals `≤ ε 3^r` for every `ε > 0` and all large `r`. -/
theorem shell_total_eventually_small {α : ℝ} (hα : 1 / 2 ≤ α) {K w : ℕ → ℕ}
    (hK : Tendsto K atTop atTop) (hKr : ∀ᶠ r : ℕ in atTop, 4 * K r ≤ r)
    (hw : ∀ᶠ r : ℕ in atTop, 0 < w r) (hKw : ∀ᶠ r : ℕ in atTop, K r ≤ 5 * w r)
    {D : ℤ} (hD : D ≠ 0)
    (hDK : ∀ᶠ r : ℕ in atTop, |(D : ℝ)| * 9 ^ K r ≤ √((3 : ℝ) ^ r)) (a b : ℕ → ℕ → ℕ)
    (hab : ∀ᶠ r : ℕ in atTop,
      ∀ n ∈ safeStarts α ((3 : ℝ) ^ r) r (K r), b r n = a r n + w r ∧ b r n ≤ K r)
    (M : ℕ → ℕ → ℝ)
    (hM : ∀ᶠ r : ℕ in atTop,
      ∀ n ∈ safeStarts α ((3 : ℝ) ^ r) r (K r), M r n = blockMean r α D (w r) (a r) (b r) n)
    (hM1 : ∀ᶠ r : ℕ in atTop,
      ∀ n ∈ shellStarts α ((3 : ℝ) ^ r),
        n ∉ safeStarts α ((3 : ℝ) ^ r) r (K r) → M r n ≤ 1)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ shellStarts α ((3 : ℝ) ^ r), M r n ≤ ε * (3 : ℝ) ^ r := by
  have hα0 : 0 < α := by linarith
  have ht := (shell_rate_div_tendsto hα0 hK hKr).eventually (gt_mem_nhds hε)
  filter_upwards [ht, hK.eventually_ge_atTop 1, hw, hKw, hDK, hab, hM, hM1] with
    r h1 h2 hwr hKwr hDKr habr hMr hM1r
  have h := shell_total_le (r := r) (K := K r) (w := w r) rfl hα h2 hwr hKwr hD hDKr
    (a r) (b r) habr (M r) hMr hM1r
  have hN : (0 : ℝ) < 3 ^ r := by positivity
  rw [div_lt_iff₀ hN] at h1
  linarith

end NormalityChecker.Phase83ShellAssembly
