module

public import NormalityChecker.ConvergenceDynamics

/-! # Word counts under addition or subtraction of a sparse digit stream

A zero word of the perturbation shields the source word when the final guard
cannot propagate the incoming carry (or borrow). No independence is assumed.
-/

@[expose] public section

namespace NormalityChecker.GuardedTranslations

open Finset SimpleNormalityKernel ConvergenceDynamics

/-- Carry in scaled prefix arithmetic. For subtraction the borrow is negative. -/
noncomputable def adjustment (b : ℕ) (s : ℤ) (y z : ℝ) (n : ℕ) : ℤ :=
  intPrefix b (y + (s : ℝ) * z) n - intPrefix b y n - s * intPrefix b z n

theorem adjustment_eq_floor (b : ℕ) (s : ℤ) (y z : ℝ) (n : ℕ) :
    adjustment b s y z n = ⌊shift b y n + (s : ℝ) * shift b z n⌋ := by
  have h : (b : ℝ)^n * (y + (s : ℝ)*z) =
      (shift b y n + (s : ℝ)*shift b z n) +
        ((intPrefix b y n + s * intPrefix b z n : ℤ) : ℝ) := by
    unfold shift Int.fract intPrefix
    push_cast
    ring
  unfold adjustment
  unfold intPrefix at h ⊢
  rw [h, Int.floor_add_intCast]
  ring

theorem add_states (b : ℕ) (y z : ℝ) (n : ℕ) :
    adjustment b 1 y z n = 0 ∨ adjustment b 1 y z n = 1 := by
  rw [adjustment_eq_floor]
  simp only [Int.cast_one, one_mul]
  have h₁ : 0 ≤ ⌊shift b y n + shift b z n⌋ :=
    Int.floor_nonneg.mpr (add_nonneg (Int.fract_nonneg _) (Int.fract_nonneg _))
  have h₂ : ⌊shift b y n + shift b z n⌋ < (2 : ℤ) := by
    apply Int.floor_lt.mpr
    push_cast
    have hy : shift b y n < 1 := Int.fract_lt_one _
    have hz : shift b z n < 1 := Int.fract_lt_one _
    linarith
  omega

theorem sub_states (b : ℕ) (y z : ℝ) (n : ℕ) :
    adjustment b (-1) y z n = -1 ∨ adjustment b (-1) y z n = 0 := by
  rw [adjustment_eq_floor]
  have hy := Int.fract_nonneg ((b : ℝ)^n*y)
  have hy' := Int.fract_lt_one ((b : ℝ)^n*y)
  have hz := Int.fract_nonneg ((b : ℝ)^n*z)
  have hz' := Int.fract_lt_one ((b : ℝ)^n*z)
  unfold shift
  push_cast
  have h₁ : (-1 : ℤ) ≤ ⌊Int.fract ((b:ℝ)^n*y) + -1 * Int.fract ((b:ℝ)^n*z)⌋ :=
    Int.le_floor.mpr (by push_cast; linarith)
  have h₂ : ⌊Int.fract ((b:ℝ)^n*y) + -1 * Int.fract ((b:ℝ)^n*z)⌋ < (1:ℤ) :=
    Int.floor_lt.mpr (by push_cast; linarith)
  omega

/-- The only hidden information in addition of two digit blocks is their two
endpoint carries, of which the left one vanishes modulo the word modulus. -/
theorem word_translate (b L n : ℕ) (s : ℤ) (y z : ℝ) :
    (wordAt b L (y + (s:ℝ)*z) n : ℤ) =
      wordAt b L y n + s * wordAt b L z n + adjustment b s y z (n+L) -
      (b:ℤ)^L * adjustment b s y z n := by
  simp only [wordAt_eq_prefix_sub, adjustment]
  ring

theorem word_append (b q r n : ℕ) (z : ℝ) :
    wordAt b (q+r) z n = b^r * wordAt b q z n + wordAt b r z (n+q) := by
  have h : (wordAt b (q+r) z n : ℤ) =
      (b:ℤ)^r * wordAt b q z n + wordAt b r z (n+q) := by
    simp only [wordAt_eq_prefix_sub, Nat.add_assoc, pow_add]
    ring
  exact_mod_cast h

private theorem zero_parts {b q r n : ℕ} {z : ℝ} (hb : 1 ≤ b)
    (hz : wordAt b (q+r) z n = 0) :
    wordAt b q z n = 0 ∧ wordAt b r z (n+q) = 0 := by
  rw [word_append] at hz
  have bp : b^r ≠ 0 := pow_ne_zero _ (by omega)
  have hmul : b^r * wordAt b q z n = 0 := by omega
  exact ⟨(Nat.mul_eq_zero.mp hmul).resolve_left bp, by omega⟩

private theorem word_upper {b : ℕ} (hb : 1 ≤ b) (q n : ℕ) (y : ℝ) :
    (wordAt b q y n : ℤ) < (b : ℤ)^q := by exact_mod_cast wordAt_lt hb q y n

/-- A zero perturbation word and a source guard other than the all-maximal
word certify that addition preserves this occurrence. -/
theorem add_word_of_guard {b q r n : ℕ} (hb : 1 ≤ b) (y z : ℝ)
    (hz : wordAt b (q+r) z n = 0) (hg : wordAt b r y (n+q) + 1 < b^r) :
    wordAt b q (y+z) n = wordAt b q y n := by
  obtain ⟨hq, hr⟩ := zero_parts hb hz
  have remove := word_translate b r (n+q) 1 y z
  have main := word_translate b q n 1 y z
  simp only [Int.cast_one, one_mul, hq, hr, Nat.cast_zero, add_zero] at main remove
  have hguard : (wordAt b r y (n+q) : ℤ) + 1 < (b:ℤ)^r := by exact_mod_cast hg
  have hc : adjustment b 1 y z (n+q) = 0 := by
    rcases add_states b y z (n+q) with h | h
    · exact h
    · rw [h, mul_one] at remove
      rcases add_states b y z (n+q+r) with h' | h' <;> rw [h'] at remove <;> omega
  rw [hc, add_zero] at main
  have upper := word_upper hb q n y
  rcases add_states b y z n with h | h <;> rw [h] at main <;> simp only [mul_zero, mul_one] at main <;> omega

/-- For subtraction the guard is any word other than the all-zero word. -/
theorem sub_word_of_guard {b q r n : ℕ} (hb : 1 ≤ b) (y z : ℝ)
    (hz : wordAt b (q+r) z n = 0) (hg : 0 < wordAt b r y (n+q)) :
    wordAt b q (y-z) n = wordAt b q y n := by
  obtain ⟨hq, hr⟩ := zero_parts hb hz
  have remove := word_translate b r (n+q) (-1) y z
  have main := word_translate b q n (-1) y z
  simp only [Int.cast_neg, Int.cast_one, neg_one_mul, ← sub_eq_add_neg, hq, hr,
    Nat.cast_zero, neg_zero] at main remove
  have ur := word_upper hb r (n+q) (y-z)
  have uq := word_upper hb q n (y-z)
  have hc : adjustment b (-1) y z (n+q) = 0 := by
    rcases sub_states b y z (n+q) with h | h
    · rw [h, mul_neg_one] at remove
      rcases sub_states b y z (n+q+r) with h' | h' <;> rw [h'] at remove <;> omega
    · exact h
  rw [hc, add_zero] at main
  rcases sub_states b y z n with h | h <;> rw [h] at main <;> simp only [mul_zero, mul_neg_one] at main <;> omega

private theorem count_eq_sum (b L w N : ℕ) (x : ℝ) :
    wordCount b L x w N = ∑ i ∈ range N, if wordAt b L x i = w then 1 else 0 := by
  classical
  exact Finset.card_filter (fun i => wordAt b L x i = w) (range N)

private theorem count_of_guard (b q r w v N : ℕ) (x y z : ℝ)
    (preserve : ∀ i, wordAt b (q+r) z i = 0 → wordAt b r y (i+q) ≠ v →
        wordAt b q x i = wordAt b q y i) :
    wordCount b q y w N + wordCount b (q+r) z 0 N ≤
      N + wordCount b q x w N + wordCount b (q+r) y (b^r*w+v) N := by
  classical
  have step (i : ℕ) :
      (if wordAt b q y i = w then 1 else 0) + (if wordAt b (q+r) z i = 0 then 1 else 0) ≤
      1 + (if wordAt b q x i = w then 1 else 0) +
        (if wordAt b (q+r) y i = b^r*w+v then 1 else 0) := by
    by_cases hy : wordAt b q y i = w
    · by_cases hz : wordAt b (q+r) z i = 0
      · by_cases htail : wordAt b r y (i+q) = v
        · have hall : wordAt b (q+r) y i = b^r*w+v := by rw [word_append, hy, htail]
          simp [hy, hz, hall]
        · have hx := (preserve i hz htail).trans hy
          simp [hy, hz, hx]
      · simp [hy, hz]
        omega
    · simp [hy]
      split_ifs <;> omega
  have h := sum_le_sum (s := range N) (fun i _ => step i)
  simpa only [count_eq_sum, sum_add_distrib, sum_const, card_range, nsmul_eq_mul, mul_one, Nat.cast_id] using h

/-- All counts use the same N starts, reading q+r digits at each. For a
finite recorded prefix censor the right edge before using the inequality. -/
theorem add_guarded_word_count {b : ℕ} (hb : 1 ≤ b) (q r w N : ℕ) (y z : ℝ) :
    wordCount b q y w N + wordCount b (q+r) z 0 N ≤
      N + wordCount b q (y+z) w N + wordCount b (q+r) y (b^r*w+(b^r-1)) N := by
  apply count_of_guard
  intro i hz hg
  have ht := wordAt_lt hb r y (i+q)
  exact add_word_of_guard hb y z hz (by omega)

theorem sub_guarded_word_count {b : ℕ} (hb : 1 ≤ b) (q r w N : ℕ) (y z : ℝ) :
    wordCount b q y w N + wordCount b (q+r) z 0 N ≤
      N + wordCount b q (y-z) w N + wordCount b (q+r) y (b^r*w) N := by
  simpa only [add_zero] using count_of_guard b q r w 0 N (y-z) y z
    (fun i hz hg => sub_word_of_guard hb y z hz (by omega))

end NormalityChecker.GuardedTranslations
