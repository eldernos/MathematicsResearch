module

public import NormalityChecker.Phase89Persistence
public import Mathlib.Data.Nat.Bits

/-! # The concatenated binary integers

The word is `1 10 11 100 101 …`. Its excess of ones over zeros has an exact
halving recurrence, proved here from the binary expansions of the integers. -/

@[expose] public section

namespace NormalityChecker.Phase89Persistence

/-- Binary expansion of `n`, most significant digit first; zero gives the empty word. -/
def binaryWord (n : ℕ) : List Bool := n.bits.reverse

/-- Concatenation of the expansions of all integers below `N`. -/
def binaryConcat (N : ℕ) : List Bool := (List.range N).flatMap binaryWord

/-- Number of ones minus number of zeros. -/
def excess (l : List Bool) : ℤ := 2 * (l.count true : ℤ) - l.length

/-- The excess after concatenating the integers below `N`. -/
def concatExcess (N : ℕ) : ℤ := excess (binaryConcat N)

theorem excess_append (l r : List Bool) : excess (l ++ r) = excess l + excess r := by
  simp only [excess, List.count_append, List.length_append, Nat.cast_add]
  ring

theorem abs_excess_le (l : List Bool) : |excess l| ≤ l.length := by
  have : l.count true ≤ l.length := List.count_le_length
  rw [abs_le, excess]
  omega

theorem binaryConcat_succ (N : ℕ) : binaryConcat (N + 1) = binaryConcat N ++ binaryWord N := by
  simp [binaryConcat, List.range_succ]

theorem concatExcess_succ (N : ℕ) :
    concatExcess (N + 1) = concatExcess N + excess (binaryWord N) := by
  rw [concatExcess, binaryConcat_succ, excess_append, concatExcess]

theorem word_excess_even {n : ℕ} (hn : 0 < n) :
    excess (binaryWord (2 * n)) = excess (binaryWord n) - 1 := by
  simp only [binaryWord, excess, List.count_reverse, List.length_reverse,
    Nat.bit0_bits n hn.ne', List.length_cons, List.count_cons]
  push_cast
  simp
  ring

theorem word_excess_odd (n : ℕ) :
    excess (binaryWord (2 * n + 1)) = excess (binaryWord n) + 1 := by
  simp only [binaryWord, excess, List.count_reverse, List.length_reverse,
    Nat.bit1_bits n, List.length_cons, List.count_cons]
  push_cast
  simp
  ring

theorem concatExcess_one : concatExcess 1 = 0 := by
  simp [concatExcess, binaryConcat, binaryWord, excess]

/-- Exact transition at even cutoffs. -/
theorem concatExcess_two_mul {n : ℕ} (hn : 0 < n) :
    concatExcess (2 * n) = 2 * concatExcess n + 1 := by
  induction n, hn using Nat.le_induction with
  | base =>
    have h := concatExcess_succ 1
    have ho := word_excess_odd 0
    have hz : excess (binaryWord 0) = 0 := by simp [binaryWord, excess]
    norm_num [concatExcess_one, hz] at h ho ⊢
    omega
  | succ n hn ih =>
    have h₁ := concatExcess_succ (2 * n)
    have h₂ := concatExcess_succ (2 * n + 1)
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, h₂, h₁, ih, word_excess_even hn,
      word_excess_odd, concatExcess_succ n]
    ring

/-- Exact transition at odd cutoffs. -/
theorem concatExcess_two_mul_add_one {n : ℕ} (hn : 0 < n) :
    concatExcess (2 * n + 1) = concatExcess n + concatExcess (n + 1) := by
  rw [concatExcess_succ, concatExcess_two_mul hn, word_excess_even hn, concatExcess_succ n]
  ring

/-- A lower slope checked on `[N₀, 2N₀]` holds at every later integer cutoff.
The transfer hypotheses of `scale_envelope` are discharged by the exact recurrence. -/
theorem concatExcess_lower_persists {N₀ p q : ℕ} (hN : 0 < N₀) (hq : 0 < q)
    (h : ∀ n, N₀ ≤ n → n ≤ 2 * N₀ → (p : ℤ) * n ≤ q * concatExcess n) :
    ∀ m, N₀ ≤ m → (p : ℤ) * m ≤ q * concatExcess m := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have hiff {n : ℕ} (hn : 0 < n) : (p : ℤ) * n ≤ q * concatExcess n ↔
      -(concatExcess n : ℝ) / n ≤ -(p : ℝ) / q := by
    have hn' : (0 : ℝ) < n := by exact_mod_cast hn
    rw [div_le_div_iff₀ hn' hq', ← Int.cast_le (R := ℝ)]
    push_cast
    constructor <;> intro h <;> linarith
  intro m hm
  obtain ⟨j, hl, hu⟩ := exists_shell hN hm
  refine (hiff (by omega)).mpr (scale_envelope (E := fun n => -(concatExcess n : ℝ) / n)
    (η := fun _ => 0) (a := fun _ => -(p : ℝ) / q) zero_le_one (fun n hn => ?_)
    (fun n hn => ?_) (fun _ _ _ _ => le_rfl) (fun n hn hn' => (hiff (by omega)).mp (h n hn hn'))
    (fun _ => by simp) j m hl hu)
  · have hn' : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    simp only [concatExcess_two_mul (show 0 < n by omega)]
    push_cast
    rw [one_mul, add_zero, div_le_div_iff₀ (by positivity) hn']
    nlinarith
  · have hn' : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    simp only [concatExcess_two_mul_add_one (show 0 < n by omega)]
    set M := max (-(concatExcess n : ℝ) / n) (-(concatExcess (n + 1) : ℝ) / (n + 1 : ℕ))
    have h₁ : -(concatExcess n : ℝ) ≤ M * n := (div_le_iff₀ hn').mp (le_max_left _ _)
    have h₂ : -(concatExcess (n + 1) : ℝ) ≤ M * (n + 1 : ℕ) :=
      (div_le_iff₀ (by positivity)).mp (le_max_right _ _)
    push_cast at h₂ ⊢
    rw [one_mul, add_zero, div_le_iff₀ (by positivity)]
    linarith

/-- The excess is nonnegative and strictly below the number of integers used. -/
theorem concatExcess_bounds {n : ℕ} (hn : 0 < n) :
    0 ≤ concatExcess n ∧ concatExcess n + 1 ≤ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
    · have := ih k (by omega) (by omega)
      rw [concatExcess_two_mul (by omega)]
      push_cast
      omega
    · rcases Nat.eq_zero_or_pos k with rfl | hk
      · simp [concatExcess_one]
      · have h₁ := ih k (by omega) hk
        have h₂ := ih (k + 1) (by omega) (by omega)
        rw [concatExcess_two_mul_add_one hk]
        push_cast at h₂ ⊢
        omega

/-- The upper bound is attained at powers of two. -/
theorem concatExcess_two_pow (k : ℕ) : concatExcess (2 ^ k) = 2 ^ k - 1 := by
  induction k with
  | zero => simpa using concatExcess_one
  | succ k ih =>
    rw [pow_succ', concatExcess_two_mul (by positivity), ih, pow_succ']
    ring

/-! ## Cutoffs inside an integer -/

theorem binaryWord_length_half {n : ℕ} (hn : 0 < n) :
    (binaryWord n).length = (binaryWord (n / 2)).length + 1 := by
  rcases Nat.even_or_odd' n with ⟨m, rfl | rfl⟩
  · rw [show 2 * m / 2 = m by omega]
    simp [binaryWord, Nat.bit0_bits m (by omega)]
  · rw [show (2 * m + 1) / 2 = m by omega]
    simp [binaryWord]

/-- The word length is the usual bit length: `n < 2^t` bounds it above by `t`. -/
theorem binaryWord_length_le {n t : ℕ} (h : n < 2 ^ t) : (binaryWord n).length ≤ t := by
  induction t generalizing n with
  | zero =>
    obtain rfl : n = 0 := by simpa using h
    simp [binaryWord]
  | succ t ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp [binaryWord]
    · rw [binaryWord_length_half hn]
      exact Nat.succ_le_succ (ih (by rw [pow_succ] at h; omega))

/-- Conversely, `2^s ≤ n` gives at least `s + 1` digits. -/
theorem lt_binaryWord_length {n s : ℕ} (h : 2 ^ s ≤ n) : s < (binaryWord n).length := by
  induction s generalizing n with
  | zero => rw [binaryWord_length_half (by rw [pow_zero] at h; omega)]; omega
  | succ s ih =>
    rw [binaryWord_length_half (lt_of_lt_of_le (by positivity) h)]
    exact Nat.succ_lt_succ (ih (by rw [pow_succ] at h; omega))

theorem binaryConcat_prefix {m n : ℕ} (h : m ≤ n) : binaryConcat m <+: binaryConcat n := by
  induction n, h using Nat.le_induction with
  | base => exact List.prefix_rfl
  | succ n _ ih => exact ih.trans (binaryConcat_succ n ▸ List.prefix_append _ _)

/-- Every digit cutoff after `N₀` complete integers lies in some integer `k ≥ N₀`. -/
theorem exists_partial_word {N₀ n : ℕ} {l : List Bool} (h₀ : binaryConcat N₀ <+: l)
    (hn : l <+: binaryConcat n) :
    ∃ k r, N₀ ≤ k ∧ l = binaryConcat k ++ r ∧ r.length ≤ (binaryWord k).length := by
  induction n with
  | zero =>
    have hl : l = [] := by simpa [binaryConcat] using hn
    subst hl
    exact ⟨N₀, [], le_rfl, by simpa using (List.prefix_nil.mp h₀).symm, by simp⟩
  | succ n ih =>
    by_cases hc : l <+: binaryConcat n
    · exact ih hc
    · by_cases hN : N₀ ≤ n
      · have hln : binaryConcat n <+: l := by
          rcases List.prefix_or_prefix_of_prefix hn (binaryConcat_prefix n.le_succ) with h | h
          · exact (hc h).elim
          · exact h
        obtain ⟨r, rfl⟩ := hln
        rw [binaryConcat_succ, List.prefix_append_right_inj] at hn
        exact ⟨n, r, hN, rfl, hn.length_le⟩
      · -- The initial word already contains the whole upper word.
        have h₁ := binaryConcat_prefix (show n + 1 ≤ N₀ by omega)
        have he := h₀.eq_of_length_le (hn.length_le.trans h₁.length_le)
        exact ⟨N₀, [], le_rfl, by simpa using he.symm, by simp⟩

/-- At every digit cutoff the excess differs from the last integer cutoff by at most one word. -/
theorem partial_excess_bounds {k : ℕ} {r : List Bool} (hr : r.length ≤ (binaryWord k).length) :
    concatExcess k - (binaryWord k).length ≤ excess (binaryConcat k ++ r) ∧
      excess (binaryConcat k ++ r) ≤ concatExcess k + (binaryWord k).length := by
  have := abs_le.mp (abs_excess_le r)
  rw [excess_append, ← concatExcess]
  omega

theorem binaryConcat_length_lower (s k : ℕ) :
    (s + 1) * (k - 2 ^ s) ≤ (binaryConcat k).length := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [binaryConcat_succ, List.length_append]
    by_cases h : 2 ^ s ≤ k
    · have hs : s + 1 ≤ (binaryWord k).length := lt_binaryWord_length h
      rw [show k + 1 - 2 ^ s = k - 2 ^ s + 1 by omega, mul_add]
      omega
    · rw [show k + 1 - 2 ^ s = 0 by omega]; simp

/-- **Digit balance at every later digit cutoff**, including cutoffs inside an integer. -/
theorem binary_digit_balance (s n : ℕ) {l : List Bool}
    (h₀ : binaryConcat (2 ^ (s + 1)) <+: l) (hn : l <+: binaryConcat n) :
    ((s : ℤ) + 1) * |excess l| ≤ 4 * l.length := by
  obtain ⟨k, r, hk, rfl, hr⟩ := exists_partial_word h₀ hn
  have hk₀ : 0 < k := lt_of_lt_of_le (by positivity) hk
  have hb := concatExcess_bounds hk₀
  have hp := partial_excess_bounds hr
  have hsize : (binaryWord k).length ≤ k := binaryWord_length_le Nat.lt_two_pow_self
  have habs : |excess (binaryConcat k ++ r)| ≤ 2 * k := by rw [abs_le]; omega
  have hlen := binaryConcat_length_lower s k
  have hhalf : k ≤ 2 * (k - 2 ^ s) := by rw [pow_succ] at hk; omega
  have h₂ : (s + 1) * k ≤ 2 * (binaryConcat k ++ r).length := by
    rw [List.length_append]
    nlinarith [Nat.mul_le_mul_left (s + 1) hhalf]
  have h₃ : ((s : ℤ) + 1) * k ≤ 2 * ((binaryConcat k ++ r).length : ℤ) := by exact_mod_cast h₂
  nlinarith [mul_le_mul_of_nonneg_left habs (show (0 : ℤ) ≤ (s : ℤ) + 1 by positivity)]

end NormalityChecker.Phase89Persistence
