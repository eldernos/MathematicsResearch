module

public import NormalityChecker.Phase104FilteredHat
public import NormalityChecker.Phase103FlagOrbit

/-! Separation for one shifted orbit and eventual bounds at the noise bandwidth. -/

@[expose] public section
open Finset Filter NormalityChecker.Phase103
namespace NormalityChecker.Phase104

/- Twice the contribution below the leading mode is bounded by the telescoping
sum of consecutive power differences. The extra shift pays for this factor of two. -/
private lemma orbit_lower {n b K : ℕ} (hk : 4 * K + 2 ≤ b)
    (h : Fin n → ℤ) (hne : h ≠ 0) (hK : ∀ i, |h i| ≤ (K : ℤ)) :
    (b : ℤ) ^ lastTime (fun i : Fin n => i.val + 1) h ≤
      |orbitFreq (fun _ => b) (fun i => i.val + 1 + 1) h| := by
  let time := fun i : Fin n => i.val + 1
  have hs : (univ.filter fun i => h i ≠ 0).Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hne
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  obtain ⟨j, hj, hjt⟩ := exists_mem_eq_sup _ hs time
  change lastTime time h = time j at hjt
  let f := fun i : Fin n => h i * (b : ℤ) ^ (time i + 1)
  let low := univ.filter fun i : Fin n => i < j
  have split : (∑ i, f i) = (∑ i ∈ low, f i) + f j := by
    rw [← sum_erase_add _ _ (mem_univ j)]
    congr 1
    symm
    apply sum_subset (fun i hi => mem_erase.mpr ⟨(mem_filter.mp hi).2.ne, mem_univ _⟩)
    intro i hi hi'
    have hji := lt_of_le_of_ne (le_of_not_gt fun hij => hi' (mem_filter.mpr
      ⟨mem_univ _, hij⟩)) (mem_erase.mp hi).1.symm
    have ht : lastTime time h < time i := by rw [hjt]; exact Nat.succ_lt_succ hji
    simp [f, zero_of_lastTime_lt time h ht]
  have hb : (2 : ℤ) ≤ b := by omega
  let p := fun i : Fin n => time i + 1
  have hsub : low.image p ⊆ range (p j) := by
    intro k hk'
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hk'
    exact mem_range.mpr (Nat.succ_lt_succ (Nat.succ_lt_succ (mem_filter.mp hi).2))
  have hinj : Function.Injective p :=
    fun _ _ he => Fin.ext (Nat.succ.inj (Nat.succ.inj he))
  have tail : 2 * |∑ i ∈ low, f i| ≤ (b : ℤ) ^ p j - 1 := by
    calc
      _ ≤ 2 * ∑ i ∈ low, |f i| :=
        mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by decide)
      _ ≤ ((b : ℤ) - 1) * ∑ i ∈ low, (b : ℤ) ^ p i := by
        rw [mul_sum, mul_sum]
        refine sum_le_sum fun i _ => ?_
        dsimp only [f, p]
        rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℤ) ^ (time i + 1)),
          ← mul_assoc]
        exact mul_le_mul_of_nonneg_right (by have := hK i; omega) (by positivity)
      _ ≤ ((b : ℤ) - 1) * ∑ k ∈ range (p j), (b : ℤ) ^ k := by
        apply mul_le_mul_of_nonneg_left _ (by omega)
        rw [← sum_image (f := fun k => (b : ℤ) ^ k) hinj.injOn]
        exact sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
      _ = _ := mul_geom_sum _ _
  have lead : (b : ℤ) ^ p j ≤ |f j| := by
    dsimp only [f, p]
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℤ) ^ (time j + 1))]
    exact le_mul_of_one_le_left (by positivity)
      (Int.add_one_le_of_lt (abs_pos.mpr (mem_filter.mp hj).2))
  have shift : 2 * (b : ℤ) ^ time j ≤ (b : ℤ) ^ p j := by
    rw [show p j = time j + 1 from rfl, pow_succ, mul_comm]
    exact mul_le_mul_of_nonneg_left hb (by positivity)
  change (b : ℤ) ^ lastTime time h ≤ |∑ i, f i|
  rw [hjt, split]
  have tri := abs_sub ((∑ i ∈ low, f i) + f j) (∑ i ∈ low, f i)
  rw [add_sub_cancel_left] at tri
  linarith only [lead, shift, tail, tri]

/-- Separation at the last occupied time for a single row of shifted powers. -/
theorem single_sep {n b : ℕ} (hb : Real.exp (((n : ℝ) + 2) / 2) ≤ b)
    (hk : 4 * bandwidth (n + 2) + 2 ≤ b) (h : Fin n → ℤ) (hne : h ≠ 0)
    (hK : ∀ i, |h i| ≤ (bandwidth (n + 2) : ℤ)) :
    Real.exp (1 / 2 * (((n : ℝ) + 2) * lastTime (fun i : Fin n => i.val + 1) h)) ≤
      |(orbitFreq (fun _ => b) (fun i => i.val + 1 + 1) h : ℝ)| := by
  let d := lastTime (fun i : Fin n => i.val + 1) h
  rw [show 1 / 2 * (((n : ℝ) + 2) * d) = d * (((n : ℝ) + 2) / 2) by ring,
    Real.exp_nat_mul]
  refine (pow_le_pow_left₀ (Real.exp_pos _).le hb d).trans ?_
  exact_mod_cast orbit_lower hk h hne hK

private lemma tendsto_size : Tendsto (fun n : ℕ => (n : ℝ) + 2) atTop atTop :=
  tendsto_atTop_mono (fun _ => le_add_of_nonneg_right (by norm_num))
    tendsto_natCast_atTop_atTop

/-- The exponential base cutoff eventually clears the whole frequency box. -/
theorem eventually_bandwidth :
    ∀ᶠ n : ℕ in atTop, 4 * (bandwidth (n + 2) : ℝ) + 2 ≤ Real.exp (((n : ℝ) + 2) / 2) := by
  have h := (isLittleO_pow_exp_pos_mul_atTop 15 (by norm_num : (0 : ℝ) < 1 / 2)
    |>.const_mul_left 6).eventuallyLE
  filter_upwards [tendsto_size.eventually h] with n hn
  simp only [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _), one_div, inv_mul_eq_div] at hn
  refine le_trans ?_ ((le_abs_self _).trans hn)
  have hK : bandwidth (n + 2) ≤ (n + 2) ^ 15 := by
    unfold bandwidth noiseM
    rw [pow_succ' (n + 2) 14]
    exact Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  have hp : 1 ≤ (n + 2) ^ 15 := Nat.one_le_pow _ _ (by omega)
  exact_mod_cast (show 4 * bandwidth (n + 2) + 2 ≤ 6 * (n + 2) ^ 15 by omega)

private lemma depth_le_log (N : ℕ) (hN : 2 ≤ N) :
    ((terminal N - 5 : ℕ) : ℝ) ≤ 20 * Real.log N := by
  have hp : 2 ^ (terminal N - 5) ≤ N ^ 10 := by
    have hx : 1 < N ^ 10 := one_lt_pow₀ hN (by decide)
    exact (Nat.pow_le_pow_right (by decide : 0 < 2)
      (show terminal N - 5 ≤ (terminal N).pred by rw [Nat.pred_eq_sub_one]; omega)).trans
      (Nat.pow_pred_clog_lt_self 2 hx).le
  have hl := Real.log_le_log (by positivity : (0 : ℝ) < 2 ^ (terminal N - 5))
    (show (2 : ℝ) ^ (terminal N - 5) ≤ (N : ℝ) ^ 10 by exact_mod_cast hp)
  rw [Real.log_pow, Real.log_pow] at hl
  norm_num at hl
  have ht := mul_le_mul_of_nonneg_left (show (1 : ℝ) / 2 ≤ Real.log 2 by
    linarith [Real.log_two_gt_d9]) (Nat.cast_nonneg (terminal N - 5) : (0 : ℝ) ≤ _)
  linarith only [ht, hl]

/-- The logarithmic cost of all refinement levels fits in the square-root budget. -/
theorem eventually_terminal :
    ∀ᶠ n : ℕ in atTop, ((terminal (n + 2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2) := by
  have h := (isLittleO_log_rpow_rpow_atTop 2 (by norm_num : (0 : ℝ) < 1 / 2)
    |>.const_mul_left 500).bound (by norm_num : (0 : ℝ) < 3 / 80)
  filter_upwards [tendsto_size.eventually h] with n hn
  simp only [Real.rpow_two, ← Real.sqrt_eq_rpow, Real.norm_eq_abs,
    abs_of_nonneg (Real.sqrt_nonneg _)] at hn
  refine le_trans ?_ ((le_abs_self _).trans hn)
  have hd := depth_le_log (n + 2) (by omega)
  push_cast at hd
  have hl : 0 ≤ Real.log ((n : ℝ) + 2) :=
    Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) n])
  linarith only [mul_le_mul_of_nonneg_right hd hl]

/-- Exponential decay in the square root absorbs the fixed constant and ten powers. -/
theorem eventually_exp_error (C : ℝ) (hC : 0 ≤ C) :
    ∀ᶠ n : ℕ in atTop, 2 * C * Real.exp (-(1 / 40) * Real.sqrt ((n : ℝ) + 2)) ≤
      1 / ((n : ℝ) + 2) ^ 10 := by
  have h := (isLittleO_pow_exp_pos_mul_atTop 20 (by norm_num : (0 : ℝ) < 1 / 40)
    |>.const_mul_left (2 * C)).eventuallyLE
  filter_upwards [(Real.tendsto_sqrt_atTop.comp tendsto_size).eventually h] with n hn
  simp only [Function.comp_apply, Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)] at hn
  rw [show 20 = 2 * 10 from rfl, pow_mul, Real.sq_sqrt (by positivity),
    abs_of_nonneg (by positivity : 0 ≤ 2 * C * ((n : ℝ) + 2) ^ 10)] at hn
  rw [neg_mul, Real.exp_neg, ← div_eq_mul_inv, div_le_div_iff₀ (Real.exp_pos _) (by positivity),
    one_mul]
  exact hn

end NormalityChecker.Phase104
