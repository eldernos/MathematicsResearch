module

public import NormalityChecker.ConvergenceDynamics
public import NormalityChecker.LogTwo

/-! # Higher-order Taylor tails and neutral binary innovation windows

The exact Taylor remainder uses the positive geometric moments of a law on
`1, 2, …`. The endpoint criterion applies to a ternary innovation alphabet,
including the offset-two Taylor frontier of GF-88.
-/

@[expose] public section

namespace NormalityChecker.TaylorInnovationTails

open Finset ConvergenceDynamics

/-- Finite reciprocal expansion with its signed remainder. Depth zero is allowed. -/
theorem reciprocal_expansion {m j : ℝ} (hm : m ≠ 0) (hmj : m + j ≠ 0) (J : ℕ) :
    1 / (m + j) = (∑ i ∈ range J, (-j) ^ i / m ^ (i + 1)) +
      (-j) ^ J / (m ^ J * (m + j)) := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [ih, sum_range_succ, add_assoc]
    congr 1
    rw [pow_succ (-j) J, pow_succ m J]
    field_simp
    ring

/-- Executable binomial recurrence for the moments of the weights `2⁻ʲ`, `j ≥ 1`. -/
def geometricMoment : ℕ → ℕ
  | 0 => 1
  | k + 1 => 1 + ∑ i : Fin (k + 1), (k + 1).choose i * geometricMoment i
termination_by k => k
decreasing_by exact i.isLt

theorem geometricMoment_initial :
    geometricMoment 0 = 1 ∧ geometricMoment 1 = 2 ∧
      geometricMoment 2 = 6 ∧ geometricMoment 3 = 26 := by
  have h₀ : geometricMoment 0 = 1 := by rw [geometricMoment]
  have h₁ : geometricMoment 1 = 2 := by
    rw [geometricMoment]
    norm_num [Fin.sum_univ_succ, h₀]
  have h₂ : geometricMoment 2 = 6 := by
    rw [geometricMoment]
    norm_num [Fin.sum_univ_succ, h₀, h₁, Nat.choose]
  have h₃ : geometricMoment 3 = 26 := by
    rw [geometricMoment]
    norm_num [Fin.sum_univ_succ, h₀, h₁, h₂, Nat.choose]
  exact ⟨h₀, h₁, h₂, h₃⟩

private noncomputable abbrev weight (j : ℕ) : ℝ := (1 / 2 : ℝ) ^ (j + 1)

private noncomputable abbrev momentTerm (k j : ℕ) : ℝ := ((j : ℝ) + 1) ^ k * weight j

private theorem summable_momentTerm (k : ℕ) : Summable (momentTerm k) := by
  have h : Summable (fun j : ℕ => (j : ℝ) ^ k * (1 / 2 : ℝ) ^ j) :=
    summable_pow_mul_geometric_of_norm_lt_one k (by norm_num)
  simpa only [momentTerm, weight, Nat.cast_add, Nat.cast_one] using
    (summable_nat_add_iff (f := fun j : ℕ => (j : ℝ) ^ k * (1 / 2 : ℝ) ^ j) 1).2 h

/-- The recurrence computes exactly the infinite moments, with index `j + 1` in Lean. -/
theorem hasSum_geometricMoment (k : ℕ) :
    HasSum (fun j : ℕ => ((j : ℝ) + 1) ^ k * (1 / 2 : ℝ) ^ (j + 1))
      (geometricMoment k : ℝ) := by
  change HasSum (momentTerm k) _
  suffices h : ∑' j, momentTerm k j = (geometricMoment k : ℝ) by
    rw [← h]
    exact (summable_momentTerm k).hasSum
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    cases k with
    | zero =>
      simp only [geometricMoment, Nat.cast_one, momentTerm, pow_zero, one_mul, weight, pow_succ]
      rw [tsum_mul_right, tsum_geometric_two]
      norm_num
    | succ k =>
      have hsplit := (summable_momentTerm (k + 1)).sum_add_tsum_nat_add 1
      have hterm (j : ℕ) : momentTerm (k + 1) (j + 1) =
          (1 / 2 : ℝ) * ∑ i ∈ range (k + 2), ((k + 1).choose i : ℝ) * momentTerm i j := by
        simp only [momentTerm, weight, Nat.cast_add, Nat.cast_one, pow_succ (1 / 2 : ℝ) (j + 1)]
        rw [add_pow, sum_mul, mul_sum]
        apply sum_congr rfl
        intro i hi
        rw [one_pow, mul_one]
        ring
      have hzero : (∑ j ∈ range 1, momentTerm (k + 1) j) = (1 / 2 : ℝ) := by
        simp [momentTerm, weight]
      rw [hzero] at hsplit
      simp only [hterm, tsum_mul_left] at hsplit
      rw [Summable.tsum_finsetSum (fun i _ => (summable_momentTerm i).mul_left _),
        sum_range_succ] at hsplit
      simp only [tsum_mul_left, Nat.choose_self, Nat.cast_one, one_mul] at hsplit
      have hsmall :
          ∑ i ∈ range (k + 1), ((k + 1).choose i : ℝ) * ∑' (j : ℕ), momentTerm i j =
          ∑ i ∈ range (k + 1), ((k + 1).choose i : ℝ) * geometricMoment i := by
        apply sum_congr rfl
        intro i hi
        rw [ih i (mem_range.mp hi)]
      rw [hsmall] at hsplit
      rw [geometricMoment, Nat.cast_add, Nat.cast_one, Nat.cast_sum]
      push_cast
      rw [Fin.sum_univ_eq_sum_range (fun i => ((k + 1).choose i : ℝ) * geometricMoment i)]
      linarith only [hsplit]

/-- The unshifted rational Taylor prefix of `ln 2` through term `m`. -/
def taylorPrefix (m : ℕ) : ℚ := logPrefix m / (2 : ℚ) ^ m

private theorem taylorPrefix_succ (m : ℕ) :
    taylorPrefix (m + 1) = taylorPrefix m + (1 / 2 : ℚ) ^ (m + 1) / (m + 1 : ℚ) := by
  simp [taylorPrefix, logPrefix, pow_succ]
  field_simp

private theorem taylorPrefix_cast_eq_sum (m : ℕ) :
    (taylorPrefix m : ℝ) = ∑ j ∈ range m, weight j / ((j : ℝ) + 1) := by
  induction m with
  | zero => simp [taylorPrefix, logPrefix]
  | succ m ih =>
    rw [taylorPrefix_succ, sum_range_succ]
    push_cast
    rw [ih]

/-- The exact tail at depth `m`, with its common factor `2⁻ᵐ` removed. -/
theorem hasSum_logTwo_tail (m : ℕ) :
    HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ (j + 1) / ((m : ℝ) + (j + 1)))
      ((2 : ℝ) ^ m * (Real.log 2 - taylorPrefix m)) := by
  have h : HasSum (fun j : ℕ => weight (j + m) / ((↑(j + m) : ℝ) + 1))
      (Real.log 2 - taylorPrefix m) := by
    have hsplit := hasSum_logTwo.summable.sum_add_tsum_nat_add m
    rw [hasSum_logTwo.tsum_eq, ← taylorPrefix_cast_eq_sum] at hsplit
    rw [← hsplit, add_sub_cancel_left]
    exact ((summable_nat_add_iff (f := fun j : ℕ => weight j / ((j : ℝ) + 1)) m).2
      hasSum_logTwo.summable).hasSum
  convert h.mul_left ((2 : ℝ) ^ m) using 1
  funext j
  simp only [weight, show j + m + 1 = m + (j + 1) by omega, pow_add, one_div_pow, Nat.cast_add]
  field_simp
  ring

/-- The rational moment approximation to the scaled Taylor tail at shift `n`. -/
def tailApprox (n m J : ℕ) : ℚ :=
  ((2 : ℚ) ^ n / (2 : ℚ) ^ m) *
    ∑ i ∈ range J, (-1 : ℚ) ^ i * geometricMoment i / (m : ℚ) ^ (i + 1)

private noncomputable abbrev remainderTerm (m J j : ℕ) : ℝ :=
  momentTerm J j / ((m : ℝ) ^ J * ((m : ℝ) + (j + 1)))

/-- The nonnegative magnitude of the scaled Taylor remainder at depth `J`. -/
noncomputable def tailRemainder (n m J : ℕ) : ℝ :=
  ((2 : ℝ) ^ n / (2 : ℝ) ^ m) *
    ∑' j : ℕ, ((j : ℝ) + 1) ^ J * (1 / 2 : ℝ) ^ (j + 1) /
      ((m : ℝ) ^ J * ((m : ℝ) + (j + 1)))

private theorem remainderTerm_le {m : ℕ} (hm : 0 < m) (J j : ℕ) :
    remainderTerm m J j ≤ momentTerm J j / ((m : ℝ) ^ J * ((m : ℝ) + 1)) := by
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  exact mul_le_mul_of_nonneg_left (by linarith [Nat.cast_nonneg (α := ℝ) j]) (by positivity)

/-- The actual scaled `ln 2` tail equals its rational approximation plus an
alternating-sign error. The error bound retains the stronger factor `m + 1`. -/
theorem scaled_tail_expansion {m : ℕ} (hm : 0 < m) (n J : ℕ) :
    0 ≤ tailRemainder n m J ∧
      tailRemainder n m J ≤ ((2 : ℝ) ^ n / (2 : ℝ) ^ m) * geometricMoment J /
        ((m : ℝ) ^ J * ((m : ℝ) + 1)) ∧
      scaledError 2 (Real.log 2) (taylorPrefix m) n =
        (tailApprox n m J : ℝ) + (-1 : ℝ) ^ J * tailRemainder n m J := by
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have hmajor := (summable_momentTerm J).div_const ((m : ℝ) ^ J * ((m : ℝ) + 1))
  have hs : Summable (remainderTerm m J) :=
    .of_nonneg_of_le (fun j => by positivity) (remainderTerm_le hm J) hmajor
  unfold tailRemainder
  refine ⟨by positivity, ?_, ?_⟩
  · have h := hs.tsum_le_tsum (remainderTerm_le hm J) hmajor
    rw [tsum_div_const, (hasSum_geometricMoment J).tsum_eq] at h
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left h (by positivity)
  · have hterm (j : ℕ) :
        weight j / ((m : ℝ) + (j + 1)) =
          (∑ i ∈ range J, ((-1 : ℝ) ^ i / (m : ℝ) ^ (i + 1)) * momentTerm i j) +
            (-1 : ℝ) ^ J * remainderTerm m J j := by
      rw [div_eq_mul_inv, ← one_div, reciprocal_expansion hm'.ne' (by positivity) J,
        mul_add, mul_sum]
      have hneg (i : ℕ) : (-(↑j + 1) : ℝ) ^ i = (-1 : ℝ) ^ i * (↑j + 1 : ℝ) ^ i := by
        rw [← neg_one_mul ((j : ℝ) + 1), mul_pow]
      simp only [hneg, momentTerm, remainderTerm]
      congr 1
      · apply sum_congr rfl
        intro i hi
        ring
      · ring
    have hsum (i : ℕ) (_ : i ∈ range J) :
        Summable (fun j => ((-1 : ℝ) ^ i / (m : ℝ) ^ (i + 1)) * momentTerm i j) :=
      (summable_momentTerm i).mul_left _
    have htail := (hasSum_logTwo_tail m).tsum_eq
    simp only [hterm] at htail
    rw [Summable.tsum_add (summable_sum hsum) (hs.mul_left _),
      Summable.tsum_finsetSum hsum, tsum_mul_left] at htail
    simp only [tsum_mul_left, show ∀ i, (∑' j, momentTerm i j) = (geometricMoment i : ℝ) from
      fun i => (hasSum_geometricMoment i).tsum_eq] at htail
    unfold scaledError tailApprox
    push_cast
    rw [show (2 : ℝ) ^ n * (Real.log 2 - taylorPrefix m) =
      ((2 : ℝ) ^ n / (2 : ℝ) ^ m) * ((2 : ℝ) ^ m * (Real.log 2 - taylorPrefix m)) by
        field_simp, ← htail, mul_add]
    congr 1
    · congr 1
      apply sum_congr rfl
      intro i hi
      ring
    · ring

/-- The arbitrary-depth error bound with denominator `m^(J+1)`. -/
theorem scaled_tail_error_le {m : ℕ} (hm : 0 < m) (n J : ℕ) :
    |scaledError 2 (Real.log 2) (taylorPrefix m) n - tailApprox n m J| ≤
      ((2 : ℝ) ^ n / (2 : ℝ) ^ m) * geometricMoment J / (m : ℝ) ^ (J + 1) := by
  obtain ⟨he, heb, h⟩ := scaled_tail_expansion hm n J
  rw [h, add_sub_cancel_left, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
    abs_of_nonneg he]
  apply heb.trans
  rw [pow_succ]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity)
    (mul_le_mul_of_nonneg_left (by linarith) (by positivity))

/-- Taylor truncation depth at binary shift `n` and nonnegative offset `r`. -/
def frontierDepth (r n : ℕ) : ℕ := n - Nat.log 2 n + r

private theorem frontier_scale (r n : ℕ) :
    (2 : ℝ) ^ n / (2 : ℝ) ^ frontierDepth r n =
      (2 : ℝ) ^ Nat.log 2 n / (2 : ℝ) ^ r := by
  have hn := Nat.log_le_self 2 n
  have hpow : (2 : ℝ) ^ n = (2 : ℝ) ^ Nat.log 2 n * (2 : ℝ) ^ (n - Nat.log 2 n) := by
    rw [← pow_add, Nat.add_sub_of_le hn]
  rw [hpow, frontierDepth, pow_add]
  field_simp

private theorem twice_log_le (n : ℕ) : 2 * Nat.log 2 n ≤ n := by
  by_cases hn : n = 0
  · simp [hn]
  refine le_trans ?_ (Nat.pow_log_le_self 2 hn)
  generalize Nat.log 2 n = k
  induction k with
  | zero => decide
  | succ k ih =>
    by_cases hk : k = 0
    · simp [hk]
    rw [pow_succ]
    omega

private theorem le_twice_frontierDepth (r n : ℕ) : n ≤ 2 * frontierDepth r n := by
  unfold frontierDepth
  have := twice_log_le n
  omega

/-- Uniform explicit `O(n⁻ᴶ)` error at every nonnegative frontier offset. -/
theorem frontier_tail_error_le (r J : ℕ) {n : ℕ} (hn : 0 < n) :
    |scaledError 2 (Real.log 2) (taylorPrefix (frontierDepth r n)) n -
      tailApprox n (frontierDepth r n) J| ≤
      (2 : ℝ) ^ (J + 1) * geometricMoment J / (n : ℝ) ^ J := by
  let m := frontierDepth r n
  have hdepth : n ≤ 2 * m := le_twice_frontierDepth r n
  have hm : 0 < m := by omega
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hhalf : (n : ℝ) / 2 ≤ m := by
    have h : (n : ℝ) ≤ 2 * (m : ℝ) := by exact_mod_cast hdepth
    linarith
  have hscale : (2 : ℝ) ^ n / (2 : ℝ) ^ m ≤ n := by
    change (2 : ℝ) ^ n / (2 : ℝ) ^ frontierDepth r n ≤ n
    rw [frontier_scale]
    have hpow : (2 : ℝ) ^ Nat.log 2 n ≤ n := by
      exact_mod_cast Nat.pow_log_le_self 2 hn.ne'
    exact (div_le_self (by positivity) (one_le_pow₀ (by norm_num) (n := r))).trans hpow
  calc
    _ ≤ ((2 : ℝ) ^ n / (2 : ℝ) ^ m) * geometricMoment J / (m : ℝ) ^ (J + 1) :=
      scaled_tail_error_le hm n J
    _ ≤ (n : ℝ) * geometricMoment J / ((n : ℝ) / 2) ^ (J + 1) := by gcongr
    _ = _ := by
      rw [div_pow, pow_succ (n : ℝ) J]
      field_simp

/-! ## Exact endpoint conditions -/

/-- In the alphabet `{0, 1, 2}`, an all-ones window is characterized by its
integer endpoint difference. Reducing modulo two recovers its final symbol. -/
theorem neutral_window_iff_endpoint (P : ℕ → ℤ) (n L : ℕ)
    (alphabet : ∀ i < L, 0 ≤ P (n + i + 1) - 2 * P (n + i) ∧
      P (n + i + 1) - 2 * P (n + i) ≤ 2) :
    (∀ i < L, P (n + i + 1) - 2 * P (n + i) = 1) ↔
      P (n + L) - (2 : ℤ) ^ L * P n = (2 : ℤ) ^ L - 1 := by
  induction L with
  | zero => simp
  | succ L ih =>
    specialize ih (fun i hi => alphabet i (Nat.lt_succ_of_lt hi))
    have split :
        P (n + (L + 1)) - (2 : ℤ) ^ (L + 1) * P n =
        2 * (P (n + L) - (2 : ℤ) ^ L * P n) + (P (n + L + 1) - 2 * P (n + L)) := by
      rw [show n + (L + 1) = n + L + 1 by omega, pow_succ]
      ring
    rw [split, pow_succ]
    constructor
    · intro run
      rw [ih.mp (fun i hi => run i (Nat.lt_succ_of_lt hi)), run L (Nat.lt_succ_self L)]
      omega
    · intro endpoints
      have parity : (P (n + L + 1) - 2 * P (n + L)) % 2 = 1 := by omega
      have last : P (n + L + 1) - 2 * P (n + L) = 1 := by
        obtain ⟨lo, hi⟩ := alphabet L (Nat.lt_succ_self L)
        omega
      have earlier : P (n + L) - (2 : ℤ) ^ L * P n = (2 : ℤ) ^ L - 1 := by omega
      intro i hi
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
      · exact ih.mpr earlier i hlt
      · exact last

/-- The ternary criterion written solely in terms of rational approximants and floors. -/
theorem rat_neutral_window_iff_endpoint (A : ℕ → ℚ) (n L : ℕ)
    (alphabet : ∀ i < L, 0 ≤ ratInnovation 2 A (n + i) ∧ ratInnovation 2 A (n + i) ≤ 2) :
    (∀ i < L, ratInnovation 2 A (n + i) = 1) ↔
      ⌊(2 : ℚ) ^ (n + L) * A (n + L)⌋ - (2 : ℤ) ^ L * ⌊(2 : ℚ) ^ n * A n⌋ =
        (2 : ℤ) ^ L - 1 := by
  exact neutral_window_iff_endpoint (fun j => ⌊(2 : ℚ) ^ j * A j⌋) n L alphabet

/-- Calibration supplies the alphabet for the rational endpoint criterion. -/
theorem calibrated_neutral_window_iff_endpoint {A : ℕ → ℚ} {x : ℝ}
    (h : Calibrated 2 x (fun j => (A j : ℝ))) (n L : ℕ) :
    (∀ i < L, ratInnovation 2 A (n + i) = 1) ↔
      ⌊(2 : ℚ) ^ (n + L) * A (n + L)⌋ - (2 : ℤ) ^ L * ⌊(2 : ℚ) ^ n * A n⌋ =
        (2 : ℤ) ^ L - 1 := by
  refine rat_neutral_window_iff_endpoint A n L fun i _ => ?_
  rw [← innovation_ratCast]
  exact ⟨h.innovation_nonneg _, h.innovation_le_base _⟩

/-- The offset-two rational Taylor approximants used in GF-88. -/
def gf88Approximant (n : ℕ) : ℚ := taylorPrefix (frontierDepth 2 n)

private theorem monotone_frontierDepth (r : ℕ) : Monotone (frontierDepth r) := by
  apply monotone_nat_of_le_succ
  intro n
  have h₁ : n + 1 ≤ 2 ^ (Nat.log 2 n + 1) := Nat.lt_pow_succ_log_self (by decide) n
  have h₂ : n + 1 < 2 ^ (Nat.log 2 n + 1 + 1) := by
    rw [pow_succ]
    have hpos : 0 < 2 ^ (Nat.log 2 n + 1) := by positivity
    omega
  have hlog := Nat.log_lt_of_lt_pow (by omega : n + 1 ≠ 0) h₂
  unfold frontierDepth
  omega

/-- The GF-88 offset-two frontier is a monotone calibrated lower approximation. -/
theorem gf88_calibrated : Calibrated 2 (Real.log 2) (fun n => (gf88Approximant n : ℝ)) := by
  have hmono : Monotone taylorPrefix := by
    apply monotone_nat_of_le_succ
    intro m
    rw [taylorPrefix_succ]
    exact le_add_of_nonneg_right (by positivity)
  refine ⟨by decide, fun a b hab => ?_, fun n => ?_⟩
  · exact_mod_cast hmono (monotone_frontierDepth 2 hab)
  · let m := frontierDepth 2 n
    have hm : 0 < m := by dsimp [m, frontierDepth]; omega
    obtain ⟨he, heb, heq⟩ := scaled_tail_expansion hm n 0
    simp [tailApprox, geometricMoment] at heb heq
    change 0 ≤ scaledError 2 (Real.log 2) (taylorPrefix m) n ∧
      scaledError 2 (Real.log 2) (taylorPrefix m) n ≤ (1 : ℝ) / 2
    rw [heq]
    refine ⟨he, heb.trans ?_⟩
    have hpow : 2 ^ Nat.log 2 n ≤ n + 1 := by
      by_cases hn : n = 0
      · simp [hn]
      · exact (Nat.pow_log_le_self 2 hn).trans (Nat.le_succ _)
    have hscale : (2 : ℝ) ^ n / (2 : ℝ) ^ m ≤ ((n : ℝ) + 1) / 4 := by
      change (2 : ℝ) ^ n / (2 : ℝ) ^ frontierDepth 2 n ≤ _
      rw [frontier_scale, show (2 : ℝ) ^ 2 = 4 by norm_num]
      exact div_le_div_of_nonneg_right (by exact_mod_cast hpow) (by norm_num)
    have hdepth : (n : ℝ) ≤ 2 * (m : ℝ) := by exact_mod_cast le_twice_frontierDepth 2 n
    rw [div_le_iff₀ (by positivity)]
    linarith

/-- The actual GF-88 neutral window is exactly the offset-two rational
endpoint relation, for any window length and starting shift. -/
theorem gf88_neutral_window_iff_endpoint (n L : ℕ) :
    (∀ i < L, ratInnovation 2 gf88Approximant (n + i) = 1) ↔
      ⌊(2 : ℚ) ^ (n + L) * gf88Approximant (n + L)⌋ -
        (2 : ℤ) ^ L * ⌊(2 : ℚ) ^ n * gf88Approximant n⌋ = (2 : ℤ) ^ L - 1 :=
  calibrated_neutral_window_iff_endpoint gf88_calibrated n L

end NormalityChecker.TaylorInnovationTails
