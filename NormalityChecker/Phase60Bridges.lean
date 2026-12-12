module

public import NormalityChecker.Phase57TernaryCarry
public import NormalityChecker.SharpTranslation
import NormalityChecker.LambertDisjunctivity

/-! # Ternary parity, nine shifted comparisons, and finite discrepancy -/

@[expose] public section

open Finset

namespace NormalityChecker.Phase60Bridges

open ClassicalDigitBounds Phase57TernaryCarry SimpleNormalityKernel SharpTranslation
  DiscrepancyGeometry

noncomputable section

open scoped Classical

/-- The digit at fractional position `p`, with position 1 immediately after the radix point. -/
abbrev baseDigit (b p : ℕ) (x : ℝ) : ℕ := wordAt b 1 x (p - 1)

/-- Least nonnegative square residue of the companion prefix at cut `n`. -/
def companionRemainder (n : ℕ) : ℕ := sqrtFivePrefix n ^ 2 % (3 ^ n)

theorem companion_remainder_normalized (n : ℕ) :
    sqrtFiveSquareResidue n = (companionRemainder n : ℝ) / (3 : ℝ)^n := by
  simp [sqrtFiveSquareResidue, companionRemainder]

/-- Integral quadratic norm of the companion prefix. -/
def companionNorm (n : ℕ) : ℤ := 5 * ((3 : ℤ) ^ n) ^ 2 - (sqrtFivePrefix n : ℤ) ^ 2

/-- The branch of the residue map containing the companion tail. -/
def companionBranch (n : ℕ) : ℤ := (companionNorm n + companionRemainder n) / (3 : ℤ) ^ n

private theorem fract_mul_int (a : ℤ) (x : ℝ) :
    Int.fract ((a : ℝ) * Int.fract x) = Int.fract ((a : ℝ) * x) := by
  rw [show Int.fract x = x - (⌊x⌋ : ℤ) from rfl, mul_sub, ← Int.cast_mul,
    Int.fract_sub_intCast]

private theorem companion_floor_real (n : ℕ) :
    (sqrtFivePrefix n : ℝ) = (3 : ℝ)^n * Real.sqrt 5 - shift 3 (Real.sqrt 5) n := by
  unfold sqrtFivePrefix shift
  rw [← Int.cast_natCast, Int.natCast_floor_eq_floor (by positivity), Int.fract]
  simp

/-- Coupling the two integer prefixes also couples the two fractional tails. -/
theorem companion_floor_carry (n : ℕ) :
    let P := ⌊(3 : ℝ)^n * goldenRatio⌋
    let c := ⌊2 * shift 3 goldenRatio n⌋
    (sqrtFivePrefix n : ℤ) = 2 * P - (3 : ℤ)^n + c ∧
      0 ≤ c ∧ c ≤ 1 ∧ shift 3 (Real.sqrt 5) n = 2 * shift 3 goldenRatio n - c := by
  dsimp only
  let x := (3 : ℝ)^n * goldenRatio
  let u := shift 3 goldenRatio n
  have hx : x = u + (⌊x⌋ : ℤ) := (Int.fract_add_floor x).symm
  have he : (3 : ℝ)^n * Real.sqrt 5 = 2 * u + ((2 * ⌊x⌋ - (3 : ℤ)^n : ℤ) : ℝ) := by
    push_cast
    have hφ : 2 * goldenRatio = 1 + Real.sqrt 5 := by unfold goldenRatio; ring
    dsimp [x] at hx
    linear_combination -(3 : ℝ)^n * hφ + 2 * hx
  have hc : 0 ≤ ⌊2 * u⌋ ∧ ⌊2 * u⌋ ≤ 1 := by
    obtain ⟨hl, hu⟩ := shift_mem 3 goldenRatio n
    exact ⟨Int.floor_nonneg.mpr (by linarith), by
      have h : ⌊2 * u⌋ < (2 : ℤ) := Int.floor_lt.mpr (by norm_num; linarith)
      omega⟩
  refine ⟨?_, hc.1, hc.2, ?_⟩
  · unfold sqrtFivePrefix
    rw [Int.natCast_floor_eq_floor (by positivity), he, Int.floor_add_intCast]
    ring
  · change Int.fract ((3 : ℝ)^n * Real.sqrt 5) = 2 * u - (⌊2 * u⌋ : ℤ)
    rw [he, Int.fract_add_intCast, Int.fract]

/-- The exact norm, expressed in terms of the companion tail. -/
theorem companion_norm_eq (n : ℕ) :
    (companionNorm n : ℝ) =
      2 * Real.sqrt 5 * (3 : ℝ)^n * shift 3 (Real.sqrt 5) n - shift 3 (Real.sqrt 5) n ^ 2 := by
  unfold companionNorm
  push_cast
  rw [companion_floor_real]
  have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  linear_combination -((3 : ℝ)^n)^2 * hs

/-- The residue equals the branch multiple of `3^n` minus the norm. -/
theorem companion_remainder_eq (n : ℕ) :
    (companionRemainder n : ℤ) = companionBranch n * (3 : ℤ)^n - companionNorm n := by
  let Q : ℕ := 3 ^ n
  let S := sqrtFivePrefix n
  have hdiv : (S : ℤ)^2 = (S^2 % Q : ℕ) + (Q : ℤ) * ((S^2 / Q : ℕ) : ℤ) := by
    exact_mod_cast (Nat.mod_add_div (S^2) Q).symm
  have hQ : (Q : ℤ) ≠ 0 := by positivity
  have hcast : (Q : ℤ) = (3 : ℤ)^n := by simp [Q]
  unfold companionBranch companionNorm companionRemainder
  rw [← hcast]
  change (S^2 % Q : ℕ) = (5 * (Q : ℤ)^2 - (S : ℤ)^2 + (S^2 % Q : ℕ)) / (Q : ℤ) *
    (Q : ℤ) - (5 * (Q : ℤ)^2 - (S : ℤ)^2)
  rw [show 5 * (Q : ℤ)^2 - (S : ℤ)^2 + (S^2 % Q : ℕ) =
    (5 * (Q : ℤ) - ((S^2 / Q : ℕ) : ℤ)) * (Q : ℤ) by linear_combination -hdiv,
    Int.mul_ediv_cancel _ hQ]
  linear_combination -hdiv

/-- The residue parity is the branch parity minus the carry parity. -/
theorem companion_branch_parity (n : ℕ) :
    let c := ⌊2 * shift 3 goldenRatio n⌋
    (companionRemainder n : ℤ) % 2 = (companionBranch n - c) % 2 := by
  dsimp only
  have hq : (3 : ℤ)^n % 2 = 1 := by
    induction n with
    | zero => decide
    | succ n ih => rw [pow_succ, Int.mul_emod, ih]; decide
  have hs := (companion_floor_carry n).1
  have hs' : (sqrtFivePrefix n : ℤ) % 2 = (⌊2 * shift 3 goldenRatio n⌋ - 1) % 2 := by
    rw [hs, Int.add_emod, Int.sub_emod, hq, Int.mul_emod]
    norm_num
    omega
  have hd : companionNorm n % 2 = ⌊2 * shift 3 goldenRatio n⌋ % 2 := by
    simp only [companionNorm, pow_two]
    rw [Int.sub_emod, Int.mul_emod 5, Int.mul_emod ((3 : ℤ)^n), hq,
      Int.mul_emod (sqrtFivePrefix n : ℤ), hs']
    let c := ⌊2 * shift 3 goldenRatio n⌋
    have hc : (c - 1) % 2 = 1 - c % 2 := by omega
    change (1 % 2 * (1 * 1 % 2) % 2 - ((c-1)%2 * ((c-1)%2)) % 2) % 2 = c % 2
    rw [hc]
    have h : c % 2 = 0 ∨ c % 2 = 1 := by omega
    rcases h with h | h <;> rw [h] <;> decide
  conv_lhs => rw [companion_remainder_eq, Int.sub_emod, Int.mul_emod, hq, hd, mul_one,
    Int.emod_emod]
  exact (Int.sub_emod _ _ _).symm

private theorem companion_tail_cases {n : ℕ} (hn : 4 ≤ n)
    (hl : 4 / 81 ≤ sqrtFiveSquareResidue n) (hu : sqrtFiveSquareResidue n ≤ 1 / 2) :
    let v := shift 3 (Real.sqrt 5) n
    let j := companionBranch n
    (j = 1 ∧ 1/9 < v ∧ v < 2/9) ∨ (j = 2 ∧ 1/3 < v ∧ v < 4/9) ∨
      (j = 3 ∧ 5/9 < v ∧ v < 2/3) ∨ (j = 4 ∧ 7/9 < v ∧ v < 8/9) := by
  dsimp only
  let q : ℝ := (3 : ℝ)^n
  let v := shift 3 (Real.sqrt 5) n
  let j := companionBranch n
  have hq : 81 ≤ q := by
    dsimp [q]
    exact_mod_cast (show 81 ≤ (3 : ℕ)^n from Nat.pow_le_pow_right (by decide : 0 < 3) hn)
  have hq0 : 0 < q := by linarith
  obtain ⟨hv0, hv1⟩ : 0 ≤ v ∧ v < 1 := shift_mem 3 (Real.sqrt 5) n
  have he := companion_norm_eq n
  have hj := congrArg (fun z : ℤ => (z : ℝ)) (companion_remainder_eq n)
  push_cast at hj
  have hjr : (j : ℝ) = 2 * Real.sqrt 5 * v - v^2 / q + sqrtFiveSquareResidue n := by
    unfold sqrtFiveSquareResidue
    rw [Nat.cast_pow]
    change (j : ℝ) = 2 * Real.sqrt 5 * v - v^2 / q + (companionRemainder n : ℝ) / q
    field_simp [hq0.ne']
    change (companionNorm n : ℝ) = 2 * Real.sqrt 5 * q * v - v^2 at he
    change (companionRemainder n : ℝ) = (j : ℝ) * q - (companionNorm n : ℝ) at hj
    linarith only [he, hj]
  have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hs0 := Real.sqrt_nonneg 5
  have hsl : (447/100 : ℝ) ≤ 2 * Real.sqrt 5 := by nlinarith
  have hsu : 2 * Real.sqrt 5 ≤ (4473/1000 : ℝ) := by nlinarith
  have hlow : (447/100 : ℝ) * v - 1/81 ≤ 2 * Real.sqrt 5 * v - v^2 / q := by
    have hsq : v^2 ≤ 1 := by nlinarith [mul_nonneg hv0 (sub_nonneg.mpr hv1.le)]
    have : v^2 / q ≤ 1/81 := (div_le_iff₀ hq0).mpr (by linarith)
    linarith [mul_le_mul_of_nonneg_right hsl hv0]
  have hupp : 2 * Real.sqrt 5 * v - v^2 / q ≤ (4473/1000 : ℝ) * v := by
    linarith [mul_le_mul_of_nonneg_right hsu hv0, div_nonneg (sq_nonneg v) hq0.le]
  have hj0 : (0 : ℝ) < j := by linarith
  have hj5 : (j : ℝ) < 5 := by linarith
  have hj1 : (1 : ℤ) ≤ j := by exact_mod_cast hj0
  have hj5' : j < 5 := by exact_mod_cast hj5
  change (j = 1 ∧ 1/9 < v ∧ v < 2/9) ∨ (j = 2 ∧ 1/3 < v ∧ v < 4/9) ∨
    (j = 3 ∧ 5/9 < v ∧ v < 2/3) ∨ (j = 4 ∧ 7/9 < v ∧ v < 8/9)
  interval_cases j <;> norm_num at hjr ⊢ <;> constructor <;> linarith

private theorem ternary_digits {x : ℝ} {n w : ℕ} (hw : wordAt 3 2 x n = w) :
    (baseDigit 3 (n + 1) x, baseDigit 3 (n + 2) x) = (w / 3, w % 3) := by
  have hp := LambertDisjunctivity.wordAt_prefix (b := 3) (by decide) x n 1 1
  have hs := LambertDisjunctivity.wordAt_suffix (b := 3) (by decide) x n 1 1
  change wordAt 3 1 x n = wordAt 3 2 x n / 3 at hp
  change wordAt 3 1 x (n + 1) = wordAt 3 2 x n % 3 at hs
  simp only [baseDigit, Nat.add_sub_cancel, show ∀ k : ℕ, k + 2 - 1 = k + 1 by omega]
  rw [hp, hs, hw]

private theorem ternary_word_of_band {n w : ℕ}
    (hl : (w : ℝ) ≤ 9 * shift 3 goldenRatio n) (hu : 9 * shift 3 goldenRatio n < w + 1) :
    wordAt 3 2 goldenRatio n = w := by
  unfold wordAt
  norm_num only [Nat.cast_ofNat, pow_succ, pow_zero, one_mul, show (3 : ℝ) * 3 = 9 by norm_num]
  exact (Nat.floor_eq_iff (by positivity [(shift_mem 3 goldenRatio n).1])).mpr ⟨hl, hu⟩

/-- The branch and carry determine the allowed two-trit words in the wide band. -/
theorem goldenRatio_wide_band_words {n : ℕ} (hn : 4 ≤ n)
    (hl : 4 / 81 ≤ sqrtFiveSquareResidue n) (hu : sqrtFiveSquareResidue n ≤ 1 / 2) :
    let j := companionBranch n
    let c := ⌊2 * shift 3 goldenRatio n⌋
    let w := wordAt 3 2 goldenRatio n
    (j = 1 ∧ ((c = 0 ∧ w = 0) ∨ (c = 1 ∧ 3 ≤ w ∧ w ≤ 5))) ∨
    (j = 2 ∧ ((c = 0 ∧ w = 1) ∨ (c = 1 ∧ w = 6))) ∨
    (j = 3 ∧ ((c = 0 ∧ w = 2) ∨ (c = 1 ∧ w = 7))) ∨
    (j = 4 ∧ ((c = 0 ∧ 3 ≤ w ∧ w ≤ 5) ∨ (c = 1 ∧ w = 8))) := by
  let c := ⌊2 * shift 3 goldenRatio n⌋
  let u := shift 3 goldenRatio n
  let v := shift 3 (Real.sqrt 5) n
  change (companionBranch n = 1 ∧ ((c = 0 ∧ _) ∨ (c = 1 ∧ _))) ∨
    (companionBranch n = 2 ∧ ((c = 0 ∧ _) ∨ (c = 1 ∧ _))) ∨
    (companionBranch n = 3 ∧ ((c = 0 ∧ _) ∨ (c = 1 ∧ _))) ∨
    (companionBranch n = 4 ∧ ((c = 0 ∧ _) ∨ (c = 1 ∧ _)))
  obtain ⟨_, hc0, hc1, hv⟩ := companion_floor_carry n
  change 0 ≤ c at hc0
  change c ≤ 1 at hc1
  change v = 2 * u - c at hv
  have hc : c = 0 ∨ c = 1 := by omega
  have hφ : 0 ≤ 9 * u := mul_nonneg (by norm_num) (shift_mem 3 goldenRatio n).1
  have hband (h₁ : (3 : ℝ) ≤ 9 * u) (h₂ : 9 * u < 6) :
      3 ≤ wordAt 3 2 goldenRatio n ∧ wordAt 3 2 goldenRatio n ≤ 5 := by
    unfold wordAt
    norm_num only [Nat.cast_ofNat, pow_succ, pow_zero, one_mul, show (3 : ℝ) * 3 = 9 by norm_num]
    exact ⟨(Nat.le_floor_iff hφ).mpr (by exact h₁),
      Nat.lt_succ_iff.mp ((Nat.floor_lt hφ).mpr (by exact h₂))⟩
  obtain ⟨h, hv₀, hv₁⟩ | ⟨h, hv₀, hv₁⟩ | ⟨h, hv₀, hv₁⟩ | ⟨h, hv₀, hv₁⟩ :=
    companion_tail_cases hn hl hu
  all_goals change (_ < v) at hv₀; change (v < _) at hv₁
  · left
    refine ⟨h, hc.imp (fun hc => ⟨hc, ?_⟩) (fun hc => ⟨hc, ?_⟩)⟩
    · rw [hc, Int.cast_zero] at hv
      exact ternary_word_of_band (by norm_num; linarith) (by norm_num; linarith)
    · rw [hc, Int.cast_one] at hv
      exact hband (by linarith) (by linarith)
  · right; left
    refine ⟨h, hc.imp (fun hc => ⟨hc, ?_⟩) (fun hc => ⟨hc, ?_⟩)⟩ <;>
      rw [hc] at hv <;> norm_num at hv <;>
      exact ternary_word_of_band (by norm_num; linarith) (by norm_num; linarith)
  · right; right; left
    refine ⟨h, hc.imp (fun hc => ⟨hc, ?_⟩) (fun hc => ⟨hc, ?_⟩)⟩ <;>
      rw [hc] at hv <;> norm_num at hv <;>
      exact ternary_word_of_band (by norm_num; linarith) (by norm_num; linarith)
  · right; right; right
    refine ⟨h, hc.imp (fun hc => ⟨hc, ?_⟩) (fun hc => ⟨hc, ?_⟩)⟩
    · rw [hc, Int.cast_zero] at hv
      exact hband (by linarith) (by linarith)
    · rw [hc, Int.cast_one] at hv
      exact ternary_word_of_band (by norm_num; linarith) (by norm_num; linarith)

/-- In the wide band, the next two golden-ratio trits contain 1 exactly when the
companion square remainder is even. -/
theorem goldenRatio_wide_band_parity {n : ℕ} (hn : 4 ≤ n)
    (hl : 4 / 81 ≤ sqrtFiveSquareResidue n) (hu : sqrtFiveSquareResidue n ≤ 1 / 2) :
    (baseDigit 3 (n + 1) goldenRatio = 1 ∨ baseDigit 3 (n + 2) goldenRatio = 1) ↔
      Even (companionRemainder n) := by
  let w := wordAt 3 2 goldenRatio n
  have hd := ternary_digits (n := n) (x := goldenRatio) (w := w) rfl
  have hp := companion_branch_parity n
  rw [Nat.even_iff]
  have he : (companionRemainder n : ℤ) % 2 = (companionRemainder n % 2 : ℕ) := by norm_cast
  change (companionRemainder n : ℤ) % 2 = _ at hp
  rw [he] at hp
  have h₁ := congrArg Prod.fst hd
  have h₂ := congrArg Prod.snd hd
  dsimp only at h₁ h₂
  rw [h₁, h₂]
  rcases goldenRatio_wide_band_words hn hl hu with h | h | h | h <;>
    rcases h with ⟨hj, ⟨hc, hw⟩ | ⟨hc, hw⟩⟩ <;>
    rw [hj, hc] at hp <;> norm_num at hp <;> change _ at hw <;> omega

/-- The four odd-remainder branches and their exact ordered pairs of next trits. -/
theorem goldenRatio_wide_band_odd {n : ℕ} (hn : 4 ≤ n)
    (hl : 4 / 81 ≤ sqrtFiveSquareResidue n) (hu : sqrtFiveSquareResidue n ≤ 1 / 2)
    (ho : Odd (companionRemainder n)) :
    let pair := (baseDigit 3 (n + 1) goldenRatio, baseDigit 3 (n + 2) goldenRatio)
    (companionBranch n = 1 ∧ pair = (0, 0)) ∨
    (companionBranch n = 2 ∧ pair = (2, 0)) ∨
    (companionBranch n = 3 ∧ pair = (0, 2)) ∨
    (companionBranch n = 4 ∧ pair = (2, 2)) := by
  dsimp only
  rw [Nat.odd_iff] at ho
  have hp := companion_branch_parity n
  have hmod : (companionRemainder n : ℤ) % 2 = 1 := by exact_mod_cast ho
  change (companionRemainder n : ℤ) % 2 = _ at hp
  rw [hmod] at hp
  rcases goldenRatio_wide_band_words hn hl hu with h | h | h | h <;>
    rcases h with ⟨hj, ⟨hc, hw⟩ | ⟨hc, hw⟩⟩ <;>
    rw [hj, hc] at hp <;> norm_num at hp
  · exact Or.inl ⟨hj, ternary_digits hw⟩
  · exact Or.inr (Or.inl ⟨hj, ternary_digits hw⟩)
  · exact Or.inr (Or.inr (Or.inl ⟨hj, ternary_digits hw⟩))
  · exact Or.inr (Or.inr (Or.inr ⟨hj, ternary_digits hw⟩))

private theorem companion_prefix_of_squares {n s : ℕ}
    (hl : s^2 ≤ 5 * (3^n)^2) (hu : 5 * (3^n)^2 < (s+1)^2) : sqrtFivePrefix n = s := by
  unfold sqrtFivePrefix
  apply (Nat.floor_eq_iff (by positivity)).mpr
  have h : ((3 : ℝ)^n * Real.sqrt 5)^2 = 5 * ((3 : ℝ)^n) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (by norm_num), mul_comm]
  exact ⟨(sq_le_sq₀ (by positivity) (by positivity)).mp (by rw [h]; exact_mod_cast hl),
    (sq_lt_sq₀ (by positivity) (by positivity)).mp (by rw [h]; exact_mod_cast hu)⟩

/-- A genuine odd wide-band hit, in branch 1. -/
theorem goldenRatio_wide_band_at_four :
    sqrtFiveSquareResidue 4 = 37 / 81 ∧ companionRemainder 4 = 37 ∧
      (baseDigit 3 5 goldenRatio, baseDigit 3 6 goldenRatio) = (0, 0) := by
  have hs : sqrtFivePrefix 4 = 181 := companion_prefix_of_squares (by decide) (by decide)
  have hr : sqrtFiveSquareResidue 4 = 37 / 81 := by norm_num [sqrtFiveSquareResidue, hs]
  have ht : companionRemainder 4 = 37 := by norm_num [companionRemainder, hs]
  have hj : companionBranch 4 = 1 := by norm_num [companionBranch, companionNorm, ht, hs]
  refine ⟨hr, ht, ?_⟩
  have h := goldenRatio_wide_band_odd (n := 4) (by decide) (by rw [hr]; norm_num)
    (by rw [hr]; norm_num) (by rw [ht]; decide)
  simpa [hj] using h

/-- A genuine even wide-band hit. -/
theorem goldenRatio_wide_band_at_five :
    sqrtFiveSquareResidue 5 = 90 / 243 ∧ companionRemainder 5 = 90 ∧
      (baseDigit 3 6 goldenRatio = 1 ∨ baseDigit 3 7 goldenRatio = 1) := by
  have hs : sqrtFivePrefix 5 = 543 := companion_prefix_of_squares (by decide) (by decide)
  have hr : sqrtFiveSquareResidue 5 = 90 / 243 := by norm_num [sqrtFiveSquareResidue, hs]
  have ht : companionRemainder 5 = 90 := by norm_num [companionRemainder, hs]
  exact ⟨hr, ht, (goldenRatio_wide_band_parity (n := 5) (by decide) (by rw [hr]; norm_num)
    (by rw [hr]; norm_num)).mpr (by rw [ht]; decide)⟩

/-- The four-branch bound requires the wide-band hypothesis. -/
theorem companion_branch_at_forty_seven : companionBranch 47 = 5 := by
  have hs : sqrtFivePrefix 47 = 59454396347751471662035 :=
    companion_prefix_of_squares (by decide) (by decide)
  norm_num [companionBranch, companionNorm, companionRemainder, hs]

/-! ## Nine shifted comparisons -/

/-- First greedy base-4 digit, with the terminating convention. -/
def d4 (t : ℝ) : ℕ := ⌊4 * Int.fract t⌋.toNat

/-- The greedy digit match for the `j`-th ninth shift on row `n`. -/
def shiftMatch (u v₀ : ℝ) (n j : ℕ) : Prop :=
  let g := Int.fract (v₀ + (4 : ℝ)^n * j / 9)
  d4 (3 * g) = d4 (u - g)

private theorem d4_floor_mod (t : ℝ) : d4 t = (⌊4 * t⌋ % 4).toNat := by
  unfold d4
  have h : 4 * Int.fract t = 4 * t + ((-4 * ⌊t⌋ : ℤ) : ℝ) := by
    rw [Int.fract]; push_cast; ring
  rw [h, Int.floor_add_intCast, Int.emod_def]
  congr 1
  have hf : ⌊4 * t⌋ / 4 = ⌊t⌋ := by
    have h₀ := Int.floor_le t
    have h₁ := Int.lt_floor_add_one t
    have hl : 4 * ⌊t⌋ ≤ ⌊4 * t⌋ := Int.le_floor.mpr (by push_cast; linarith)
    have hu : ⌊4 * t⌋ < 4 * (⌊t⌋ + 1) := Int.floor_lt.mpr (by push_cast; linarith)
    omega
  omega

private theorem shiftMatch_lift {u v₀ : ℝ} {n j : ℕ} {y : ℝ}
    (hy : Int.fract (v₀ + (4 : ℝ)^n * j / 9) = Int.fract y)
    (h : ⌊4 * (3 * y)⌋ % 4 = ⌊4 * (u - y)⌋ % 4) : shiftMatch u v₀ n j := by
  unfold shiftMatch
  rw [hy]
  dsimp only
  have hl : 3 * Int.fract y = 3 * y - ((3 * ⌊y⌋ : ℤ) : ℝ) := by
    rw [Int.fract]; push_cast; ring
  have hr : u - Int.fract y = u - y + (⌊y⌋ : ℤ) := by rw [Int.fract]; ring
  have h₁ : 4 * (3 * Int.fract y) = 4 * (3 * y) + ((-12 * ⌊y⌋ : ℤ) : ℝ) := by
    rw [hl]; push_cast; ring
  have h₂ : 4 * (u - Int.fract y) = 4 * (u - y) + ((4 * ⌊y⌋ : ℤ) : ℝ) := by
    rw [hr]; push_cast; ring
  rw [d4_floor_mod, d4_floor_mod, h₁, h₂, Int.floor_add_intCast, Int.floor_add_intCast]
  congr 1
  omega

private theorem ninth_residue (n : ℕ) (z : ℤ) :
    ∃ j : ℕ, j < 9 ∧ (4 : ℤ)^(n + 1) * (j : ℤ) ≡ z [ZMOD 9] := by
  let q : ℤ := (7 : ℤ)^(n + 1) * z
  let j := (q % 9).toNat
  have hj : (j : ℤ) = q % 9 := Int.toNat_of_nonneg (Int.emod_nonneg _ (by decide))
  refine ⟨j, ?_, ?_⟩
  · have h := Int.emod_lt_of_pos q (by decide : (0 : ℤ) < 9)
    exact_mod_cast (show (j : ℤ) < 9 by omega)
  · have hq : (j : ℤ) ≡ q [ZMOD 9] := by
      change (j : ℤ) % 9 = q % 9
      simp [hj]
    have hinv : (4 * 7 : ℤ) ≡ 1 [ZMOD 9] := by decide
    calc
      (4 : ℤ)^(n + 1) * (j : ℤ) ≡ (4 : ℤ)^(n + 1) * q [ZMOD 9] :=
        hq.mul_left _
      _ = ((4 * 7 : ℤ)^(n + 1)) * z := by
        change 4 ^ (n+1) * (7 ^ (n+1) * z) = ((4 * 7 : ℤ)^(n+1)) * z
        rw [mul_pow, mul_assoc]
      _ ≡ 1 ^ (n + 1) * z [ZMOD 9] := (hinv.pow _).mul_right _
      _ = z := by simp

private theorem match_of_projected_shift {u v₀ : ℝ} {n j : ℕ} {z : ℤ}
    (hj : (4 : ℤ)^(n + 1) * (j : ℤ) ≡ z [ZMOD 9])
    {δ : ℝ} (hδ : δ = (36 * v₀ - 9 * u + z) / 36)
    (h₁ : -Int.fract (3 * u) < 12 * δ) (h₂ : 12 * δ < 1 - Int.fract (3 * u))
    (h₃ : -Int.fract (3 * u) < -4 * δ) (h₄ : -4 * δ < 1 - Int.fract (3 * u)) :
    shiftMatch u v₀ n j := by
  obtain ⟨k, hk⟩ := Int.modEq_iff_dvd.mp hj.symm
  have hkr := congrArg (fun a : ℤ => (a : ℝ)) hk
  push_cast at hkr
  let y := (u + (k : ℝ)) / 4 + δ
  have hy : v₀ + (4 : ℝ)^n * j / 9 = y := by
    rw [pow_succ] at hkr
    dsimp [y]
    rw [hδ]
    linarith only [hkr]
  apply shiftMatch_lift (y := y) (by rw [hy])
  have h₀ := Int.fract_add_floor (3 * u)
  have hleft : ⌊4 * (3 * y)⌋ = ⌊3 * u⌋ + 3*k := by
    apply Int.floor_eq_iff.mpr
    dsimp [y]; push_cast
    exact ⟨by linarith only [h₀, h₁], by linarith only [h₀, h₂]⟩
  have hright : ⌊4 * (u - y)⌋ = ⌊3 * u⌋ - k := by
    apply Int.floor_eq_iff.mpr
    dsimp [y]; push_cast
    exact ⟨by linarith only [h₀, h₃], by linarith only [h₀, h₄]⟩
  rw [hleft, hright]
  omega

/-- Every row at distance at least `1/5` from the third lattice has two matching shifts. -/
theorem nine_shift_covering (u v₀ : ℝ) (n : ℕ) (hu : 1 / 5 ≤ distInt (3 * u)) :
    2 ≤ ((range 9).filter (fun j => shiftMatch u v₀ n j)).card := by
  let f := Int.fract (3 * u)
  have hf : 1/5 ≤ f ∧ 1/5 ≤ 1 - f := le_min_iff.mp hu
  let a := max (-3 * f) (-9 * (1-f))
  let c := min (3 * (1-f)) (9 * f)
  have hw : a + 2 < c := by
    dsimp [a, c]
    rw [show max (-3*f) (-9*(1-f)) + 2 = max (-3*f+2) (-9*(1-f)+2) by
      rcases le_total (-3*f) (-9*(1-f)) with h | h
      · rw [max_eq_right h, max_eq_right (show -3*f+2 ≤ -9*(1-f)+2 by linarith)]
      · rw [max_eq_left h, max_eq_left (show -9*(1-f)+2 ≤ -3*f+2 by linarith)]]
    simp only [lt_min_iff, max_lt_iff]
    exact ⟨⟨by linarith, by linarith [hf.2]⟩, ⟨by linarith [hf.1], by linarith⟩⟩
  let q := 36 * v₀ - 9 * u
  let z := ⌊a - q⌋ + 1
  have hz₀ : a < q + (z : ℝ) := by dsimp [z]; push_cast; linarith [Int.lt_floor_add_one (a-q)]
  have hz₂ : q + (z + 1 : ℤ) < c := by
    dsimp [z]; push_cast; linarith [Int.floor_le (a-q)]
  have hm (s : ℤ) (hs₀ : a < q + s) (hs₁ : q + s < c) :
      ∃ j : ℕ, j ∈ (range 9).filter (fun j => shiftMatch u v₀ n j) ∧
        (4 : ℤ)^(n+1) * (j : ℤ) ≡ s [ZMOD 9] := by
    obtain ⟨j, hj, hjmod⟩ := ninth_residue n s
    refine ⟨j, mem_filter.mpr ⟨mem_range.mpr hj, ?_⟩, hjmod⟩
    apply match_of_projected_shift hjmod (δ := (q + s) / 36) rfl
    · linarith only [lt_of_le_of_lt (le_max_left (-3 * f) (-9 * (1-f))) hs₀]
    · linarith only [hs₁.trans_le (min_le_left (3 * (1-f)) (9 * f))]
    · linarith only [hs₁.trans_le (min_le_right (3 * (1-f)) (9 * f))]
    · linarith only [lt_of_le_of_lt (le_max_right (-3 * f) (-9 * (1-f))) hs₀]
  obtain ⟨i, hi, hi'⟩ := hm z hz₀ (by push_cast at hz₂; linarith)
  obtain ⟨j, hj, hj'⟩ := hm (z+1) (by push_cast; linarith) hz₂
  have hne : i ≠ j := by
    rintro rfl
    have hh := hi'.symm.trans hj'
    change z % 9 = (z+1) % 9 at hh
    omega
  have hc := card_le_card (show {i, j} ⊆ (range 9).filter (fun j => shiftMatch u v₀ n j) by
    intro t ht
    rcases (by simpa only [mem_insert, mem_singleton] using ht : t = i ∨ t = j) with rfl | rfl
    · exact hi
    · exact hj)
  simpa [hne] using hc

private theorem separated_row (n : ℕ) (X : ℝ) :
    distInt (3 * Int.fract ((4 : ℝ)^n * X)) = distInt (3 * (4 : ℝ)^n * X) := by
  unfold distInt
  rw [show 3 * (4 : ℝ)^n * X = 3 * ((4 : ℝ)^n * X) by ring]
  congr 1 <;> rw [show (3 : ℝ) = ((3 : ℤ) : ℝ) by norm_num, fract_mul_int]

private theorem sum_matches (I : Finset ℕ) (X S : ℝ) (e : ℕ → ℕ) :
    2 * (I.filter (fun n => 1 / 5 ≤ distInt (3 * (4 : ℝ)^n * X))).card ≤
      ∑ j ∈ range 9, (I.filter (fun n => shiftMatch (shift 4 X n) (shift 4 S n) (e n) j)).card := by
  have h (n : ℕ) : (if 1 / 5 ≤ distInt (3 * (4 : ℝ)^n * X) then 2 else 0) ≤
      ((range 9).filter (fun j => shiftMatch (shift 4 X n) (shift 4 S n) (e n) j)).card := by
    split_ifs with h
    · apply nine_shift_covering
      rwa [show shift 4 X n = Int.fract ((4 : ℝ)^n * X) by simp [shift], separated_row]
    · exact Nat.zero_le _
  simpa only [card_filter, mul_sum, mul_ite, mul_one, mul_zero, sum_comm (s := range 9) (t := I)]
    using (sum_le_sum (s := I) (fun n _ => h n))

/-- Summing over the nine comparison columns with ninth shifts in row coordinates. -/
theorem nine_shift_covering_sum (I : Finset ℕ) (X S : ℝ) :
    2 * (I.filter (fun n => 1 / 5 ≤ distInt (3 * (4 : ℝ)^n * X))).card ≤
      ∑ j ∈ range 9, (I.filter (fun n => shiftMatch (shift 4 X n) (shift 4 S n) 0 j)).card :=
  sum_matches I X S (fun _ => 0)

/-- The same estimate for the nine fixed real shifts `S+j/9`. -/
theorem nine_shift_covering_sum_fixed (I : Finset ℕ) (X S : ℝ) :
    2 * (I.filter (fun n => 1 / 5 ≤ distInt (3 * (4 : ℝ)^n * X))).card ≤
      ∑ j ∈ range 9, (I.filter (fun n =>
        d4 (3 * shift 4 (S + (j : ℝ)/9) n) = d4 (shift 4 X n - shift 4 (S + (j : ℝ)/9) n))).card := by
  have he (j n : ℕ) : shift 4 (S + (j : ℝ)/9) n =
      Int.fract (shift 4 S n + (4 : ℝ)^n * j / 9) := by
    unfold shift
    push_cast
    rw [show (4 : ℝ)^n * (S + (j : ℝ)/9) =
        Int.fract ((4 : ℝ)^n * S) + (4 : ℝ)^n * j / 9 + (⌊(4 : ℝ)^n * S⌋ : ℤ) by
      linarith only [Int.fract_add_floor ((4 : ℝ)^n * S)]]
    rw [Int.fract_add_intCast]
  refine (sum_matches I X S id).trans_eq (sum_congr rfl (fun j _ => ?_))
  congr 1
  apply filter_congr
  intro n _
  rw [he, shiftMatch, id_eq]

/-- A fixed shift receives at least the ceiling of two ninths of the separated rows. -/
theorem nine_shift_covering_max (I : Finset ℕ) (X S : ℝ) :
    ∃ j : ℕ, j < 9 ∧ 2 * (I.filter (fun n => 1 / 5 ≤ distInt (3 * (4 : ℝ)^n * X))).card ≤
      9 * (I.filter (fun n =>
        d4 (3 * shift 4 (S + (j : ℝ)/9) n) = d4 (shift 4 X n - shift 4 (S + (j : ℝ)/9) n))).card := by
  let C (j : ℕ) := (I.filter (fun n =>
    d4 (3 * shift 4 (S + (j : ℝ)/9) n) = d4 (shift 4 X n - shift 4 (S + (j : ℝ)/9) n))).card
  obtain ⟨j, hj, hjmax⟩ := exists_max_image (range 9) C (by simp)
  refine ⟨j, mem_range.mp hj, (nine_shift_covering_sum_fixed I X S).trans ?_⟩
  calc
    ∑ i ∈ range 9, C i ≤ ∑ _i ∈ range 9, C j := sum_le_sum (fun i hi => hjmax i hi)
    _ = 9 * C j := by simp

/-- Equality in the separation hypothesis, with precisely shifts 0 and 7 matching. -/
theorem nine_shift_covering_sharp :
    distInt (3 * (1/15 : ℝ)) = 1/5 ∧
      (range 9).filter (fun j => shiftMatch (1/15) (1/80) 0 j) = {0, 7} := by
  constructor
  · unfold distInt
    rw [show 3 * (1/15 : ℝ) = 1/5 by norm_num, Int.fract_eq_self.mpr (by constructor <;> norm_num)]
    norm_num
  · ext j
    simp only [mem_filter, mem_range, mem_insert, mem_singleton]
    by_cases hj : j < 9
    · interval_cases j <;> norm_num [shiftMatch, d4_floor_mod, Int.fract]
    · omega

/-- The sharp example attains the lower bound of two matching shifts. -/
theorem nine_shift_covering_sharp_card :
    ((range 9).filter (fun j => shiftMatch (1/15) (1/80) 0 j)).card = 2 := by
  rw [nine_shift_covering_sharp.2]
  decide

/-! ## Finite discrepancy on short arcs -/

private def orbitLift (b : ℕ) (x a : ℝ) (n : ℕ) : ℝ :=
  a + Int.fract ((b : ℝ)^n * x - a)

private def outside (b : ℕ) (x a l : ℝ) (N : ℕ) : ℕ :=
  ((range N).filter (fun n => ¬ orbitLift b x a n ≤ a + l)).card

private theorem orbitLift_spec (b : ℕ) (x a : ℝ) (n : ℕ) :
    orbitLift b x a n = (b : ℝ)^n * x - (⌊(b : ℝ)^n * x - a⌋ : ℤ) := by
  unfold orbitLift Int.fract
  ring

private theorem orbitLift_ge (b : ℕ) (x a : ℝ) (n : ℕ) : a ≤ orbitLift b x a n :=
  le_add_of_nonneg_right (Int.fract_nonneg _)

private theorem fract_orbitLift (b : ℕ) (x a : ℝ) (n : ℕ) :
    Int.fract (orbitLift b x a n) = shift b x n := by
  rw [orbitLift_spec, Int.fract_sub_intCast]
  rfl

private theorem arcCount_lift (b : ℕ) (x a l : ℝ) (N : ℕ) :
    arcCount (shift b x) a l N =
      ((range N).filter (fun n => orbitLift b x a n < a + l)).card := by
  unfold arcCount
  congr 1
  apply filter_congr
  intro n _
  have h : shift b x n - a = ((b : ℝ)^n * x - a) - (⌊(b : ℝ)^n * x⌋ : ℤ) := by
    unfold shift Int.fract
    ring
  rw [h, Int.fract_sub_intCast]
  change Int.fract ((b : ℝ)^n * x - a) < l ↔ a + Int.fract ((b : ℝ)^n * x - a) < a + l
  exact (add_lt_add_iff_left a).symm

private theorem deficit_le_closed_cost (b : ℕ) (x a l : ℝ) {N : ℕ}
    (hN : 0 < N) (hl : 0 ≤ l) :
    1 - radixDiscrepancy b x N ≤ l + (outside b x a l N : ℝ) / N := by
  rw [radixDiscrepancy_eq_sampleDisc]
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  by_cases h : 1 ≤ l
  · linarith [sampleDisc_nonneg (shift b x) N, div_nonneg (Nat.cast_nonneg (outside b x a l N)) hNr.le]
  apply le_of_forall_pos_le_add
  intro ε hε
  let d := min ε ((1-l)/2)
  have hd : 0 < d := lt_min hε (by linarith)
  have hdε : d ≤ ε := min_le_left _ _
  have hd₁ : l + d ≤ 1 := by linarith [min_le_right ε ((1-l)/2)]
  have hcount := arc_le (shift_mem b x) hN a (show 0 ≤ l + d by linarith) hd₁
  rw [arcCount_lift] at hcount
  have hsum := card_filter_add_card_filter_not (s := range N) (fun n => orbitLift b x a n ≤ a+l)
  rw [card_range] at hsum
  change ((range N).filter (fun n => orbitLift b x a n ≤ a+l)).card + outside b x a l N = N at hsum
  have hle : ((range N).filter (fun n => orbitLift b x a n ≤ a+l)).card ≤
      ((range N).filter (fun n => orbitLift b x a n < a+(l+d))).card :=
    card_le_card (fun n hn => mem_filter.mpr ⟨(mem_filter.mp hn).1, by
      linarith [(mem_filter.mp hn).2]⟩)
  have hsumr := congrArg (fun n : ℕ => (n : ℝ)) hsum
  push_cast at hsumr
  have hler : (((range N).filter (fun n => orbitLift b x a n ≤ a+l)).card : ℝ) ≤
      (((range N).filter (fun n => orbitLift b x a n < a+(l+d))).card : ℝ) := by exact_mod_cast hle
  have hin := div_le_div_of_nonneg_right hler hNr.le
  have he : (N : ℝ) / N = 1 := div_self hNr.ne'
  have hadd : (((range N).filter (fun n => orbitLift b x a n ≤ a+l)).card : ℝ) / N +
      (outside b x a l N : ℝ) / N = 1 := by rw [← add_div, hsumr, he]
  linarith [le_abs_self (((range N).filter (fun n => orbitLift b x a n < a + (l+d))).card /
    (N : ℝ) - (l+d))]

private theorem deficit_ge_of_arc_costs {b N : ℕ} {x L : ℝ} (hN : 0 < N)
    (h : ∀ a l, 0 ≤ l → l ≤ 1 → L ≤ l + (outside b x a l N : ℝ) / N) :
    L ≤ 1 - radixDiscrepancy b x N := by
  rw [radixDiscrepancy_eq_sampleDisc]
  suffices sampleDisc (shift b x) N ≤ 1 - L by linarith
  apply sampleDisc_le_of
  intro a c ha hac hc
  obtain ⟨α, l, hl, hl₁, he⟩ := interval_eq_arc_excess (shift_mem b x) hN ha hac hc
  rw [arcCount_lift] at he
  have hsum := card_filter_add_card_filter_not (s := range N) (fun n => orbitLift b x α n ≤ α+l)
  rw [card_range] at hsum
  change ((range N).filter (fun n => orbitLift b x α n ≤ α+l)).card + outside b x α l N = N at hsum
  have hcount : ((range N).filter (fun n => orbitLift b x α n < α+l)).card ≤
      ((range N).filter (fun n => orbitLift b x α n ≤ α+l)).card :=
    card_le_card (fun n hn => mem_filter.mpr ⟨(mem_filter.mp hn).1, (mem_filter.mp hn).2.le⟩)
  have hsumr := congrArg (fun n : ℕ => (n : ℝ)) hsum
  push_cast at hsumr
  have hcr : (((range N).filter (fun n => orbitLift b x α n < α+l)).card : ℝ) ≤
      (((range N).filter (fun n => orbitLift b x α n ≤ α+l)).card : ℝ) := by exact_mod_cast hcount
  have hin := div_le_div_of_nonneg_right hcr (show (0:ℝ) ≤ N by positivity)
  have he' : (N : ℝ) / N = 1 := div_self (by exact_mod_cast hN.ne')
  have hadd : (((range N).filter (fun n => orbitLift b x α n ≤ α+l)).card : ℝ) / N +
      (outside b x α l N : ℝ) / N = 1 := by rw [← add_div, hsumr, he']
  linarith [h α l hl hl₁]

private def orbitDefect (b : ℕ) (x a : ℝ) (n : ℕ) : ℤ :=
  ⌊(b : ℝ)^(n+1) * x - a⌋ - b * ⌊(b : ℝ)^n * x - a⌋

private theorem orbitDefect_eq (b : ℕ) (x a : ℝ) (n : ℕ) :
    (orbitDefect b x a n : ℝ) = (b : ℝ) * orbitLift b x a n - orbitLift b x a (n+1) := by
  simp only [orbitDefect, orbitLift_spec, Int.cast_sub, Int.cast_mul, Int.cast_natCast, pow_succ]
  ring

private theorem orbitDefect_unique {b : ℕ} {x a l : ℝ} {i j : ℕ}
    (hl : ((b : ℝ)+1)*l < 1)
    (hi : orbitLift b x a i ≤ a+l) (hi' : orbitLift b x a (i+1) ≤ a+l)
    (hj : orbitLift b x a j ≤ a+l) (hj' : orbitLift b x a (j+1) ≤ a+l) :
    orbitDefect b x a i = orbitDefect b x a j := by
  have hb : (0 : ℝ) ≤ b := by positivity
  have h (n : ℕ) (h₀ : orbitLift b x a n ≤ a+l) (h₁ : orbitLift b x a (n+1) ≤ a+l) :
      (b : ℝ)*a - (a+l) ≤ orbitDefect b x a n ∧ orbitDefect b x a n ≤ (b : ℝ)*(a+l) - a := by
    rw [orbitDefect_eq]
    exact ⟨by linarith [mul_le_mul_of_nonneg_left (orbitLift_ge b x a n) hb],
      by linarith [mul_le_mul_of_nonneg_left h₀ hb, orbitLift_ge b x a (n+1)]⟩
  have h₁ : (orbitDefect b x a i : ℝ) < (orbitDefect b x a j : ℝ) + 1 := by
    linarith [(h i hi hi').2, (h j hj hj').1]
  have h₂ : (orbitDefect b x a j : ℝ) < (orbitDefect b x a i : ℝ) + 1 := by
    linarith [(h j hj hj').2, (h i hi hi').1]
  have h₁' : orbitDefect b x a i < orbitDefect b x a j + 1 := by exact_mod_cast h₁
  have h₂' : orbitDefect b x a j < orbitDefect b x a i + 1 := by exact_mod_cast h₂
  omega

private theorem short_run_difference {b : ℕ} {x a l : ℝ} {i j : ℕ}
    (hl : ((b : ℝ)+1)*l < 1) (k : ℕ)
    (hi : ∀ t ≤ k, orbitLift b x a (i+t) ≤ a+l)
    (hj : ∀ t ≤ k, orbitLift b x a (j+t) ≤ a+l) :
    orbitLift b x a (i+k) - orbitLift b x a (j+k) =
      (b : ℝ)^k * (orbitLift b x a i - orbitLift b x a j) := by
  induction k with
  | zero => simp
  | succ k ih =>
      have h₀ := ih (fun t ht => hi t (by omega)) (fun t ht => hj t (by omega))
      have h₁ := orbitDefect_unique hl (hi k (by omega)) (hi (k+1) le_rfl)
        (hj k (by omega)) (hj (k+1) le_rfl)
      have he := congrArg (fun z : ℤ => (z : ℝ)) h₁
      rw [orbitDefect_eq, orbitDefect_eq] at he
      rw [pow_succ, ← Nat.add_assoc, ← Nat.add_assoc]
      linear_combination (b : ℝ) * h₀ - he

private theorem shifted_bad_count (P : ℕ → Prop) [DecidablePred P] (N t : ℕ) :
    ((range N).filter (fun n => P (n+t))).card ≤ ((range N).filter P).card + t := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h (Q : ℕ → Prop) [DecidablePred Q] :
        ((range N).filter (fun n => Q (n+1))).card ≤ ((range N).filter Q).card + 1 := by
      have h₀ : ((range N).filter (fun n => Q (n+1))).card ≤ ((range (N+1)).filter Q).card := by
        apply card_le_card_of_injOn (fun n => n+1)
        · intro n hn
          obtain ⟨hn, hQ⟩ := mem_filter.mp hn
          exact mem_filter.mpr ⟨mem_range.mpr (Nat.succ_lt_succ (mem_range.mp hn)), hQ⟩
        · intro i _ j _ hij
          exact Nat.succ.inj hij
      rw [Finset.range_add_one, filter_insert] at h₀
      split_ifs at h₀
      · exact h₀.trans (card_insert_le _ _)
      · omega
    simpa only [Nat.add_assoc, Nat.add_comm 1 t] using
      (h (fun n => P (n+t))).trans (Nat.add_le_add_right ih 1)

private theorem run_bad_count (P : ℕ → Prop) [DecidablePred P] (N k : ℕ) :
    2 * ((range N).filter (fun n => ∃ t ≤ k, P (n+t))).card ≤
      2 * (k+1) * ((range N).filter P).card + k*(k+1) := by
  classical
  induction k with
  | zero => simp
  | succ k ih =>
    let A := (range N).filter (fun n => ∃ t ≤ k, P (n+t))
    let B := (range N).filter (fun n => P (n+(k+1)))
    have hsub : (range N).filter (fun n => ∃ t ≤ k+1, P (n+t)) ⊆ A ∪ B := by
      intro n hn
      obtain ⟨hn, t, ht, hp⟩ := mem_filter.mp hn
      rcases eq_or_lt_of_le ht with rfl | ht
      · exact mem_union_right _ (mem_filter.mpr ⟨hn, hp⟩)
      · exact mem_union_left _ (mem_filter.mpr ⟨hn, t, by omega, hp⟩)
    have hu := (card_le_card hsub).trans (card_union_le A B)
    have hb := shifted_bad_count P N (k+1)
    change 2 * A.card ≤ _ at ih
    change B.card ≤ _ at hb
    calc
      _ ≤ 2 * (A.card + B.card) := Nat.mul_le_mul_left _ hu
      _ ≤ _ := by nlinarith only [ih, hb]

private theorem multiplier_closed_cost {b m N : ℕ} {x a l : ℝ} (hb : 2 ≤ b) (hN : 0 < N)
    (k : ℕ) (hl : 0 ≤ l) (hshort : l < 1 / ((b : ℝ)+1)) :
    1 - radixDiscrepancy b ((m : ℝ)*x) N ≤ (m : ℝ) / (b : ℝ)^k * l +
      ((k : ℝ)+1) * ((outside b x a l N : ℝ) / N) + (k*(k+1) : ℕ) / (2*(N : ℝ)) := by
  let Y := orbitLift b x a
  let P (n : ℕ) := ¬ Y n ≤ a+l
  let G := (range N).filter (fun n => ∀ t ≤ k, Y (n+t) ≤ a+l)
  let M := ((range N).filter (fun n => ∃ t ≤ k, P (n+t))).card
  let L := (m : ℝ) / (b : ℝ)^k * l
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hB : (0 : ℝ) < b := by exact_mod_cast (show 0 < b by omega)
  have hbpow : (0 : ℝ) < (b : ℝ)^k := pow_pos hB _
  have hlL : 0 ≤ L := mul_nonneg (div_nonneg (Nat.cast_nonneg _) hbpow.le) hl
  have hs : ((b : ℝ)+1)*l < 1 := by
    have := (lt_div_iff₀ (by positivity : 0 < (b : ℝ)+1)).mp hshort
    linarith
  have hm := run_bad_count P N k
  change 2*M ≤ 2*(k+1)*outside b x a l N + k*(k+1) at hm
  have hmr : (2 : ℝ)*M ≤ 2*((k : ℝ)+1)*outside b x a l N + (k*(k+1) : ℕ) := by
    exact_mod_cast hm
  have hmass : (M : ℝ) / N ≤ ((k : ℝ)+1) * ((outside b x a l N : ℝ) / N) +
      (k*(k+1) : ℕ) / (2*(N : ℝ)) := by
    field_simp [hNr.ne']; linarith only [hmr]
  suffices h : 1 - radixDiscrepancy b ((m : ℝ)*x) N ≤ L + (M : ℝ) / N by linarith
  by_cases hg : G.Nonempty
  · obtain ⟨i, hi, hmin⟩ := exists_min_image G Y hg
    have hi' := (mem_filter.mp hi).2
    let A := (m : ℝ) * Y i
    have hsub : ((range N).filter (fun n => ¬ orbitLift b ((m : ℝ)*x) A n ≤ A+L)) ⊆
        ((range N).filter (fun n => ∃ t ≤ k, P (n+t))) := by
      intro n hn
      have hnMem := (mem_filter.mp hn).1
      refine mem_filter.mpr ⟨hnMem, ?_⟩
      by_contra! hn'
      simp only [P, not_not] at hn'
      have hY : Y i ≤ Y n := hmin n (mem_filter.mpr ⟨hnMem, hn'⟩)
      have hd := short_run_difference hs k hn' hi'
      have hup : Y n - Y i ≤ l / (b : ℝ)^k := by
        apply (le_div_iff₀ hbpow).mpr
        linarith only [hd, hn' k le_rfl, orbitLift_ge b x a (i+k)]
      have h₀ : 0 ≤ (m : ℝ) * Y n - A := by
        exact sub_nonneg.mpr (mul_le_mul_of_nonneg_left hY (Nat.cast_nonneg _))
      have h₁ : (m : ℝ) * Y n - A ≤ L := by
        dsimp [A, L]
        calc
          _ = (m : ℝ) * (Y n - Y i) := by ring
          _ ≤ (m : ℝ) * (l / (b : ℝ)^k) := mul_le_mul_of_nonneg_left hup (Nat.cast_nonneg _)
          _ = _ := by ring
      have hfr : Int.fract ((m : ℝ) * Y n - A) = Int.fract ((b : ℝ)^n * ((m : ℝ)*x) - A) := by
        change Int.fract ((m : ℝ) * orbitLift b x a n - A) = _
        rw [orbitLift_spec, show (m : ℝ) * ((b : ℝ)^n*x - (⌊(b : ℝ)^n*x-a⌋ : ℤ)) - A =
            (b : ℝ)^n * ((m : ℝ)*x) - A - ((m * ⌊(b : ℝ)^n*x-a⌋ : ℤ) : ℝ) by push_cast; ring,
          Int.fract_sub_intCast]
      have hfr' : Int.fract ((m : ℝ) * Y n - A) ≤ L := by
        by_cases h : L < 1
        · rwa [Int.fract_eq_self.mpr ⟨h₀, h₁.trans_lt h⟩]
        · exact (Int.fract_lt_one _).le.trans (le_of_not_gt h)
      apply (mem_filter.mp hn).2
      unfold orbitLift
      rw [← hfr]
      linarith only [hfr']
    have hcount : outside b ((m : ℝ)*x) A L N ≤ M := card_le_card hsub
    have hcount' : (outside b ((m : ℝ)*x) A L N : ℝ) ≤ M := by exact_mod_cast hcount
    exact (deficit_le_closed_cost b ((m : ℝ)*x) A L hN hlL).trans
      (add_le_add_right (div_le_div_of_nonneg_right hcount' hNr.le) L)
  · have hM : M = N := by
      dsimp [M]
      rw [filter_true_of_mem, card_range]
      intro n hn
      by_contra! hh
      simp only [P, not_not] at hh
      exact hg ⟨n, mem_filter.mpr ⟨hn, hh⟩⟩
    rw [hM, div_self hNr.ne']
    linarith [sampleDisc_nonneg (shift b ((m : ℝ)*x)) N,
      radixDiscrepancy_eq_sampleDisc b ((m : ℝ)*x) N]

/-- A short arc contracts through `k` orbit steps, with a triangular error for the
end of the finite sample. -/
theorem multiplier_log_contraction_below_threshold {b m N : ℕ} (hb : 2 ≤ b) (_hm : 1 ≤ m)
    (k : ℕ) (hN : 1 ≤ N) (x : ℝ)
    (h : 1 - radixDiscrepancy b x N < 1 / ((b : ℝ) + 1)) :
    1 - radixDiscrepancy b ((m : ℝ) * x) N ≤
      max ((m : ℝ) / (b : ℝ)^k) ((k : ℝ)+1) * (1 - radixDiscrepancy b x N) +
        (k*(k+1) : ℕ) / (2*(N : ℝ)) := by
  let C := max ((m : ℝ) / (b : ℝ)^k) ((k : ℝ)+1)
  let ε := (k*(k+1) : ℕ) / (2*(N : ℝ))
  let δ := (1 - radixDiscrepancy b ((m : ℝ)*x) N - ε) / C
  let τ := 1 / ((b : ℝ)+1)
  have hC : 0 < C := (by positivity : 0 < (k : ℝ)+1).trans_le (le_max_right _ _)
  have hδ : min τ δ ≤ 1 - radixDiscrepancy b x N := by
    apply deficit_ge_of_arc_costs (by omega : 0 < N)
    intro a l hl _
    let μ := (outside b x a l N : ℝ) / N
    by_cases hτ : τ ≤ l
    · exact (min_le_left _ _).trans (hτ.trans (le_add_of_nonneg_right (by positivity)))
    · have hmul := multiplier_closed_cost (m := m) (x := x) (a := a) hb
        (by omega : 0 < N) k hl (lt_of_not_ge hτ)
      have hμ : 0 ≤ μ := by dsimp [μ]; positivity
      have hlC := mul_le_mul_of_nonneg_right (le_max_left ((m : ℝ) / (b : ℝ)^k) ((k : ℝ)+1)) hl
      have hμC := mul_le_mul_of_nonneg_right (le_max_right ((m : ℝ) / (b : ℝ)^k) ((k : ℝ)+1)) hμ
      apply (min_le_right _ _).trans
      change δ ≤ l + μ
      apply (div_le_iff₀ hC).mpr
      dsimp [δ, ε] at *
      change _ ≤ (l+μ)*C
      linarith only [hmul, hlC, hμC]
  have hsmall : δ ≤ 1 - radixDiscrepancy b x N := by
    rcases min_le_iff.mp hδ with h' | h'
    · exact (not_le_of_gt h h').elim
    · exact h'
  have hfinal := (div_le_iff₀ hC).mp hsmall
  change 1 - radixDiscrepancy b ((m : ℝ)*x) N ≤ C * _ + ε
  linarith only [hfinal]

private theorem complete_good_block (P : ℕ → Prop) [DecidablePred P] (N : ℕ) :
    let M := ((range N).filter (fun n => ¬ P n)).card
    let L := N / (M+1)
    ∃ i, ∀ t < L, P (i+t) := by
  dsimp only
  let B := (range N).filter (fun n => ¬ P n)
  let M := B.card
  let L := N / (M+1)
  change ∃ i, ∀ t < L, P (i+t)
  by_contra! h
  choose t ht hbad using (fun i : ℕ => h (i*L))
  have hsub : Set.MapsTo (fun i => i*L+t i) ↑(range (M+1)) ↑B := by
    intro i hi
    have hi' : i < M+1 := mem_range.mp hi
    have hN : (M+1)*L ≤ N := Nat.mul_div_le N (M+1)
    have h₁ := Nat.mul_le_mul_right L (show i+1 ≤ M+1 by omega)
    rw [Nat.add_mul, one_mul] at h₁
    exact mem_filter.mpr ⟨mem_range.mpr (show i*L+t i < N by have := ht i; omega), hbad i⟩
  have hinj : Set.InjOn (fun i => i*L+t i) ↑(range (M+1)) := by
    intro i _ j _ hij
    change i*L+t i = j*L+t j at hij
    rcases lt_trichotomy i j with hlt | he | hgt
    · have h₁ := Nat.mul_le_mul_right L (show i+1 ≤ j by omega)
      rw [Nat.add_mul, one_mul] at h₁
      have := ht i
      omega
    · exact he
    · have h₁ := Nat.mul_le_mul_right L (show j+1 ≤ i by omega)
      rw [Nat.add_mul, one_mul] at h₁
      have := ht j
      omega
  have hcontra := card_le_card_of_injOn _ hsub hinj
  rw [card_range] at hcontra
  change M+1 ≤ M at hcontra
  omega

private theorem separated_lift_distance {b : ℕ} (hb : 2 ≤ b) {E : Set ℝ} {ρ : ℝ}
    (hE : ∀ z ∈ E, ∀ r : ℕ, r < b-1 → ρ ≤ distInt (z - (r : ℝ) / ((b : ℝ)-1)))
    {y : ℝ} (hy : Int.fract y ∈ E) (d : ℤ) : ρ ≤ |y - (d : ℝ) / ((b : ℝ)-1)| := by
  let B : ℤ := (b : ℤ)-1
  let r := (d % B).toNat
  have hB : 0 < B := by dsimp [B]; omega
  have hBr : (B : ℝ) = (b : ℝ)-1 := by simp [B]
  have hr : (r : ℤ) = d % B := Int.toNat_of_nonneg (Int.emod_nonneg _ hB.ne')
  have hrlt : r < b-1 := by
    have hb₁ : (0 : ℕ) < b := by omega
    have ht : (r : ℤ) < (b-1 : ℕ) := by
      rw [hr, Nat.cast_sub (by omega : 1 ≤ b)]
      exact Int.emod_lt_of_pos _ hB
    exact_mod_cast ht
  have he := hE (Int.fract y) hy r hrlt
  refine he.trans (near_iff_distInt_le.mp ⟨d / B - ⌊y⌋, ?_⟩)
  have hdiv : d % B + B * (d / B) = d := by rw [Int.emod_def]; ring
  have hdivr := congrArg (fun z : ℤ => (z : ℝ)) hdiv
  rw [← hr] at hdivr
  push_cast at hdivr
  rw [hBr] at hdivr
  rw [Int.fract]
  push_cast
  have hbR : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  rw [show y - (⌊y⌋ : ℝ) - (r : ℝ)/((b : ℝ)-1) - ((d / B : ℤ) - (⌊y⌋ : ℝ)) =
      y - (d : ℝ)/((b : ℝ)-1) by field_simp [show (b : ℝ)-1 ≠ 0 by linarith]; linarith]

private theorem run_approaches_fixed_lift {b : ℕ} (hb : 2 ≤ b) {x a l : ℝ}
    (hshort : ((b : ℝ)+1)*l < 1) {i k : ℕ} (hk : 1 ≤ k)
    (hi : ∀ t ≤ k, orbitLift b x a (i+t) ≤ a+l) :
    |orbitLift b x a i - (orbitDefect b x a i : ℝ) / ((b : ℝ)-1)| ≤ l / ((b : ℝ)^k - 1) := by
  let p := (orbitDefect b x a i : ℝ) / ((b : ℝ)-1)
  have hB : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hp : ((b : ℝ)-1)*p = (orbitDefect b x a i : ℝ) := by
    dsimp [p]; field_simp [show (b : ℝ)-1 ≠ 0 by linarith]
  have hstep (t : ℕ) (ht : t < k) :
      orbitLift b x a (i+t+1) - p = (b : ℝ)*(orbitLift b x a (i+t) - p) := by
    have h₀ := orbitDefect_unique hshort (hi t (by omega)) (hi (t+1) (by omega))
      (by simpa using hi 0 (by omega)) (hi 1 hk)
    have h₁ := orbitDefect_eq b x a (i+t)
    rw [h₀] at h₁
    linarith only [hp, h₁]
  have hrun (t : ℕ) (ht : t ≤ k) : orbitLift b x a (i+t) - p =
      (b : ℝ)^t * (orbitLift b x a i - p) := by
    induction t with
    | zero => simp
    | succ t ih => rw [← Nat.add_assoc, hstep t (by omega), ih (by omega), pow_succ]; ring
  have hbpow : (1 : ℝ) < (b : ℝ)^k := one_lt_pow₀ hB (by omega)
  change |orbitLift b x a i - p| ≤ l / ((b : ℝ)^k - 1)
  apply (le_div_iff₀ (sub_pos.mpr hbpow)).mpr
  rw [mul_comm, ← abs_of_nonneg (sub_nonneg.mpr hbpow.le), ← abs_mul,
    show ((b : ℝ)^k - 1)*(orbitLift b x a i - p) =
      orbitLift b x a (i+k) - orbitLift b x a i by linarith only [hrun k le_rfl]]
  apply abs_le.mpr
  have hi₀ := hi 0 (by omega)
  rw [Nat.add_zero] at hi₀
  exact ⟨by linarith [hi₀, orbitLift_ge b x a (i+k)],
    by linarith [hi k le_rfl, orbitLift_ge b x a i]⟩

private theorem short_arc_fixed_floor {b N : ℕ} (hb : 2 ≤ b) (hN : 0 < N)
    {x a l ρ : ℝ} {E : Set ℝ} (hl : l < 1 / ((b : ℝ)+1))
    (hE : ∀ z ∈ E, ∀ r : ℕ, r < b-1 → ρ ≤ distInt (z - (r : ℝ) / ((b : ℝ)-1)))
    {n : ℕ} (hn : orbitLift b x a n ≤ a+l) (hnE : shift b x n ∈ E) :
    min (1 / ((b : ℝ)+1)) ρ - 1 / (N : ℝ) ≤ l + (outside b x a l N : ℝ) / N := by
  let M := outside b x a l N
  let L := N / (M+1)
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hB : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hM : (0 : ℝ) < (M : ℝ)+1 := by positivity
  have hL : N < (L+1)*(M+1) := by
    dsimp [L]; exact Nat.lt_mul_of_div_lt (by omega : N/(M+1) < N/(M+1)+1) (by omega)
  have hLr : (N : ℝ) < ((L : ℝ)+1)*((M : ℝ)+1) := by exact_mod_cast hL
  have hμ : 1 / ((L : ℝ)+1) ≤ ((M : ℝ)+1) / N := by
    apply (div_le_div_iff₀ (by positivity) hNr).mpr
    linarith only [hLr]
  have hl0 : 0 ≤ l := by linarith [orbitLift_ge b x a n]
  by_cases h₂ : 2 ≤ L
  · obtain ⟨i, hi⟩ := complete_good_block (fun i => orbitLift b x a i ≤ a+l) N
    change ∀ t < L, orbitLift b x a (i+t) ≤ a+l at hi
    let k := L-1
    have hk : 1 ≤ k := by dsimp [k]; omega
    have hkL : L = k+1 := by dsimp [k]; omega
    have hshort : ((b : ℝ)+1)*l < 1 := by
      linarith [(lt_div_iff₀ (by positivity : 0 < (b : ℝ)+1)).mp hl]
    let p := (orbitDefect b x a i : ℝ) / ((b : ℝ)-1)
    have hnear : |orbitLift b x a i - p| ≤ l / ((b : ℝ)^k - 1) :=
      run_approaches_fixed_lift hb hshort hk (fun t ht => hi t (by omega))
    have hr : ρ ≤ |orbitLift b x a n - p| :=
      separated_lift_distance hb hE (by rwa [fract_orbitLift]) _
    have habs : |orbitLift b x a n - orbitLift b x a i| ≤ l := by
      apply abs_le.mpr
      have hi₀ : orbitLift b x a i ≤ a+l := by simpa using hi 0 (by omega)
      exact ⟨by linarith [orbitLift_ge b x a n, hi₀],
        by linarith [orbitLift_ge b x a i]⟩
    have hρ : ρ ≤ l + l / ((b : ℝ)^k - 1) := calc
      ρ ≤ |orbitLift b x a n - p| := hr
      _ ≤ |orbitLift b x a n - orbitLift b x a i| + |orbitLift b x a i - p| := abs_sub_le _ _ _
      _ ≤ _ := add_le_add habs hnear
    have hp : (k : ℝ)+1 ≤ (b : ℝ)^k := by
      induction k with
      | zero => simp
      | succ k ih =>
        rw [pow_succ]
        push_cast
        have h₀ := mul_le_mul_of_nonneg_right (ih) (show (0 : ℝ) ≤ b by positivity)
        nlinarith [mul_nonneg (show 0 ≤ (k : ℝ) by positivity) (show 0 ≤ (b : ℝ)-2 by linarith)]
    have hp₁ : 0 < (b : ℝ)^k-1 := by
      have : (1 : ℝ) ≤ k := by exact_mod_cast hk
      linarith
    have hp₂ : (L : ℝ)+1 ≤ ((b : ℝ)+1)*((b : ℝ)^k-1) := by
      rw [hkL]; push_cast
      have hkr : (1 : ℝ) ≤ k := by exact_mod_cast hk
      nlinarith [mul_nonneg (show 0 ≤ (b : ℝ)-2 by linarith) hp₁.le,
        mul_nonneg (show 0 ≤ (b : ℝ)+1 by positivity) (show 0 ≤ (b : ℝ)^k-1-k by linarith)]
    have herror : l / ((b : ℝ)^k-1) ≤ 1 / ((L : ℝ)+1) := calc
      _ ≤ (1/((b : ℝ)+1)) / ((b : ℝ)^k-1) := div_le_div_of_nonneg_right hl.le hp₁.le
      _ = 1 / (((b : ℝ)+1)*((b : ℝ)^k-1)) := by rw [div_div]
      _ ≤ _ := one_div_le_one_div_of_le (by positivity) hp₂
    change _ ≤ l + (M : ℝ)/N
    linarith [min_le_right (1 / ((b : ℝ)+1)) ρ, add_div (M : ℝ) 1 (N : ℝ)]
  · have hL₂ : (L : ℝ)+1 ≤ 2 := by exact_mod_cast (show L+1 ≤ 2 by omega)
    have hτ : 1 / ((b : ℝ)+1) ≤ 1 / ((L : ℝ)+1) :=
      one_div_le_one_div_of_le (by positivity) (by linarith)
    change _ ≤ l + (M : ℝ)/N
    linarith [min_le_left (1 / ((b : ℝ)+1)) ρ, add_div (M : ℝ) 1 (N : ℝ)]

/-- Positive empirical mass away from the fixed points bounds the finite discrepancy deficit. -/
theorem fixedPoint_separation_finiteN_floor {b N : ℕ} (hb : 2 ≤ b) (hN : 2 ≤ N)
    (E : Set ℝ) (ρ : ℝ) (_hρ : 0 < ρ)
    (hE : ∀ z ∈ E, ∀ r : ℕ, r < b-1 → ρ ≤ distInt (z - (r : ℝ) / ((b : ℝ)-1))) (x : ℝ) :
    min (1 / ((b : ℝ)+1)) (min ρ ((((range N).filter (fun n => shift b x n ∈ E)).card : ℝ) / N)) -
      1 / (N : ℝ) ≤ 1 - radixDiscrepancy b x N := by
  apply deficit_ge_of_arc_costs (by omega : 0 < N)
  intro a l hl _
  let mass := (((range N).filter (fun n => shift b x n ∈ E)).card : ℝ) / N
  let τ := 1 / ((b : ℝ)+1)
  have hμ : 0 ≤ (outside b x a l N : ℝ) / N := by positivity
  have hε : 0 ≤ 1 / (N : ℝ) := by positivity
  by_cases h : τ ≤ l
  · linarith [min_le_left τ (min ρ mass)]
  · by_cases hex : ∃ n, orbitLift b x a n ≤ a+l ∧ shift b x n ∈ E
    · obtain ⟨n, hn, hnE⟩ := hex
      have hbound := short_arc_fixed_floor hb (by omega : 0 < N) (lt_of_not_ge h) hE hn hnE
      have hm : min τ (min ρ mass) ≤ min τ ρ := min_le_min_left τ (min_le_left _ _)
      linarith
    · have hcount : ((range N).filter (fun n => shift b x n ∈ E)).card ≤ outside b x a l N := by
        apply card_le_card
        intro n hn
        exact mem_filter.mpr ⟨(mem_filter.mp hn).1, fun h => hex ⟨n, h, (mem_filter.mp hn).2⟩⟩
      have hmass : mass ≤ (outside b x a l N : ℝ) / N :=
        div_le_div_of_nonneg_right (by exact_mod_cast hcount) (Nat.cast_nonneg _)
      linarith [min_le_right τ (min ρ mass), min_le_right ρ mass]

/-- A sample strictly below the contraction threshold, yielding a nontrivial upper bound. -/
theorem multiplier_contraction_witness :
    1 - radixDiscrepancy 2 (1/128) 4 ≤ 1/16 ∧
      1 - radixDiscrepancy 2 (3/128) 4 ≤ 3/8 := by
  have hout : outside 2 (1/128) 0 (1/16) 4 = 0 := by
    unfold outside
    rw [filter_false_of_mem]
    · simp
    · intro n hn
      have hn' := mem_range.mp hn
      interval_cases n <;> norm_num [orbitLift, Int.fract]
  have hx := deficit_le_closed_cost 2 (1/128) 0 (1/16) (N := 4) (by decide) (by norm_num)
  rw [hout] at hx
  have hx' : 1 - radixDiscrepancy 2 (1/128) 4 ≤ 1/16 := by norm_num at hx; linarith
  have h := multiplier_log_contraction_below_threshold (b := 2) (m := 3) (N := 4)
    (by decide) (by decide) 1 (by decide) (1/128) (hx'.trans_lt (by norm_num))
  norm_num [max_def] at h
  exact ⟨hx', by linarith only [h, hx']⟩

/-- The binary orbit of `1/3` stays a third away from the fixed point and gives
a strictly positive finite discrepancy floor at sample size six. -/
theorem fixedPoint_separation_witness : (1/6 : ℝ) ≤ 1 - radixDiscrepancy 2 (1/3) 6 := by
  let E : Set ℝ := {1/3, 2/3}
  have hE (z : ℝ) (hz : z ∈ E) (r : ℕ) (hr : r < 2-1) :
      1/3 ≤ distInt (z - (r : ℝ) / ((2 : ℝ)-1)) := by
    have hr₀ : r = 0 := by omega
    rcases (by simpa [E] using hz : z = 1/3 ∨ z = 2/3) with rfl | rfl <;>
      norm_num [hr₀, distInt, Int.fract, min_def]
  have hcard : ((range 6).filter (fun n => shift 2 (1/3) n ∈ E)).card = 6 := by
    rw [filter_true_of_mem, card_range]
    intro n hn
    have hn' := mem_range.mp hn
    interval_cases n <;> norm_num [E, shift, Int.fract]
  have h := fixedPoint_separation_finiteN_floor (b := 2) (N := 6)
    (by decide) (by decide) E (1/3) (by norm_num) hE (1/3)
  norm_num [hcard, min_def] at h
  exact h

/-! ## Closed missing-digit sets -/

/-- The closed digit-restricted set, using any expansion with digits in `0,...,b-1`.
The series representation includes endpoints with nonterminating expansions. -/
def missingDigitSet (b d : ℕ) : Set ℝ :=
  {y | ∃ s : ℕ → ℕ, (∀ n, s n < b ∧ s n ≠ d) ∧
    HasSum (fun n => (s n : ℝ) * ((b : ℝ)⁻¹)^(n+1)) y}

private theorem ternary_weights : HasSum (fun n : ℕ => ((3 : ℝ)⁻¹)^(n+1)) (1/2) := by
  have h := (hasSum_geometric_of_lt_one (by norm_num : 0 ≤ (3 : ℝ)⁻¹)
    (by norm_num : (3 : ℝ)⁻¹ < 1)).mul_left ((3 : ℝ)⁻¹)
  convert h using 1
  · ext n; rw [pow_succ']
  · norm_num

private theorem ternary_digit_affine_sum {s e : ℕ → ℕ} {y : ℝ} {c : ℕ}
    (he : ∀ n, 2 * s n = c * 2 + e n) :
    HasSum (fun n => (s n : ℝ) * ((3 : ℝ)⁻¹)^(n+1)) y ↔
      HasSum (fun n => (e n : ℝ) * ((3 : ℝ)⁻¹)^(n+1)) (2*y-c) := by
  have hr (n : ℕ) : 2 * (s n : ℝ) = (c : ℝ)*2 + (e n : ℝ) := by exact_mod_cast he n
  have hw := ternary_weights.mul_left ((c : ℝ)*2)
  constructor
  · intro hs
    have h := (hs.mul_left 2).sub hw
    convert h using 1
    · ext n; linear_combination -((3 : ℝ)⁻¹)^(n+1) * (hr n)
    · ring
  · intro hs
    have h := (hw.add hs).mul_left (1/2 : ℝ)
    convert h using 1
    · ext n; linear_combination (1/2 : ℝ) * ((3 : ℝ)⁻¹)^(n+1) * hr n
    · ring

private theorem ternary_cantor_affine (m c : ℕ) (hc : c ≤ 1) :
    (fun y : ℝ => Int.fract ((2 * m : ℝ) * y)) '' missingDigitSet 3 (2 - 2*c) =
      (fun y : ℝ => Int.fract ((m : ℝ) * y)) '' missingDigitSet 3 1 := by
  have hfract (y : ℝ) : Int.fract ((m : ℝ)*(2*y-c)) = Int.fract ((2*m : ℝ)*y) := by
    rw [show (m : ℝ)*(2*y-c) = (2*m : ℝ)*y - ((m*c : ℤ) : ℝ) by push_cast; ring,
      Int.fract_sub_intCast]
  ext z
  constructor
  · rintro ⟨y, ⟨s, hs, hsum⟩, rfl⟩
    let e (n : ℕ) := 2 * (s n-c)
    have hd (n : ℕ) : (e n < 3 ∧ e n ≠ 1) ∧ 2*s n = c*2+e n := by
      obtain ⟨hl, hn⟩ := hs n
      dsimp [e]; omega
    exact ⟨2*y-c, ⟨e, fun n => (hd n).1, (ternary_digit_affine_sum (fun n => (hd n).2)).mp hsum⟩,
      hfract y⟩
  · rintro ⟨y, ⟨e, he, hsum⟩, rfl⟩
    let s (n : ℕ) := e n / 2 + c
    let w := (y+c)/2
    have hd (n : ℕ) : (s n < 3 ∧ s n ≠ 2-2*c) ∧ 2*s n = c*2+e n := by
      obtain ⟨hl, hn⟩ := he n
      dsimp [s]; omega
    have hw : 2*w-c = y := by dsimp [w]; ring
    refine ⟨w, ⟨s, fun n => (hd n).1, (ternary_digit_affine_sum (fun n => (hd n).2)).mpr ?_⟩, ?_⟩
    · rwa [hw]
    · change Int.fract ((2*m : ℝ)*w) = Int.fract ((m : ℝ)*y)
      rw [← hfract, hw]

/-- Doubling exchanges the outer missing-digit sets with the middle missing-digit set
on the circle, including endpoints. -/
theorem base3_cantor_doubling_identity (m : ℕ) (_hm : 1 ≤ m) :
    (fun y : ℝ => Int.fract ((2 * m : ℝ) * y)) '' missingDigitSet 3 0 =
      (fun y : ℝ => Int.fract ((m : ℝ) * y)) '' missingDigitSet 3 1 ∧
    (fun y : ℝ => Int.fract ((2 * m : ℝ) * y)) '' missingDigitSet 3 2 =
      (fun y : ℝ => Int.fract ((m : ℝ) * y)) '' missingDigitSet 3 1 :=
  ⟨ternary_cantor_affine m 1 (by decide), ternary_cantor_affine m 0 (by decide)⟩

/-- The two nonterminating endpoint witnesses belong to the closed missing-zero set. -/
theorem missingZero_ternary_endpoints : (1/2 : ℝ) ∈ missingDigitSet 3 0 ∧ 1 ∈ missingDigitSet 3 0 := by
  constructor
  · exact ⟨fun _ => 1, fun _ => by norm_num, by simpa using ternary_weights⟩
  · exact ⟨fun _ => 2, fun _ => by norm_num, by
      convert ternary_weights.mul_left (2 : ℝ) using 1; norm_num⟩

/-- The two doubled sets share the nonzero circle phase `2/3` at multiplier one. -/
theorem base3_cantor_doubling_witness :
    (2/3 : ℝ) ∈ (fun y : ℝ => Int.fract (2*y)) '' missingDigitSet 3 0 ∧
    (2/3 : ℝ) ∈ (fun y : ℝ => Int.fract (2*y)) '' missingDigitSet 3 2 := by
  have hs : (2/3 : ℝ) ∈ missingDigitSet 3 1 := by
    refine ⟨fun n => if n = 0 then 2 else 0, ?_, ?_⟩
    · intro n
      by_cases h : n = 0 <;> norm_num [h]
    · convert hasSum_ite_eq (0 : ℕ) (2/3 : ℝ) using 1
      ext n
      by_cases h : n = 0 <;> norm_num [h]
  have hi : (2/3 : ℝ) ∈ (fun y : ℝ => Int.fract y) '' missingDigitSet 3 1 :=
    ⟨2/3, hs, Int.fract_eq_self.mpr (by constructor <;> norm_num)⟩
  obtain ⟨h₀, h₂⟩ := base3_cantor_doubling_identity 1 (by decide)
  simp only [Nat.cast_one, mul_one, one_mul] at h₀ h₂
  rw [h₀, h₂]
  exact ⟨hi, hi⟩

end

end NormalityChecker.Phase60Bridges
