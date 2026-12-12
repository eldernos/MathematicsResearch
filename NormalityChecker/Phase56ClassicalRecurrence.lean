module

public import NormalityChecker.Phase55ClassicalRecurrence
import all NormalityChecker.Phase55ClassicalRecurrence
import all NormalityChecker.SimpleNormalityKernel
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-! # Phase 56 classical digit recurrence -/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase56ClassicalRecurrence

open SimpleNormalityKernel SharpTranslation DiscrepancyGeometry ClassicalDigitBounds

/-! ## Ternary carry alternation -/

/-- Signed integer prefix, including the integer part of the expansion. -/
noncomputable def ternaryPrefix (x : ℝ) (n : ℕ) : ℤ := ⌊(3 : ℝ) ^ n * x⌋

/-- Carry into the prefix of length `n` when doubling. -/
noncomputable def ternaryDoubleCarry (x : ℝ) (n : ℕ) : ℤ :=
  ternaryPrefix (2 * x) n - 2 * ternaryPrefix x n

/-- The given ternary digit occurs at arbitrarily late indices. -/
def TernaryRecurs (x : ℝ) (d : ℕ) : Prop :=
  ∀ K : ℕ, ∃ n : ℕ, K ≤ n ∧ wordAt 3 1 x n = d

private theorem doubleCarry_eq_floor (x : ℝ) (n : ℕ) :
    ternaryDoubleCarry x n = ⌊2 * shift 3 x n⌋ := by
  unfold ternaryDoubleCarry ternaryPrefix shift
  rw [show (3 : ℝ) ^ n * (2 * x) =
    2 * Int.fract ((3 : ℝ) ^ n * x) + ((2 * ⌊(3 : ℝ) ^ n * x⌋ : ℤ) : ℝ) by
      simp only [Int.fract, Int.cast_mul, Int.cast_ofNat]; ring,
    Int.floor_add_intCast, add_sub_cancel_right]
  norm_num

/-- Each doubling carry is a bit, including the carry into the integer part. -/
theorem ternaryDoubleCarry_bounds (x : ℝ) (n : ℕ) :
    0 ≤ ternaryDoubleCarry x n ∧ ternaryDoubleCarry x n ≤ 1 := by
  rw [doubleCarry_eq_floor]
  have hl : (0 : ℝ) ≤ 2 * shift 3 x n := by linarith [(shift_mem 3 x n).1]
  have hu : (2 : ℝ) * shift 3 x n < (2 : ℤ) := by
    norm_num
    linarith [(shift_mem 3 x n).2]
  exact ⟨Int.floor_nonneg.mpr hl, by have := Int.floor_lt.mpr hu; omega⟩

private theorem ternary_word_eq_prefix_sub (x : ℝ) (n : ℕ) :
    (wordAt 3 1 x n : ℤ) = ternaryPrefix x (n + 1) - 3 * ternaryPrefix x n := by
  rw [wordAt, pow_one, Int.natCast_floor_eq_floor (by
    have := (shift_mem 3 x n).1
    positivity)]
  unfold ternaryPrefix shift
  rw [pow_succ, show (3 : ℝ) ^ n * 3 * x =
    3 * Int.fract ((3 : ℝ) ^ n * x) + ((3 * ⌊(3 : ℝ) ^ n * x⌋ : ℤ) : ℝ) by
      simp only [Int.fract, Int.cast_mul, Int.cast_ofNat]; ring,
    Int.floor_add_intCast, add_sub_cancel_right]
  norm_num

private theorem ternary_word_lt (x : ℝ) (n : ℕ) : wordAt 3 1 x n < 3 := by
  rw [wordAt, pow_one, Nat.floor_lt (by
    have := (shift_mem 3 x n).1
    positivity)]
  norm_num
  linarith [(shift_mem 3 x n).2]

private theorem carry_digit (x : ℝ) (n : ℕ) :
    (wordAt 3 1 (2 * x) n : ℤ) = 2 * (wordAt 3 1 x n : ℤ) +
      ternaryDoubleCarry x (n + 1) - 3 * ternaryDoubleCarry x n := by
  rw [ternary_word_eq_prefix_sub, ternary_word_eq_prefix_sub]
  unfold ternaryDoubleCarry
  ring

private theorem carry_cases (x : ℝ) (n : ℕ) :
    (ternaryDoubleCarry x n = 0 ∧ ternaryDoubleCarry x (n + 1) = 1 ∧
      wordAt 3 1 x n = 0 ∧ wordAt 3 1 (2 * x) n = 1) ∨
    (ternaryDoubleCarry x n = 1 ∧ ternaryDoubleCarry x (n + 1) = 0 ∧
      wordAt 3 1 x n = 2 ∧ wordAt 3 1 (2 * x) n = 1) ∨
    (ternaryDoubleCarry x n = ternaryDoubleCarry x (n + 1) ∧
      wordAt 3 1 (2 * x) n ≠ 1 ∧
      (wordAt 3 1 x n = 0 → ternaryDoubleCarry x n = 0) ∧
      (wordAt 3 1 x n = 2 → ternaryDoubleCarry x n = 1)) := by
  have := carry_digit x n
  obtain ⟨_, _⟩ := ternaryDoubleCarry_bounds x n
  obtain ⟨_, _⟩ := ternaryDoubleCarry_bounds x (n + 1)
  have := ternary_word_lt x n
  have := ternary_word_lt (2 * x) n
  omega

/-- Count changes of carry from `a` to `c` in the first `N` ternary positions. -/
noncomputable def ternaryFlipCount (x : ℝ) (a c : ℤ) (N : ℕ) : ℕ :=
  ((range N).filter fun n =>
    ternaryDoubleCarry x n = a ∧ ternaryDoubleCarry x (n + 1) = c).card

private theorem card_filter_range_succ (P : ℕ → Prop) [DecidablePred P] (N : ℕ) :
    ((range (N + 1)).filter P).card = ((range N).filter P).card + if P N then 1 else 0 := by
  rw [range_add_one, filter_insert]
  split <;> simp_all

/-- The companion ones split into the two orientations, whose difference telescopes. -/
theorem ternary_carry_endpoint (x : ℝ) (N : ℕ) :
    2 * (ternaryFlipCount x 0 1 N : ℤ) =
        (wordCount 3 1 (2 * x) 1 N : ℤ) + ternaryDoubleCarry x N - ternaryDoubleCarry x 0 ∧
    2 * (ternaryFlipCount x 1 0 N : ℤ) =
        (wordCount 3 1 (2 * x) 1 N : ℤ) + ternaryDoubleCarry x 0 - ternaryDoubleCarry x N := by
  classical
  induction N with
  | zero => simp [ternaryFlipCount, wordCount]
  | succ N ih =>
    unfold ternaryFlipCount wordCount at ih ⊢
    simp only [card_filter_range_succ, Nat.cast_add]
    rcases carry_cases x N with h | h | h
    · obtain ⟨h₀, h₁, _, hd⟩ := h
      change ⌊(3 : ℝ) ^ 1 * shift 3 (2 * x) N⌋₊ = 1 at hd
      simp [h₀, h₁] at *
      omega
    · obtain ⟨h₀, h₁, _, hd⟩ := h
      change ⌊(3 : ℝ) ^ 1 * shift 3 (2 * x) N⌋₊ = 1 at hd
      simp [h₀, h₁] at *
      omega
    · obtain ⟨he, hd, _, _⟩ := h
      change ⌊(3 : ℝ) ^ 1 * shift 3 (2 * x) N⌋₊ ≠ 1 at hd
      simp [← he] at *
      omega

/-- The doubling carry identity on the suffix from position `K` through position `N - 1`. -/
theorem ternary_carry_suffix (x : ℝ) (K N : ℕ) :
    2 * ((ternaryFlipCount x 0 1 N : ℤ) - ternaryFlipCount x 0 1 K) =
        ((wordCount 3 1 (2 * x) 1 N : ℤ) - wordCount 3 1 (2 * x) 1 K) +
          ternaryDoubleCarry x N - ternaryDoubleCarry x K ∧
    2 * ((ternaryFlipCount x 1 0 N : ℤ) - ternaryFlipCount x 1 0 K) =
        ((wordCount 3 1 (2 * x) 1 N : ℤ) - wordCount 3 1 (2 * x) 1 K) +
          ternaryDoubleCarry x K - ternaryDoubleCarry x N := by
  obtain ⟨_, _⟩ := ternary_carry_endpoint x K
  obtain ⟨_, _⟩ := ternary_carry_endpoint x N
  omega

/-- A companion one selects an outer digit by the parity of its occurrence number. -/
theorem ternary_digit_of_companion_one {x : ℝ} {n : ℕ} (h : wordAt 3 1 (2 * x) n = 1) :
    wordAt 3 1 x n =
      if (wordCount 3 1 (2 * x) 1 n : ℤ) % 2 = ternaryDoubleCarry x 0 then 0 else 2 := by
  obtain ⟨_, _⟩ := ternary_carry_endpoint x n
  obtain ⟨_, _⟩ := ternaryDoubleCarry_bounds x 0
  rcases carry_cases x n with h₀ | h₂ | hn
  · split <;> omega
  · split <;> omega
  · exact (hn.2.1 h).elim

/-- Each orientation of a doubling flip requires its corresponding outer digit. -/
theorem ternary_flipCount_le_wordCount (x : ℝ) (N : ℕ) :
    ternaryFlipCount x 0 1 N ≤ wordCount 3 1 x 0 N ∧
    ternaryFlipCount x 1 0 N ≤ wordCount 3 1 x 2 N := by
  classical
  constructor <;> apply card_le_card <;> intro n hn <;> obtain ⟨hn, ha, hc⟩ := mem_filter.mp hn <;>
    apply mem_filter.mpr <;> refine ⟨hn, ?_⟩ <;>
    change wordAt 3 1 x n = _ <;> rcases carry_cases x n with h | h | h <;> omega

/-- Half the number of companion ones, rounded down, bounds both outer counts from below. -/
theorem ternary_min_outer_count (x : ℝ) (N : ℕ) :
    wordCount 3 1 (2 * x) 1 N / 2 ≤
      min (wordCount 3 1 x 0 N) (wordCount 3 1 x 2 N) := by
  obtain ⟨_, _⟩ := ternary_carry_endpoint x N
  obtain ⟨_, _⟩ := ternary_flipCount_le_wordCount x N
  obtain ⟨_, _⟩ := ternaryDoubleCarry_bounds x N
  obtain ⟨_, _⟩ := ternaryDoubleCarry_bounds x 0
  rw [le_min_iff]
  omega

private theorem carry_constant_of_no_companion_ones {x : ℝ} {K : ℕ}
    (h : ∀ n, K ≤ n → wordAt 3 1 (2 * x) n ≠ 1) (n : ℕ) (hn : K ≤ n) :
    ternaryDoubleCarry x n = ternaryDoubleCarry x K := by
  induction n, hn using Nat.le_induction with
  | base => rfl
  | succ n hn ih =>
    rcases carry_cases x n with hh | hh | hh
    · exact (h n hn hh.2.2.2).elim
    · exact (h n hn hh.2.2.2).elim
    · exact hh.1.symm.trans ih

private theorem exists_opposite_flip {x : ℝ} {K : ℕ}
    (h : TernaryRecurs (2 * x) 1) :
    (∃ n, K ≤ n ∧ wordAt 3 1 x n = 0) ∧ (∃ n, K ≤ n ∧ wordAt 3 1 x n = 2) := by
  obtain ⟨i, hiK, hi⟩ := h K
  obtain ⟨j, hj, hjMin⟩ := Nat.findX (show ∃ n, i + 1 ≤ n ∧ wordAt 3 1 (2 * x) n = 1
    from h (i + 1))
  have he' : ternaryDoubleCarry x j = ternaryDoubleCarry x (i + 1) := by
    -- Until the next companion one the carry is constant.
    have hseg : ∀ n, i + 1 ≤ n → n ≤ j →
        ternaryDoubleCarry x n = ternaryDoubleCarry x (i + 1) := by
      intro n hn
      induction n, hn using Nat.le_induction with
      | base => intro _; rfl
      | succ n hn ih =>
        intro hnj
        have hnone : wordAt 3 1 (2 * x) n ≠ 1 := fun hh =>
          hjMin n (by omega) ⟨hn, hh⟩
        rcases carry_cases x n with hh | hh | hh
        · exact (hnone hh.2.2.2).elim
        · exact (hnone hh.2.2.2).elim
        · exact hh.1.symm.trans (ih (by omega))
    exact hseg j hj.1 le_rfl
  rcases carry_cases x i with hp | hp | hp
  · refine ⟨⟨i, hiK, hp.2.2.1⟩, j, by omega, ?_⟩
    rcases carry_cases x j with hq | hq | hq <;> omega
  · refine ⟨⟨j, by omega, ?_⟩, i, hiK, hp.2.2.1⟩
    rcases carry_cases x j with hq | hq | hq <;> omega
  · exact (hp.2.1 hi).elim

/-- Both outer digits recur exactly when the doubled number has a recurrent middle digit. -/
theorem ternary_outer_recurrence_iff (x : ℝ) :
    (TernaryRecurs x 0 ∧ TernaryRecurs x 2) ↔ TernaryRecurs (2 * x) 1 := by
  classical
  refine ⟨?_, fun h => ⟨fun K => (exists_opposite_flip (K := K) h).1,
    fun K => (exists_opposite_flip (K := K) h).2⟩⟩
  rintro ⟨h₀, h₂⟩ K
  by_contra! h
  obtain ⟨p, hp, hp₀⟩ := h₀ K
  obtain ⟨q, hq, hq₂⟩ := h₂ K
  have hp' := carry_constant_of_no_companion_ones h p hp
  have hq' := carry_constant_of_no_companion_ones h q hq
  have hpnone := h p hp
  have hqnone := h q hq
  rcases carry_cases x p with ha | ha | ha <;>
    rcases carry_cases x q with hc | hc | hc <;> specialize h p hp <;>
    have hd := carry_digit x q <;> omega

/-- All three digits recur if and only if the middle digit recurs in both `x` and `2*x`. -/
theorem ternary_full_alphabet_iff (x : ℝ) :
    (∀ d : ℕ, d < 3 → TernaryRecurs x d) ↔
      TernaryRecurs x 1 ∧ TernaryRecurs (2 * x) 1 := by
  refine ⟨fun h => ⟨h 1 (by decide), (ternary_outer_recurrence_iff x).mp
    ⟨h 0 (by decide), h 2 (by decide)⟩⟩, ?_⟩
  rintro ⟨h₁, h⟩ d hd
  obtain ⟨h₀, h₂⟩ := (ternary_outer_recurrence_iff x).mpr h
  interval_cases d <;> assumption

private theorem wordAt_translate_int (b L : ℕ) (x : ℝ) (z : ℤ) (n : ℕ) :
    wordAt b L (x + z) n = wordAt b L x n := by
  simp only [wordAt, shift, mul_add]
  rw [show (b : ℝ) ^ n * (z : ℝ) = (((b : ℤ) ^ n * z : ℤ) : ℝ) by push_cast; rfl,
    Int.fract_add_intCast]

/-- The companion middle digit for the golden ratio can be read in `√5`. -/
theorem ternary_full_alphabet_goldenRatio_iff :
    (∀ d : ℕ, d < 3 → TernaryRecurs goldenRatio d) ↔
      TernaryRecurs goldenRatio 1 ∧ TernaryRecurs (Real.sqrt 5) 1 := by
  rw [ternary_full_alphabet_iff, show 2 * goldenRatio = Real.sqrt 5 + ((1 : ℤ) : ℝ) by
    unfold goldenRatio; push_cast; ring]
  simp only [TernaryRecurs, wordAt_translate_int]

/-- The companion middle digit for `√2` can be read in `√8`. -/
theorem ternary_full_alphabet_sqrt_two_iff :
    (∀ d : ℕ, d < 3 → TernaryRecurs (Real.sqrt 2) d) ↔
      TernaryRecurs (Real.sqrt 2) 1 ∧ TernaryRecurs (Real.sqrt 8) 1 := by
  rw [ternary_full_alphabet_iff, show 2 * Real.sqrt 2 = Real.sqrt 8 by
    rw [show (8 : ℝ) = 4 * 2 by norm_num, Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 4)]
    norm_num]

private theorem initial_carry_of_bounds {x : ℝ} (hl : 1 ≤ x) (hu : x < 2) :
    ternaryDoubleCarry x 0 = ⌊2 * (x - 1)⌋ := by
  have hf : ⌊x⌋ = 1 := Int.floor_eq_iff.mpr (by norm_num; exact ⟨hl, hu⟩)
  rw [doubleCarry_eq_floor]
  simp [shift, Int.fract, hf]

/-- The first companion one selects digit 2 of the golden ratio. -/
theorem ternaryDoubleCarry_goldenRatio_zero : ternaryDoubleCarry goldenRatio 0 = 1 := by
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 5 by norm_num)
  have hp := Real.sqrt_nonneg 5
  have h₂ : (2 : ℝ) ≤ Real.sqrt 5 := by nlinarith
  have h₃ : Real.sqrt 5 < (3 : ℝ) := by nlinarith
  rw [initial_carry_of_bounds (by unfold goldenRatio; linarith) (by unfold goldenRatio; linarith)]
  apply Int.floor_eq_iff.mpr
  unfold goldenRatio
  norm_num
  constructor <;> linarith

/-- The first companion one selects digit 0 of the square root of two. -/
theorem ternaryDoubleCarry_sqrt_two_zero : ternaryDoubleCarry (Real.sqrt 2) 0 = 0 := by
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have hp := Real.sqrt_nonneg 2
  have h₁ : (1 : ℝ) ≤ Real.sqrt 2 := by nlinarith
  have h₃ : Real.sqrt 2 < (3 / 2 : ℝ) := by nlinarith
  rw [initial_carry_of_bounds h₁ (by linarith)]
  apply Int.floor_eq_iff.mpr
  norm_num
  linarith


/-! ## Farey word recurrence -/

open Phase55ClassicalRecurrence

private noncomputable def fareyGap {M : ℕ} {y : ℝ} (F : FareyInterval M y) : ℝ :=
  let u := (F.s : ℝ) * y - F.a
  let v := (F.c : ℝ) - (F.t : ℝ) * y
  if F.s + F.t = M + 1 then max u v else u + v

private theorem farey_hit_of_gap {M Q w : ℕ} {y : ℝ} (F : FareyInterval M y)
    (hw : w < Q) (hgap : fareyGap F < 1 / Q) :
    ∃ m : ℕ, 0 < m ∧ m ≤ M ∧ (w : ℝ) / Q < Int.fract ((m : ℝ) * y) ∧
      Int.fract ((m : ℝ) * y) < ((w : ℝ) + 1) / Q := by
  classical
  let z (m : ℕ) := Int.fract ((m : ℝ) * y)
  let I := (range (M + 1)).filter fun k => z k ≤ (w : ℝ) / Q
  obtain ⟨k, hk, hmax⟩ := exists_max_image I z ⟨0, by simp [I, z]; positivity⟩
  obtain ⟨hkM, hkz⟩ := mem_filter.mp hk
  have hkM : k ≤ M := by have := mem_range.mp hkM; omega
  let u := (F.s : ℝ) * y - F.a
  let v := (F.c : ℝ) - (F.t : ℝ) * y
  have hu : 0 < u := sub_pos.mpr F.left
  have hv : 0 < v := sub_pos.mpr F.right
  have huGap : u ≤ fareyGap F := by
    unfold fareyGap
    split
    · exact le_max_left _ _
    · linarith
  have hvGap : v ≤ fareyGap F := by
    unfold fareyGap
    split
    · exact le_max_right _ _
    · linarith
  have hQ : (0 : ℝ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hkstep (m : ℕ) (j : ℤ) (d : ℝ) (hm : m ≤ M) (hd : 0 < d) (hdu : d ≤ fareyGap F)
      (he : (m : ℝ) * y = (k : ℝ) * y + (j : ℝ) + d) :
      ∃ m : ℕ, 0 < m ∧ m ≤ M ∧ (w : ℝ) / Q < z m ∧ z m < ((w : ℝ) + 1) / Q := by
    have hup : ((w : ℝ) + 1) / Q ≤ 1 := (div_le_one hQ).mpr (by exact_mod_cast hw)
    have hlt : z k + d < ((w : ℝ) + 1) / Q := by linarith [hgap, hdu, hkz, add_div (w : ℝ) 1 (Q : ℝ)]
    have hfract : z m = z k + d := by
      have hrew : (m : ℝ) * y = z k + d + ((⌊(k : ℝ) * y⌋ + j : ℤ) : ℝ) := by
        rw [he, Int.cast_add]
        linarith only [Int.fract_add_floor ((k : ℝ) * y)]
      change Int.fract ((m : ℝ) * y) = z k + d
      rw [hrew, Int.fract_add_intCast]
      exact Int.fract_eq_self.mpr ⟨by linarith [Int.fract_nonneg ((k : ℝ) * y)], hlt.trans_le hup⟩
    have hl : (w : ℝ) / Q < z m := by
      by_contra! h
      have hmem : m ∈ I := mem_filter.mpr ⟨mem_range.mpr (by omega), h⟩
      linarith [hmax m hmem, hfract]
    have hm0 : m ≠ 0 := by
      rintro rfl
      have hz : z 0 = 0 := by simp [z]
      rw [hz] at hl
      exact (not_lt_of_ge (div_nonneg (Nat.cast_nonneg _) hQ.le)) hl
    exact ⟨m, Nat.pos_of_ne_zero hm0, hm, hl, hfract ▸ hlt⟩
  by_cases hs : k + F.s ≤ M
  · apply hkstep (k + F.s) F.a u hs hu huGap
    dsimp [u]; push_cast; ring
  by_cases ht : F.t ≤ k
  · apply hkstep (k - F.t) (-F.c) v (by omega) hv hvGap
    dsimp [v]; rw [Nat.cast_sub ht, Int.cast_neg]; ring
  have hst : F.t ≤ k + F.s := by have := F.htM; omega
  have hne : F.s + F.t ≠ M + 1 := by omega
  have huv : u + v = fareyGap F := by simp [fareyGap, hne, u, v]
  apply hkstep (k + F.s - F.t) (F.a - F.c) (u + v) (by have := F.hsM; omega)
    (add_pos hu hv) huv.le
  dsimp [u, v]; rw [Nat.cast_sub hst]; push_cast; ring


private def fareyMirror {M : ℕ} {y : ℝ} (F : FareyInterval M y) : FareyInterval M (-y) :=
  ⟨-F.c, -F.a, F.t, F.s, F.ht, F.hs, F.htM, F.hsM, by simpa [add_comm] using F.hsum,
    by linarith only [F.det], by simpa using F.right, by simpa using F.left⟩

private theorem fareyGap_mirror {M : ℕ} {y : ℝ} (F : FareyInterval M y) :
    fareyGap (fareyMirror F) = fareyGap F := by
  simp only [fareyGap, fareyMirror, add_comm F.t F.s, Int.cast_neg, mul_neg, sub_neg_eq_add,
    neg_add_eq_sub]
  rw [max_comm ((F.c : ℝ) - F.t * y), add_comm ((F.c : ℝ) - F.t * y)]

private theorem irrational_linear_gap {y : ℝ} (hy : Irrational y) {k : ℤ}
    (hk : k ≠ 0) (a : ℤ) (Q : ℕ) : (k : ℝ) * y + a ≠ 1 / (Q : ℝ) := by
  simpa only [Int.cast_natCast, Int.cast_one] using
    ((hy.intCast_mul hk).add_intCast a).ne_rational 1 (Q : ℤ)

private theorem fareyGap_ne {M Q : ℕ} {y : ℝ} (F : FareyInterval M y)
    (hM : 2 ≤ M) (hy : Irrational y) : fareyGap F ≠ 1 / (Q : ℝ) := by
  have hst : F.s ≠ F.t := by
    intro h
    have hd : (F.c - F.a) * (F.s : ℤ) = 1 := by
      have := F.det
      rw [← h] at this
      linarith
    have hs1 := Int.eq_one_of_mul_eq_one_right (show (0 : ℤ) ≤ F.s by positivity)
      (by rwa [mul_comm])
    have := F.hsum
    omega
  unfold fareyGap
  split
  · rcases le_total ((F.s : ℝ) * y - F.a) ((F.c : ℝ) - F.t * y) with h | h
    · rw [max_eq_right h, show (F.c : ℝ) - F.t * y = ((-(F.t : ℤ) : ℤ) : ℝ) * y + F.c by
        push_cast; ring]
      exact irrational_linear_gap hy (by have := F.ht; omega) F.c Q
    · rw [max_eq_left h, sub_eq_add_neg]
      simpa using irrational_linear_gap hy (show (F.s : ℤ) ≠ 0 by have := F.hs; omega) (-F.a) Q
  · rw [show (F.s : ℝ) * y - F.a + ((F.c : ℝ) - F.t * y) =
      (((F.s : ℤ) - F.t : ℤ) : ℝ) * y + ((F.c - F.a : ℤ) : ℝ) by push_cast; ring]
    exact irrational_linear_gap hy (by omega) (F.c - F.a) Q

private def fareySideWitness (M Q : ℕ) (y : ℝ) (a : ℤ) (s : ℕ) : Prop :=
  ∃ F : FareyInterval M y, F.a = a ∧ F.s = s ∧ 1 / (Q : ℝ) < fareyGap F

private structure FareyCenter (M Q : ℕ) (y : ℝ) where
  a : ℤ
  s : ℕ
  hs : 0 < s
  hsQ : s < Q
  side : fareySideWitness M Q y a s ∨ fareySideWitness M Q (-y) (-a) s

private def fareyCenterMirror {M Q : ℕ} {y : ℝ} (A : FareyCenter M Q y) :
    FareyCenter M Q (-y) where
  a := -A.a
  s := A.s
  hs := A.hs
  hsQ := A.hsQ
  side := by simpa only [neg_neg] using A.side.symm

private noncomputable def FareyCenter.error {M Q : ℕ} {y : ℝ} (A : FareyCenter M Q y) :
    ℝ := y - (A.a : ℝ) / A.s

private theorem fareyCenterMirror_error {M Q : ℕ} {y : ℝ} (A : FareyCenter M Q y) :
    (fareyCenterMirror A).error = -A.error := by
  simp [FareyCenter.error, fareyCenterMirror]
  ring

private theorem fareyGap_has_small {M Q : ℕ} {y : ℝ} (F : FareyInterval M y)
    (hQ : 0 < Q) (hg : 1 / (Q : ℝ) < fareyGap F) : F.s < Q ∨ F.t < Q := by
  let u := (F.s : ℝ) * y - F.a
  let v := (F.c : ℝ) - (F.t : ℝ) * y
  have hu : 0 < u := sub_pos.mpr F.left
  have hv : 0 < v := sub_pos.mpr F.right
  have hdet : (F.c : ℝ) * F.s - (F.a : ℝ) * F.t = 1 := by exact_mod_cast F.det
  have hsum : (F.t : ℝ) * u + F.s * v = 1 := by dsimp [u, v]; linarith only [hdet]
  have hgap : fareyGap F ≤ u + v := by
    unfold fareyGap
    split
    · exact max_le (by linarith) (by linarith)
    · exact le_rfl
  by_contra! h
  have hs : (Q : ℝ) ≤ F.s := by exact_mod_cast h.1
  have ht : (Q : ℝ) ≤ F.t := by exact_mod_cast h.2
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hp := (div_lt_iff₀ hQ').mp (hg.trans_le hgap)
  nlinarith only [hp, hsum, mul_le_mul_of_nonneg_right hs hv.le,
    mul_le_mul_of_nonneg_right ht hu.le]

private theorem fareyCenterOfGap {M Q : ℕ} {y : ℝ} (F : FareyInterval M y)
    (hQ : 0 < Q) (hg : 1 / (Q : ℝ) < fareyGap F) : Nonempty (FareyCenter M Q y) := by
  rcases fareyGap_has_small F hQ hg with hs | ht
  · exact ⟨⟨F.a, F.s, F.hs, hs, Or.inl ⟨F, rfl, rfl, hg⟩⟩⟩
  · exact ⟨⟨F.c, F.t, F.ht, ht, Or.inr ⟨fareyMirror F, rfl, rfl, fareyGap_mirror F ▸ hg⟩⟩⟩

private theorem fareySide_error {M Q : ℕ} {y : ℝ} (F : FareyInterval M y)
    (hQ : 0 < Q) (htQ : Q ≤ F.t) (hg : 1 / (Q : ℝ) < fareyGap F) :
    let d := y - (F.a : ℝ) / F.s
    let D : ℝ := if F.s + F.t = M + 1 then F.t else (F.t : ℝ) - F.s
    0 < d ∧ D * ((Q : ℝ) * F.s * d) < (Q : ℝ) - F.s := by
  let d := y - (F.a : ℝ) / F.s
  let D : ℝ := if F.s + F.t = M + 1 then F.t else (F.t : ℝ) - F.s
  let u := (F.s : ℝ) * y - F.a
  let v := (F.c : ℝ) - (F.t : ℝ) * y
  change 0 < d ∧ D * ((Q : ℝ) * F.s * d) < (Q : ℝ) - F.s
  have hs : (0 : ℝ) < F.s := by exact_mod_cast F.hs
  have ht : (0 : ℝ) < F.t := by exact_mod_cast F.ht
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hQt : (Q : ℝ) ≤ F.t := by exact_mod_cast htQ
  have hdet : (F.c : ℝ) * F.s - (F.a : ℝ) * F.t = 1 := by exact_mod_cast F.det
  have huv : (F.t : ℝ) * u + F.s * v = 1 := by dsimp [u,v]; linarith only [hdet]
  have hv : 0 < v := sub_pos.mpr F.right
  have hu : 0 < u := sub_pos.mpr F.left
  have heu : u = F.s * d := by dsimp [u, d]; field_simp
  have hd : 0 < d := pos_of_mul_pos_right (heu ▸ hu) hs.le
  refine ⟨hd, ?_⟩
  have he : (F.s : ℝ) * fareyGap F = 1 - D * (F.s * d) := by
    by_cases h : F.s + F.t = M + 1
    · have hu' : u < 1 / (Q : ℝ) := (lt_div_iff₀ hQ').mpr (by
        nlinarith only [huv, mul_le_mul_of_nonneg_right hQt hu.le, mul_pos hs hv])
      have hv' : u ≤ v := by
        by_contra! hv'
        have hh := hg.le
        change 1 / (Q : ℝ) ≤ (if F.s + F.t = M + 1 then max u v else u + v) at hh
        rw [ite_eq_left h, max_eq_left hv'.le] at hh
        exact hu'.not_ge hh
      simp only [fareyGap, D, ite_eq_left h]
      change (F.s : ℝ) * max u v = _
      rw [max_eq_right hv', ← heu]
      linarith only [huv]
    · simp only [fareyGap, D, ite_eq_right h]
      change (F.s : ℝ) * (u + v) = _
      rw [← heu]
      linarith only [huv]
  have hp := mul_lt_mul_of_pos_left ((div_lt_iff₀ hQ').mp hg) hs
  linarith only [hp, congrArg (fun r : ℝ => (Q : ℝ) * r) he]

private theorem fareySide_bound {b Q s : ℕ} (hb : 2 ≤ b) (hs : 0 < s) (hsQ : s < Q)
    {y : ℝ} {a : ℤ} (H : fareySideWitness (b * (Q - 1)) Q y a s) :
    0 < y - (a : ℝ) / s ∧
      ((b : ℝ) * (Q - 1) + 2 - 2 * s) * ((Q : ℝ) * s * (y - (a : ℝ) / s)) < Q - s := by
  obtain ⟨F, rfl, rfl, hg⟩ := H
  let d := y - (F.a : ℝ) / F.s
  have hQ : 1 ≤ Q := by omega
  have hQ' : (1 : ℝ) ≤ Q := by exact_mod_cast hQ
  have hb' : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hM : (b : ℝ) * (Q - 1) < (F.s : ℝ) + F.t := by
    exact_mod_cast (show ((b * (Q - 1) : ℕ) : ℝ) < ((F.s + F.t : ℕ) : ℝ) by exact_mod_cast F.hsum)
  have hM' : (2 : ℝ) * (Q - 1) ≤ (b : ℝ) * (Q - 1) :=
    mul_le_mul_of_nonneg_right hb' (by linarith)
  have htQ : Q ≤ F.t := by
    have h : ((F.s + 1 : ℕ) : ℝ) ≤ (Q : ℝ) := by exact_mod_cast Nat.succ_le_of_lt hsQ
    have h' : (Q : ℝ) < F.t + 1 := by push_cast at h; linarith
    exact Nat.lt_succ_iff.mp (by exact_mod_cast h')
  obtain ⟨hd, hgap⟩ := fareySide_error F (by omega) htQ hg
  refine ⟨hd, ?_⟩
  let D := (if F.s + F.t = b * (Q - 1) + 1 then (F.t : ℝ) else (F.t : ℝ) - F.s)
  change D * ((Q : ℝ) * F.s * d) < _ at hgap
  have hD : (b : ℝ) * (Q - 1) + 2 - 2 * F.s ≤ D := by
    have hs' : (1 : ℝ) ≤ F.s := by exact_mod_cast hs
    unfold D
    split
    · have h : (b : ℝ) * (Q - 1) + 1 ≤ (F.s : ℝ) + F.t := by
        exact_mod_cast (show (b * (Q - 1) + 1 : ℕ) ≤ F.s + F.t by have := F.hsum; omega)
      linarith
    · rename_i hn
      have h : (b : ℝ) * (Q - 1) + 2 ≤ (F.s : ℝ) + F.t := by
        exact_mod_cast (show (b * (Q - 1) + 2 : ℕ) ≤ F.s + F.t by have := F.hsum; omega)
      linarith
  exact (mul_le_mul_of_nonneg_right hD (by positivity)).trans_lt hgap

private theorem fareyCenter_bound {b Q : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (A : FareyCenter (b * (Q - 1)) Q y) :
    ((b : ℝ) * (Q - 1) + 2 - 2 * A.s) * ((Q : ℝ) * A.s * |A.error|) < Q - A.s := by
  rcases A.side with H | H
  · obtain ⟨hd, h⟩ := fareySide_bound hb A.hs A.hsQ H
    simpa only [FareyCenter.error, abs_of_pos hd] using h
  · obtain ⟨hd, h⟩ := fareySide_bound hb A.hs A.hsQ H
    simp only [Int.cast_neg, neg_div, sub_neg_eq_add, neg_add_eq_sub] at hd h
    simpa only [FareyCenter.error, abs_sub_comm y, abs_of_pos hd] using h

private theorem fareyCenter_uniform {b Q : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (A : FareyCenter (b * (Q - 1)) Q y) :
    (b : ℝ) * Q * A.s * |A.error| < 1 := by
  have hh := fareyCenter_bound hb A
  have hb' : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hs' : (1 : ℝ) ≤ A.s := by exact_mod_cast A.hs
  have hsq : (A.s : ℝ) < Q := by exact_mod_cast A.hsQ
  have hD : (b : ℝ) * (Q - A.s) ≤ (b : ℝ) * (Q - 1) + 2 - 2 * A.s := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hb') (sub_nonneg.mpr hs')]
  have h := (mul_le_mul_of_nonneg_right hD (show 0 ≤ (Q : ℝ) * A.s * |A.error| by positivity)).trans_lt hh
  rw [show (b : ℝ) * (Q - A.s) * (Q * A.s * |A.error|) =
      ((b : ℝ) * Q * A.s * |A.error|) * (Q - A.s) by ring] at h
  exact lt_of_mul_lt_mul_right (by simpa only [one_mul] using h) (sub_nonneg.mpr hsq.le)

private theorem fareyCenter_bound_large_base {b Q : ℕ} (hb : 3 ≤ b) {y y' : ℝ}
    (A : FareyCenter (b * (Q - 1)) Q y) (B : FareyCenter (b * (Q - 1)) Q y') :
    ((b : ℝ) * |A.error| + |B.error|) * (A.s * (B.s : ℝ)) < 1 := by
  have hQ : (2 : ℝ) ≤ Q := by exact_mod_cast (show 2 ≤ Q by have := A.hs; have := A.hsQ; omega)
  have hb' : (3 : ℝ) ≤ b := by exact_mod_cast hb
  have hA : (A.s : ℝ) + 1 ≤ Q := by exact_mod_cast Nat.succ_le_of_lt A.hsQ
  have hB : (B.s : ℝ) + 1 ≤ Q := by exact_mod_cast Nat.succ_le_of_lt B.hsQ
  have hs : (0 : ℝ) < A.s := by exact_mod_cast A.hs
  have ht : (0 : ℝ) < B.s := by exact_mod_cast B.hs
  have hd : (A.s : ℝ) ≤ (b : ℝ) * (Q - 1) + 2 - 2 * B.s := by
    nlinarith only [hA, hB, mul_nonneg (show 0 ≤ (b : ℝ) - 3 by linarith)
      (show 0 ≤ (Q : ℝ) - 1 by linarith)]
  have hu := mul_lt_mul_of_pos_right (fareyCenter_uniform (by omega) A) ht
  have hv := (mul_le_mul_of_nonneg_right hd
    (show 0 ≤ (Q : ℝ) * B.s * |B.error| by positivity)).trans_lt (fareyCenter_bound (by omega) B)
  have h : ((b : ℝ) * |A.error| + |B.error|) * (A.s * (B.s : ℝ)) * Q < 1 * Q := by
    linarith only [hu, hv]
  exact lt_of_mul_lt_mul_right h (Nat.cast_nonneg Q)

private theorem fareySide_of_error_pos {M Q : ℕ} {y : ℝ} (A : FareyCenter M Q y)
    (h : 0 < A.error) : fareySideWitness M Q y A.a A.s := by
  rcases A.side with H | H
  · exact H
  · obtain ⟨F, ha, hs, _⟩ := H
    have hp : (0 : ℝ) < A.s := by exact_mod_cast A.hs
    have hl := F.left
    rw [ha, hs, Int.cast_neg, mul_neg, neg_lt_neg_iff] at hl
    unfold FareyCenter.error at h
    have := (div_lt_iff₀ hp).mp (sub_pos.mp h)
    linarith only [hl, this]

private theorem integer_multiple_unique {s d k : ℤ} (hs : 0 < s)
    (hd : d = s * k) (hl : -s < d) (hu : d < s) : d = 0 := by
  by_cases hk : k = 0
  · simp [hd, hk]
  · rcases lt_or_gt_of_ne hk with h | h
    · have hp := mul_nonneg hs.le (show 0 ≤ -1 - k by omega)
      nlinarith only [hd, hl, hp]
    · have hp := mul_nonneg hs.le (show 0 ≤ k - 1 by omega)
      nlinarith only [hd, hu, hp]

private theorem binary_farey_neighbors {Q s t u v : ℕ} {a c p r z : ℤ}
    (hs : 0 < s) (ht : 0 < t) (hsQ : s < Q) (htQ : t < Q) (hsize : 2 * Q < s + 2 * t)
    (hu : u ≤ 2 * (Q - 1)) (hv : v ≤ 2 * (Q - 1))
    (hsu : 2 * (Q - 1) < s + u) (htv : 2 * (Q - 1) < t + v)
    (hd₁ : p * (s : ℤ) - a * u = 1) (hd₂ : r * (t : ℤ) + c * v = 1)
    (hj : z * (s : ℤ) * t - 2 * a * t + c * s = 1) : u = 2 * t ∧ v = s + t := by
  have h₁ : a * ((u : ℤ) - 2 * t) = s * (p - c - z * t) := by linarith only [hd₁, hj]
  have h₂ : c * ((v : ℤ) - s - t) = t * (z * s - 2 * a - r - c) := by linarith only [hd₂, hj]
  have h₁' : (u : ℤ) - 2 * t =
      s * (p * (u - 2 * (t : ℤ)) - u * (p - c - z * t)) := by
    linear_combination -((u : ℤ) - 2 * t) * hd₁ - (u : ℤ) * h₁
  have h₂' : (v : ℤ) - s - t =
      t * (r * (v - (s : ℤ) - t) + v * (z * s - 2 * a - r - c)) := by
    linear_combination -((v : ℤ) - s - t) * hd₂ + (v : ℤ) * h₂
  have hU := integer_multiple_unique (by omega) h₁' (by omega) (by omega)
  have hV := integer_multiple_unique (by omega) h₂' (by omega) (by omega)
  omega

private theorem binary_farey_impossible {Q : ℕ} {y y' : ℝ}
    (A : FareyCenter (2 * (Q - 1)) Q y) (B : FareyCenter (2 * (Q - 1)) Q y')
    (z : ℤ) (hj : z * A.s * B.s - 2 * A.a * B.s + B.a * A.s = 1)
    (he : (2 * A.error - B.error) * (A.s * (B.s : ℝ)) = 1) : False := by
  let s : ℝ := A.s
  let t : ℝ := B.s
  let q : ℝ := Q
  have hs : 0 < s := by dsimp [s]; exact_mod_cast A.hs
  have ht : 0 < t := by dsimp [t]; exact_mod_cast B.hs
  have hsQ : s < q := by dsimp [s, q]; exact_mod_cast A.hsQ
  have htQ : t < q := by dsimp [t, q]; exact_mod_cast B.hsQ
  change (2 * A.error - B.error) * (s * t) = 1 at he
  have hu := mul_lt_mul_of_pos_right (fareyCenter_uniform (by decide) A) ht
  have hv := mul_lt_mul_of_pos_right (fareyCenter_uniform (by decide) B) hs
  simp only [Nat.cast_ofNat, one_mul] at hu hv
  have h₁ := mul_le_mul_of_nonneg_left (le_abs_self A.error)
    (show 0 ≤ 2 * q * s * t by positivity)
  have h₂ := mul_le_mul_of_nonneg_left (neg_le_abs B.error)
    (show 0 ≤ 2 * q * s * t by positivity)
  have hsum : 2 * q < s + 2 * t := by
    nlinarith only [hu, hv, h₁, h₂, congrArg (fun v : ℝ => 2 * q * v) he]
  have hA : 0 < A.error := by
    by_contra! hh
    have h := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 2 * q * s * t by positivity) hh
    nlinarith only [hv, h₂, h, hsQ, congrArg (fun v : ℝ => q * v) he]
  have hB : B.error < 0 := by
    by_contra! hh
    have h := mul_nonneg (show 0 ≤ q * s * t by positivity) hh
    nlinarith only [hu, h₁, h, htQ, congrArg (fun v : ℝ => q * v) he]
  obtain ⟨F, ha, hfs, hf⟩ := fareySide_of_error_pos A hA
  obtain ⟨G, hc, hgs, hg⟩ := fareySide_of_error_pos (fareyCenterMirror B)
    (by rwa [fareyCenterMirror_error, neg_pos])
  change G.a = -B.a at hc
  change G.s = B.s at hgs
  have hdF := F.det
  have hdG := G.det
  rw [ha, hfs] at hdF
  rw [hc, hgs] at hdG
  have hn : 2 * Q < A.s + 2 * B.s := by dsimp [q, s, t] at hsum; exact_mod_cast hsum
  have hsumF := F.hsum
  have hsumG := G.hsum
  rw [hfs] at hsumF
  rw [hgs] at hsumG
  have hdG' : G.c * (B.s : ℤ) + B.a * G.t = 1 := by linarith only [hdG]
  obtain ⟨hFt, hGt⟩ := binary_farey_neighbors A.hs B.hs A.hsQ B.hsQ hn
    F.htM G.htM hsumF hsumG hdF hdG' hj
  have hQ : 0 < Q := Nat.zero_lt_of_lt A.hsQ
  have hNF : F.s + F.t ≠ 2 * (Q - 1) + 1 := by rw [hfs, hFt]; omega
  have hNG : G.s + G.t ≠ 2 * (Q - 1) + 1 := by rw [hgs, hGt]; omega
  have hQt : Q ≤ 2 * B.s := by have := A.hsQ; omega
  have hQst : Q ≤ A.s + B.s := by have := B.hsQ; omega
  have f := (fareySide_error F hQ (hFt ▸ hQt) hf).2
  have g := (fareySide_error G hQ (hGt ▸ hQst) hg).2
  rw [ite_eq_right hNF, hfs, hFt, ha, Nat.cast_mul, Nat.cast_ofNat] at f
  rw [ite_eq_right hNG, hgs, hGt, hc, Nat.cast_add, Int.cast_neg, neg_div, sub_neg_eq_add,
    neg_add_eq_sub, add_sub_cancel_right] at g
  change (2 * t - s) * (q * s * A.error) < q - s at f
  have g' : s * (q * t * (-B.error)) < q - t := by
    unfold FareyCenter.error
    convert g using 1
    ring
  let U := 2 * A.error * (s * t)
  let V := -B.error * (s * t)
  have hUV : U + V = 1 := by dsimp [U, V]; linarith only [he]
  have hU : t < q * U := by
    dsimp only [U, V] at hUV ⊢
    linarith only [g', congrArg (fun v : ℝ => q * v) hUV]
  have hD : 0 < 2 * t - s := by linarith
  have hlow := mul_lt_mul_of_pos_left hU hD
  have hhigh := mul_lt_mul_of_pos_right f (show 0 < 2 * t by positivity)
  have hcontra := mul_lt_mul_of_pos_right (show 2 * (q - s) < 2 * t - s by linarith) ht
  dsimp only [U] at hlow
  linarith only [hlow, hhigh, hcontra]

private theorem fareyCenter_step {b Q : ℕ} (hb : 2 ≤ b) {y y' : ℝ}
    (A : FareyCenter (b * (Q - 1)) Q y) (B : FareyCenter (b * (Q - 1)) Q y')
    (z : ℤ) (hz : (b : ℝ) * y - y' = z) : B.error = (b : ℝ) * A.error := by
  let j : ℤ := z * A.s * B.s - (b : ℤ) * A.a * B.s + B.a * A.s
  have hs : (0 : ℝ) < A.s := by exact_mod_cast A.hs
  have ht : (0 : ℝ) < B.s := by exact_mod_cast B.hs
  have hj : ((b : ℝ) * A.error - B.error) * (A.s * (B.s : ℝ)) = j := by
    simp only [FareyCenter.error, j, Int.cast_sub, Int.cast_add, Int.cast_mul, Int.cast_natCast]
    field_simp
    linear_combination ((A.s : ℝ) * (B.s : ℝ)) * hz
  have he : |(j : ℝ)| ≤ ((b : ℝ) * |A.error| + |B.error|) * (A.s * (B.s : ℝ)) := by
    rw [← hj, abs_mul, abs_of_pos (mul_pos hs ht)]
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    simpa only [abs_mul, abs_of_nonneg (Nat.cast_nonneg b : (0 : ℝ) ≤ b)] using
      abs_sub ((b : ℝ) * A.error) B.error
  have hzero : j = 0 := by
    by_cases hb' : b = 2
    · subst b
      have hsQ : (A.s : ℝ) < Q := by exact_mod_cast A.hsQ
      have htQ : (B.s : ℝ) < Q := by exact_mod_cast B.hsQ
      have hu := mul_lt_mul_of_pos_right (fareyCenter_uniform (by decide) A) ht
      have hv := mul_lt_mul_of_pos_right (fareyCenter_uniform (by decide) B) hs
      have hj₂ : |(j : ℝ)| < 2 := by
        have hlt : |(j : ℝ)| * Q < 2 * Q := by
          push_cast at hu hv ⊢
          have hp := mul_le_mul_of_nonneg_right he (show (0 : ℝ) ≤ Q by positivity)
          push_cast at hp
          nlinarith only [hu, hv, hsQ, htQ, hp]
        exact lt_of_mul_lt_mul_right hlt (Nat.cast_nonneg Q)
      have hj₂' : |j| < 2 := by exact_mod_cast hj₂
      rcases (show j = 0 ∨ j = 1 ∨ j = -1 by have := abs_lt.mp hj₂'; omega) with h | h | h
      · exact h
      · exfalso
        exact binary_farey_impossible A B z h (by simpa [h] using hj)
      · exfalso
        have hm : (-z) * (fareyCenterMirror A).s * (fareyCenterMirror B).s -
            2 * (fareyCenterMirror A).a * (fareyCenterMirror B).s +
              (fareyCenterMirror B).a * (fareyCenterMirror A).s = 1 := by
          change (-z) * A.s * B.s - 2 * (-A.a) * B.s + (-B.a) * A.s = 1
          dsimp [j] at h
          linear_combination -h
        apply binary_farey_impossible (fareyCenterMirror A) (fareyCenterMirror B) (-z) hm
        rw [fareyCenterMirror_error, fareyCenterMirror_error]
        change (2 * -A.error - -B.error) * (A.s * (B.s : ℝ)) = 1
        rw [h, Int.cast_neg, Int.cast_one] at hj
        push_cast at hj
        linear_combination -hj
    · have hj' : |(j : ℝ)| < 1 := he.trans_lt (fareyCenter_bound_large_base (by omega) A B)
      have hj'' : |j| < 1 := by exact_mod_cast hj'
      have := abs_lt.mp hj''
      omega
  rw [hzero, Int.cast_zero] at hj
  exact (sub_eq_zero.mp ((mul_eq_zero.mp hj).resolve_right (mul_pos hs ht).ne')).symm

/-- A base factor in the multiplier advances the word by one place. -/
theorem wordAt_base_mul (b L m : ℕ) (x : ℝ) (n : ℕ) :
    wordAt b L (((b * m : ℕ) : ℝ) * x) n =
      wordAt b L ((m : ℝ) * x) (n + 1) := by
  simp only [wordAt, shift, Nat.cast_mul, pow_succ]
  congr 3
  ring

private theorem exists_mul_word_farey_before_base_factor {b L w : ℕ} (hb : 2 ≤ b)
    (hL : 1 ≤ L) (hw : w < b ^ L) {x : ℝ} (hx : Irrational x) :
    ∃ m : ℕ, 0 < m ∧ m ≤ b * (b ^ L - 1) ∧
      ∃ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n = w := by
  classical
  let Q := b ^ L
  let M := b * (Q - 1)
  have hQ : 2 ≤ Q := hb.trans (by
    simpa only [pow_one] using pow_le_pow_right₀ (show 1 ≤ b by omega) hL)
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hM : 2 ≤ M := calc
    2 ≤ b := hb
    _ ≤ M := by simpa only [mul_one] using
      Nat.mul_le_mul_left b (show 1 ≤ Q - 1 by omega)
  let S := (range (M + 1)).erase 0
  have hmem (m : ℕ) : m ∈ S ↔ 0 < m ∧ m ≤ M := by
    simp only [S, mem_erase, mem_range]
    omega
  by_contra h
  have hav : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n ≠ w := by
    intro m hm
    rw [← not_frequently]
    exact fun hf => h ⟨m, ((hmem m).mp hm).1, ((hmem m).mp hm).2, hf⟩
  obtain ⟨N, hN⟩ := eventually_atTop.mp ((eventually_all_finset S).mpr hav)
  let y (k : ℕ) := shift b x (N + k)
  have hy (k : ℕ) : Irrational (y k) := by
    have hpow : b ^ (N + k) ≠ 0 := (pow_pos (by omega : 0 < b) _).ne'
    have hz : Irrational ((b : ℝ) ^ (N + k) * x) := by
      simpa only [Nat.cast_pow] using hx.natCast_mul hpow
    exact hz.sub_intCast _
  have hy0 (k : ℕ) : 0 < y k := by
    have hz : 0 ≤ y k := Int.fract_nonneg _
    exact hz.lt_of_ne (Ne.symm (by simpa using (hy k).ne_rational 0 1))
  have hstep (k : ℕ) : y (k + 1) = Int.fract ((b : ℝ) * y k) := by
    dsimp only [y, shift]
    rw [fract_nat_mul_fract, ← Nat.add_assoc, pow_succ]
    congr 1
    ring
  have hclose (k : ℕ) : Nonempty (FareyCenter M Q (y k)) := by
    obtain ⟨F⟩ := exists_fareyInterval (by omega : 0 < M) (hy k) (hy0 k) (Int.fract_lt_one _)
    apply fareyCenterOfGap F (by omega)
    apply lt_of_le_of_ne _ (Ne.symm (fareyGap_ne F hM (hy k)))
    by_contra! hgap
    obtain ⟨m, hm, hmM, hl, hu⟩ := farey_hit_of_gap F hw hgap
    apply hN (N + k) (by omega) m ((hmem m).mpr ⟨hm, hmM⟩)
    have he : shift b ((m : ℝ) * x) (N + k) = Int.fract ((m : ℝ) * y k) := by
      dsimp only [shift, y]
      rw [fract_nat_mul_fract, mul_left_comm]
    rw [wordAt, he, ← Nat.cast_pow]
    apply (Nat.floor_eq_iff (mul_nonneg hQ'.le (Int.fract_nonneg _))).mpr
    exact ⟨by linarith [(div_lt_iff₀ hQ').mp hl], by linarith [(lt_div_iff₀ hQ').mp hu]⟩
  let A (k : ℕ) := Classical.choice (hclose k)
  let e (k : ℕ) := (A k).error
  have he (k : ℕ) : e (k + 1) = (b : ℝ) * e k :=
    fareyCenter_step hb (A k) (A (k + 1)) ⌊(b : ℝ) * y k⌋ (by rw [hstep, Int.fract]; ring)
  have hp (k : ℕ) : e k = (b : ℝ) ^ k * e 0 := by
    induction k with
    | zero => simp
    | succ k ih => rw [he, ih, pow_succ]; ring
  have hbounded (k : ℕ) : |e k| ≤ 1 := by
    have hb' : (1 : ℝ) ≤ b := by exact_mod_cast (show 1 ≤ b by omega)
    have hQ'' : (1 : ℝ) ≤ Q := by exact_mod_cast (show 1 ≤ Q by omega)
    have hs' : (1 : ℝ) ≤ (A k).s := by exact_mod_cast (A k).hs
    have hprod := one_le_mul_of_one_le_of_one_le (one_le_mul_of_one_le_of_one_le hb' hQ'') hs'
    exact (le_mul_of_one_le_left (abs_nonneg (e k)) hprod).trans (fareyCenter_uniform hb (A k)).le
  have hne : e 0 ≠ 0 := by
    intro he0
    apply (hy 0).ne_rational (A 0).a ((A 0).s : ℤ)
    simpa only [Int.cast_natCast] using sub_eq_zero.mp he0
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hpos : 0 < |e 0| := abs_pos.mpr hne
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_gt_atTop (1 / |e 0|)).exists
  have hcontra := (div_lt_iff₀ hpos).mp hk
  have hbk := hbounded k
  rw [hp, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (b : ℝ) ^ k)] at hbk
  exact hcontra.not_ge hbk

/-- In every base a multiplier at most `b * b^L - b - 1` gives the prescribed recurrent word. -/
theorem exists_mul_word_recurrent_farey_sharp {b L w : ℕ} (hb : 2 ≤ b) (hL : 1 ≤ L)
    (hw : w < b ^ L) {x : ℝ} (hx : Irrational x) :
    ∃ m : ℕ, 0 < m ∧ m ≤ b * b ^ L - b - 1 ∧ m < b ^ (L + 1) ∧
      ∃ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n = w := by
  let Q := b ^ L
  let M := b * (Q - 1)
  have hQ : 2 ≤ Q := hb.trans (by
    simpa only [pow_one] using pow_le_pow_right₀ (show 1 ≤ b by omega) hL)
  have hM : M = b * Q - b := by simp [M, Nat.mul_sub_left_distrib]
  have hpow : b * Q = b ^ (L + 1) := by rw [pow_succ, mul_comm]
  obtain ⟨m, hm, hmM, hr⟩ := exists_mul_word_farey_before_base_factor hb hL hw hx
  change m ≤ M at hmM
  change ∃ m, 0 < m ∧ m ≤ b * Q - b - 1 ∧ m < b ^ (L + 1) ∧ _
  by_cases he : m = M
  · subst m
    refine ⟨Q - 1, by omega, ?_, ?_, ?_⟩
    · have hle : 2 * (Q - 1) ≤ M := Nat.mul_le_mul_right _ hb
      omega
    · have hle : Q ≤ b * Q := by simpa only [one_mul] using Nat.mul_le_mul_right Q (show 1 ≤ b by omega)
      omega
    · rw [frequently_atTop] at hr ⊢
      intro K
      obtain ⟨n, hn, hnw⟩ := hr K
      exact ⟨n + 1, by omega, (wordAt_base_mul b L (Q - 1) x n).symm.trans hnw⟩
  · exact ⟨m, hm, by omega, by omega, hr⟩

/-! ## Discrepancy gap from disjoint hit blocks -/

/-- Starting at any position, a displacement hit occurs within a linear waiting bound. -/
def RadixHitWait (b : ℕ) (x η C : ℝ) : Prop :=
  ∀ p : ℕ, ∃ t : ℕ, p ≤ t ∧ (t : ℝ) ≤ η * (p : ℝ) + C ∧
    1 / ((b : ℝ) + 1) ≤ distInt ((b : ℝ) ^ t * (((b : ℝ) - 1) * x))

private theorem distInt_sub_int (y : ℝ) (z : ℤ) : distInt (y - z) = distInt y := by
  simp only [distInt, Int.fract_sub_intCast]

private theorem radix_disp_shift (b : ℕ) (x : ℝ) (n : ℕ) :
    distInt ((b : ℝ) ^ n * (((b : ℝ) - 1) * x)) =
      distInt (((b : ℝ) - 1) * shift b x n) := by
  unfold shift Int.fract
  rw [show ((b : ℝ) - 1) * ((b : ℝ) ^ n * x - ↑⌊(b : ℝ) ^ n * x⌋) =
    (b : ℝ) ^ n * (((b : ℝ) - 1) * x) -
      ((((b : ℤ) - 1) * ⌊(b : ℝ) ^ n * x⌋ : ℤ) : ℝ) by push_cast; ring, distInt_sub_int]

private theorem radix_disp_succ (b : ℕ) (x : ℝ) (n : ℕ) :
    distInt (shift b x (n + 1) - shift b x n) =
      distInt (((b : ℝ) - 1) * shift b x n) := by
  rw [show shift b x (n + 1) = Int.fract ((b : ℝ) * shift b x n) by
    simpa only [pow_one] using shift_add_of_fract b x n 1]
  rw [show Int.fract ((b : ℝ) * shift b x n) - shift b x n =
    ((b : ℝ) - 1) * shift b x n - (⌊(b : ℝ) * shift b x n⌋ : ℤ) by unfold Int.fract; ring,
    distInt_sub_int]

private theorem radix_short_arc_disp {b : ℕ} (hb : 2 ≤ b) {x α l : ℝ} {m j : ℕ}
    (hm : Int.fract (shift b x m - α) < l) (hm' : Int.fract (shift b x (m + 1) - α) < l)
    (hj : Int.fract (shift b x j - α) < l) :
    distInt ((b : ℝ) ^ j * (((b : ℝ) - 1) * x)) ≤ (b : ℝ) * l := by
  have h₁ := distInt_sub_le_of_arc hm hm'
  rw [radix_disp_succ] at h₁
  have h₂ := distInt_sub_le_of_arc hm hj
  have ha : ((b - 1 : ℕ) : ℝ) = (b : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega : 1 ≤ b), Nat.cast_one]
  have h := near_add (near_iff_distInt_le.mpr h₁)
    (near_mul_nat (b - 1) (near_iff_distInt_le.mpr h₂))
  rw [near_iff_distInt_le, ha, show ((b : ℝ) - 1) * shift b x m +
    ((b : ℝ) - 1) * (shift b x j - shift b x m) = ((b : ℝ) - 1) * shift b x j by ring] at h
  rw [radix_disp_shift]
  linarith only [h]

private theorem no_adjacent_arc_count {p : ℕ → Prop} [DecidablePred p] {N : ℕ}
    (h : ∀ j < N - 1, ¬ (p j ∧ p (j + 1))) :
    N - 1 ≤ 2 * ((range N).filter fun j => ¬ p j).card := by
  let outside := (range N).filter fun j => ¬ p j
  let f (j : ℕ) : ℕ × Bool := if p j then (j + 1, true) else (j, false)
  have hcard := card_le_card_of_injOn (s := range (N - 1))
    (t := outside ×ˢ (univ : Finset Bool)) f
    (by
      intro j hj
      simp only [SetLike.mem_coe, mem_range] at hj
      simp only [SetLike.mem_coe, mem_product, mem_univ, and_true]
      by_cases hp : p j
      · have hn : ¬ p (j + 1) := fun hs => h j hj ⟨hp, hs⟩
        simp [outside, f, hp, hn, show j + 1 < N by omega]
      · simp [outside, f, hp, show j < N by omega])
    (by
      intro j _ k _ he
      by_cases hj : p j <;> by_cases hk : p k <;> simp [f, hj, hk] at he <;> omega)
  simpa [outside, mul_comm] using hcard

/-- Disjoint blocks ending at displacement hits give a lower bound on discrepancy gap mass. -/
theorem radix_gap_mass_of_wait {b N K J : ℕ} {x η C : ℝ}
    (hb : 2 ≤ b) (hN : 2 ≤ N) (hK : 1 ≤ K) (_hJ : 1 ≤ J)
    (hη : 1 < η) (hC : 0 ≤ C) (hw : RadixHitWait b x η C)
    (hfit : ((η * (K : ℝ) + C) / (η - 1)) * η ^ J < (N : ℝ) - 1) :
    min ((N : ℝ) / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)))
      (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (J : ℝ))) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  classical
  choose next hnext hwait hhit using hw
  let t : ℕ → ℕ := Nat.rec 0 (fun _ p => next (p + K))
  have hsep (i : ℕ) : t i + K ≤ t (i + 1) := hnext _
  have hmon : Monotone t := monotone_nat_of_le_succ (fun i => (Nat.le_add_right _ _).trans (hsep i))
  let B := (η * (K : ℝ) + C) / (η - 1)
  have hBr : 0 ≤ B := by
    dsimp [B]
    exact div_nonneg (by positivity) (by linarith)
  have hB : (η - 1) * B = η * (K : ℝ) + C := by
    dsimp [B]
    field_simp
  have hti (i : ℕ) : (Nat.cast (t i) : ℝ) + B ≤ B * η ^ i := by
    induction i with
    | zero => simp [t]
    | succ i ih =>
      have h := hwait (t i + K)
      change (Nat.cast (t (i + 1)) : ℝ) ≤ _ at h
      push_cast at h
      rw [pow_succ]
      linarith only [mul_le_mul_of_nonneg_left ih (show 0 ≤ η by linarith), hB, h]
  have htN : t J < N := by
    have h : (Nat.cast (t J) : ℝ) < N := by linarith only [hti J, hBr, hfit]
    exact_mod_cast h
  let u := shift b x
  let L := 1 / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1))
  let δ := min ((N : ℝ) * L) (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (J : ℝ)))
  have hNp : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hδ : δ ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) := by
    rw [radixDiscrepancy_eq_sampleDisc]
    suffices hh : sampleDisc u N ≤ 1 - δ / N by
      linarith only [mul_le_mul_of_nonneg_left hh hNp.le, div_mul_cancel₀ δ hNp.ne']
    apply sampleDisc_le_of
    intro a c ha hac hc
    obtain ⟨α, l, hl, _, heq⟩ := interval_eq_arc_excess (shift_mem b x)
      (show 0 < N by omega) ha hac hc
    rw [← heq]
    let inside (j : ℕ) := Int.fract (u j - α) < l
    let S := (range N).filter fun j => ¬ inside j
    have hcount : S.card + arcCount u α l N = N := by
      simpa [S, arcCount, inside, add_comm] using
        card_filter_add_card_filter_not (s := range N) (p := inside)
    have hcnt : (S.card : ℝ) + (arcCount u α l N : ℝ) = (N : ℝ) := by exact_mod_cast hcount
    suffices hcost : δ ≤ (N : ℝ) * l + S.card by
      have hd := div_mul_cancel₀ (δ) hNp.ne'
      have he' := div_mul_cancel₀ (arcCount u α l N : ℝ) hNp.ne'
      have h := show ((arcCount u α l N : ℝ) / N - l) * N ≤ (1 - δ / N) * N by
        linarith only [hcost, hcnt, hd, he']
      exact le_of_mul_le_mul_right h hNp
    by_cases hL : L ≤ l
    · exact (min_le_left _ _).trans (by
        linarith only [mul_le_mul_of_nonneg_left hL hNp.le, Nat.cast_nonneg (α := ℝ) S.card])
    by_cases ha : ∃ m < N - 1, inside m ∧ inside (m + 1)
    · obtain ⟨m, _hm, hm₁, hm₂⟩ := ha
      let index (p : ℕ × ℕ) := t (p.1 + 1) - p.2
      have hcard : K * J ≤ S.card := by
        have h := card_le_card_of_injOn (s := range J ×ˢ range K) (t := S) index
          (by
            intro ⟨i,k⟩ hmem
            have hi := (mem_product.mp hmem).1
            have hk := (mem_product.mp hmem).2
            simp only [mem_range] at hi hk
            have htk := hsep i
            have hsub : t (i + 1) - k + k = t (i + 1) := by omega
            have htop : t (i + 1) ≤ t J := hmon (show i + 1 ≤ J by omega)
            apply mem_filter.mpr
            refine ⟨mem_range.mpr (by dsimp [index]; omega), ?_⟩
            intro hins
            let j := t (i + 1) - k
            have hsmall := radix_short_arc_disp hb hm₁ hm₂ hins
            have hx := near_mul_nat (b ^ k) (near_iff_distInt_le.mpr hsmall)
            rw [near_iff_distInt_le, Nat.cast_pow, ← mul_assoc, ← pow_add, add_comm k j, hsub] at hx
            have hh := (hhit (t i + K)).trans hx
            have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
            have hp : (b : ℝ) ^ k ≤ (b : ℝ) ^ K := pow_le_pow_right₀ hb'.le hk.le
            have hpos : (0 : ℝ) < b := by linarith
            have hl' : l < L := lt_of_not_ge hL
            have hlt : (b : ℝ) ^ k * ((b : ℝ) * l) <
                (b : ℝ) ^ K * ((b : ℝ) * L) := by
              exact (mul_le_mul_of_nonneg_right hp (by positivity)).trans_lt
                (mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left hl' hpos) (by positivity))
            have hcancel : (b : ℝ) ^ K * ((b : ℝ) * L) = 1 / ((b : ℝ) + 1) := by
              dsimp [L]
              rw [pow_succ]
              field_simp
            linarith only [hh, hlt, hcancel])
          (by
            intro ⟨i,k⟩ h₁ ⟨i',k'⟩ h₂ hh
            have hk := mem_range.mp (mem_product.mp h₁).2
            have hk' := mem_range.mp (mem_product.mp h₂).2
            have hs := hsep i
            have hs' := hsep i'
            change t (i + 1) - k = t (i' + 1) - k' at hh
            have hei : i = i' := by
              rcases lt_trichotomy i i' with hlt | heq | hgt
              · have := hmon (show i + 1 ≤ i' by omega)
                omega
              · exact heq
              · have := hmon (show i' + 1 ≤ i by omega)
                omega
            subst i'
            congr 1
            omega)
        simpa [mul_comm] using h
      have hcard' : (K : ℝ) * (J : ℝ) ≤ S.card := by exact_mod_cast hcard
      exact ((min_le_right _ _).trans (min_le_right _ _)).trans (by
        linarith only [hcard', mul_nonneg hNp.le hl])
    · have hh := no_adjacent_arc_count (N := N) (p := inside) (fun j hj hp => ha ⟨j, hj, hp⟩)
      have hh' : (N : ℝ) - 1 ≤ 2 * S.card := by
        have := Nat.cast_le (α := ℝ).mpr hh
        rwa [Nat.cast_sub (show 1 ≤ N by omega), Nat.cast_one, Nat.cast_mul, Nat.cast_ofNat] at this
      exact ((min_le_right _ _).trans (min_le_left _ _)).trans (by
        linarith only [hh', mul_nonneg hNp.le hl])
  simpa [δ, L, div_eq_mul_inv] using hδ

private theorem eventually_log_pow_lt_rpow (p : ℕ) {r : ℝ} (hr : 0 < r) (c : ℝ) :
    ∀ᶠ N : ℕ in atTop, c * Real.log (N : ℝ) ^ p < (N : ℝ) ^ r := by
  let D := max c 0 + 1
  have hD : 0 < D := by dsimp [D]; positivity
  have hcD : c < D := by dsimp [D]; linarith [le_max_left c 0]
  have hl := (isLittleO_log_rpow_rpow_atTop (p : ℝ) hr).bound
    (show 0 < 1 / D by positivity)
  have ht : Tendsto (fun N : ℕ => (N : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  filter_upwards [ht.eventually hl, (Real.tendsto_log_atTop.comp ht).eventually_ge_atTop 1,
    eventually_ge_atTop (1 : ℕ)] with N hn hlog hN
  change ‖Real.log (N : ℝ) ^ (p : ℝ)‖ ≤ 1 / D * ‖(N : ℝ) ^ r‖ at hn
  change 1 ≤ Real.log (N : ℝ) at hlog
  have hpos : 0 < Real.log (N : ℝ) ^ p := pow_pos (by linarith) p
  rw [Real.rpow_natCast, Real.norm_of_nonneg hpos.le, Real.norm_of_nonneg (by positivity)] at hn
  have h := mul_le_mul_of_nonneg_left hn hD.le
  rw [← mul_assoc, mul_one_div_cancel hD.ne', one_mul] at h
  exact (mul_lt_mul_of_pos_right hcD hpos).trans_le h

private theorem floor_log_bounds {z n u v : ℝ} (hz : 1 < z) (hn : 1 < n)
    (hu : 0 < u) (huv : u < v)
    (hlarge : Real.log z / (v - u) ≤ Real.log n) :
    let k := ⌊(v / Real.log z) * Real.log n⌋₊
    1 ≤ k ∧ (u / Real.log z) * Real.log n ≤ k ∧
      (z ^ k : ℝ) ≤ n ^ v ∧ (k : ℝ) ≤ (v / Real.log z) * Real.log n := by
  dsimp only
  let k := ⌊(v / Real.log z) * Real.log n⌋₊
  have hlz := Real.log_pos hz
  have hln := Real.log_pos hn
  have hv : 0 < v := hu.trans huv
  have hlow : (v / Real.log z) * Real.log n < (k : ℝ) + 1 := Nat.lt_floor_add_one _
  have hup : (k : ℝ) ≤ (v / Real.log z) * Real.log n := Nat.floor_le (by positivity)
  have hdiff := (div_le_iff₀ (sub_pos.mpr huv)).mp hlarge
  have hmul : (u / Real.log z) * Real.log n < (k : ℝ) := by
    apply lt_of_mul_lt_mul_right (show
      (u / Real.log z * Real.log n) * Real.log z < (k : ℝ) * Real.log z from ?_) hlz.le
    have hh := mul_lt_mul_of_pos_right hlow hlz
    field_simp [hlz.ne'] at hh ⊢
    nlinarith only [hh, hdiff]
  have hk : 1 ≤ k := by
    by_contra! h
    have hk0 : k = 0 := by omega
    rw [hk0, Nat.cast_zero] at hmul
    exact (not_lt_of_ge (by positivity)) hmul
  refine ⟨hk, hmul.le, ?_, hup⟩
  apply (Real.log_le_log_iff (pow_pos (by linarith) _) (Real.rpow_pos_of_pos (by linarith) _)).mp
  rw [Real.log_pow, Real.log_rpow (by linarith)]
  have h := mul_le_mul_of_nonneg_right hup hlz.le
  rwa [mul_right_comm, div_mul_cancel₀ _ hlz.ne'] at h

/-- Every coefficient strictly below the squared-logarithmic threshold holds eventually. -/
theorem eventually_radix_gap_of_wait {b : ℕ} {x η C : ℝ}
    (hb : 2 ≤ b) (hη : 1 < η) (hC : 0 ≤ C)
    (hw : RadixHitWait b x η C) {A : ℝ}
    (hA : A < 1 / (Real.log (b : ℝ) * Real.log η)) :
    ∀ᶠ N : ℕ in atTop,
      A ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2 := by
  let A₀ := max A 0
  let a := Real.log (b : ℝ)
  let e := Real.log η
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have ha : 0 < a := Real.log_pos hb'
  have he : 0 < e := Real.log_pos hη
  have hA₀ : 0 ≤ A₀ := le_max_right _ _
  have hA₁ : A₀ * (a * e) < 1 := by
    apply (lt_div_iff₀ (mul_pos ha he)).mp
    exact max_lt hA (by positivity)
  let ρ := Real.sqrt (A₀ * (a * e))
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρsq : ρ ^ 2 = A₀ * (a * e) := Real.sq_sqrt (by positivity)
  have hρ₁ : ρ < 1 := by nlinarith only [hρsq, hA₁, hρ]
  let u := (ρ + 1) / 2
  let v := (u + 1) / 2
  have hu : 0 < u := by dsimp [u]; linarith
  have hρu : ρ < u := by dsimp [u]; linarith
  have huv : u < v := by dsimp [u,v]; linarith
  have hv : v < 1 := by dsimp [u,v]; linarith
  have hv₀ : 0 < v := hu.trans huv
  have hcoef : A₀ ≤ (u / a) * (u / e) := by
    apply le_of_mul_le_mul_right _ (mul_pos ha he)
    rw [show (u / a) * (u / e) * (a * e) = u ^ 2 by field_simp]
    rw [← hρsq]
    exact sq_le_sq₀ hρ hu.le |>.mpr hρu.le
  let B := (η * (v / a) + C) / (η - 1)
  have hB : 0 < B := by dsimp [B]; exact div_pos (by positivity) (by linarith)
  have ht : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    ht.eventually_ge_atTop (max 1 (max (a / (v - u)) (e / (v - u)))),
    eventually_log_pow_lt_rpow 1 (sub_pos.mpr hv) (2 * B),
    eventually_log_pow_lt_rpow 2 (sub_pos.mpr hv) (A₀ * (((b : ℝ) + 1) * b)),
    eventually_log_pow_lt_rpow 2 zero_lt_one (4 * A₀)] with N hN hl hwait hmass hpairs
  let n : ℝ := N
  let X := Real.log n
  have hn : 1 < n := by dsimp [n]; exact_mod_cast (show 1 < N by omega)
  have hn₀ : 0 < n := by linarith
  have hX : 1 ≤ X := (le_max_left _ _).trans hl
  have hXa : a / (v - u) ≤ X := (le_max_left _ _).trans ((le_max_right _ _).trans hl)
  have hXe : e / (v - u) ≤ X := (le_max_right _ _).trans ((le_max_right _ _).trans hl)
  let K := ⌊(v / a) * X⌋₊
  let J := ⌊(v / e) * X⌋₊
  obtain ⟨hK, hKlow, hKpow, hKbound⟩ := floor_log_bounds hb' hn hu huv hXa
  obtain ⟨hJ, hJlow, hJpow, _⟩ := floor_log_bounds hη hn hu huv hXe
  have hXX : 0 < X ^ 2 := by positivity
  have hn_prod : n ^ (1 - v) * n ^ v = n := by
    rw [← Real.rpow_add hn₀, sub_add_cancel, Real.rpow_one]
  have hBK : ((η * (K : ℝ) + C) / (η - 1)) ≤ B * X := by
    apply (div_le_iff₀ (sub_pos.mpr hη)).mpr
    dsimp [B]
    rw [div_mul_eq_mul_div, div_mul_cancel₀ _ (sub_pos.mpr hη).ne']
    nlinarith only [mul_le_mul_of_nonneg_left hKbound (show 0 ≤ η by linarith),
      mul_le_mul_of_nonneg_left hX hC]
  have hcount : A₀ * X ^ 2 ≤ (K : ℝ) * (J : ℝ) := by
    have h := mul_le_mul hKlow hJlow (show 0 ≤ (u / e) * X by positivity) (Nat.cast_nonneg K)
    linarith only [h, mul_le_mul_of_nonneg_right hcoef hXX.le]
  have hpair : A₀ * X ^ 2 ≤ (n - 1) / 2 := by
    rw [Real.rpow_one] at hpairs
    have : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    linarith only [hpairs, this]
  have hshort : A₀ * X ^ 2 ≤ n / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)) := by
    apply (le_div_iff₀ (by positivity)).mpr
    rw [pow_succ (b : ℝ) K]
    have h : (A₀ * (((b : ℝ) + 1) * b) * X ^ 2) * n ^ v < n ^ (1 - v) * n ^ v :=
      mul_lt_mul_of_pos_right hmass (Real.rpow_pos_of_pos hn₀ v)
    rw [hn_prod] at h
    have h' := mul_le_mul_of_nonneg_left (show (b : ℝ) ^ K ≤ n ^ v from hKpow)
      (show 0 ≤ A₀ * X ^ 2 * (((b : ℝ) + 1) * b) by positivity)
    linarith only [h, h']
  have hlogN : 2 * B * X < n ^ (1 - v) := by
    simpa only [pow_one] using hwait
  have htotal : ((η * (K : ℝ) + C) / (η - 1)) * η ^ J < n - 1 := by
    have h := mul_lt_mul_of_pos_right hlogN (Real.rpow_pos_of_pos hn₀ v)
    rw [hn_prod] at h
    have h' := mul_le_mul hBK hJpow (show 0 ≤ η ^ J by positivity)
      (show 0 ≤ B * X by positivity)
    have : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    linarith only [h, h', this]
  have hg := radix_gap_mass_of_wait hb hN hK hJ hη hC hw htotal
  apply (le_div_iff₀ hXX).mpr
  exact (mul_le_mul_of_nonneg_right (le_max_left A 0) hXX.le).trans
    ((le_min hshort (le_min hpair hcount)).trans hg)

/-- Arbitrarily small excess waiting slopes force the normalized gap mass to diverge. -/
theorem tendsto_radix_gap_of_all_waits {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (hw : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ RadixHitWait b x (1 + ε) C) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2)
      atTop atTop := by
  apply tendsto_atTop.mpr
  intro A
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  let a := Real.log (b : ℝ)
  have ha : 0 < a := Real.log_pos hb'
  let T := max A 0 + 1
  have hT : 0 < T := by dsimp [T]; positivity
  let η := Real.exp (1 / (a * T))
  have hη : 1 < η := Real.one_lt_exp_iff.mpr (by positivity)
  obtain ⟨C, hC, h⟩ := hw (η - 1) (by linarith)
  rw [show 1 + (η - 1) = η by ring] at h
  apply eventually_radix_gap_of_wait hb hη hC h
  rw [show Real.log (b : ℝ) * Real.log η = 1 / T by
    dsimp [η]; rw [Real.log_exp]; change a * (1 / (a * T)) = _; field_simp]
  rw [one_div_one_div]
  dsimp [T]
  linarith [le_max_left A 0]
end NormalityChecker.Phase56ClassicalRecurrence
