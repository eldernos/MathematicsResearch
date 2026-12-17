import Golden

/-!
# Phase 68 C: sixth-power bounds for ordinary ternary changes of φ and balanced corrections of 2φ

This file reuses the generic lemmas of `Golden` (the geometric series `G3`, the carry
telescoping `fwd_sum`/`bwd_bound`, the coefficient-sum estimate and `Golden.Wset`) and
redoes the series section for the normalisation `Y = X - 1` in place of `Y = 2X - 1`.

Let `M : ℕ → ℤ` be an integer sequence with `|M j - 2φ·3^j| ≤ 1` for every `j`, and put
`Y = (M 0 - 1) + Σ_{1 ≤ j ≤ N} (M j - 3 M (j - 1)) z^j`, so that `3^N Y(1/3) = M N - 3^N`,
and `U = (Y² - 5)/(1 - 3z) ∈ ℤ⟦z⟧`. Since `(2φ - 1)² = 5`, `U_{2N} = (M N - 3^N)² - 5·9^N`
has size `≤ 7·3^N`, and the argument of `Golden` gives, with
`W = #{1 ≤ j ≤ N : M j ≠ 3 M (j - 1)}`,

  `N ≤ 78 (W + 1)^6`                                          (`core_of_near`).

Two sequences satisfy the hypothesis.

* **Ordinary digits of φ.** With `F j = ⌊3^j φ⌋` the ternary digits are
  `d i = F i - 3 F (i - 1)` (`i ≥ 1`), and `M j = F (j + 1) - F j` satisfies
  `M j - 3 M (j - 1) = d (j + 1) - d j`. With `T N = #{1 ≤ i < N : d i ≠ d (i + 1)}`,

    `N ≤ 78 (T (N + 1) + 1)^6`                                (`ordinary_changes`).

* **Balanced corrections of 2φ.** With `M j = ⌊3^j·2φ + 1/2⌋`,

    `N ≤ 78 (#{1 ≤ j ≤ N : M j ≠ 3 M (j - 1)} + 1)^6`        (`two_golden_ratio_corrections`).
-/

open PowerSeries Finset Ramification

namespace Changes

/-! ## The truncated series `Y = X - 1` -/

section Series

variable (M : ℕ → ℤ) (N : ℕ)

/-- `Y = X - 1`, where `X = M 0 + Σ_{1 ≤ j ≤ N} (M j - 3 M (j-1)) z^j`. -/
noncomputable def Yser : ℤ⟦X⟧ :=
  PowerSeries.mk fun j =>
    if j ≤ N then (if j = 0 then M 0 - 1 else M j - 3 * M (j - 1)) else 0

/-- `T = Y/(1 - 3z)`, the scaled prefix values. -/
noncomputable def Tser : ℤ⟦X⟧ := Yser M N * Golden.G3

/-- `U = (Y² - 5)/(1 - 3z)`. -/
noncomputable def User : ℤ⟦X⟧ := Yser M N * Tser M N - C 5 * Golden.G3

theorem coeff_Yser_of_lt {j : ℕ} (hj : N < j) : coeff j (Yser M N) = 0 := by
  rw [Yser, coeff_mk, if_neg (by omega)]

theorem coeff_Yser_zero : coeff 0 (Yser M N) = M 0 - 1 := by
  rw [Yser, coeff_mk, if_pos (Nat.zero_le _), if_pos rfl]

theorem coeff_Yser_succ {n : ℕ} (hn : n + 1 ≤ N) :
    coeff (n + 1) (Yser M N) = M (n + 1) - 3 * M n := by
  rw [Yser, coeff_mk, if_pos hn, if_neg (Nat.succ_ne_zero n), Nat.add_sub_cancel]

theorem abs_coeff_Yser_le (h0 : |M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 4) (j : ℕ) :
    |coeff j (Yser M N)| ≤ 4 := by
  rw [Yser, coeff_mk]
  split_ifs with h1 h2
  · exact h0
  · exact hw j (by omega) h1
  · simp

theorem card_support_Yser_le (K : ℕ) :
    ((range K).filter (fun j => coeff j (Yser M N) ≠ 0)).card ≤ (Golden.Wset M N).card + 1 := by
  calc ((range K).filter (fun j => coeff j (Yser M N) ≠ 0)).card
      ≤ (insert 0 (Golden.Wset M N)).card := by
        apply card_le_card
        intro j hj
        rw [mem_filter] at hj
        rw [mem_insert, Golden.Wset, mem_filter, mem_Icc]
        by_cases hj0 : j = 0
        · left; exact hj0
        · right
          have hjN : j ≤ N := by
            by_contra hc
            exact hj.2 (coeff_Yser_of_lt M N (by omega))
          refine ⟨⟨by omega, hjN⟩, fun he => hj.2 ?_⟩
          rw [Yser, coeff_mk, if_pos hjN, if_neg hj0, he, sub_self]
    _ ≤ (Golden.Wset M N).card + 1 := card_insert_le _ _

theorem cnt_Yser_le (n : ℕ) : cnt (Yser M N) n ≤ (Golden.Wset M N).card + 1 :=
  card_support_Yser_le M N (n + 1)

theorem sum_abs_Yser_le (h0 : |M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 4) (K : ℕ) :
    ∑ j ∈ range K, |coeff j (Yser M N)| ≤ 4 * ((Golden.Wset M N).card + 1 : ℕ) := by
  refine (Golden.sum_abs_le_mul_card _ _ 4 (abs_coeff_Yser_le M N h0 hw)).trans ?_
  have := card_support_Yser_le M N K
  have h' : (((range K).filter (fun j => coeff j (Yser M N) ≠ 0)).card : ℤ) ≤
      ((Golden.Wset M N).card + 1 : ℕ) := by exact_mod_cast this
  linarith

theorem one_sub_mul_Tser : (1 - C (3 : ℤ) * X) * Tser M N = Yser M N := by
  rw [Tser, mul_left_comm, Golden.one_sub_three_mul_G3, mul_one]

theorem one_sub_mul_User : (1 - C (3 : ℤ) * X) * User M N = Yser M N * Yser M N - C 5 := by
  rw [User, Tser]
  linear_combination (Yser M N * Yser M N - C 5) * Golden.one_sub_three_mul_G3

theorem coeff_Tser_succ (n : ℕ) :
    coeff (n + 1) (Tser M N) = 3 * coeff n (Tser M N) + coeff (n + 1) (Yser M N) := by
  have := congrArg (coeff (n + 1)) (one_sub_mul_Tser M N)
  rw [Golden.coeff_succ_one_sub_C_mul_X_mul] at this
  linarith

theorem coeff_Tser_eq {n : ℕ} (hn : n ≤ N) : coeff n (Tser M N) = M n - 3 ^ n := by
  induction n with
  | zero =>
    have := congrArg (coeff 0) (one_sub_mul_Tser M N)
    rw [Golden.coeff_zero_one_sub_C_mul_X_mul, coeff_Yser_zero] at this
    rw [this, pow_zero]
  | succ n ih =>
    rw [coeff_Tser_succ, ih (by omega), coeff_Yser_succ M N hn, pow_succ]
    ring

theorem coeff_Tser_tail (k : ℕ) : coeff (N + k) (Tser M N) = 3 ^ k * coeff N (Tser M N) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← Nat.add_assoc, coeff_Tser_succ, ih, coeff_Yser_of_lt M N (by omega), pow_succ]
    ring

theorem coeff_Tser_N_eq_sum :
    coeff N (Tser M N) = ∑ i ∈ range (N + 1), coeff i (Yser M N) * 3 ^ (N - i) := by
  rw [Tser, coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => coeff a (Yser M N) * coeff b Golden.G3)]
  simp only [Golden.G3, coeff_mk]

theorem coeff_two_N_YT :
    coeff (2 * N) (Yser M N * Tser M N) = coeff N (Tser M N) ^ 2 := by
  rw [coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => coeff a (Yser M N) * coeff b (Tser M N))]
  rw [show (2 * N).succ = (N + 1) + N by omega, sum_range_add]
  have h2 : ∑ x ∈ range N, coeff (N + 1 + x) (Yser M N) * coeff (2 * N - (N + 1 + x)) (Tser M N)
      = 0 := sum_eq_zero (fun x _ => by rw [coeff_Yser_of_lt M N (by omega), zero_mul])
  rw [h2, add_zero]
  calc ∑ i ∈ range (N + 1), coeff i (Yser M N) * coeff (2 * N - i) (Tser M N)
      = coeff N (Tser M N) * ∑ i ∈ range (N + 1), coeff i (Yser M N) * 3 ^ (N - i) := by
        rw [Finset.mul_sum]
        apply sum_congr rfl
        intro i hi
        rw [mem_range] at hi
        rw [show 2 * N - i = N + (N - i) by omega, coeff_Tser_tail]
        ring
    _ = coeff N (Tser M N) * coeff N (Tser M N) := by rw [← coeff_Tser_N_eq_sum]
    _ = _ := (sq _).symm

theorem coeff_User_two_N :
    coeff (2 * N) (User M N) = (M N - 3 ^ N) ^ 2 - 5 * 9 ^ N := by
  rw [User, map_sub, coeff_two_N_YT, coeff_Tser_eq M N le_rfl, coeff_C_mul, Golden.G3, coeff_mk,
    pow_mul]
  norm_num

theorem coeff_User_succ (n : ℕ) :
    coeff (n + 1) (User M N) =
      3 * coeff n (User M N) + coeff (n + 1) (Yser M N * Yser M N) := by
  have := congrArg (coeff (n + 1)) (one_sub_mul_User M N)
  rw [Golden.coeff_succ_one_sub_C_mul_X_mul, map_sub, coeff_C, if_neg (Nat.succ_ne_zero n),
    sub_zero] at this
  linarith

/-- The carry support bound: `2 #{j ≤ N : U_j ≠ 0} ≤ 25 (W+1)²`. -/
theorem two_cnt_User_le (h0 : |M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 4)
    (hnear : |(M N - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N) :
    2 * cnt (User M N) N ≤ 25 * ((Golden.Wset M N).card + 1) ^ 2 := by
  set u : ℕ → ℤ := fun n => coeff n (User M N) with hu
  set q : ℕ → ℤ := fun n => coeff n (Yser M N * Yser M N) with hq
  have hrec : ∀ n, u (n + 1) = 3 * u n + q (n + 1) := fun n => coeff_User_succ M N n
  set t : ℕ := (Golden.Wset M N).card + 1 with ht
  have hL : ∑ j ∈ range (2 * N + 1), |q j| ≤ 16 * (t : ℤ) ^ 2 := by
    have h1 := Golden.sum_abs_coeff_mul_le (Yser M N) (Yser M N) (2 * N)
    have h2 := sum_abs_Yser_le M N h0 hw (2 * N + 1)
    have h3 : (0 : ℤ) ≤ ∑ j ∈ range (2 * N + 1), |coeff j (Yser M N)| :=
      sum_nonneg (fun _ _ => abs_nonneg _)
    calc ∑ j ∈ range (2 * N + 1), |q j| ≤ _ := h1
    _ ≤ (4 * (t : ℤ)) * (4 * t) := mul_le_mul h2 h2 h3 (by positivity)
    _ = 16 * (t : ℤ) ^ 2 := by ring
  have hb := Golden.bwd_bound u q hrec N N
  have h2N : |u (N + N)| ≤ 7 * 3 ^ N := by
    rw [hu]
    simp only
    rw [show N + N = 2 * N by ring, coeff_User_two_N M N]
    exact hnear
  have hUN : |u N| ≤ 7 + ∑ i ∈ range N, |q (N + i + 1)| := by
    have hpos : (0 : ℤ) < 3 ^ N := by positivity
    have : 3 ^ N * |u N| ≤ 3 ^ N * (7 + ∑ i ∈ range N, |q (N + i + 1)|) := by nlinarith
    exact le_of_mul_le_mul_left this hpos
  have hf := Golden.fwd_sum u q hrec N
  have hsplit : ∑ j ∈ range N, |q (j + 1)| + ∑ i ∈ range N, |q (N + i + 1)| =
      ∑ j ∈ range (N + N), |q (j + 1)| := by
    rw [sum_range_add]
  have htail : ∑ j ∈ range (N + N), |q (j + 1)| ≤ ∑ j ∈ range (2 * N + 1), |q j| := by
    rw [sum_range_succ', show N + N = 2 * N by ring]
    linarith [abs_nonneg (q 0)]
  have hsum : 2 * ∑ j ∈ range N, |u j| ≤ 7 + 16 * (t : ℤ) ^ 2 := by linarith
  have hcard : cnt (User M N) N ≤ ((range N).filter (fun j => u j ≠ 0)).card + 1 := by
    unfold cnt
    rw [range_add_one, filter_insert]
    split_ifs
    · exact card_insert_le _ _
    · exact Nat.le_succ _
  have hc0 := Golden.card_filter_le_sum_abs (range N) u
  have hc1 : (cnt (User M N) N : ℤ) ≤ (((range N).filter (fun j => u j ≠ 0)).card : ℤ) + 1 := by
    exact_mod_cast hcard
  have ht1 : (1 : ℤ) ≤ t := by
    rw [ht]; push_cast; linarith [Nat.cast_nonneg (α := ℤ) (Golden.Wset M N).card]
  have hfin : (2 * cnt (User M N) N : ℤ) ≤ 25 * (t : ℤ) ^ 2 := by nlinarith
  exact_mod_cast hfin

/-- **Integer core.** Let `M : ℕ → ℤ` satisfy `|M 0 - 1| ≤ 4`, `|M j - 3 M (j-1)| ≤ 4` for
`1 ≤ j ≤ N`, and `|(M N - 3^N)² - 5·9^N| ≤ 7·3^N`. Then `N ≤ 78 (W + 1)^6`, where
`W = #{1 ≤ j ≤ N : M j ≠ 3 M (j-1)}`. -/
theorem changes_finite (h0 : |M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 4)
    (hnear : |(M N - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N) :
    N ≤ 78 * ((Golden.Wset M N).card + 1) ^ 6 := by
  have h2u := two_cnt_User_le M N h0 hw hnear
  have hsm := cnt_Yser_le M N ((N + 1) / 5 - 1)
  have hsN := cnt_Yser_le M N N
  set t := (Golden.Wset M N).card + 1 with ht
  have ht1 : 1 ≤ t := by omega
  have ht6 : 1 ≤ t ^ 6 := Nat.one_le_pow _ _ ht1
  have ht26 : t ^ 2 ≤ t ^ 6 := Nat.pow_le_pow_right ht1 (by norm_num)
  by_cases hN : N + 1 < 5
  · have : N ≤ 3 := by omega
    calc N ≤ 3 := this
    _ ≤ 78 * 1 := by norm_num
    _ ≤ 78 * t ^ 6 := Nat.mul_le_mul_left _ ht6
  · have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
    set m := (N + 1) / 5 - 1 with hm
    have hmN : 5 * (m + 1) ≤ N + 1 := by omega
    have hm2 : N + 1 ≤ 5 * (m + 1) + 4 := by omega
    have hYU : Yser M N ^ 2 - C (5 : ℤ) = (1 - C ((3 : ℕ) : ℤ) * X) * User M N := by
      rw [sq, ← one_sub_mul_User]
      norm_num
    have key := finite_support_bound_int 5 (Yser M N) (User M N) 5 3 (by norm_num)
      (by norm_num) (by norm_num) hYU hmN
    set e := cnt (User M N) N with he
    have huN : cnt (map (Int.castRingHom (ZMod (5 ^ 2))) (User M N)) N ≤ e := cnt_map_le _ _ _
    have hum : cnt (map (Int.castRingHom (ZMod (5 ^ 2))) (User M N)) m ≤ e :=
      (Golden.cnt_mono _ (by omega)).trans huN
    have k1 : cnt (Yser M N) m * (cnt (Yser M N) N ^ (5 - 2) *
        cnt (map (Int.castRingHom (ZMod (5 ^ 2))) (User M N)) N) ≤ t * (t ^ 3 * e) :=
      Nat.mul_le_mul hsm (Nat.mul_le_mul (Nat.pow_le_pow_left hsN _) huN)
    have k4 : t * (t ^ 3 * (2 * e)) ≤ t * (t ^ 3 * (25 * t ^ 2)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h2u)
    have k5 : 5 * (2 * e) ≤ 5 * (25 * t ^ 2) := Nat.mul_le_mul_left _ h2u
    nlinarith

end Series

/-! ## Sequences within distance 1 of `2φ·3^j` -/

open Real

/-- **Real-analytic reduction.** If `|M j - 2φ·3^j| ≤ 1` for every `j`, then
`N ≤ 78 (#{1 ≤ j ≤ N : M j ≠ 3 M (j-1)} + 1)^6`. -/
theorem core_of_near (M : ℕ → ℤ) (hM : ∀ j, |(M j : ℝ) - 2 * goldenRatio * 3 ^ j| ≤ 1)
    (N : ℕ) : N ≤ 78 * ((Golden.Wset M N).card + 1) ^ 6 := by
  have h1 := one_lt_goldenRatio
  have h2 := goldenRatio_lt_two
  apply changes_finite M N
  · have h := hM 0
    rw [pow_zero, mul_one, abs_le] at h
    obtain ⟨hl, hr⟩ := h
    have : |((M 0 - 1 : ℤ) : ℝ)| ≤ ((4 : ℤ) : ℝ) := by
      push_cast
      rw [abs_le]
      constructor <;> linarith
    exact_mod_cast this
  · intro j hj _
    obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
    rw [Nat.add_sub_cancel]
    have hi1 := hM (i + 1)
    have hi0 := hM i
    rw [abs_le] at hi1 hi0
    obtain ⟨a1, b1⟩ := hi1
    obtain ⟨a0, b0⟩ := hi0
    have hx : 2 * goldenRatio * (3 : ℝ) ^ (i + 1) = 3 * (2 * goldenRatio * (3 : ℝ) ^ i) := by
      ring
    have : |((M (i + 1) - 3 * M i : ℤ) : ℝ)| ≤ ((4 : ℤ) : ℝ) := by
      push_cast
      rw [abs_le]
      constructor <;> linarith
    exact_mod_cast this
  · have h := hM N
    rw [abs_le] at h
    obtain ⟨hl, hr⟩ := h
    have hsq := goldenRatio_sq
    have ha : (1 : ℝ) ≤ 3 ^ N := one_le_pow₀ (by norm_num)
    have h9 : (9 : ℝ) ^ N = ((3 : ℝ) ^ N) ^ 2 := by
      rw [← pow_mul, mul_comm, pow_mul]
      norm_num
    have hreal : |((M N : ℝ) - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N := by
      rw [h9]
      generalize (3 : ℝ) ^ N = a at hl hr ha ⊢
      set δ : ℝ := M N - 2 * goldenRatio * a with hδ
      have hn : (M N : ℝ) = 2 * goldenRatio * a + δ := by rw [hδ]; ring
      have key : ((M N : ℝ) - a) ^ 2 - 5 * a ^ 2 =
          2 * δ * (a * (2 * goldenRatio - 1)) + δ ^ 2 := by
        rw [hn]
        linear_combination (4 * a ^ 2) * hsq
      have he : 0 ≤ a * (2 * goldenRatio - 1) := by nlinarith
      have he3 : a * (2 * goldenRatio - 1) ≤ 3 * a := by nlinarith
      have p1 := mul_nonneg (show 0 ≤ δ + 1 by linarith) he
      have p2 := mul_nonneg (show 0 ≤ 1 - δ by linarith) he
      have p3 : δ ^ 2 ≤ 1 := by nlinarith
      rw [key, abs_le]
      constructor <;> nlinarith
    have : |((((M N - 3 ^ N) ^ 2 - 5 * 9 ^ N : ℤ)) : ℝ)| ≤ ((7 * 3 ^ N : ℤ) : ℝ) := by
      push_cast
      exact hreal
    exact_mod_cast this

/-! ## Ordinary ternary digits of φ -/

/-- `F j = ⌊3^j φ⌋`, the integer formed by the first `j` ternary digits of `φ`. -/
noncomputable def F (j : ℕ) : ℤ := ⌊(3 : ℝ) ^ j * goldenRatio⌋

/-- The `i`-th ternary digit of `φ` after the point (`i ≥ 1`): `d i = F i - 3 F (i - 1)`. -/
noncomputable def digit (i : ℕ) : ℤ := F i - 3 * F (i - 1)

/-- `T N = #{1 ≤ i < N : d i ≠ d (i + 1)}`, the adjacent changes among the first `N` digits. -/
noncomputable def T (N : ℕ) : ℕ := ((Ico 1 N).filter (fun i => digit i ≠ digit (i + 1))).card

/-- `M j = F (j + 1) - F j`, within `1` of `2φ·3^j`. -/
noncomputable def Mo (j : ℕ) : ℤ := F (j + 1) - F j

/-- The digits are genuine ternary digits: `0 ≤ d (i+1) ≤ 2`. -/
theorem digit_bounds (i : ℕ) : 0 ≤ digit (i + 1) ∧ digit (i + 1) ≤ 2 := by
  have h1 := Int.floor_le ((3 : ℝ) ^ (i + 1) * goldenRatio)
  have h2 := Int.lt_floor_add_one ((3 : ℝ) ^ (i + 1) * goldenRatio)
  have h3 := Int.floor_le ((3 : ℝ) ^ i * goldenRatio)
  have h4 := Int.lt_floor_add_one ((3 : ℝ) ^ i * goldenRatio)
  have hx : (3 : ℝ) ^ (i + 1) * goldenRatio = 3 * ((3 : ℝ) ^ i * goldenRatio) := by ring
  have hlo : ((-1 : ℤ) : ℝ) < ((digit (i + 1) : ℤ) : ℝ) := by
    unfold digit F
    rw [Nat.add_sub_cancel]
    push_cast
    linarith
  have hhi : ((digit (i + 1) : ℤ) : ℝ) < ((3 : ℤ) : ℝ) := by
    unfold digit F
    rw [Nat.add_sub_cancel]
    push_cast
    linarith
  have hlo' := Int.cast_lt.mp hlo
  have hhi' := Int.cast_lt.mp hhi
  constructor <;> omega

theorem Mo_spec (j : ℕ) : |(Mo j : ℝ) - 2 * goldenRatio * 3 ^ j| ≤ 1 := by
  have h1 := Int.floor_le ((3 : ℝ) ^ (j + 1) * goldenRatio)
  have h2 := Int.lt_floor_add_one ((3 : ℝ) ^ (j + 1) * goldenRatio)
  have h3 := Int.floor_le ((3 : ℝ) ^ j * goldenRatio)
  have h4 := Int.lt_floor_add_one ((3 : ℝ) ^ j * goldenRatio)
  have hx : (3 : ℝ) ^ (j + 1) * goldenRatio = 3 * ((3 : ℝ) ^ j * goldenRatio) := by ring
  unfold Mo F
  push_cast
  rw [abs_le]
  constructor <;> linarith

/-- `T (N + 1)` is the number of nonzero corrections `Mo j - 3 Mo (j - 1)`, `1 ≤ j ≤ N`. -/
theorem T_succ_eq (N : ℕ) : T (N + 1) = (Golden.Wset Mo N).card := by
  unfold T Golden.Wset
  congr 1
  ext i
  simp only [mem_filter, mem_Ico, mem_Icc]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    refine ⟨⟨h1, by omega⟩, fun h => h3 ?_⟩
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    simp only [Mo, digit, Nat.add_sub_cancel] at h ⊢
    linarith
  · rintro ⟨⟨h1, h2⟩, h3⟩
    refine ⟨⟨h1, by omega⟩, fun h => h3 ?_⟩
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    simp only [Mo, digit, Nat.add_sub_cancel] at h ⊢
    linarith

/-- **Ordinary ternary changes of φ.** If `T N` counts the adjacent changes `d i ≠ d (i+1)`,
`1 ≤ i < N`, among the ternary digits of `φ`, then `N ≤ 78 (T (N + 1) + 1)^6`. -/
theorem ordinary_changes (N : ℕ) : N ≤ 78 * (T (N + 1) + 1) ^ 6 := by
  rw [T_succ_eq]
  exact core_of_near Mo Mo_spec N

/-! ## Balanced ternary corrections of 2φ -/

/-- The nearest integer `⌊3^j·2φ + 1/2⌋` to `3^j·2φ`. -/
noncomputable def nearest2 (j : ℕ) : ℤ := ⌊(3 : ℝ) ^ j * (2 * goldenRatio) + 1 / 2⌋

theorem nearest2_spec (j : ℕ) : |(nearest2 j : ℝ) - 2 * goldenRatio * 3 ^ j| ≤ 1 / 2 := by
  have h1 := Int.floor_le ((3 : ℝ) ^ j * (2 * goldenRatio) + 1 / 2)
  have h2 := Int.lt_floor_add_one ((3 : ℝ) ^ j * (2 * goldenRatio) + 1 / 2)
  rw [abs_le]
  unfold nearest2
  constructor <;> linarith

/-- The corrections of `2φ` are balanced ternary digits: `|w (i+1)| ≤ 1`. -/
theorem nearest2_balanced (i : ℕ) : |nearest2 (i + 1) - 3 * nearest2 i| ≤ 1 := by
  have h1 := Int.floor_le ((3 : ℝ) ^ (i + 1) * (2 * goldenRatio) + 1 / 2)
  have h2 := Int.lt_floor_add_one ((3 : ℝ) ^ (i + 1) * (2 * goldenRatio) + 1 / 2)
  have h3 := Int.floor_le ((3 : ℝ) ^ i * (2 * goldenRatio) + 1 / 2)
  have h4 := Int.lt_floor_add_one ((3 : ℝ) ^ i * (2 * goldenRatio) + 1 / 2)
  have hx : (3 : ℝ) ^ (i + 1) * (2 * goldenRatio) = 3 * ((3 : ℝ) ^ i * (2 * goldenRatio)) := by
    ring
  have hlo : ((-2 : ℤ) : ℝ) < ((nearest2 (i + 1) - 3 * nearest2 i : ℤ) : ℝ) := by
    unfold nearest2
    push_cast
    linarith
  have hhi : ((nearest2 (i + 1) - 3 * nearest2 i : ℤ) : ℝ) < ((2 : ℤ) : ℝ) := by
    unfold nearest2
    push_cast
    linarith
  have hlo' := Int.cast_lt.mp hlo
  have hhi' := Int.cast_lt.mp hhi
  rw [abs_le]
  constructor <;> omega

/-- **Balanced corrections of 2φ.** For `M j = ⌊3^j·2φ + 1/2⌋`, the number `W` of nonzero
corrections `M j - 3 M (j-1)`, `1 ≤ j ≤ N`, satisfies `N ≤ 78 (W + 1)^6`. -/
theorem two_golden_ratio_corrections (N : ℕ) :
    N ≤ 78 * (((Icc 1 N).filter (fun j => nearest2 j ≠ 3 * nearest2 (j - 1))).card + 1) ^ 6 :=
  core_of_near nearest2 (fun j => (nearest2_spec j).trans (by norm_num)) N

end Changes

#print axioms Changes.changes_finite
#print axioms Changes.core_of_near
#print axioms Changes.digit_bounds
#print axioms Changes.ordinary_changes
#print axioms Changes.nearest2_balanced
#print axioms Changes.two_golden_ratio_corrections
