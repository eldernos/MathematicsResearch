module

public import NormalityChecker.Phase104BracketReference
public import NormalityChecker.Phase104BracketRates
public import NormalityChecker.Phase104NoiseAverage

/-! Relative errors for the two stopped brackets and the squared upper bracket
at the forcing threshold. -/

@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

private lemma binMass_le_one (n h : ℕ) {p : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) :
    binMass n h p ≤ 1 := by
  have hq : 0 ≤ 1 - p := sub_nonneg.mpr hp'
  calc
    _ ≤ ∑ j ∈ range (n+1), (n.choose j : ℝ) * p^j * (1-p)^(n-j) := by
      apply sum_le_sum_of_subset_of_nonneg
      · exact fun _ hj => mem_range.mpr (Nat.lt_succ_of_le (mem_Icc.mp hj).2)
      · intros
        positivity
    _ = (p + (1-p))^n := by
      rw [add_pow]
      exact sum_congr rfl fun _ _ => by ring
    _ = 1 := by ring

private lemma upper_mass_nonneg (n h : ℕ) (p θ : ℝ) :
    0 ≤ tree n 5 h 25 p θ .upper (mass θ) := by
  have hm (s : Box n) : 0 ≤ mass θ s := by
    apply prod_nonneg
    intro i _
    exact intervalIntegral.integral_nonneg zero_le_one fun _ _ => le_max_left _ _
  have hb := tree_bound 5 h 25 p θ .upper (n := n) (F := mass θ) (G := mass θ)
    (c := 1) (fun s => by simpa using hm s)
  simpa using hb

-- Work in units of N⁻⁹. The tangent bound at the negative argument also
-- gives the upper estimate after multiplication by exp(32t).
private lemma exp_upper {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1 / 2000) :
    Real.exp (32*t) ≤ 1 + 33*t := by
  have h : 1 ≤ (1 + 33*t) * Real.exp (-(32*t)) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (by positivity))
    nlinarith
  rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ (Real.exp_pos _), one_mul] at h
  exact h

private lemma relative_bounds {N a L U w e r : ℝ} (hN : 102 ≤ N)
    (ha : 0 < a) (ha' : a ≤ 1) (hU : 0 ≤ U)
    (hl : Real.exp (-(32 / N^9)) * a - w ≤ L)
    (hu : U ≤ Real.exp (32 / N^9) * a + w)
    (hw : w * N^18 ≤ 10 * a) (he : e ≤ a^2 / N^10)
    (hr : 0 ≤ r) (hr' : r ≤ 1 / N^10) :
    a * (1 - 1 / N^8) ≤ (1-r)*L - e ∧
    (1+r)*U + e ≤ a * (1 + 1 / N^8) ∧
    (1+r)*U^2 + 2*e ≤ a^2 * (1 + 1 / N^8) := by
  have hpos : 0 < N := by linarith
  have hbig : 2000 ≤ N^9 :=
    le_trans (by norm_num : (2000:ℝ) ≤ 102^9) (pow_le_pow_left₀ (by norm_num) hN _)
  let t := 1 / N^9
  have ht : 0 ≤ t := by unfold t; positivity
  have ht' : t ≤ 1 / 2000 := one_div_le_one_div_of_le (by norm_num) hbig
  have hsmall : 1 / N^10 ≤ t :=
    one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by linarith) (by decide))
  have hgoal : 102*t ≤ 1 / N^8 := by
    calc
      _ ≤ N*t := mul_le_mul_of_nonneg_right hN ht
      _ = 1 / N^8 := by unfold t; field_simp
  have hw' : w ≤ a*t := by
    rw [show a*t = a / N^9 by unfold t; ring, le_div_iff₀ (by positivity)]
    apply le_of_mul_le_mul_right _ (show 0 < N^9 by positivity)
    rw [mul_assoc, ← pow_add]
    exact hw.trans (by nlinarith)
  have he₂ : e ≤ a^2*t := by
    rw [div_eq_mul_one_div] at he
    exact he.trans (mul_le_mul_of_nonneg_left hsmall (sq_nonneg _))
  have he₁ : e ≤ a*t :=
    he₂.trans (mul_le_mul_of_nonneg_right (by nlinarith) ht)
  have hrt := hr'.trans hsmall
  have hx : 32 / N^9 = 32*t := by unfold t; ring
  rw [hx] at hl hu
  have hL' : a*(1-33*t) ≤ L := by
    linarith only [hl, hw', mul_le_mul_of_nonneg_right (Real.add_one_le_exp (-(32*t))) ha.le]
  have hU' : U ≤ a*(1+34*t) := by
    linarith only [hu, hw', mul_le_mul_of_nonneg_right (exp_upper ht ht') ha.le]
  have ht₂ := mul_le_mul_of_nonneg_right ht' ht
  have ht₃ := mul_le_mul_of_nonneg_right ht₂ ht
  refine ⟨?_, ?_, ?_⟩
  · calc
      _ ≤ a * ((1-t)*(1-33*t) - t) := by
        apply mul_le_mul_of_nonneg_left _ ha.le
        nlinarith only [hgoal, ht, sq_nonneg t]
      _ = (1-t) * (a*(1-33*t)) - a*t := by ring
      _ ≤ _ := sub_le_sub (mul_le_mul (by linarith) hL'
        (mul_nonneg ha.le (by linarith)) (by linarith)) he₁
  · calc
      _ ≤ (1+r) * (a*(1+34*t)) + a*t :=
        add_le_add (mul_le_mul_of_nonneg_left hU' (add_nonneg zero_le_one hr)) he₁
      _ ≤ (1+t) * (a*(1+34*t)) + a*t := by gcongr
      _ = a * ((1+t)*(1+34*t) + t) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith only [hgoal, ht, ht₂]) ha.le
  · calc
      _ ≤ (1+t) * (a*(1+34*t))^2 + 2*(a^2*t) := by gcongr
      _ = a^2 * ((1+t)*(1+34*t)^2 + 2*t) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith only [hgoal, ht, ht₂, ht₃]) (sq_nonneg _)

/-- The forcing mass is positive. The stopped lower and upper masses, with
relative perturbation and leakage, have relative error at most N⁻⁸ in the
indicated directions. The same upper estimate holds for the pair mass. -/
theorem forcing_relative_bounds {n : ℕ} {p θ r : ℝ} (hn : 100 ≤ n)
    (hp : 5/16 ≤ p) (hp' : p ≤ 1/3) (hθ : represents (n+2) p θ)
    (hw : weightedFlags n 5 (forcing n p) 25 p θ * ((n:ℝ)+2)^18 ≤
      10 * binMass n (forcing n p) p)
    (hr : 0 ≤ r) (hr' : r ≤ 1 / ((n:ℝ)+2)^10) :
    let N := (n:ℝ)+2
    let a := binMass n (forcing n p) p
    let L := tree n 5 (forcing n p) 25 p θ .lower (mass θ)
    let U := tree n 5 (forcing n p) 25 p θ .upper (mass θ)
    0 < a ∧
    a * (1 - 1 / N^8) ≤ (1-r)*L - leak (n+2) ∧
    (1+r)*U + leak (n+2) ≤ a * (1 + 1 / N^8) ∧
    (1+r)*U^2 + 2*leak (n+2) ≤ a^2 * (1 + 1 / N^8) := by
  have hp₀ : 0 < p := by linarith
  have ha := lt_of_lt_of_le (pow_pos hp₀ n) (pow_le_forcing_binMass hn hp hp')
  have hN : 102 ≤ (n:ℝ)+2 := by exact_mod_cast (show 102 ≤ n+2 by omega)
  have hl := (binMass_terminal_certain hn hp hp' hθ).1
  have hu := (binMass_terminal_possible hn hp hp' hθ).2
  have ref := tree_reference n (forcing n p) p θ hn hp' hθ
  have hrad (l : ℕ) (x : ℝ) : radius l * x = x / (2:ℝ)^l := by unfold radius; ring
  simp only [hrad] at hl hu
  have he : leak (n+2) ≤ (binMass n (forcing n p) p)^2 / ((n:ℝ)+2)^10 := by
    unfold leak
    simpa only [Nat.cast_add, Nat.cast_ofNat] using noise_leakage_le_forcing_binMass_sq hn hp hp'
  refine ⟨ha, relative_bounds hN ha (binMass_le_one _ _ hp₀.le (by linarith))
    (upper_mass_nonneg ..) ?_ ?_ hw he hr hr'⟩
  · exact (sub_le_sub hl le_rfl).trans ref.1
  · exact ref.2.trans (add_le_add hu le_rfl)

end NormalityChecker.Phase104
end
