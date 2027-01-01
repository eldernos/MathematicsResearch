module

public import NormalityChecker.Phase103FlagTilt
public import NormalityChecker.Phase103FlagMass
public import NormalityChecker.Phase103FlagIntegral
public import NormalityChecker.Phase103FlagGrid
public import NormalityChecker.Phase103FlagTerminal

/-! The two integrated flag estimates. These refer to product length,
not the probability of a discrepancy event under the Fourier law. -/
@[expose] public section
noncomputable section
open Finset Real NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase103

/-- The original, unexpanded leaf integrals, with their scalar weights. -/
def weightedFlags (n a h D : ℕ) (v θ : ℝ) : ℝ :=
  ∑ x : Row n a, leafProducts θ (cut v θ) h D (terminal (n+2)-a) a x
    (fun i => hatIntegral θ (x i))

/-- The integer labels represent exactly the possible, certain and
ambiguous memberships of the enlarged supports at every usable level. -/
def represents (N : ℕ) (v θ : ℝ) : Prop :=
  let δ := 1 / (N : ℝ)^12
  δ < θ ∧ θ < radius (terminal N) - δ ∧
  (∀ k : ℤ, δ < |v - (θ + k * radius (terminal N))|) ∧
  ∀ l ≤ terminal N, ∀ x : Grid l,
    (possible (cut v θ l) x ↔ ∃ z ∈ gridSupport θ δ x, arcHit v z) ∧
    (certain (cut v θ l) x ↔ ∀ z ∈ gridSupport θ δ x, arcHit v z) ∧
    (active (cut v θ l) x ↔ (∃ z ∈ gridSupport θ δ x, arcHit v z) ∧
      ∃ z ∈ gridSupport θ δ x, ¬ arcHit v z)

private lemma optimizer {p t : ℝ} (hp : 0 < p) (hp' : p < 1/2) (ht : 0 ≤ t)
    (hq : p * exp t = (p+1/2)*(1+p*(exp t-1))) :
    bernoulliKL (p+1/2) p = t*(p+1/2) - log (1+p*(exp t-1)) := by
  let z := 1+p*(exp t-1)
  have hz : 0 < z := by
    have := sub_nonneg.mpr (one_le_exp ht)
    unfold z
    positivity
  have hi : (p+1/2)/p = exp t/z := by
    rw [div_eq_div_iff hp.ne' hz.ne']
    exact hq.symm.trans (mul_comm _ _)
  have hj : (1-(p+1/2))/(1-p) = 1/z := by
    rw [div_eq_div_iff (by linarith : 1-p ≠ 0) hz.ne']
    unfold z
    linarith
  unfold bernoulliKL
  rw [hi, hj, log_div (exp_pos _).ne' hz.ne', log_exp, log_div one_ne_zero hz.ne', log_one]
  unfold z
  ring

private lemma mass_eq (n a h D : ℕ) {v θ : ℝ} (ha : 1 ≤ a) (hv : v ≤ 1)
    (hθ : 0 ≤ θ) :
    weightedFlags n a h D v θ = flagMass n a (terminal (n+2)-a) (cut v θ) h D :=
  leafProducts_eq_flagMass n a _ h D ha hv hθ

/-- For n retained sites, N = n+2. The same optimizer works at every
horizon. Both estimates apply to the actual integer forcing threshold. -/
theorem forcing_flags :
    ∃ p : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧
      bernoulliKL (p+1/2) p = bernoulliRateI (1/2) ∧
      ∀ n : ℕ, 100 ≤ n → ∃ θ : ℝ, represents (n+2) p θ ∧
        weightedFlags n 5 (forcing n p) 25 p θ * ((n:ℝ)+2)^18 ≤
          10 * binMass n (forcing n p) p ∧
        weightedFlags n 5 (forcing n p) 25 p θ * ((n:ℝ)+2)^24 ≤
          10 * exp (28/3 - ((n:ℝ)+2)*bernoulliRateI (1/2)) := by
  obtain ⟨p,t,hl,hu,ht,ht',_,hs,hq,hi,_⟩ := optimal_tilt
  have hp : 0 < p := by linarith
  have hp' : p < 1 := by linarith
  refine ⟨p,hl,hu,(optimizer hp (by linarith) ht hq).trans hi.symm,?_⟩
  intro n hn
  obtain ⟨θ, hθ⟩ := exists_grid_translation (N := n+2) (by omega) hp hp'
  have hθ' : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  refine ⟨θ,hθ,?_⟩
  rw [mass_eq _ _ _ _ (by decide) hp'.le hθ']
  refine ⟨relative_flag n p θ t hn hl hu hθ' ht ht' hs hq, ?_⟩
  have hh : ((n:ℝ)+2)*(p+1/2)-4 ≤ forcing n p := by
    unfold forcing
    push_cast
    linarith [Nat.lt_floor_add_one (((n:ℝ)+2)*(p+1/2))]
  have he := exponential_flag n 5 (forcing n p) 25 p θ t _ hp.le hp'.le hθ' ht
    (schedule_25 hp.le ht ht' hs hq hl) hi.le hh
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (n:ℝ)+2)
  rw [mul_assoc, ← pow_succ, show 24+1 = (25:ℕ) by decide]
  refine he.trans ?_
  rw [mul_right_comm 10]
  gcongr
  linarith

/-- The covering arc need not be the optimizer. Its error is compared
with the common exponential scale, not with that arc's own binomial tail. -/
theorem covering_flags (n : ℕ) (hn : 100 ≤ n) (v : ℝ) (hv : 0 < v) (hv' : v < 1) :
    ∃ θ : ℝ, represents (n+2) v θ ∧
      weightedFlags n 7 (covering n v) 100 v θ * ((n:ℝ)+2)^99 ≤
        10 * exp (28/3 - ((n:ℝ)+2)*bernoulliRateI (1/2)) := by
  obtain ⟨_,t,_,_,ht,ht',he,_,_,_,hi⟩ := optimal_tilt
  obtain ⟨θ, hθ⟩ := exists_grid_translation (N := n+2) (by omega) hv hv'
  have hθ' : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  refine ⟨θ,hθ,?_⟩
  rw [mass_eq _ _ _ _ (by decide) hv'.le hθ']
  have h := exponential_flag n 7 (covering n v) 100 v θ t _ hv.le hv'.le hθ' ht
    (schedule_100 hv.le ht he) (hi v hv.le hv'.le) (Nat.le_ceil _)
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (n:ℝ)+2)
  rw [mul_assoc, ← pow_succ, show 99+1 = (100:ℕ) by decide]
  refine h.trans ?_
  rw [mul_right_comm 10]
  gcongr
  linarith

end NormalityChecker.Phase103
end
