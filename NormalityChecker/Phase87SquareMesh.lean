module

public import NormalityChecker.Phase86DetNormal

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Square
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

/- The Phase 83 shell proof needs only 1 ≤ |D|. We specialize its private
numerical estimates and assembly to real D with that explicit lower bound.
The moving-window and denominator estimates are used unchanged. -/
open Phase80SelectorWindow Phase82MovingWindow
open scoped Classical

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

private theorem inner_le {α N q : ℝ} {K : ℕ} {D : ℝ} (hα : 0 < α) (hN : 1 ≤ N) (hq1 : 1 ≤ q)
    (hq8 : q ^ 8 = K) (hD1 : 1 ≤ |D|) (hDK : |D| * 9 ^ K ≤ √N) :
    72 * (K : ℝ) * (9 + 2 / |6 * D|) / (q ^ 4)⁻¹ + 18 * (q ^ 4)⁻¹ * (K : ℝ) ^ 2 +
      (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * D| * (9 ^ K / 8))) +
        2 * (K : ℝ) ^ 2) ≤ q ^ 12 * (1700 + 450 * α) := by
  have hq0 : 0 < q := by linarith
  have hKq : (K : ℝ) = q ^ 8 := hq8.symm
  have habs : |6 * D| = 6 * |D| := by rw [abs_mul]; norm_num
  have hξ1 : 6 ≤ |6 * D| := by rw [habs]; linarith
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
  have t1 : 72 * (K : ℝ) * (9 + 2 / |6 * D|) / (q ^ 4)⁻¹ ≤ 720 * q ^ 12 := by
    rw [div_inv_eq_mul]
    have h2 : 2 / |6 * D| ≤ 1 := by
      rw [div_le_one (by linarith)]; linarith
    have h3 : (9 + 2 / |6 * D|) ≤ 10 := by linarith
    calc 72 * (K : ℝ) * (9 + 2 / |6 * D|) * q ^ 4
        ≤ 72 * (K : ℝ) * 10 * q ^ 4 := by gcongr
      _ = 720 * q ^ 12 := by rw [hKq]; ring
  have t2 : 18 * (q ^ 4)⁻¹ * (K : ℝ) ^ 2 = 18 * q ^ 12 := by
    rw [hKq]; field_simp
  have t3 : (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * D| * (9 ^ K / 8))) +
        2 * (K : ℝ) ^ 2) ≤ 434 * (α + 2) * q ^ 12 := by
    have hP : 36 * (4 * Real.pi * K * (|6 * D| * (9 ^ K / 8))) + 2 * (K : ℝ) ^ 2 ≤
        434 * K * √N := by
      have e : 36 * (4 * Real.pi * K * (|6 * D| * (9 ^ K / 8))) =
          108 * Real.pi * K * (|D| * 9 ^ K) := by rw [habs]; ring
      rw [e]
      have h1 : 108 * Real.pi * K * (|D| * 9 ^ K) ≤ 432 * K * √N := by
        have hpi := Real.pi_le_four
        have : 108 * Real.pi * K ≤ 432 * K := by nlinarith
        calc 108 * Real.pi * K * (|D| * 9 ^ K) ≤ 432 * K * (|D| * 9 ^ K) := by
              gcongr
          _ ≤ 432 * K * √N := by gcongr
      have h2 : 2 * (K : ℝ) ^ 2 ≤ 2 * K * √N := by nlinarith
      linarith
    calc (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * D| * (9 ^ K / 8))) +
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

theorem real_block_mean_le {r K w : ℕ} {N α : ℝ} (hN : N = (3 : ℝ) ^ r) (hα : 1 / 2 ≤ α)
    (hK : 1 ≤ K) (hw : 0 < w) (hKw : K ≤ 5 * w) {D : ℝ} (hD1 : 1 ≤ |D|)
    (hDK : |D| * 9 ^ K ≤ √N) (a b : ℕ → ℕ)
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
  have hξ : (6 : ℝ) * D ≠ 0 := mul_ne_zero (by norm_num) (by intro h; norm_num [h] at hD1)
  have hS3 : ∀ n ∈ S, α * n / N ∈ Set.Icc (1 : ℝ) 3 :=
    fun n hn => mem_shellStarts hα0 hN0 (hSshell n hn)
  have hab' : ∀ n ∈ S, a n ≤ b n := fun n hn => by rw [(hab n hn).1]; omega
  have hlin := moving_lacunary_le (ξ := 6 * D) hξ hε0 hε1 hα0 hN1 r S hS3 hJ0 a b hab'
    (fun n hn => (hab n hn).2)
  have hlin' : ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (6 * D * 9 ^ i * shellParameter r N (α * n))‖ ≤
      N * q ^ 7 * (20 + √(45 * (1700 + 450 * α) / α)) := by
    refine hlin.trans ?_
    have hA : (S.card : ℝ) * (2 * (((K + J - 1) / J : ℕ) : ℝ)) ≤ 5 * N * (4 * q ^ 7) :=
      mul_le_mul hScard (ceil_term_le hq1 hq8 hJq hJ0) (by positivity) (by positivity)
    have hB := sqrt_term_le (c := (S.card : ℝ)) (N := N) (α := α) (q := q) (J := J)
      (C := 1700 + 450 * α) hα0 hN1 hq1 hScard (by positivity)
      (by linarith)
      (inner := 72 * (K : ℝ) * (9 + 2 / |6 * D|) / (q ^ 4)⁻¹ +
        18 * (q ^ 4)⁻¹ * (K : ℝ) ^ 2 +
        (α + 2) / √N * (36 * (4 * Real.pi * K * (|6 * D| * (9 ^ K / 8))) +
          2 * (K : ℝ) ^ 2)) (by positivity) (inner_le hα0 hN1 hq1 hq8 hD1 hDK)
    nlinarith
  have hden : ∀ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (2 * D * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
        slotValue r (α * n) i)‖ ≤
      ‖∑ i ∈ Ico (a n) (b n), phase (6 * D * 9 ^ i * shellParameter r N (α * n))‖ +
        108 * Real.pi * |D| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) := by
    intro n hn
    have hx := hSsafe n hn
    have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg r
    have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
    exact denominator_sum_error hN (by linarith) (Ico (a n) (b n))
      (fun i hi => mem_range.mpr ((mem_Ico.mp hi).2.trans_le (hab n hn).2))
      (fun i => slotValue r (α * n) i)
      (fun i hi => safe_slot_ge (lt_of_lt_of_le (mem_Ico.mp hi).2 (hab n hn).2) hx)
      (fun i _ => rfl) D
  have hsN : 1 ≤ √N := Real.one_le_sqrt.mpr hN1
  have hK9 : (K : ℝ) ≤ 9 ^ K := by exact_mod_cast (Nat.lt_pow_self (by norm_num : 1 < 9)).le
  have hKs : (K : ℝ) ≤ √N := by
    have h9 : (0 : ℝ) ≤ 9 ^ K := by positivity
    nlinarith
  have hrs : (r : ℝ) ≤ √N := by rw [hN]; exact nat_le_sqrt_three_pow r
  have herr1 : 108 * Real.pi * |D| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) ≤ 270 := by
    have hsqN : √N * √N = N := Real.mul_self_sqrt hN0.le
    have hY : (r : ℝ) + 2 * K + 2 ≤ 5 * √N := by linarith
    have h1 : 108 * Real.pi * |D| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) =
        27 / 2 * Real.pi * (|D| * 9 ^ K) * (r + 2 * K + 2) / N := by
      field_simp
      ring
    rw [h1, div_le_iff₀ hN0]
    have hpi := Real.pi_le_four
    calc 27 / 2 * Real.pi * (|D| * 9 ^ K) * (r + 2 * K + 2)
        ≤ 27 / 2 * 4 * √N * (5 * √N) := by gcongr
      _ = 270 * N := by linear_combination 270 * hsqN
  have hsumle : ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (2 * D * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
        slotValue r (α * n) i)‖ ≤
      N * q ^ 7 * (20 + √(45 * (1700 + 450 * α) / α)) + 1350 * N := by
    calc _ ≤ ∑ n ∈ S, (‖∑ i ∈ Ico (a n) (b n),
          phase (6 * D * 9 ^ i * shellParameter r N (α * n))‖ +
          108 * Real.pi * |D| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8)) :=
          sum_le_sum hden
      _ = ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
          phase (6 * D * 9 ^ i * shellParameter r N (α * n))‖ +
          S.card * (108 * Real.pi * |D| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8)) := by
          rw [sum_add_distrib, sum_const, nsmul_eq_mul]
      _ ≤ _ := by
          refine add_le_add hlin' ?_
          calc (S.card : ℝ) * _ ≤ (5 * N) * 270 :=
                mul_le_mul hScard herr1 (by positivity) (by positivity)
            _ = 1350 * N := by ring
  have hmean : ∑ n ∈ S, blockMean r α D w a b n = (w : ℝ)⁻¹ * ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (2 * D * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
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
        phase (2 * D * (3 : ℝ) ^ (α * n - slotValue r (α * n) i) /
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
theorem real_total_le {r K w : ℕ} {N α : ℝ} (hN : N = (3 : ℝ) ^ r) (hα : 1 / 2 ≤ α)
    (hK : 1 ≤ K) (hw : 0 < w) (hKw : K ≤ 5 * w) {D : ℝ} (hD1 : 1 ≤ |D|)
    (hDK : |D| * 9 ^ K ≤ √N) (a b : ℕ → ℕ)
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
    exact real_block_mean_le hN hα hK hw hKw hD1 hDK a b hab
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

theorem real_total_eventually_small {α : ℝ} (hα : 1 / 2 ≤ α) {K w : ℕ → ℕ}
    (hK : Tendsto K atTop atTop) (hKr : ∀ᶠ r : ℕ in atTop, 4 * K r ≤ r)
    (hw : ∀ᶠ r : ℕ in atTop, 0 < w r) (hKw : ∀ᶠ r : ℕ in atTop, K r ≤ 5 * w r)
    {D : ℝ} (hD1 : 1 ≤ |D|)
    (hDK : ∀ᶠ r : ℕ in atTop, |D| * 9 ^ K r ≤ √((3 : ℝ) ^ r)) (a b : ℕ → ℕ → ℕ)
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
  have h := real_total_le (r := r) (K := K r) (w := w r) rfl hα h2 hwr hKwr hD1 hDKr
    (a r) (b r) habr (M r) hMr hM1r
  have hN : (0 : ℝ) < 3 ^ r := by positivity
  rw [div_lt_iff₀ hN] at h1
  linarith


variable (B : Mesh)

noncomputable def real_mass (D : ℝ) (r n : ℕ) : ℝ :=
  if n ∈ safeSet B r then blockMean r B.α D (width r) (lo B r) (hi B r) n else 1

theorem real_freq_cube (D : ℝ) : ∀ᶠ r : ℕ in atTop,
    |(D : ℝ)| * 9 ^ K r ≤ Real.sqrt ((3 : ℝ) ^ r) := by
  have ht : Tendsto (fun r : ℕ => (3 : ℝ) ^ K r) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 3)).comp K_tendsto
  filter_upwards [K_tendsto.eventually_ge_atTop 20, ht.eventually_ge_atTop |(D : ℝ)|] with r hr hd
  have h6 : 6 * K r ≤ r := by
    apply le_trans _ (large hr)
    nlinarith [Nat.mul_le_mul_right (K r ^ 2) hr]
  apply Real.le_sqrt_of_sq_le
  calc
    _ ≤ ((3 : ℝ) ^ K r * 9 ^ K r) ^ 2 := by gcongr
    _ = (3 : ℝ) ^ (6 * K r) := by
      rw [show (9 : ℝ) = 3 ^ 2 by norm_num, ← pow_mul, ← pow_add, ← pow_mul]
      congr 1
      ring
    _ ≤ (3 : ℝ) ^ r := pow_le_pow_right₀ (by norm_num) h6

theorem real_mesh_small (D : ℝ) (hD : 1 ≤ |D|) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, real_mass B D r n ≤ ε * (3 : ℝ) ^ r := by
  refine real_total_eventually_small B.ha (K := K) (w := width) K_tendsto
    (eventually_atTop.mpr ⟨12, fun _ hr => four_K_le hr⟩)
    (Eventually.of_forall wpos) (Eventually.of_forall fun r => by
      have := wpos r
      unfold width at *
      omega)
    hD (real_freq_cube D) (lo B) (hi B) ?_ (real_mass B D) ?_ ?_ hε
  · refine Eventually.of_forall fun r n hn => ?_
    obtain ⟨hl,hu⟩ := safe_geom B hn
    exact ⟨rfl, (geometry hl hu).2.2.1⟩
  · exact Eventually.of_forall fun r n hn => by simp [real_mass,safeSet,hn]
  · exact Eventually.of_forall fun r n _ hn => by simp [real_mass,safeSet,hn]

theorem real_slot_match (D : ℝ) {r n : ℕ} (hn : n ∈ safeSet B r)
    {t : ℕ} (ht : t < width r) :
    let m := slotValue r (B.α * n) (lo B r n + (width r - 1 - t))
    phase (2 * (D : ℝ) * (3 : ℝ) ^ (B.α * n - m) / m) =
      phase ((D : ℝ) * ((B.b : ℝ) ^ n * aval (place r (pivot r (B.tick n)) t))) := by
  obtain ⟨hl,hu⟩ := safe_geom B hn
  have he : slotValue r (B.α * n) (lo B r n + (width r - 1 - t)) =
      (place r (pivot r (B.tick n)) t : ℝ) := by
    have hrs : r ≤ B.tick n := by
      have : r < 3^r := Nat.lt_pow_self (by decide)
      unfold Bc at hl
      omega
    have hnat := (geometry hl hu).2.2.2 t ht
    have h : (Bc r (B.tick n) : ℝ) = (place r (pivot r (B.tick n)) t : ℝ) +
        2*((lo B r n + (width r-1-t) : ℕ) : ℝ) + 1 := by unfold lo; exact_mod_cast hnat
    unfold slotValue
    rw [B.window hrs, windowBase_eq hrs]
    push_cast at h ⊢
    linarith
  dsimp only
  rw [he, Real.rpow_sub (by norm_num : (0 : ℝ) < 3), B.power, Real.rpow_natCast]
  congr 1
  unfold aval
  ring

theorem real_mesh_block (D : ℝ) {r n : ℕ} (hn : n ∈ safeSet B r) :
    ‖(width r : ℂ)⁻¹ * ∑ t ∈ range (width r), phase ((D : ℝ) * ((B.b : ℝ) ^ n *
      aval (place r (pivot r (B.tick n)) t)))‖ = real_mass B D r n := by
  rw [real_mass, ite_eq_left hn, blockMean, norm_mul, norm_inv, Complex.norm_natCast]
  congr 1
  have hba : hi B r n - lo B r n = width r := by unfold hi; omega
  rw [sum_Ico_eq_sum_range, hba]
  symm
  congr 1
  rw [← sum_range_reflect (fun k => phase (2 * (D : ℝ) * (3 : ℝ) ^ (B.α * n -
    slotValue r (B.α * n) (lo B r n + k)) / slotValue r (B.α * n) (lo B r n + k))) (width r)]
  exact sum_congr rfl fun _ ht => real_slot_match B D hn (mem_range.mp ht)

end NormalityChecker.Phase87Square
