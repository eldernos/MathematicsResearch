module

public import NormalityChecker.Phase89Certificate

/-! # Failures of weaker certificates -/

@[expose] public section

namespace NormalityChecker.Phase89Persistence

/-! ## Finite prefixes without a transfer rule -/

theorem windowCount_eq_length {P : ℕ → Prop} [DecidablePred P] {s L : ℕ}
    (h : ∀ i < L, P (s + i)) : windowCount P s L = L := by
  rw [windowCount, Finset.filter_true_of_mem fun i hi => h i (Finset.mem_range.mp hi),
    Finset.card_range]

theorem windowCount_eq_zero {P : ℕ → Prop} [DecidablePred P] {s L : ℕ}
    (h : ∀ i < L, ¬ P (s + i)) : windowCount P s L = 0 := by
  rw [windowCount, Finset.filter_false_of_mem fun i hi => h i (Finset.mem_range.mp hi),
    Finset.card_empty]

/-- Every finite prefix has continuations attaining both ends of `frequency_envelope`. -/
theorem opposite_futures (f : ℕ → Bool) (N : ℕ) :
    ∃ g h : ℕ → Bool, (∀ n < N, g n = f n ∧ h n = f n) ∧ ∀ M,
      windowCount (g · = true) 0 (N + M) = windowCount (f · = true) 0 N + M ∧
      windowCount (h · = true) 0 (N + M) = windowCount (f · = true) 0 N := by
  refine ⟨fun n => if n < N then f n else true, fun n => if n < N then f n else false,
    fun n hn => by simp [hn], fun M => ?_⟩
  have hpre (c : Bool) : windowCount (fun n => (if n < N then f n else c) = true) 0 N =
      windowCount (f · = true) 0 N := by
    unfold windowCount
    congr 1
    apply Finset.filter_congr
    intro i hi
    simp [Finset.mem_range.mp hi]
  have h₁ : windowCount (fun n => (if n < N then f n else true) = true) N M = M :=
    windowCount_eq_length fun i _ => by simp
  have h₀ : windowCount (fun n => (if n < N then f n else false) = true) N M = 0 :=
    windowCount_eq_zero fun i _ => by simp
  constructor
  · rw [windowCount_add, hpre, zero_add, h₁]
  · rw [windowCount_add, hpre, zero_add, h₀, add_zero]

/-- The certified digits may be followed by arbitrarily many zeros. With at least 21
of them the word stops being a prefix of the concatenated integers. -/
theorem zero_continuation_excluded {M : ℕ} (hM : 21 ≤ M) (n : ℕ) :
    excess (binaryConcat 43 ++ List.replicate M false) ≤ 0 ∧
      ¬ binaryConcat 43 ++ List.replicate M false <+: binaryConcat n := by
  have h : excess (binaryConcat 43 ++ List.replicate M false) ≤ 0 := by
    have hs := (SlopeCertificate.check_sound certificate43_check).1
    have hr : excess (List.replicate M false) = -M := by simp [excess, List.count_replicate]
    rw [excess_append, ← concatExcess, hr]
    simp only [certificate43] at hs
    omega
  exact ⟨h, fun hp => (ones_exceed_zeros (List.prefix_append _ _) hp).not_ge h⟩

/-! ## Dyadic endpoints alone -/

/-- The first half of each dyadic block of positive integers. -/
def FirstHalf (n : ℕ) : Prop := 1 ≤ n ∧ 2 * n < 3 * 2 ^ Nat.log 2 n

instance : DecidablePred FirstHalf := fun _ => inferInstanceAs (Decidable (_ ∧ _))

/-- The frequency is exactly one half at every dyadic endpoint and two thirds in between. -/
theorem dyadic_drift (j : ℕ) :
    windowCount FirstHalf 0 (2 ^ (j + 1)) = 2 ^ j ∧
      windowCount FirstHalf 0 (3 * 2 ^ (j + 1)) = 2 * 2 ^ (j + 1) := by
  have hlog (k i : ℕ) (hi : i < 2 ^ k) : Nat.log 2 (2 ^ k + i) = k :=
    Nat.log_eq_of_pow_le_of_lt_pow (Nat.le_add_right _ _) (by rw [pow_succ]; omega)
  have hfirst (k : ℕ) : windowCount FirstHalf (2 ^ (k + 1)) (2 ^ k) = 2 ^ k := by
    apply windowCount_eq_length
    intro i hi
    have h := hlog (k + 1) i (by rw [pow_succ]; omega)
    refine ⟨by have := Nat.two_pow_pos (k + 1); omega, ?_⟩
    rw [h, pow_succ]
    omega
  have hlast (k : ℕ) : windowCount FirstHalf (2 ^ (k + 1) + 2 ^ k) (2 ^ k) = 0 := by
    apply windowCount_eq_zero
    rintro i hi ⟨_, h⟩
    rw [add_assoc, hlog (k + 1) (2 ^ k + i) (by rw [pow_succ]; omega), pow_succ] at h
    omega
  have hdyadic (k : ℕ) : windowCount FirstHalf 0 (2 ^ (k + 1)) = 2 ^ k := by
    induction k with
    | zero => decide
    | succ k ih =>
      rw [show 2 ^ (k + 1 + 1) = 2 ^ (k + 1) + 2 ^ k + 2 ^ k by ring, windowCount_add,
        windowCount_add, zero_add, zero_add, ih, hfirst, hlast, pow_succ]
      omega
  refine ⟨hdyadic j, ?_⟩
  rw [show 3 * 2 ^ (j + 1) = 2 ^ (j + 1 + 1) + 2 ^ (j + 1) by ring, windowCount_add, zero_add,
    hdyadic, hfirst]
  ring

/-- The same gap occurs for the integer word: slope `7/8` holds at every endpoint
`2^k`, `k ≥ 3`, and fails at cutoff 11. The scan rejects this claimed slope. -/
theorem endpoint_check_insufficient :
    (∀ k, 3 ≤ k → 7 * (2 : ℤ) ^ k ≤ 8 * concatExcess (2 ^ k)) ∧
      8 * concatExcess 11 < 7 * 11 ∧
      SlopeCertificate.check ⟨8, 7, 7, 8⟩ = false := by
  refine ⟨fun k hk => ?_, ?_, by decide +kernel⟩
  · have : (2 : ℤ) ^ 3 ≤ 2 ^ k := pow_le_pow_right₀ (by norm_num) hk
    rw [concatExcess_two_pow]
    linarith
  · have h : concatExcess 11 = 5 :=
      ((SlopeCertificate.check_sound (c := ⟨11, 5, 5, 11⟩) (by decide +kernel)).1).symm
    rw [h]
    norm_num

/-! ## Onset and off-by-one errors -/

/-- An exact halving inequality after an uncertified onset says nothing about later
values when the checked window ends before that onset. -/
theorem uncertified_onset (N₀ : ℕ) :
    ∃ (E : ℕ → ℝ) (N₁ : ℕ),
      (∀ n, N₁ ≤ n → E (2 * n) ≤ E n ∧ E (n + 1) ≤ E n + 1 / ((n : ℝ) + 1)) ∧
      (∀ n, N₀ ≤ n → n ≤ 2 * N₀ → E n = 0) ∧ ∀ n, 2 * N₀ < n → E n = 1 := by
  refine ⟨fun n => if n ≤ 2 * N₀ then 0 else 1, 2 * N₀ + 1, fun n hn => ?_,
    fun n _ hn => ite_eq_left hn, fun n hn => ite_eq_right (by omega)⟩
  dsimp only
  rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega)]
  exact ⟨le_rfl, le_add_of_nonneg_right (by positivity)⟩

/-- The increment in `B(2n)=2B(n)+1` matters for upper bounds. The largest ratio on
`[3,6]` is `3/4`, while the ratio at 8 is `7/8`. -/
theorem upper_increment_control :
    (∀ n, 3 ≤ n → n ≤ 6 → 4 * concatExcess n ≤ 3 * n) ∧ 3 * 8 < 4 * concatExcess 8 := by
  have h (n : ℕ) : concatExcess n = runState n 0 0 := by
    have hz : concatExcess 0 = 0 := by simp [concatExcess, binaryConcat, excess]
    have := runState_eq n 0
    rw [hz, zero_add] at this
    exact this.symm
  constructor
  · intro n hl hu
    rw [h]
    interval_cases n <;> decide +kernel
  · rw [h]
    decide +kernel

/-- Rounding `21/43` up to one half, changing the state by one, a zero denominator,
and an empty start are all rejected. The first claim is false at cutoff 43 itself. -/
theorem corrupted_certificates_rejected :
    SlopeCertificate.check ⟨43, 21, 1, 2⟩ = false ∧
      SlopeCertificate.check ⟨43, 22, 21, 43⟩ = false ∧
      SlopeCertificate.check ⟨43, 20, 21, 43⟩ = false ∧
      SlopeCertificate.check ⟨43, 21, 0, 0⟩ = false ∧
      SlopeCertificate.check ⟨0, 0, 1, 1⟩ = false ∧
      2 * concatExcess 43 < 43 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, ?_⟩
  have h := (SlopeCertificate.check_sound certificate43_check).1
  simp only [certificate43] at h
  rw [← h]
  norm_num

end NormalityChecker.Phase89Persistence
