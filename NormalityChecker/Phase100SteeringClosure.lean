module

public import NormalityChecker.Phase99OppositeNorms
public import NormalityChecker.Phase99WeylSteering

/-!
# Strict extreme discrepancy by signed fourth-power steering

For each horizon the multiplier and base may change. The open fractional-part
window is qualitative. No size bound or one-sided discrepancy estimate follows here.
-/

@[expose] public section
set_option autoImplicit false

open NormalityChecker.Phase98Quadratic NormalityChecker.Phase99OppositeNorms
open NormalityChecker.Phase99Weyl

namespace NormalityChecker.Phase100Steering

variable {x : ℝ}

section Records

variable {D : QuadraticUnitData x} {O : QuadraticOrderData D}

private theorem quartic_irrational (hx : Irrational x) {d A : ℕ} (hd : 1 ≤ d) (hA : 1 ≤ A) :
    Irrational (12 * (d : ℝ) ^ 4 * (A : ℝ) ^ 4 * x) := by
  have hc : 12 * (d : ℤ) ^ 4 * (A : ℤ) ^ 4 ≠ 0 := by positivity
  have hi := hx.intCast_mul hc
  push_cast at hi
  exact hi

/-- The opposite-norm polynomial has negative fourth central coefficient. -/
theorem oppositeNorm_strict (W : OppositeNormData O) (hx : Irrational x)
    {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  have hi : Irrational (-12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x) := by
    simpa only [neg_mul] using (quartic_irrational hx W.one_le_d D.one_le_A).neg
  have hpos : 0 < N := by omega
  obtain ⟨q, hq, hs⟩ := exists_small_fract_fourth hi (w := 1 / (32 * (N : ℝ))) (by positivity)
  exact W.conditional_steered_discrepancy hN hq hs

/-- The norm −2 autocorrelation has positive fourth central coefficient. -/
theorem normNegTwo_strict (W : NormNegTwoData O) (hx : Irrational x)
    {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  have hi := quartic_irrational hx W.one_le_d D.one_le_A
  have hpos : 0 < N := by omega
  obtain ⟨q, hq, hs⟩ := exists_small_fract_fourth hi (w := 1 / (32 * (N : ℝ))) (by positivity)
  exact W.conditional_steered_discrepancy hN hq hs

private theorem irrational_sqrt34 : Irrational (Real.sqrt 34) := by
  simpa using (irrational_sqrt_natCast_iff (n := 34)).mpr (by
    rintro ⟨k, hk⟩
    rcases le_or_gt k 5 with h | h
    · nlinarith
    · nlinarith [show 6 ≤ k by omega])

/-- The element 3 + √34 has norm −25. -/
theorem sqrt34_strict {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 34) N :=
  oppositeNorm_strict sqrt34OppNormFive irrational_sqrt34 hN

/-- A second proof for √34 using 5 + √34 of norm −9. -/
theorem sqrt34_strict_three {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 34) N :=
  oppositeNorm_strict sqrt34OppNormThree irrational_sqrt34 hN

/-- The element 1 + √3 has norm −2. -/
theorem sqrt3_strict {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 3) N :=
  normNegTwo_strict sqrt3NormNegTwo (by simpa using Nat.prime_three.irrational_sqrt) hN

end Records

/-! ## The order ℤ[√D] and targets with a common denominator -/

section Coordinates

variable {D A : ℕ} {m n : ℤ}

/-- Construct compatible unit and order data, retaining the generator for norm witnesses. -/
theorem exists_sqrt_order (hD : 2 ≤ D) (hns : ¬ IsSquare D) (hA : 1 ≤ A)
    (he : (A : ℝ) * x = m + n * Real.sqrt D) :
    ∃ U : QuadraticUnitData x, ∃ O : QuadraticOrderData U,
      O.τ = 0 ∧ O.ω = Real.sqrt D := by
  have hpos : 0 < (D : ℤ) := by omega
  have hsq : ¬ IsSquare (D : ℤ) := mt Int.isSquare_natCast_iff.mp hns
  obtain ⟨a, b, hab, hb⟩ := Pell.exists_of_not_isSquare hpos hsq
  have hp : |a| ^ 2 - (D : ℤ) * |b| ^ 2 = 1 := by rw [sq_abs, sq_abs]; exact hab
  have hb₁ : 1 ≤ |b| := Int.one_le_abs hb
  have ha : 2 ≤ |a| := by
    by_contra! h
    have : |a| ≤ 1 := by omega
    nlinarith [abs_nonneg a]
  let w := Real.sqrt D
  have hw : w ^ 2 = (D : ℝ) := Real.sq_sqrt (by positivity)
  have hw' : w ^ 2 = ((0 : ℤ) : ℝ) * w - ((-(D : ℤ) : ℤ) : ℝ) := by
    simpa using hw
  have hwpos : 0 < w := Real.sqrt_pos.mpr (by positivity)
  let u := |(a : ℝ)| + |(b : ℝ)| * w
  have hu : 1 < u := by
    have ha' : (2 : ℝ) ≤ |(a : ℝ)| := by exact_mod_cast ha
    dsimp [u]
    linarith [mul_nonneg (abs_nonneg (b : ℝ)) hwpos.le]
  have hui : u⁻¹ = |(a : ℝ)| - |(b : ℝ)| * w := by
    have hp' : |(a : ℝ)| ^ 2 - D * |(b : ℝ)| ^ 2 = 1 := by exact_mod_cast hp
    apply inv_eq_of_mul_eq_one_right
    dsimp [u]
    linear_combination hp' - |(b : ℝ)| ^ 2 * hw
  have huO : InOrder 0 w (u, u⁻¹) := by
    refine ⟨|a|, |b|, ?_⟩
    rw [hui]
    ext <;> dsimp [u] <;> push_cast <;> ring
  let y : ℝ := (m - n * w) / A
  have hy : (A : ℝ) * y = m - n * w := by unfold y; field_simp
  have hxO : InOrder 0 w ((A : ℝ) * x, (A : ℝ) * y) := by
    refine ⟨m, n, ?_⟩
    rw [he, hy]
    simp [w, sub_eq_add_neg]
  obtain ⟨s₀, hs₀⟩ := hxO.trace_int
  obtain ⟨s₁, hs₁⟩ := (hxO.mul hw' huO).trace_int
  let U := QuadraticUnitData.ofInitial (x := x) A hA y u hu (2 * |a|) (by omega)
    (by rw [hui]; dsimp [u]; push_cast; ring) s₀ s₁
    (by rw [← hs₀]; unfold ptrace; dsimp; ring)
    (by rw [← hs₁]; unfold ptrace; dsimp; ring)
  exact ⟨U, ⟨0, -(D : ℤ), w, hw', by push_cast; positivity, huO, hxO⟩, rfl, rfl⟩

private theorem coordinate_irrational (hns : ¬ IsSquare D) (hn : n ≠ 0)
    (he : (A : ℝ) * x = m + n * Real.sqrt D) : Irrational x := by
  apply Irrational.of_natCast_mul A
  rw [he]
  exact ((irrational_sqrt_natCast_iff.mpr hns).intCast_mul hn).intCast_add m

private theorem integral_pair (D : ℕ) (p q : ℤ) :
    ∃ z : QuadPair, InOrder 0 (Real.sqrt D) z ∧ z.1 * z.2 = ((p ^ 2 - D * q ^ 2 : ℤ) : ℝ) := by
  refine ⟨(p + q * Real.sqrt D, p - q * Real.sqrt D), ⟨p, q, ?_⟩, ?_⟩
  · simp [sub_eq_add_neg]
  · dsimp
    push_cast
    linear_combination -(q : ℝ) ^ 2 * Real.sq_sqrt (Nat.cast_nonneg D)

/-- Rational norm −1, with both the target and the norm witness in explicit coordinates. -/
theorem quadratic_strict_of_norm_neg_one (hD : 2 ≤ D) (hns : ¬ IsSquare D)
    (hA : 1 ≤ A) (hn : n ≠ 0) (he : (A : ℝ) * x = m + n * Real.sqrt D)
    {a b d : ℤ} (hd : 1 ≤ d) (heq : a ^ 2 - D * b ^ 2 = -(d ^ 2))
    {N : ℕ} (hN : 5 ≤ N) :
    ∃ B : ℕ, 2 ≤ B ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy B x N := by
  obtain ⟨U, O, hτ, hω⟩ := exists_sqrt_order hD hns hA he
  obtain ⟨z, hz, hnorm⟩ := integral_pair D a b
  rw [heq] at hnorm
  let W : OppositeNormData O := {
    α := z
    d := d.toNat
    one_le_d := by omega
    alpha_inOrder := by rwa [hτ, hω]
    alpha_norm := by
      rw [Int.toNat_of_nonneg (by omega : 0 ≤ d)]
      ext <;> dsimp <;> push_cast at hnorm ⊢
      · exact hnorm
      · rwa [mul_comm] }
  exact oppositeNorm_strict W (coordinate_irrational hns hn he) hN

/-- If z has norm −2r² then t = z/r and h = t²/2 admit the common denominator 2r². -/
private theorem norm_neg_two_data {U : QuadraticUnitData x} (O : QuadraticOrderData U)
    {z : QuadPair} (hz : InOrder O.τ O.ω z) {r : ℤ} (hr : 1 ≤ r)
    (hnorm : z.1 * z.2 = -2 * (r : ℝ) ^ 2) : Nonempty (NormNegTwoData O) := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast (show 0 < r by omega)
  let t : QuadPair := (z.1 / r, z.2 / r)
  have ht : t.1 * t.2 = -2 := by
    dsimp [t]
    rw [div_mul_div_comm, hnorm, ← sq]
    field_simp
  have ht₀ : t.1 ≠ 0 := by
    intro h
    rw [h, zero_mul] at ht
    norm_num at ht
  let d := 2 * r.toNat ^ 2
  have hd : (d : ℝ) = 2 * (r : ℝ) ^ 2 := by
    have hrn : (r.toNat : ℝ) = r := by exact_mod_cast Int.toNat_of_nonneg (by omega : 0 ≤ r)
    unfold d
    push_cast
    rw [hrn]
  have hdPair : (d : QuadPair) = (2 * (r : ℝ) ^ 2, 2 * (r : ℝ) ^ 2) :=
    Prod.ext hd hd
  refine ⟨⟨t, (t.1 ^ 2 / 2, t.2 ^ 2 / 2), d, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩⟩
  · have : 0 < r.toNat := by omega
    exact Nat.one_le_iff_ne_zero.mpr (by unfold d; positivity)
  · ext <;> dsimp
    · exact ht
    · rwa [mul_comm]
  · ext <;> dsimp
    · linear_combination t.1 / 2 * ht
    · linear_combination t.2 / 2 * ht
  · ext <;> dsimp <;> linear_combination (t.1 * t.2 - 2) / 4 * ht
  · exact div_pos (sq_pos_of_ne_zero ht₀) (by norm_num)
  · have he : (d : QuadPair) * t = ((2 * r : ℤ) : QuadPair) * z := by
      rw [hdPair]
      ext <;> dsimp [t] <;> push_cast <;> field_simp
    rw [he]
    exact (InOrder.intCast _ _ _).mul O.omega_sq hz
  · have he : (d : QuadPair) * (t.1 ^ 2 / 2, t.2 ^ 2 / 2) = z * z := by
      rw [hdPair]
      ext <;> dsimp [t] <;> field_simp
    rw [he]
    exact hz.mul O.omega_sq hz

/-- Rational norm −2, with no separate assumption about the autocorrelation coefficients. -/
theorem quadratic_strict_of_norm_neg_two (hD : 2 ≤ D) (hns : ¬ IsSquare D)
    (hA : 1 ≤ A) (hn : n ≠ 0) (he : (A : ℝ) * x = m + n * Real.sqrt D)
    {p q r : ℤ} (hr : 1 ≤ r) (heq : p ^ 2 - D * q ^ 2 = -2 * r ^ 2)
    {N : ℕ} (hN : 5 ≤ N) :
    ∃ B : ℕ, 2 ≤ B ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy B x N := by
  obtain ⟨U, O, hτ, hω⟩ := exists_sqrt_order hD hns hA he
  obtain ⟨z, hz, hnorm⟩ := integral_pair D p q
  rw [heq] at hnorm
  push_cast at hnorm
  obtain ⟨W⟩ := norm_neg_two_data O (by rwa [hτ, hω]) hr hnorm
  exact normNegTwo_strict W (coordinate_irrational hns hn he) hN

/-- Square-root specialization of the rational norm −1 criterion. -/
theorem sqrt_strict_of_norm_neg_one (hD : 2 ≤ D) (hns : ¬ IsSquare D)
    {a b d : ℤ} (hd : 1 ≤ d) (heq : a ^ 2 - D * b ^ 2 = -(d ^ 2))
    {N : ℕ} (hN : 5 ≤ N) :
    ∃ B : ℕ, 2 ≤ B ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy B (Real.sqrt D) N :=
  quadratic_strict_of_norm_neg_one (m := 0) (n := 1) hD hns le_rfl one_ne_zero (by simp) hd heq hN

/-- Square-root specialization of the rational norm −2 criterion. -/
theorem sqrt_strict_of_norm_neg_two (hD : 2 ≤ D) (hns : ¬ IsSquare D)
    {p q r : ℤ} (hr : 1 ≤ r) (heq : p ^ 2 - D * q ^ 2 = -2 * r ^ 2)
    {N : ℕ} (hN : 5 ≤ N) :
    ∃ B : ℕ, 2 ≤ B ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy B (Real.sqrt D) N :=
  quadratic_strict_of_norm_neg_two (m := 0) (n := 1) hD hns le_rfl one_ne_zero (by simp) hr heq hN

end Coordinates
end NormalityChecker.Phase100Steering
