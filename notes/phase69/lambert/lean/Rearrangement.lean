import Expansion

namespace Five
noncomputable section
open scoped Classical
open LambertDigits.Resonance.ZeroBlocks

/-- The actual Lambert sum. The index restriction precedes geometric expansion. -/
def named (s : Case) (B : ℕ) : ℝ :=
  ∑' n : ℕ+, if restrictIndex s (n:ℕ) then
      1 / ((B:ℝ)^(n:ℕ) + if plus s then 1 else -1) else 0

def term (s : Case) (z : ℝ) (p : ℕ+ × ℕ+) : ℝ :=
  (weight s p.1.val : ℝ) * (sign s p.2.val : ℝ) * z^(p.1.val*p.2.val)

theorem abs_term (s : Case) {z : ℝ} (hz : ‖z‖ < 1) :
    Summable (term s z) := by
  have h : Summable (fun p : ℕ+ × ℕ+ => z^(p.1.val*p.2.val)) := by
    simpa using summable_prod_mul_pow 0 hz
  apply h.norm.of_norm_bounded
  intro p
  simp only [term,weight,sign,ArithmeticFunction.coe_mk,Int.cast_ite,
    Int.cast_neg,Int.cast_one,Int.cast_zero]
  split_ifs <;> simp

theorem reindex (s : Case) {z : ℝ} (hz : ‖z‖ < 1) :
    ∑' p, term s z p = ∑' n : ℕ+, ((raw s).coeff n.val : ℝ)*z^n.val := by
  have hs := (sigmaAntidiagonalEquivProd.summable_iff).2 (abs_term s hz)
  rw [← sigmaAntidiagonalEquivProd.tsum_eq]
  refine (Summable.tsum_sigma hs).trans ?_
  apply tsum_congr
  intro n
  rw [← coefficient_identity s n.pos.ne',divCoeff,ArithmeticFunction.mul_apply,
    Int.cast_sum,Finset.sum_mul,tsum_fintype]
  rw [← (n:ℕ).divisorsAntidiagonal.sum_attach]
  apply Finset.sum_congr rfl
  intro j _
  have hj := (Nat.mem_divisorsAntidiagonal.mp j.property).1
  change (weight s j.val.1:ℝ) * (sign s j.val.2:ℝ) * z^(j.val.1*j.val.2) =
    ((weight s j.val.1 * sign s j.val.2:ℤ):ℝ) * z^n.val
  rw [Int.cast_mul,hj]

theorem sign_succ (s : Case) (n : ℕ) :
    (sign s (n+1) : ℝ) = (if plus s then (-1:ℝ) else 1)^n := by
  have par : 2 ∣ n+1 ↔ ¬Even n := by rw [even_iff_two_dvd]; omega
  simp only [sign,ArithmeticFunction.coe_mk,Nat.succ_ne_zero,↓reduceIte,
    Int.cast_ite,Int.cast_neg,Int.cast_one,par]
  by_cases h : plus s = true
  · simp only [h,true_and,↓reduceIte,neg_one_pow_eq_ite]
    split_ifs <;> rfl
  · simp [h]

theorem row (s : Case) {B : ℕ} (hB : 2 ≤ B) (n : ℕ+) :
    ∑' m : ℕ+, term s (1/(B:ℝ)) (n,m) =
      if restrictIndex s n.val then
        1/((B:ℝ)^n.val + if plus s then 1 else -1) else 0 := by
  let z := (1/(B:ℝ))^n.val
  let a : ℝ := if plus s then -1 else 1
  have hb : (1:ℝ) < B := by exact_mod_cast (show 1 < B by omega)
  have hb' : (1:ℝ) < (B:ℝ)^n.val := one_lt_pow₀ hb n.pos.ne'
  have hz : ‖a*z‖ < 1 := by
    have one : ‖a‖ = 1 := by unfold a; split <;> simp
    rw [norm_mul,one,one_mul,Real.norm_of_nonneg (by unfold z; positivity)]
    dsimp [z]
    rw [div_pow,one_pow]
    exact (div_lt_one (by positivity)).2 hb'
  have geom := tsum_geometric_of_norm_lt_one hz
  have hw : (weight s n.val:ℝ) = if restrictIndex s n.val then 1 else 0 := by
    simp [weight,n.pos.ne']
  calc
    _ = ∑' m : ℕ, (weight s n.val:ℝ) * z * (a*z)^m := by
      unfold term
      rw [tsum_pnat_eq_tsum_succ (f:=fun k => (weight s n.val:ℝ) * (sign s k:ℝ) *
        (1/(B:ℝ))^(n.val*k))]
      apply tsum_congr
      intro m
      rw [sign_succ, pow_mul, pow_succ, mul_pow]
      dsimp only [z,a]
      ring
    _ = _ := by
      rw [tsum_mul_left,geom,hw]
      have hp : (B:ℝ)^n.val ≠ 0 := by positivity
      dsimp only [z,a]
      rw [div_pow,one_pow]
      generalize (B:ℝ)^n.val = t at hp hb' ⊢
      have h1 : t - 1 ≠ 0 := by linarith
      have h2 : t + 1 ≠ 0 := by linarith
      have h3 : t + -1 ≠ 0 := by linarith
      split_ifs <;> simp only [zero_mul,one_mul] <;>
        first | rfl | (rw [one_div,one_div, ← mul_inv_rev]; congr 1; field_simp; ring)

theorem series_identity (s : Case) {B : ℕ} (hB : 2 ≤ B) :
    seriesValue B (raw s).coeff = named s B := by
  have h : (1:ℝ) < B := by exact_mod_cast (show 1 < B by omega)
  have hz : ‖1/(B:ℝ)‖ < 1 := by
    rw [Real.norm_of_nonneg (by positivity), div_lt_one (by positivity)]
    exact h
  have r := reindex s hz
  rw [(abs_term s hz).tsum_prod] at r
  simp_rw [row s hB,one_div,inv_pow,← div_eq_mul_inv] at r
  simpa only [seriesValue,named,one_div] using r.symm

#print axioms coefficient_identity
#print axioms series_identity
end
end Five
