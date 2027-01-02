module

public import NormalityChecker.Phase104BracketReference
public import NormalityChecker.Phase104NoiseAverage

/-! Uniform covering bound for the upper bracket under product length.
The tilt is applied at the actual terminal proportion, which can equal one. -/

@[expose] public section
noncomputable section
open Finset Real NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
open scoped Classical
namespace NormalityChecker.Phase104

private lemma possible_bounds (n : ℕ) {v θ : ℝ} (hv : 0 ≤ v) (hθ : 0 ≤ θ) :
    0 ≤ pPlus n v θ ∧ pPlus n v θ ≤ 1 ∧
    pPlus n v θ ≤ v + 3 * radius (terminal (n+2)) := by
  let l := terminal (n+2)
  let m := cut v θ l
  let S := (univ : Finset (Grid l)).filter (possible m)
  have hs : S.card ≤ m + 2 := by
    have hinj : Set.InjOn (Fin.val : Grid l → ℕ) ↑S := fun _ _ _ _ e => Fin.ext e
    rw [← card_image_of_injOn hinj]
    refine (card_le_card (t := insert (2^l-1) (range (m+1))) ?_).trans ?_
    · intro i hi
      obtain ⟨x,hx,rfl⟩ := mem_image.mp hi
      have hp := (mem_filter.mp hx).2
      simp only [mem_insert, mem_range]
      unfold possible at hp
      omega
    · exact (card_insert_le ..).trans (by simp)
  have he : pPlus n v θ = S.card / (2:ℝ)^l := rfl
  rw [he]
  refine ⟨by positivity, ?_, ?_⟩
  · rw [div_le_one (by positivity)]
    have hcard : S.card ≤ 2^l := by simpa [Grid] using card_le_univ S
    exact_mod_cast hcard
  · have hc : (S.card : ℝ) ≤ cut v θ l + (2:ℝ) := by exact_mod_cast hs
    change _ ≤ v + 3 * (1 / (2:ℝ)^l)
    field_simp
    linarith only [hc, cut_upper hv hθ l]

private lemma binMass_chernoff (n h : ℕ) {q t : ℝ} (hq : 0 ≤ q) (hq' : q ≤ 1)
    (ht : 0 ≤ t) :
    binMass n h q * exp (t*h) ≤ (1 + q*(exp t-1))^n := by
  have hc := sub_nonneg.mpr hq'
  rw [binMass, sum_mul]
  calc
    _ ≤ ∑ j ∈ Icc h n, (n.choose j : ℝ) * q^j * (1-q)^(n-j) * exp (t*j) := by
      apply sum_le_sum
      intro j hj
      have hj' : (h:ℝ) ≤ j := by exact_mod_cast (mem_Icc.mp hj).1
      gcongr
    _ ≤ ∑ j ∈ range (n+1), (n.choose j : ℝ) * q^j * (1-q)^(n-j) * exp (t*j) := by
      apply sum_le_sum_of_subset_of_nonneg
      · exact fun _ hj => mem_range.mpr (Nat.lt_succ_of_le (mem_Icc.mp hj).2)
      · intros
        positivity
    _ = _ := by
      rw [show 1 + q*(exp t-1) = q*exp t + (1-q) by ring, add_pow]
      apply sum_congr rfl
      intro j _
      rw [mul_comm t, exp_nat_mul, mul_pow]
      ring

private lemma covering_binMass (n : ℕ) {v θ : ℝ} (hv : 0 ≤ v) (hθ : 0 ≤ θ) :
    binMass n (covering n v) (pPlus n v θ) ≤
      exp (49/3 - ((n:ℝ)+2)*bernoulliRateI (1/2)) := by
  obtain ⟨_,t,_,_,ht,ht',_,_,_,_,hi⟩ := optimal_tilt
  let q := pPlus n v θ
  obtain ⟨hq,hq',hgrid⟩ := possible_bounds n hv hθ
  have hd : (n:ℝ)+2 ≤ 2^(terminal (n+2)) := by
    have h : n+2 ≤ (n+2)^10 := Nat.le_self_pow (by decide) _
    exact_mod_cast h.trans (Nat.le_pow_clog (by decide : 1 < 2) _)
  have hr : ((n:ℝ)+2) * radius (terminal (n+2)) ≤ 1 := by
    rw [radius, ← mul_div_assoc, mul_one, div_le_one (by positivity)]
    exact hd
  have hh : ((n:ℝ)+2)*(q+1/2)-7 ≤ covering n v := by
    refine le_trans ?_ (Nat.le_ceil (((n:ℝ)+2)*(v+1/2)-4))
    unfold q
    linarith only [hr, mul_le_mul_of_nonneg_left hgrid (by positivity : 0 ≤ (n:ℝ)+2)]
  have hz : 1 ≤ 1 + q*(exp t-1) :=
    le_add_of_nonneg_right (mul_nonneg hq (sub_nonneg.mpr (one_le_exp ht)))
  apply le_of_mul_le_mul_right _ (exp_pos (t * covering n v))
  refine (binMass_chernoff n _ hq hq' ht).trans ?_
  rw [← exp_add, ← exp_log (zero_lt_one.trans_le hz), ← exp_nat_mul, exp_le_exp]
  linarith only [ht', log_nonneg hz, mul_le_mul_of_nonneg_left hh ht,
    mul_le_mul_of_nonneg_left (hi q hq hq') (by positivity : 0 ≤ (n:ℝ)+2)]

private lemma covering_leak (N : ℕ) (hN : 102 ≤ N) :
    leak N ≤ exp (-((N:ℝ)*bernoulliRateI (1/2))) := by
  obtain ⟨_,t,_,_,ht,_,he,_,_,_,hi⟩ := optimal_tilt
  have h := hi 0 le_rfl zero_le_one
  simp only [zero_add, zero_mul, add_zero, log_one, sub_zero] at h
  have hNr : (102:ℝ) ≤ N := by exact_mod_cast hN
  have hpos : (0:ℝ) < N := by linarith
  have hbase : exp (bernoulliRateI (1/2)) ≤ N :=
    (exp_le_exp.mpr (by linarith : bernoulliRateI (1/2) ≤ t)).trans (he.trans (by linarith))
  rw [exp_neg, exp_nat_mul, ← one_div]
  refine le_trans (b := 1 / (N:ℝ)^N) ?_ (by gcongr)
  rw [leak, noiseM, Nat.cast_pow, ← mul_div_assoc, ← mul_div_assoc,
    div_le_div_iff₀ (by positivity) (by positivity), one_mul]
  calc
    _ = 3 * (N:ℝ)^(15+N) := by rw [pow_add]; ring
    _ ≤ (N:ℝ)^(15+N+1) := by
      rw [pow_succ']
      exact mul_le_mul_of_nonneg_right (by linarith) (by positivity)
    _ ≤ (N:ℝ)^(4*N) := pow_le_pow_right₀ (by linarith) (by omega)

/-- A single exponential bound for all covering arcs, including the flag
cost and the probability of a noise shift outside the allowed range. -/
theorem covering_mass :
    ∃ A : ℝ, 0 < A ∧ ∀ n : ℕ, 100 ≤ n → ∀ v : ℝ, 0 < v → v < 1 →
      ∃ θ : ℝ, represents (n+2) v θ ∧
        2 * tree n 7 (covering n v) 100 v θ .upper (mass θ) + leak (n+2) ≤
          A * exp (-(((n:ℝ)+2)*bernoulliRateI (1/2))) := by
  refine ⟨2 * (exp (49/3) + 10 * exp (28/3)) + 1, by positivity, ?_⟩
  intro n hn v hv hv'
  obtain ⟨θ,hθ,hflag⟩ := covering_flags n hn v hv hv'
  have ht : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  have hL : 7 ≤ terminal (n+2) := by
    have hmin : 2^7 ≤ (n+2)^10 := le_trans (by decide : 2^7 ≤ 102^10)
      (Nat.pow_le_pow_left (by omega) _)
    exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
      (hmin.trans (Nat.le_pow_clog (by decide) _))
  have hu := tree_upper_reference n 7 (covering n v) 100 v θ (by decide) hL hv'.le ht
  have hf : weightedFlags n 7 (covering n v) 100 v θ ≤
      10 * exp (28/3 - ((n:ℝ)+2)*bernoulliRateI (1/2)) := by
    apply le_of_mul_le_mul_right _ (by positivity : 0 < ((n:ℝ)+2)^99)
    exact hflag.trans (le_mul_of_one_le_right (by positivity) (one_le_pow₀ (by linarith)))
  have hb := covering_binMass n hv.le ht
  have he := covering_leak (n+2) (by omega)
  push_cast at he
  rw [sub_eq_add_neg, exp_add] at hb hf
  refine ⟨θ,hθ,?_⟩
  linarith only [hu, hb, hf, he]

end NormalityChecker.Phase104
end
