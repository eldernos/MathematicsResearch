module

public import NormalityChecker.Phase102Transfer

/-! Uniform block parameters for bases below the exponential cutoff. -/

@[expose] public section
set_option autoImplicit false

open Filter NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase104

/- Expanding the term proportional to log b before estimating d keeps its
linear contribution below half the horizon even at the largest bases. -/
private lemma split_product {L B n d k : ℝ} (hL : 1 ≤ L) (hB : 1 / 2 ≤ B)
    (hsmall : B ≤ 6 / 25 * n) (hbudget : 100000 * L ^ 2 ≤ n)
    (hd : 0 ≤ d) (hdb : d * B ≤ 1000 * L + B)
    (hk : k ≤ 101 / 50 * B + 20 * L + 1) : d * k ≤ n := by
  have hd' : d ≤ 2000 * L + 1 := by
    have h := mul_le_mul_of_nonneg_left hB (show 0 ≤ 2000 * L by linarith)
    apply le_of_mul_le_mul_right _ (show 0 < B by linarith)
    linarith only [h, hdb]
  have hrest := mul_le_mul_of_nonneg_right hd' (show 0 ≤ 20 * L + 1 by linarith)
  have hsq : L ≤ L ^ 2 := by nlinarith only [hL]
  linarith only [mul_le_mul_of_nonneg_left hk hd, hdb, hrest, hsmall, hbudget, hsq, hL]

/-- The same horizon threshold works for every base below the cutoff. Each
block length from k through 2k admits the large-base estimate at base b^d
and the resulting exponential error pays for summation over b. -/
theorem split_parameters (M : ℕ) :
    ∀ᶠ N : ℕ in atTop, ∀ b : ℕ, 2 ≤ b → (b : ℝ) < Real.exp (6 / 25 * (N : ℝ)) →
      ∃ d k : ℕ, 1 ≤ d ∧ 1 ≤ k ∧ d * k ≤ N ∧ M ≤ k ∧
        ∀ m : ℕ, k ≤ m → m ≤ 2 * k →
          Real.exp (6 / 25 * (m : ℝ)) ≤ ((b ^ d : ℕ) : ℝ) ∧
          Real.exp (-((m : ℝ) * bernoulliRateI (1 / 2))) ≤
            1 / ((N : ℝ) ^ 10 * (b : ℝ) ^ (101 / 100 : ℝ)) := by
  have ht : Tendsto (fun N : ℕ => (N : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have h := (isLittleO_log_rpow_rpow_atTop 2 (by norm_num : (0 : ℝ) < 1)
    |>.const_mul_left 100000).eventuallyLE
  filter_upwards [ht.eventually h, (Real.tendsto_log_atTop.comp ht).eventually_ge_atTop
    ((M : ℝ) + 1), eventually_gt_atTop (0 : ℕ)] with N hbudget hlog hN
  simp only [Real.rpow_two, Real.rpow_one, Real.norm_of_nonneg (by positivity :
    0 ≤ 100000 * Real.log (N : ℝ) ^ 2), Real.norm_of_nonneg (Nat.cast_nonneg N)] at hbudget
  change (M : ℝ) + 1 ≤ Real.log (N : ℝ) at hlog
  have hL : 1 ≤ Real.log (N : ℝ) := by linarith [Nat.cast_nonneg (α := ℝ) M]
  intro b hb hsmall
  have hb' : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hb0 : 0 < (b : ℝ) := by linarith
  have hB : 1 / 2 ≤ Real.log (b : ℝ) := by
    have htwo := Real.log_le_sub_one_of_pos (by norm_num : 0 < (2 : ℝ)⁻¹)
    rw [Real.log_inv] at htwo
    linarith only [htwo, Real.log_le_log (by norm_num) hb']
  have hB0 : 0 < Real.log (b : ℝ) := by linarith
  let d := ⌈1000 * Real.log (N : ℝ) / Real.log (b : ℝ)⌉₊
  let k := ⌈101 / 50 * Real.log (b : ℝ) + 20 * Real.log (N : ℝ)⌉₊
  have hd0 : 0 < 1000 * Real.log (N : ℝ) / Real.log (b : ℝ) :=
    div_pos (by linarith) hB0
  have hk0 : 0 < 101 / 50 * Real.log (b : ℝ) + 20 * Real.log (N : ℝ) := by linarith
  have hd : 1 ≤ d := Nat.ceil_pos.mpr hd0
  have hk : 101 / 50 * Real.log (b : ℝ) + 20 * Real.log (N : ℝ) ≤ k := Nat.le_ceil _
  have hk' : (k : ℝ) ≤ 101 / 50 * Real.log (b : ℝ) + 20 * Real.log (N : ℝ) + 1 :=
    (Nat.ceil_lt_add_one hk0.le).le
  have hdb : 1000 * Real.log (N : ℝ) ≤ (d : ℝ) * Real.log (b : ℝ) :=
    (div_le_iff₀ hB0).mp (Nat.le_ceil _)
  have hdb' : (d : ℝ) * Real.log (b : ℝ) ≤ 1000 * Real.log (N : ℝ) + Real.log (b : ℝ) := by
    have hu : (d : ℝ) < 1000 * Real.log (N : ℝ) / Real.log (b : ℝ) + 1 :=
      Nat.ceil_lt_add_one hd0.le
    rw [← sub_lt_iff_lt_add, lt_div_iff₀ hB0] at hu
    linarith only [hu]
  refine ⟨d, k, hd, Nat.ceil_pos.mpr hk0, ?_, ?_, ?_⟩
  · have hcut := (Real.log_le_iff_le_exp hb0).mpr hsmall.le
    exact_mod_cast split_product hL hB hcut hbudget (Nat.cast_nonneg d) hdb' hk'
  · exact Nat.cast_le (α := ℝ) |>.mp (by linarith only [hlog, hk, hL, hB])
  intro m hkm hmk
  constructor
  · have hbase := mul_le_mul_of_nonneg_right (show (1 : ℝ) ≤ d by exact_mod_cast hd) hB0.le
    have hm : (m : ℝ) ≤ 2 * k := by exact_mod_cast hmk
    rw [Nat.cast_pow, ← Real.exp_log (show 0 < (b : ℝ) ^ d by positivity),
      Real.exp_le_exp, Real.log_pow]
    linarith only [hm, hk', hbase, hdb, hL]
  · have hrate : 1 / 2 ≤ bernoulliRateI (1 / 2) := by
      linarith only [two_mul_sq_le_bernoulliRateI (r := 1 / 2) (by norm_num) (by norm_num)]
    have hm : (k : ℝ) ≤ m := by exact_mod_cast hkm
    rw [Real.exp_neg, one_div (_ * _), inv_le_inv₀ (Real.exp_pos _) (by positivity),
      ← Real.log_le_iff_le_exp (by positivity), Real.log_mul (by positivity) (by positivity),
      Real.log_pow, Real.log_rpow hb0]
    push_cast
    linarith only [mul_le_mul_of_nonneg_left hrate (Nat.cast_nonneg m), hm, hk]

end NormalityChecker.Phase104
