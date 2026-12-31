module

public import NormalityChecker.Phase100QuadraticSize
public import NormalityChecker.Phase96SlotScheduler

/-!
# Conditional height bound for the steered mixed trace

A polynomial bound on the quartic multiplier is an assumption throughout.
Enlarging the horizon in the Phase 100 index estimate absorbs the multiplier,
while the Phase 99 hit count still uses the original horizon.
-/

@[expose] public section
set_option autoImplicit false
noncomputable section

namespace NormalityChecker.Phase101QuarticHeight
open Phase93Range Phase96Cost Phase98Quadratic Phase99Mixed

variable {x : ℝ} (D : NormNegOneUnitData x)

private lemma multiplier_bound {C d N q : ℕ} (hq : q ≤ C * N ^ d) :
    4 * (D.A : ℝ) * q ≤
      (4 * (D.A : ℝ)) ^ ((C + d + 1) * (1 + Nat.clog 2 (N + 1))) := by
  let l := Nat.clog 2 (N + 1)
  have hn : N + 1 ≤ 2 ^ l := Nat.le_pow_clog (by decide) _
  have hq' : q ≤ 2 ^ (C + l * d) := by
    rw [pow_add, pow_mul]
    exact hq.trans (Nat.mul_le_mul (Nat.lt_two_pow_self (n := C)).le
      (Nat.pow_le_pow_left (by omega) _))
  have ha : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
  have h : (2 : ℝ) ≤ 4 * D.A := by linarith
  calc
    _ ≤ 4 * (D.A : ℝ) * (4 * (D.A : ℝ)) ^ (C + l * d) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      exact (show (q : ℝ) ≤ 2 ^ (C + l * d) by exact_mod_cast hq').trans
        (pow_le_pow_left₀ (by norm_num) h _)
    _ ≤ _ := by
      rw [← pow_succ']
      apply pow_le_pow_right₀ (by linarith)
      change C + l * d + 1 ≤ (C + d + 1) * (1 + l)
      nlinarith

private lemma base_height {N q k M j t : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hk : Odd k) (hm : 1 ≤ M) (hj : 4 * (D.A : ℝ) * q ≤ 2 ^ (j * M))
    (hz : D.u ^ k ≤ 2 ^ (t * M)) :
    bitLen (D.base q k (scale N)) ≤ (j + 2 * t + 1) * M * N := by
  let m := scale N
  let z := D.u ^ k
  have hm' : N ≤ m := scale_ge N
  have hm'' : m ≤ 2 * N := by unfold m scale; omega
  have hz₁ : 1 ≤ z := one_le_pow₀ D.one_lt_u.le
  have hz₂ : z ≤ z ^ m := by
    simpa using (pow_le_pow_right₀ hz₁ (show 1 ≤ m by omega))
  have hp : 1 ≤ z ^ m := one_le_pow₀ hz₁
  obtain ⟨hb, he⟩ := D.base_spec hq hk (scale_even N)
  have hh : (D.base q k m : ℝ) < 2 ^ ((j + 2 * t + 1) * M * N) := by
    unfold m
    rw [he]
    calc
      _ ≤ 4 * (D.A : ℝ) * q * z ^ m := by
        rw [show 4 * (D.A : ℝ) * q * z ^ m = D.A * (q : ℝ) * (4 * z ^ m) by ring]
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        change z - z⁻¹ + z ^ m + (z ^ m)⁻¹ ≤ 4 * z ^ m
        linarith [inv_le_one_of_one_le₀ hp, show 0 ≤ z⁻¹ by positivity]
      _ ≤ (2 : ℝ) ^ (j * M) * (2 ^ (t * M)) ^ m :=
        mul_le_mul hj (pow_le_pow_left₀ (by positivity) hz m) (by positivity) (by positivity)
      _ < _ := by
        rw [← pow_mul, ← pow_add]
        apply pow_lt_pow_right₀ (by norm_num)
        have h₁ := Nat.mul_le_mul_left (t * M) hm''
        have h₂ := Nat.mul_le_mul_left (j * M) (show 1 ≤ N by omega)
        nlinarith [show 0 < M * N by positivity]
  have hh' : D.base q k m < 2 ^ ((j + 2 * t + 1) * M * N) := by exact_mod_cast hh
  have hlo := (bitLen_spec_and_log2 (show 0 < D.base q k m from lt_of_lt_of_le
    (by decide : 0 < 2) hb)).2.1
  have := (pow_lt_pow_iff_right₀ (by decide : 1 < (2 : ℕ))).mp (hlo.trans_lt hh')
  unfold m at this
  omega

/-- Conditional composition with a polynomial one-sided quartic return bound. -/
theorem steered_height_of_polynomial_return
    (hs : ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
      0 < Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  obtain ⟨C, d, hs⟩ := hs
  obtain ⟨r, hr⟩ := pow_unbounded_of_one_lt (D.u ^ 2 * (32 * |x - D.xbar| + 1))
    (by norm_num : (1 : ℝ) < 2)
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (4 * (D.A : ℝ)) (by norm_num : (1 : ℝ) < 2)
  refine ⟨(j + 2 * (r + j + 1) + 1) * (C + d + 1), ?_⟩
  intro N hN
  obtain ⟨q, hq, hsize, hs'⟩ := hs N (by omega)
  let L := (C + d + 1) * (1 + Nat.clog 2 (N + 1))
  let M := L * N
  have hL : 1 ≤ L := by unfold L; exact Nat.succ_le_of_lt (by positivity)
  have hM : N ≤ M := Nat.le_mul_of_pos_left _ hL
  have hq' : 4 * (D.A : ℝ) * q ≤ (4 * (D.A : ℝ)) ^ L := multiplier_bound D hsize
  obtain ⟨k, hk, he, hz⟩ := Phase100QuadraticSize.NormNegOneUnitData.bounded_index D
    (r := r) (show 2 ≤ M by omega) (hr.le.trans (pow_le_pow_right₀ (by norm_num) (by omega))) hj.le
  refine ⟨_, (D.base_spec hq hk (scale_even N)).1, ?_, ?_⟩
  · have hj' : 4 * (D.A : ℝ) * q ≤ 2 ^ (j * M) := by
      rw [pow_mul]
      exact hq'.trans ((pow_le_pow_left₀ (by positivity) hj.le L).trans
        (pow_le_pow_right₀ (one_le_pow₀ (by norm_num)) (Nat.le_mul_of_pos_right _ (by omega))))
    exact (base_height D hN hq hk (by omega : 1 ≤ M) hj' hz).trans (by unfold M L; exact le_of_eq (by ring))
  have hn : (5 : ℝ) ≤ N := by exact_mod_cast hN
  have hp : (0 : ℝ) < N := by linarith
  have hu := D.u_pos
  have he' : |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / D.u ^ k < 1 / (32 * (N : ℝ)) := by
    have hnm : (N : ℝ) ≤ M := by exact_mod_cast hM
    refine lt_of_le_of_lt ?_ (he.trans_le (one_div_le_one_div_of_le (by positivity) ?_))
    · unfold M
      rw [pow_mul]
      gcongr
    · gcongr
  have hw : 2 * (1 / (16 * (N : ℝ))) ≤ 1 := by field_simp; linarith
  have hd := discrepancy_of_hits (by omega : 1 ≤ N) (by positivity) hw
    (extraHits_subset hN) (D.steered_hits hN hq hk hs' he')
  have hc : 3 * (N : ℝ) + 1 ≤ 4 * (extraHits N).card := by
    exact_mod_cast (show 3 * N + 1 ≤ 4 * (extraHits N).card by
      rw [residue_count]; split <;> omega)
  refine lt_of_le_of_lt ?_ hd
  field_simp
  linarith

theorem sqrt_two_steered_height_of_polynomial_return
    (hs : ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
      0 < Int.fract (-12 * (Real.sqrt 2) * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (Real.sqrt 2) * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N := by
  apply steered_height_of_polynomial_return sqrtTwoUnit
  simpa only [show sqrtTwoUnit.A = 1 from rfl, Nat.cast_one, one_pow, mul_one] using hs

theorem phi_steered_height_of_polynomial_return
    (hs : ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
      0 < Int.fract (-12 * phi * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * phi * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b phi N := by
  apply steered_height_of_polynomial_return phiUnit
  simpa only [show phiUnit.A = 1 from rfl, Nat.cast_one, one_pow, mul_one] using hs

end NormalityChecker.Phase101QuarticHeight
end
