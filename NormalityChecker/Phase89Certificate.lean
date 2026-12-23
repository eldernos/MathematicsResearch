module

public import NormalityChecker.Phase89PersistenceBinary

/-! # Finite certificates for the concatenated binary integers

A certificate contains a cutoff, a claimed slope and a claimed current state.
The checker recomputes the state from the first integer and tests one closed
window. Nothing in the record concerns integers beyond that window. -/

@[expose] public section

namespace NormalityChecker.Phase89Persistence

/-- Digit excess of `n`, computed by repeated halving with explicit fuel. -/
def wordState : ℕ → ℕ → ℤ
  | 0, _ => 0
  | k + 1, n => if n = 0 then 0 else wordState k (n / 2) + if n % 2 = 1 then 1 else -1

theorem wordState_eq (k n : ℕ) (h : n < 2 ^ k) : wordState k n = excess (binaryWord n) := by
  induction k generalizing n with
  | zero =>
    have : n = 0 := by simpa using h
    subst this
    simp [wordState, binaryWord, excess]
  | succ k ih =>
    rw [pow_succ] at h
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp [wordState, binaryWord, excess]
    · rw [wordState, ite_eq_right hn.ne', ih _ (by omega)]
      rcases Nat.even_or_odd' n with ⟨m, rfl | rfl⟩
      · rw [show 2 * m / 2 = m by omega, ite_eq_right (by omega), word_excess_even (by omega)]
        ring
      · rw [show (2 * m + 1) / 2 = m by omega, ite_eq_left (by omega), word_excess_odd]

/-- State update from cutoff `n` to cutoff `n + 1`. -/
def nextState (n : ℕ) (b : ℤ) : ℤ := b + wordState (Nat.log2 n + 1) n

theorem nextState_eq (n : ℕ) : nextState n (concatExcess n) = concatExcess (n + 1) := by
  rw [nextState, wordState_eq _ _ Nat.lt_log2_self, concatExcess_succ]

/-- Run the update for a prescribed number of integers. -/
def runState : ℕ → ℕ → ℤ → ℤ
  | 0, _, b => b
  | s + 1, n, b => runState s (n + 1) (nextState n b)

theorem runState_eq (s n : ℕ) : runState s n (concatExcess n) = concatExcess (n + s) := by
  induction s generalizing n with
  | zero => rfl
  | succ s ih => rw [runState, nextState_eq, ih, add_right_comm, add_assoc]

/-- Test `p n ≤ q b` at the current cutoff and the next `s` cutoffs. -/
def scanWindow (p q : ℕ) : ℕ → ℕ → ℤ → Bool
  | 0, n, b => decide ((p : ℤ) * n ≤ q * b)
  | s + 1, n, b => decide ((p : ℤ) * n ≤ q * b) && scanWindow p q s (n + 1) (nextState n b)

theorem scanWindow_sound {p q s n : ℕ} (h : scanWindow p q s n (concatExcess n) = true) :
    ∀ m, n ≤ m → m ≤ n + s → (p : ℤ) * m ≤ q * concatExcess m := by
  induction s generalizing n with
  | zero =>
    intro m hl hu
    obtain rfl : m = n := by omega
    simpa [scanWindow] using h
  | succ s ih =>
    rw [scanWindow, Bool.and_eq_true, decide_eq_true_eq, nextState_eq] at h
    intro m hl hu
    rcases hl.eq_or_lt with rfl | hl
    · exact h.1
    · exact ih h.2 m hl (by omega)

/-- A claimed lower slope `num/den` from cutoff `start`, with the claimed excess there. -/
structure SlopeCertificate where
  start : ℕ
  state : ℤ
  num : ℕ
  den : ℕ

/-- Recompute the state from zero, then scan the closed window `[start, 2 start]`. -/
def SlopeCertificate.check (c : SlopeCertificate) : Bool :=
  decide (0 < c.start) && decide (0 < c.den) && decide (runState c.start 0 0 = c.state) &&
    scanWindow c.num c.den c.start c.start c.state

/-- An accepted finite record controls every later integer cutoff. -/
theorem SlopeCertificate.check_sound {c : SlopeCertificate} (h : c.check = true) :
    c.state = concatExcess c.start ∧
      ∀ m, c.start ≤ m → (c.num : ℤ) * m ≤ c.den * concatExcess m := by
  simp only [check, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hs, hd⟩, hb⟩, hw⟩ := h
  have hz : concatExcess 0 = 0 := by simp [concatExcess, binaryConcat, excess]
  have hr := runState_eq c.start 0
  rw [hz, zero_add, hb] at hr
  rw [hr] at hw
  exact ⟨hr, concatExcess_lower_persists hs hd fun n hl hu =>
    scanWindow_sound hw n hl (by omega)⟩

/-- The same record at a cutoff inside an integer, with the cost of one partial word. -/
theorem SlopeCertificate.check_sound_digits {c : SlopeCertificate} (h : c.check = true)
    {n : ℕ} {l : List Bool} (h₀ : binaryConcat c.start <+: l) (hn : l <+: binaryConcat n) :
    ∃ k, c.start ≤ k ∧ (binaryConcat k).length ≤ l.length ∧
      (c.num : ℤ) * k ≤ c.den * (excess l + (binaryWord k).length) := by
  obtain ⟨k, r, hk, rfl, hr⟩ := exists_partial_word h₀ hn
  refine ⟨k, hk, by simp, ((c.check_sound h).2 k hk).trans ?_⟩
  exact mul_le_mul_of_nonneg_left (by linarith [(partial_excess_bounds hr).1]) (by positivity)

/-! ## Three accepted records -/

def certificate6 : SlopeCertificate := ⟨6, 3, 5, 11⟩
def certificate43 : SlopeCertificate := ⟨43, 21, 21, 43⟩
def certificate171 : SlopeCertificate := ⟨171, 85, 85, 171⟩

theorem certificate6_check : certificate6.check = true := by decide +kernel
theorem certificate43_check : certificate43.check = true := by decide +kernel
theorem certificate171_check : certificate171.check = true := by decide +kernel

/-- Checking the integer cutoffs through 342 bounds the excess at every larger cutoff.
Equality holds in the lower bound at 171. -/
theorem excess_slope_from_171 (m : ℕ) (hm : 171 ≤ m) :
    85 * (m : ℤ) ≤ 171 * concatExcess m ∧ concatExcess m + 1 ≤ m :=
  ⟨(SlopeCertificate.check_sound certificate171_check).2 m hm,
    (concatExcess_bounds (by omega)).2⟩

private theorem length_le_third {k : ℕ} (hk : 12 ≤ k) : 3 * (binaryWord k).length ≤ k := by
  have h (t : ℕ) (ht : 4 ≤ t) : 3 * t + 2 < 2 ^ t := by
    induction t, ht using Nat.le_induction with
    | base => decide
    | succ t _ ih => rw [pow_succ]; omega
  have := binaryWord_length_le (show k < 2 ^ (k / 3) by have := h (k / 3) (by omega); omega)
  omega

/-- After the first 42 positive integers, ones outnumber zeros at **every** digit cutoff. -/
theorem ones_exceed_zeros {n : ℕ} {l : List Bool} (h₀ : binaryConcat 43 <+: l)
    (hn : l <+: binaryConcat n) : 0 < excess l := by
  obtain ⟨k, hk, _, h⟩ := SlopeCertificate.check_sound_digits certificate43_check h₀ hn
  have hs := length_le_third (show 12 ≤ k from le_trans (by decide) hk)
  simp only [certificate43] at h hk
  push_cast at h
  omega

end NormalityChecker.Phase89Persistence
