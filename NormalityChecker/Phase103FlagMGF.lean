module

public import NormalityChecker.Phase103FlagCore
public import Mathlib.Analysis.Complex.ExponentialBounds

/-! A deterministic-level probability bound. Both scores are evaluated on
the same center. No independence of hit and boundary indicators is used. -/
@[expose] public section
noncomputable section
open Finset Real
open scoped Classical
namespace NormalityChecker.Phase103

def score (l m : ℕ) (t : ℝ) (i : Grid l) : ℝ :=
  exp ((if possible m i then t else 0) + (if active m i then 1 else 0))

private lemma possible_count (l m : ℕ) :
    (univ.filter fun x : Grid l => possible m x).card ≤ m+2 := by
  let f : Grid l → ℕ := fun x => x.val
  have he : Set.InjOn f ↑(univ.filter fun x : Grid l => possible m x) :=
    fun _ _ _ _ h => Fin.ext h
  rw [← card_image_of_injOn he]
  refine (card_le_card (t := insert (2^l-1) (range (m+1))) ?_).trans ?_
  · intro i hi
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hi
    have hp := (mem_filter.mp hx).2
    simp only [mem_insert, mem_range, f]
    unfold possible at hp
    omega
  · exact (card_insert_le ..).trans (by simp)

private lemma active_count (l m : ℕ) :
    (univ.filter fun x : Grid l => active m x).card ≤ 4 := by
  let f : Grid l → ℕ := fun x => x.val
  have he : Set.InjOn f ↑(univ.filter fun x : Grid l => active m x) :=
    fun _ _ _ _ h => Fin.ext h
  rw [← card_image_of_injOn he]
  refine (card_le_card (t := {0, m, m-1, 2^l-1}) ?_).trans ?_
  · intro i hi
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hi
    have hp := (mem_filter.mp hx).2
    simp only [mem_insert, mem_singleton, f]
    unfold active possible certain at hp
    omega
  · exact (card_insert_le ..).trans (Nat.succ_le_succ ((card_insert_le ..).trans
      (Nat.succ_le_succ ((card_insert_le ..).trans (by simp)))))

theorem center_mgf (l m D : ℕ) (v t : ℝ) (ht : 0 ≤ t)
    (hm : (m:ℝ) ≤ v * 2^l + 1)
    (hc : 3 * (exp t-1) + 4 * (exp 1-1) * exp t ≤
      D * (1 + v * (exp t-1))) :
    radius l * ∑ i, score l m t i ≤
      (1 + v * (exp t-1)) * (1 + D * radius l) := by
  have he (i : Grid l) : score l m t i =
      1 + (if possible m i then exp t - 1 else 0) +
        (if active m i then (exp 1 - 1)*exp t else 0) := by
    unfold score
    by_cases hp : possible m i
    · by_cases h : active m i <;> simp [hp,h,exp_add]; ring
    · have h : ¬ active m i := fun h => hp h.1
      simp [h,hp]
  have p : (((univ.filter fun i : Grid l => possible m i).card) : ℝ) ≤ v*2^l + 3 := by
    have hh : (((univ.filter fun i : Grid l => possible m i).card) : ℝ) ≤ m+2 := by
      exact_mod_cast possible_count l m
    linarith
  have a : (((univ.filter fun i : Grid l => active m i).card) : ℝ) ≤ 4 := by
    exact_mod_cast active_count l m
  have hp := mul_le_mul_of_nonneg_right p (sub_nonneg.mpr (Real.one_le_exp ht))
  have ha := mul_le_mul_of_nonneg_right a (mul_nonneg
    (sub_nonneg.mpr (Real.one_le_exp (by norm_num : (0:ℝ) ≤ 1))) (exp_pos t).le)
  simp_rw [he]
  rw [sum_add_distrib, sum_add_distrib, ← sum_filter, ← sum_filter]
  simp only [sum_const, nsmul_eq_mul, card_univ, Grid, Fintype.card_fin, Nat.cast_pow, Nat.cast_ofNat]
  unfold radius
  field_simp
  linarith only [hp, ha, hc]

theorem level_mgf (n l m h D : ℕ) (t : ℝ) (ht : 0 ≤ t) :
    levelMass n l m h D * exp (t*h + threshold (n+2) D l) ≤
      (radius l * ∑ i, score l m t i)^n := by
  have hr : 0 ≤ radius l := by unfold radius; positivity
  unfold levelMass uniform
  rw [mul_pow, mul_assoc, sum_mul]
  apply mul_le_mul_of_nonneg_left _ (pow_nonneg hr _)
  rw [show (∑ i, score l m t i)^n = ∏ _j : Fin n, ∑ i, score l m t i by simp,
    Fintype.prod_sum]
  apply sum_le_sum
  intro x _
  split
  next hx =>
    rw [one_mul]
    unfold score
    rw [← Real.exp_sum, sum_add_distrib, ← sum_filter, ← sum_filter, sum_const,
      sum_const, nsmul_eq_mul, nsmul_eq_mul, mul_one]
    apply Real.exp_le_exp.mpr
    refine add_le_add ?_ hx.2.le
    rw [mul_comm]
    apply mul_le_mul_of_nonneg_right _ ht
    exact_mod_cast hx.1
  next => rw [zero_mul]; exact prod_nonneg fun _ _ => (exp_pos _).le

end NormalityChecker.Phase103
end
