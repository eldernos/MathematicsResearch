module

public import NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.ClassicalDigitObstructions
public import NormalityChecker.Phase56ClassicalRecurrence
import all NormalityChecker.Phase56ClassicalRecurrence
public import Mathlib.Tactic

open Finset
open NormalityChecker
open ClassicalDigitObstructions GlobalArithmeticBounds
open Phase56ClassicalRecurrence SimpleNormalityKernel

@[expose] public section

namespace Phase67.Suffix

/-- Number of ones in the last `w` ternary digits, with leading zeroes if needed.
For a signed integer these digits are taken modulo `3^w`. -/
def countOnes : ℕ → ℤ → ℕ
  | 0, _ => 0
  | w + 1, z => countOnes w (z / 3) + if z % 3 = 1 then 1 else 0

/-- Adding one changes the number of ones by at most one, even across wraparound. -/
theorem countOnes_add_one (w : ℕ) (z : ℤ) :
    countOnes w z ≤ countOnes w (z + 1) + 1 ∧
    countOnes w (z + 1) ≤ countOnes w z + 1 := by
  induction w generalizing z with
  | zero => simp [countOnes]
  | succ w ih =>
    rw [countOnes, countOnes]
    have hz0 : 0 ≤ z % 3 := Int.emod_nonneg _ (by decide)
    have hz3 : z % 3 < 3 := Int.emod_lt_of_pos _ (by decide)
    rcases (show z % 3 = 0 ∨ z % 3 = 1 ∨ z % 3 = 2 by omega) with h | h | h
    · have hq : (z + 1) / 3 = z / 3 := by omega
      have hr : (z + 1) % 3 = 1 := by omega
      simp [hq, hr, h]; omega
    · have hq : (z + 1) / 3 = z / 3 := by omega
      have hr : (z + 1) % 3 = 2 := by omega
      simp [hq, hr, h]; omega
    · have hq : (z + 1) / 3 = z / 3 + 1 := by omega
      have hr : (z + 1) % 3 = 0 := by omega
      simpa [hq, hr, h] using ih (z / 3)

/-- The one-unit bound in both directions, including borrowing. -/
theorem countOnes_stable (w : ℕ) {a b : ℤ} (h : |b - a| ≤ 1) :
    countOnes w a ≤ countOnes w b + 1 ∧ countOnes w b ≤ countOnes w a + 1 := by
  have hh := abs_le.mp h
  rcases (show b = a ∨ b = a + 1 ∨ a = b + 1 by omega) with rfl | rfl | rfl
  · omega
  · exact countOnes_add_one w a
  · exact (countOnes_add_one w b).symm

/-- The first digit other than 2, read from the right within the suffix, is 1. -/
def erasesOnIncrement : ℕ → ℤ → Prop
  | 0, _ => False
  | w + 1, z => z % 3 = 1 ∨ (z % 3 = 2 ∧ erasesOnIncrement w (z / 3))

/-- The first digit other than 0, read from the right within the suffix, is 1. -/
def erasesOnDecrement : ℕ → ℤ → Prop
  | 0, _ => False
  | w + 1, z => z % 3 = 1 ∨ (z % 3 = 0 ∧ erasesOnDecrement w (z / 3))

theorem erasesOnIncrement_iff (w : ℕ) (z : ℤ) :
    erasesOnIncrement w z ↔ countOnes w z = countOnes w (z + 1) + 1 := by
  induction w generalizing z with
  | zero => simp [erasesOnIncrement, countOnes]
  | succ w ih =>
    rw [erasesOnIncrement, countOnes, countOnes]
    rcases (show z % 3 = 0 ∨ z % 3 = 1 ∨ z % 3 = 2 by omega) with h | h | h
    · have hq : (z + 1) / 3 = z / 3 := by omega
      have hr : (z + 1) % 3 = 1 := by omega
      simp [hq, hr, h]; omega
    · have hq : (z + 1) / 3 = z / 3 := by omega
      have hr : (z + 1) % 3 = 2 := by omega
      simp [hq, hr, h]
    · have hq : (z + 1) / 3 = z / 3 + 1 := by omega
      have hr : (z + 1) % 3 = 0 := by omega
      simp [hq, hr, h, ih]

theorem erasesOnDecrement_iff (w : ℕ) (z : ℤ) :
    erasesOnDecrement w z ↔ countOnes w z = countOnes w (z - 1) + 1 := by
  induction w generalizing z with
  | zero => simp [erasesOnDecrement, countOnes]
  | succ w ih =>
    rw [erasesOnDecrement, countOnes, countOnes]
    rcases (show z % 3 = 0 ∨ z % 3 = 1 ∨ z % 3 = 2 by omega) with h | h | h
    · have hq : (z - 1) / 3 = z / 3 - 1 := by omega
      have hr : (z - 1) % 3 = 2 := by omega
      simp [hq, hr, h, ih]
    · have hq : (z - 1) / 3 = z / 3 := by omega
      have hr : (z - 1) % 3 = 0 := by omega
      simp [hq, hr, h]
    · have hq : (z - 1) / 3 = z / 3 := by omega
      have hr : (z - 1) % 3 = 1 := by omega
      simp [hq, hr, h]; omega

/-- The two possible floors admit an omission exactly when the rational suffix
has no one or has a unique one at the increment's carry stop. -/
theorem increment_allows_omission (w : ℕ) (a : ℤ) :
    (countOnes w a = 0 ∨ countOnes w (a + 1) = 0) ↔
      (countOnes w a = 0 ∨ (countOnes w a = 1 ∧ erasesOnIncrement w a)) := by
  rw [erasesOnIncrement_iff]
  have h := (countOnes_add_one w a).1
  omega

/-- The corresponding possible omission for the actual borrow direction. -/
theorem decrement_allows_omission (w : ℕ) (a : ℤ) :
    (countOnes w a = 0 ∨ countOnes w (a - 1) = 0) ↔
      (countOnes w a = 0 ∨ (countOnes w a = 1 ∧ erasesOnDecrement w a)) := by
  rw [erasesOnDecrement_iff]
  have h := (countOnes_add_one w (a - 1)).2
  rw [sub_add_cancel] at h
  omega

private theorem prefix_div_three (x : ℝ) (n : ℕ) :
    ternaryPrefix x (n + 1) / 3 = ternaryPrefix x n := by
  change ⌊(3 : ℝ) ^ (n + 1) * x⌋ / (↑(3 : ℕ) : ℤ) = ⌊(3 : ℝ) ^ n * x⌋
  rw [← Int.floor_div_natCast]
  congr 1
  push_cast
  rw [pow_succ]
  ring

private theorem prefix_mod_three (x : ℝ) (n : ℕ) :
    ternaryPrefix x (n + 1) % 3 = (wordAt 3 1 x n : ℤ) := by
  have hs := ternary_word_eq_prefix_sub x n
  have hq := prefix_div_three x n
  omega

private theorem wordCount_succ (x : ℝ) (n : ℕ) :
    wordCount 3 1 x 1 (n + 1) =
      wordCount 3 1 x 1 n + if wordAt 3 1 x n = 1 then 1 else 0 := by
  classical
  unfold wordCount wordAt
  rw [range_add_one, filter_insert]
  split <;> simp_all

/-- The width-`w` suffix is exactly the actual word count between cuts `N`
and `N+w`, indexing fractional digit positions from one. -/
theorem suffix_eq_wordCount (x : ℝ) (N w : ℕ) :
    countOnes w (ternaryPrefix x (N + w)) =
      wordCount 3 1 x 1 (N + w) - wordCount 3 1 x 1 N := by
  have h : countOnes w (ternaryPrefix x (N + w)) + wordCount 3 1 x 1 N =
      wordCount 3 1 x 1 (N + w) := by
    induction w with
    | zero => simp [countOnes]
    | succ w ih =>
      rw [← Nat.add_assoc, countOnes, prefix_div_three, prefix_mod_three,
        wordCount_succ]
      by_cases hd : wordAt 3 1 x (N + w) = 1
      · have hc : (wordAt 3 1 x (N + w) : ℤ) = 1 := by exact_mod_cast hd
        rw [ite_eq_left hc, ite_eq_left hd]
        omega
      · have hc : (wordAt 3 1 x (N + w) : ℤ) ≠ 1 := by exact_mod_cast hd
        rw [ite_eq_right hc, ite_eq_right hd]
        omega
  omega

/-- The multiplier (s) times the initialized Euler Padé approximant. -/
noncomputable def padeApprox (s k : ℕ) : ℝ :=
  (s : ℝ) * (padeNumerator k : ℝ) / (padeDenominator k : ℝ)

def scaleLimit (s k : ℕ) : ℕ :=
  padeDenominator k * padeDenominator (k + 1) / (2 * s)

/-- Greatest admissible scale if one exists. The default is zero. -/
def doubledWidth (s k : ℕ) : ℕ := Nat.log 3 (scaleLimit s k)

theorem doubledWidth_spec {s k : ℕ} (hs : 0 < s)
    (h : 2 * s ≤ padeDenominator k * padeDenominator (k + 1)) :
    2 * s * 3 ^ doubledWidth s k ≤ padeDenominator k * padeDenominator (k + 1) ∧
      ∀ m, 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1) →
        m ≤ doubledWidth s k := by
  have hs2 : 0 < 2 * s := by omega
  have hl : 1 ≤ scaleLimit s k := by
    unfold scaleLimit
    apply (Nat.le_div_iff_mul_le hs2).mpr
    simpa using h
  constructor
  · rw [Nat.mul_comm (2 * s)]
    apply (Nat.le_div_iff_mul_le hs2).mp
    exact Nat.pow_log_le_self 3 (show scaleLimit s k ≠ 0 by omega)
  · intro m hm
    apply Nat.le_log_of_pow_le (by decide : 1 < 3)
    exact (Nat.le_div_iff_mul_le hs2).mpr (by rwa [Nat.mul_comm])

/-- The rational prefix is computable by integer division. -/
theorem padePrefix_eq_div (s k m : ℕ) :
    ternaryPrefix (padeApprox s k) m =
      ((3 : ℤ) ^ m * (s : ℤ) * (padeNumerator k : ℤ)) / (padeDenominator k : ℤ) := by
  have hz : (3 : ℝ) ^ m * padeApprox s k =
      (((3 : ℤ) ^ m * (s : ℤ) * (padeNumerator k : ℤ) : ℤ) : ℝ) /
        (padeDenominator k : ℝ) := by
    unfold padeApprox
    push_cast
    simp only [mul_div_assoc, mul_assoc]
  unfold ternaryPrefix
  rw [hz, Int.floor_div_natCast, Int.floor_intCast]

private theorem scaled_error {s k m : ℕ} (hs : 0 < s)
    (hm : 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1)) :
    |(3 : ℝ) ^ m * ((s : ℝ) * Real.exp 1) - (3 : ℝ) ^ m * padeApprox s k| < 1 := by
  let q : ℝ := padeDenominator k
  let r : ℝ := padeDenominator (k + 1)
  let t : ℝ := (3 : ℝ) ^ m * (s : ℝ)
  have hq : 0 < q := by dsimp [q]; exact_mod_cast padeDenominator_pos k
  have hr : 0 < r := by dsimp [r]; exact_mod_cast padeDenominator_pos (k + 1)
  have ht : 0 < t := by
    have hs' : (0 : ℝ) < s := by exact_mod_cast hs
    dsimp [t]
    positivity
  have hmul : 2 * t ≤ q * r := by
    have hc : (2 : ℝ) * (s : ℝ) * (3 : ℝ) ^ m ≤ q * r := by dsimp [q, r]; exact_mod_cast hm
    dsimp [t]
    linarith only [hc, show 2 * ((3 : ℝ) ^ m * (s : ℝ)) = 2 * (s : ℝ) * (3 : ℝ) ^ m by ring]
  have hd : (3 : ℝ) ^ m * ((s : ℝ) * Real.exp 1) - (3 : ℝ) ^ m * padeApprox s k =
      t * (q * Real.exp 1 - padeNumerator k) / q := by
    unfold padeApprox
    have hq' : (padeDenominator k : ℝ) ≠ 0 := hq.ne'
    dsimp [q, t]
    field_simp [hq']
  rw [hd, abs_div, abs_mul, abs_of_pos hq, abs_of_pos ht, div_lt_iff₀ hq, one_mul]
  have hlt : |q * Real.exp 1 - padeNumerator k| < 2 / r := pade_error_lt k
  calc
    t * |q * Real.exp 1 - padeNumerator k| < t * (2 / r) :=
      mul_lt_mul_of_pos_left hlt ht
    _ = 2 * t / r := by ring
    _ ≤ q := (div_le_iff₀ hr).mpr (by simpa [mul_comm q r] using hmul)

private theorem floor_neighbors {a b : ℝ} (h : |b - a| < 1) :
    |⌊b⌋ - ⌊a⌋| ≤ 1 := by
  have hh := abs_lt.mp h
  have hb : ⌊b⌋ < ⌊a⌋ + 2 := by
    apply Int.floor_lt.mpr
    push_cast
    linarith [Int.lt_floor_add_one a]
  have ha : ⌊a⌋ < ⌊b⌋ + 2 := by
    apply Int.floor_lt.mpr
    push_cast
    linarith [Int.lt_floor_add_one b]
  exact abs_le.mpr (by omega)

/-- At every admissible scale, the scaled floors differ by at most one. -/
theorem padePrefix_stable {s k m : ℕ} (hs : 0 < s)
    (hm : 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1)) :
    |ternaryPrefix ((s : ℝ) * Real.exp 1) m - ternaryPrefix (padeApprox s k) m| ≤ 1 :=
  floor_neighbors (scaled_error hs hm)

private theorem pade_sign (s k m : ℕ) (hs : 0 < s) :
    (Even k → (3 : ℝ) ^ m * padeApprox s k < (3 : ℝ) ^ m * ((s : ℝ) * Real.exp 1)) ∧
    (Odd k → (3 : ℝ) ^ m * ((s : ℝ) * Real.exp 1) < (3 : ℝ) ^ m * padeApprox s k) := by
  have hq : (0 : ℝ) < padeDenominator k := by exact_mod_cast padeDenominator_pos k
  have hs' : (0 : ℝ) < s := by exact_mod_cast hs
  have ht : 0 < (3 : ℝ) ^ m * (s : ℝ) := by positivity
  have hj : 0 < padeMoment k / (k.factorial : ℝ) := div_pos (padeMoment_pos k) (by positivity)
  have h := pade_error_formula k
  have hd : (3 : ℝ) ^ m * ((s : ℝ) * Real.exp 1) - (3 : ℝ) ^ m * padeApprox s k =
      ((3 : ℝ) ^ m * (s : ℝ)) * (((padeDenominator k : ℝ) * Real.exp 1 - padeNumerator k) /
        (padeDenominator k : ℝ)) := by
    unfold padeApprox
    field_simp [hq.ne']
  constructor
  · intro he
    rw [he.neg_one_pow, one_mul] at h
    exact sub_pos.mp (by rw [hd, h]; exact mul_pos ht (div_pos hj hq))
  · intro ho
    rw [ho.neg_one_pow, neg_one_mul] at h
    exact sub_neg.mp (by rw [hd, h]; exact mul_neg_of_pos_of_neg ht (div_neg_of_neg_of_pos (neg_neg_of_pos hj) hq))

/-- The genuine floor is the rational floor or its successor at even indices,
and the rational floor or its predecessor at odd indices. -/
theorem padePrefix_signed_neighbor {s k m : ℕ} (hs : 0 < s)
    (hm : 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1)) :
    let a := ternaryPrefix (padeApprox s k) m
    let b := ternaryPrefix ((s : ℝ) * Real.exp 1) m
    (Even k → b = a ∨ b = a + 1) ∧ (Odd k → b = a ∨ b = a - 1) := by
  have h := abs_le.mp (padePrefix_stable hs hm)
  have hsign := pade_sign s k m hs
  constructor
  · intro he
    have hc := Int.floor_mono (hsign.1 he).le
    change ternaryPrefix (padeApprox s k) m ≤ ternaryPrefix ((s : ℝ) * Real.exp 1) m at hc
    omega
  · intro ho
    have hc := Int.floor_mono (hsign.2 ho).le
    change ternaryPrefix ((s : ℝ) * Real.exp 1) m ≤ ternaryPrefix (padeApprox s k) m at hc
    omega

/-- The genuine count on any band ending at an admissible scale differs from
the rational count on the same band by at most one. -/
theorem pade_band_count_stable {s k N m : ℕ} (hs : 0 < s) (hNm : N ≤ m)
    (hm : 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1)) :
    let a := wordCount 3 1 (padeApprox s k) 1 m - wordCount 3 1 (padeApprox s k) 1 N
    let b := wordCount 3 1 ((s : ℝ) * Real.exp 1) 1 m -
      wordCount 3 1 ((s : ℝ) * Real.exp 1) 1 N
    a ≤ b + 1 ∧ b ≤ a + 1 := by
  have h := countOnes_stable (m - N) (padePrefix_stable hs hm)
  have hcut : N + (m - N) = m := by omega
  have ha := suffix_eq_wordCount (padeApprox s k) N (m - N)
  have hb := suffix_eq_wordCount ((s : ℝ) * Real.exp 1) N (m - N)
  rw [hcut] at ha hb
  rwa [ha, hb] at h

/-- Two rational ones force a genuine one inside the very same band. -/
theorem pade_two_ones_force_one {s k N m : ℕ} (hs : 0 < s) (hNm : N ≤ m)
    (hm : 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1))
    (h : 2 ≤ wordCount 3 1 (padeApprox s k) 1 m - wordCount 3 1 (padeApprox s k) 1 N) :
    ∃ n, N ≤ n ∧ n < m ∧ wordAt 3 1 ((s : ℝ) * Real.exp 1) n = 1 := by
  have hbound := (pade_band_count_stable hs hNm hm).1
  by_contra! hmiss
  generalize hx : ((s : ℝ) * Real.exp 1) = x at *
  have hfixed : ∀ j, N ≤ j → j ≤ m → wordCount 3 1 x 1 j = wordCount 3 1 x 1 N := by
    intro j hj
    induction j, hj using Nat.le_induction with
    | base => intro _; rfl
    | succ j hj ih =>
      intro hjm
      rw [wordCount_succ, ih (by omega), ite_eq_right (hmiss j hj (by omega)), Nat.add_zero]
  have hzero := hfixed m hNm le_rfl
  omega

/-- Genuine omission forces the rational suffix into the exact sign-specific
language allowed by the one-unit ambiguity. -/
theorem pade_omission_forces_language {s k N m : ℕ} (hs : 0 < s) (hNm : N ≤ m)
    (hm : 2 * s * 3 ^ m ≤ padeDenominator k * padeDenominator (k + 1))
    (hzero : wordCount 3 1 ((s : ℝ) * Real.exp 1) 1 m -
      wordCount 3 1 ((s : ℝ) * Real.exp 1) 1 N = 0) :
    let a := ternaryPrefix (padeApprox s k) m
    let w := m - N
    (Even k → countOnes w a = 0 ∨ (countOnes w a = 1 ∧ erasesOnIncrement w a)) ∧
    (Odd k → countOnes w a = 0 ∨ (countOnes w a = 1 ∧ erasesOnDecrement w a)) := by
  have hcut : N + (m - N) = m := by omega
  have hb := suffix_eq_wordCount ((s : ℝ) * Real.exp 1) N (m - N)
  rw [hcut, hzero] at hb
  have hsigned := padePrefix_signed_neighbor hs hm
  dsimp only at hsigned ⊢
  constructor
  · intro he
    apply (increment_allows_omission _ _).mp
    rcases hsigned.1 he with h | h
    · exact Or.inl (h ▸ hb)
    · exact Or.inr (h ▸ hb)
  · intro ho
    apply (decrement_allows_omission _ _).mp
    rcases hsigned.2 ho with h | h
    · exact Or.inl (h ▸ hb)
    · exact Or.inr (h ▸ hb)

private theorem le_padeDenominator_succ (k : ℕ) : k + 1 ≤ padeDenominator (k + 1) := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [padeDenominator]
    have hcoef : 1 ≤ 4 * (k + 1) + 2 := by omega
    have hmul := Nat.mul_le_mul_right (padeDenominator (k + 1)) hcoef
    have hpos := padeDenominator_pos k
    simp only [one_mul] at hmul
    omega

private theorem width_eventually (s M : ℕ) :
    ∃ K, ∀ k, K ≤ k →
      2 * s * 3 ^ M ≤ padeDenominator k * padeDenominator (k + 1) := by
  refine ⟨2 * s * 3 ^ M, fun k hk => ?_⟩
  calc
    2 * s * 3 ^ M ≤ k + 1 := by omega
    _ ≤ padeDenominator (k + 1) := le_padeDenominator_succ k
    _ ≤ padeDenominator k * padeDenominator (k + 1) :=
      Nat.le_mul_of_pos_left _ (padeDenominator_pos k)

/-- Padé observation widths tend to infinity for each fixed positive multiplier. -/
theorem doubledWidth_eventually_ge (s M : ℕ) (hs : 0 < s) :
    ∃ K, ∀ k, K ≤ k → M ≤ doubledWidth s k := by
  obtain ⟨K, hK⟩ := width_eventually s M
  refine ⟨K, fun k hk => ?_⟩
  apply Nat.le_log_of_pow_le (by decide : 1 < 3)
  exact (Nat.le_div_iff_mul_le (show 0 < 2 * s by omega)).mpr
    (by rw [Nat.mul_comm]; exact hK k hk)

/-- Number of middle trits in the maximal admissible fractional Padé prefix.
Returns zero where no scale is admissible. -/
noncomputable def padeCount (s k : ℕ) : ℕ :=
  wordCount 3 1 (padeApprox s k) 1 (doubledWidth s k)

/-- An executable integer formula for the actual rational word count. -/
theorem padeCount_eq_countOnes_div (s k : ℕ) :
    padeCount s k = countOnes (doubledWidth s k)
      (((3 : ℤ) ^ doubledWidth s k * (s : ℤ) * (padeNumerator k : ℤ)) /
        (padeDenominator k : ℤ)) := by
  have h := suffix_eq_wordCount (padeApprox s k) 0 (doubledWidth s k)
  have hzero : wordCount 3 1 (padeApprox s k) 1 0 = 0 := by simp [wordCount]
  simpa only [zero_add, hzero, Nat.sub_zero, padePrefix_eq_div, padeCount] using h.symm

private theorem wordCount_mono (x : ℝ) {a b : ℕ} (hab : a ≤ b) :
    wordCount 3 1 x 1 a ≤ wordCount 3 1 x 1 b := by
  classical
  unfold wordCount
  apply Finset.card_le_card
  intro n hn
  rw [mem_filter, mem_range] at hn ⊢
  exact ⟨lt_of_lt_of_le hn.1 hab, hn.2⟩

private theorem unbounded_wordCount_iff (x : ℝ) :
    (∀ C : ℕ, ∃ n : ℕ, C < wordCount 3 1 x 1 n) ↔ TernaryRecurs x 1 := by
  constructor
  · intro h N
    by_contra! hmiss
    have hfixed : ∀ n, N ≤ n → wordCount 3 1 x 1 n = wordCount 3 1 x 1 N := by
      intro n hn
      induction n, hn using Nat.le_induction with
      | base => rfl
      | succ n hn ih => rw [wordCount_succ, ih, ite_eq_right (hmiss n hn), Nat.add_zero]
    obtain ⟨n, hn⟩ := h (wordCount 3 1 x 1 N)
    by_cases hN : N ≤ n
    · exact (Nat.ne_of_gt hn) (hfixed n hN)
    · exact (Nat.not_le_of_gt hn) (wordCount_mono x (by omega))
  · intro h C
    induction C with
    | zero =>
      obtain ⟨n, _, hd⟩ := h 0
      refine ⟨n + 1, ?_⟩
      rw [wordCount_succ, ite_eq_left hd]
      omega
    | succ C ih =>
      obtain ⟨n, hn⟩ := ih
      obtain ⟨j, hj, hd⟩ := h n
      have hmono := wordCount_mono x hj
      refine ⟨j + 1, ?_⟩
      rw [wordCount_succ, ite_eq_left hd]
      omega

private theorem maximal_count_stable {s k : ℕ} (hs : 0 < s) :
    let c := wordCount 3 1 ((s : ℝ) * Real.exp 1) 1 (doubledWidth s k)
    padeCount s k ≤ c + 1 ∧ c ≤ padeCount s k + 1 := by
  classical
  by_cases h : 2 * s ≤ padeDenominator k * padeDenominator (k + 1)
  · have hh := pade_band_count_stable hs (Nat.zero_le (doubledWidth s k))
      (doubledWidth_spec hs h).1
    simpa [padeCount, wordCount] using hh
  · have hz : scaleLimit s k = 0 := by
      apply Nat.div_eq_of_lt
      exact Nat.lt_of_not_ge h
    have hw : doubledWidth s k = 0 := by
      rw [doubledWidth, hz]
      decide
    simp [padeCount, hw, wordCount]

/-- Unbounded rational prefix counts at the doubled scale are equivalent to
recurrence of the middle trit of the full multiplied Euler constant. -/
theorem padeCount_unbounded_iff_recurs (s : ℕ) (hs : 0 < s) :
    (∀ C : ℕ, ∃ k : ℕ, C < padeCount s k) ↔ TernaryRecurs ((s : ℝ) * Real.exp 1) 1 := by
  rw [← unbounded_wordCount_iff]
  constructor
  · intro h C
    obtain ⟨k, hk⟩ := h (C + 1)
    have hbound := (maximal_count_stable (k := k) hs).1
    exact ⟨doubledWidth s k, by omega⟩
  · intro h C
    obtain ⟨n, hn⟩ := h (C + 1)
    obtain ⟨K, hK⟩ := doubledWidth_eventually_ge s n hs
    have hmono := wordCount_mono ((s : ℝ) * Real.exp 1) (hK K le_rfl)
    have hbound := (maximal_count_stable (k := K) hs).2
    exact ⟨K, by omega⟩

/-- For doubling, rational count unboundedness is equivalent to recurrence of
both outer trits of Euler's number by the Phase 56 carry theorem. -/
theorem padeCount_two_unbounded_iff_outer_recurs :
    (∀ C : ℕ, ∃ k : ℕ, C < padeCount 2 k) ↔
      TernaryRecurs (Real.exp 1) 0 ∧ TernaryRecurs (Real.exp 1) 2 := by
  rw [padeCount_unbounded_iff_recurs 2 (by decide)]
  exact (ternary_outer_recurrence_iff _).symm

/-- Unboundedness for the original multiplier is equivalent to recurrence of
the middle trit of Euler's number itself. -/
theorem padeCount_one_unbounded_iff_middle_recurs :
    (∀ C : ℕ, ∃ k : ℕ, C < padeCount 1 k) ↔ TernaryRecurs (Real.exp 1) 1 := by
  simpa using padeCount_unbounded_iff_recurs 1 (by decide)

/-- Full ternary alphabet recurrence is equivalent to unbounded rational
counts at both fixed multipliers. -/
theorem padeCount_one_two_unbounded_iff_full_alphabet :
    ((∀ C : ℕ, ∃ k : ℕ, C < padeCount 1 k) ∧ (∀ C : ℕ, ∃ k : ℕ, C < padeCount 2 k)) ↔
      ∀ d : ℕ, d < 3 → TernaryRecurs (Real.exp 1) d := by
  rw [padeCount_one_unbounded_iff_middle_recurs, padeCount_unbounded_iff_recurs 2 (by decide)]
  exact (ternary_full_alphabet_iff _).symm

#print axioms countOnes_stable
#print axioms increment_allows_omission
#print axioms decrement_allows_omission
#print axioms suffix_eq_wordCount
#print axioms doubledWidth_spec
#print axioms padePrefix_eq_div
#print axioms padePrefix_signed_neighbor
#print axioms pade_band_count_stable
#print axioms pade_two_ones_force_one
#print axioms pade_omission_forces_language
#print axioms padeCount_eq_countOnes_div
#print axioms padeCount_unbounded_iff_recurs
#print axioms padeCount_two_unbounded_iff_outer_recurs
#print axioms padeCount_one_unbounded_iff_middle_recurs
#print axioms padeCount_one_two_unbounded_iff_full_alphabet

end Phase67.Suffix
