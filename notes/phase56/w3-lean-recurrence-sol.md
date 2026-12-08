# Phase 56 Wave III Lean recurrence and discrepancy

**Evidence label.** Kernel-verified. All proofs in this module use Lean and mathlib, with the waiting-time condition carried as an explicit hypothesis. Applying the divergence theorem to a classical constant requires establishing that condition for the constant. [Lean module](../../NormalityChecker/Phase56ClassicalRecurrence.lean)

## Results and proof interfaces

- For a wait bound with slope `η > 1`, `radix_gap_mass_of_wait` packs disjoint predecessor blocks at hits on the original radix orbit. `eventually_radix_gap_of_wait` gives every eventual coefficient strictly below `1 / (log b * log η)`, expressing the corresponding lower bound on the squared-logarithmic limit inferior. The proof uses two floor cutoffs with slack in their exponents and lets the logarithmic factors be dominated by the remaining positive powers. `tendsto_radix_gap_of_all_waits` derives divergence from the family of waits with slopes `1 + ε`. [Discrepancy specification](w1-allbase-discrepancy-astra.md#6-lean-4-specification-for-wave-iii)
- In ternary doubling, each companion one is a carry flip. The endpoint identities count the flips from 0 to 1 and from 1 to 0. The two flip counts are bounded by the ordinary counts of digits 0 and 2, respectively, yielding the lower bound by half the companion ones rounded down. The transducer and recurrence equivalence hold for every real input. The golden ratio and square root of two specializations identify the companions as `√5` and `√8`. Their respective initial carries are 1 and 0, which determine the alternating outer digits. [Ternary specification](w2-ex-ternary-norm-carry-sol.md#5-wave-iii-lean-specification)
- For `b ≥ 2`, `L ≥ 1`, any code `w < b^L`, and irrational `x`, `exists_mul_word_recurrent_farey_sharp` supplies a recurrent multiplier satisfying `1 ≤ m ≤ b * b^L - b - 1` and `m < b^(L+1)`. At a Farey interval with denominator sum `M + 1`, the two available step branches give the bound `max u v`. The third step is used only when the sum is larger. In binary the signed lift is an integer of absolute value less than two. The two nonzero cases are treated by reflection and the determinant identities locking the neighbors. The final base-factor shift removes the endpoint multiplier `b * (b^L - 1)`. [Farey specification](w1-w-wildcard-neon.md#7-wave-iii-lean-4-formalization-spec--remaining-open-questions)

## Hail verification receipt

- Checkout `~/phase38-full-gate` at `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`. The pre-existing Phase 56 quadratic module was present. Only the recurrence module was transferred.
- Toolchain Lean `4.36.0`, `x86_64-unknown-linux-gnu`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release.
- SHA-256 for `NormalityChecker/Phase56ClassicalRecurrence.lean`, matching on Windows and Hail, was `b85906ae18a7af4fb465cf2746015203b7257c4e1b31fbf8694ed6ed07ecada5`.
- `lake build NormalityChecker.Phase56ClassicalRecurrence` exited 0 with zero warnings. It completed 7,637 jobs, built the target in 6.6 s, and reported 8.27 s real, 29.01 s user, and 1.90 s sys. Lake replayed three informational tactic suggestions from an imported module.
- Standalone `lake env leanchecker NormalityChecker.Phase56ClassicalRecurrence` exited 0 with no checker output. It reported 6.71 s real, 3.06 s user, and 3.66 s sys.
- The source scan found zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, or `ofReduceBool` in the Lean file.

### Public declarations and exact axiom output

The audit imported the built module and ran `#print axioms` on all 17 public theorems and five public definitions. The definitions are `ternaryPrefix`, `ternaryDoubleCarry`, `TernaryRecurs`, `ternaryFlipCount`, and `RadixHitWait`. The remaining declarations below are the complete public theorem list. The command exited 0.

~~~text
'NormalityChecker.Phase56ClassicalRecurrence.ternaryPrefix' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternaryDoubleCarry' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.TernaryRecurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternaryDoubleCarry_bounds' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternaryFlipCount' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_carry_endpoint' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_carry_suffix' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_digit_of_companion_one' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_flipCount_le_wordCount' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_min_outer_count' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_outer_recurrence_iff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_full_alphabet_iff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_full_alphabet_goldenRatio_iff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternary_full_alphabet_sqrt_two_iff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternaryDoubleCarry_goldenRatio_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.ternaryDoubleCarry_sqrt_two_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.wordAt_base_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.exists_mul_word_recurrent_farey_sharp' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.RadixHitWait' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.radix_gap_mass_of_wait' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.eventually_radix_gap_of_wait' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56ClassicalRecurrence.tendsto_radix_gap_of_all_waits' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
~~~

### Non-vacuity checks

The Lean examples below ran via `lake env lean --stdin` on Hail and exited 0 with no diagnostic output (3.24 s real). The binary expansion of `1/3` supplies a hit at every start with zero additive waiting constant, so the packing, positive eventual lower bound, and divergence statements all have an explicit witness. Binary length one forces multiplier 1 for each word of `√2`. The ternary length-two check uses the largest word code. The ternary example at `1/5` exercises a companion one, an outer zero, and a nonzero endpoint carry change.

~~~lean
import NormalityChecker.Phase56ClassicalRecurrence

open Filter NormalityChecker NormalityChecker.SimpleNormalityKernel
open NormalityChecker.Phase56ClassicalRecurrence

private theorem twoPow_thirds (n : ℕ) :
    ∃ z : ℤ, (2 : ℝ) ^ n / 3 = (z : ℝ) + 1 / 3 ∨
      (2 : ℝ) ^ n / 3 = (z : ℝ) + 2 / 3 := by
  induction n with
  | zero => exact ⟨0, Or.inl (by norm_num)⟩
  | succ n ih =>
    obtain ⟨z, hz | hz⟩ := ih
    · refine ⟨2 * z, Or.inr ?_⟩
      rw [pow_succ]
      push_cast
      linarith
    · refine ⟨2 * z + 1, Or.inl ?_⟩
      rw [pow_succ]
      push_cast
      linarith

private theorem binary_third_wait {η : ℝ} (hη : 1 ≤ η) : RadixHitWait 2 (1 / 3) η 0 := by
  intro p
  refine ⟨p, le_rfl, by simpa using mul_le_mul_of_nonneg_right hη (Nat.cast_nonneg p), ?_⟩
  norm_num
  rw [show (2 : ℝ) ^ p * (1 / 3) = (2 : ℝ) ^ p / 3 by ring]
  obtain ⟨z, hz | hz⟩ := twoPow_thirds p
  · rw [hz, add_comm (z : ℝ), distInt, Int.fract_add_intCast,
      Int.fract_eq_self.mpr (by norm_num : 0 ≤ (1 / 3 : ℝ) ∧ (1 / 3 : ℝ) < 1)]
    norm_num
  · rw [hz, add_comm (z : ℝ), distInt, Int.fract_add_intCast,
      Int.fract_eq_self.mpr (by norm_num : 0 ≤ (2 / 3 : ℝ) ∧ (2 / 3 : ℝ) < 1)]
    norm_num

example : 1 ≤ (20 : ℝ) * (1 - radixDiscrepancy 2 (1 / 3) 20) := by
  exact (by norm_num : (1 : ℝ) ≤ min ((20 : ℝ) / ((2 + 1 : ℝ) * (2 : ℝ) ^ (1 + 1 : ℕ)))
    (min ((20 - 1 : ℝ) / 2) (1 * 1))).trans
    (radix_gap_mass_of_wait
      (b := 2) (N := 20) (K := 1) (J := 1) (η := 2) (C := 0) (x := 1 / 3)
      (by decide) (by decide) (by decide) (by decide) (by norm_num) (by norm_num)
      (binary_third_wait (by norm_num)) (by norm_num))

example : ∀ᶠ N : ℕ in atTop,
    (1 / 2 : ℝ) ≤ (N : ℝ) * (1 - radixDiscrepancy 2 (1 / 3) N) / (Real.log (N : ℝ)) ^ 2 :=
  eventually_radix_gap_of_wait (by decide : 2 ≤ (2 : ℕ)) (by norm_num : (1 : ℝ) < 2)
    (by norm_num : (0 : ℝ) ≤ 0) (binary_third_wait (by norm_num)) (by
      have hp : 0 < Real.log 2 := Real.log_pos (by norm_num)
      have h : Real.log 2 < 1 := Real.log_lt_sub_one_of_pos (by norm_num) (by norm_num) |>.trans_le (by norm_num)
      apply (lt_div_iff₀ (mul_pos hp hp)).mpr
      nlinarith only [mul_lt_mul_of_pos_right h hp, h])

example : Tendsto (fun N : ℕ =>
    (N : ℝ) * (1 - radixDiscrepancy 2 (1 / 3) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_all_waits (by decide) (fun ε hε =>
    ⟨0, le_rfl, binary_third_wait (by linarith)⟩)

example (w : ℕ) (hw : w < 2) :
    ∃ᶠ n : ℕ in atTop, wordAt 2 1 (Real.sqrt 2) n = w := by
  obtain ⟨m, hm, hcap, _, hr⟩ := exists_mul_word_recurrent_farey_sharp
    (b := 2) (L := 1) (by decide) (by decide) (by simpa using hw) irrational_sqrt_two
  norm_num at hcap
  have hm' : m = 1 := by omega
  simpa [hm'] using hr

example : ∃ m : ℕ, 0 < m ∧ m ≤ 23 ∧
    ∃ᶠ n : ℕ in atTop, wordAt 3 2 ((m : ℝ) * Real.sqrt 2) n = 8 := by
  obtain ⟨m, hm, hcap, _, hr⟩ := exists_mul_word_recurrent_farey_sharp
    (b := 3) (L := 2) (w := 8) (by decide) (by decide) (by decide) irrational_sqrt_two
  exact ⟨m, hm, hcap, hr⟩

private theorem shift_zero_third_example : shift 3 (2 / 5 : ℝ) 0 = 2 / 5 := by
  simp only [shift, pow_zero, one_mul]
  exact Int.fract_eq_self.mpr (by norm_num)

private theorem doubled_first_middle : wordAt 3 1 (2 * (1 / 5 : ℝ)) 0 = 1 := by
  rw [show (2 : ℝ) * (1 / 5) = 2 / 5 by norm_num, wordAt, shift_zero_third_example]
  apply (Nat.floor_eq_iff (by positivity)).mpr
  norm_num

example : wordAt 3 1 (1 / 5 : ℝ) 0 = 0 := by
  rw [ternary_digit_of_companion_one doubled_first_middle]
  have hc : ternaryDoubleCarry (1 / 5 : ℝ) 0 = 0 := by
    unfold ternaryDoubleCarry ternaryPrefix
    simp only [pow_zero, one_mul]
    have h1 : ⌊(1 / 5 : ℝ)⌋ = 0 := Int.floor_eq_iff.mpr (by norm_num)
    have h2 : ⌊2 * (1 / 5 : ℝ)⌋ = 0 := Int.floor_eq_iff.mpr (by norm_num)
    rw [h1, h2]
    norm_num
  simp only [hc, wordCount, Finset.range_zero, Finset.filter_empty, Finset.card_empty,
    Nat.cast_zero, Int.zero_emod, ite_true]

example : ternaryDoubleCarry (1 / 5 : ℝ) 1 - ternaryDoubleCarry (1 / 5 : ℝ) 0 = 1 := by
  unfold ternaryDoubleCarry ternaryPrefix
  simp only [pow_zero, pow_one, one_mul]
  have h1 : ⌊(1 / 5 : ℝ)⌋ = 0 := Int.floor_eq_iff.mpr (by norm_num)
  have h2 : ⌊2 * (1 / 5 : ℝ)⌋ = 0 := Int.floor_eq_iff.mpr (by norm_num)
  have h3 : ⌊3 * (1 / 5 : ℝ)⌋ = 0 := Int.floor_eq_iff.mpr (by norm_num)
  have h4 : ⌊3 * (2 * (1 / 5 : ℝ))⌋ = 1 := Int.floor_eq_iff.mpr (by norm_num)
  rw [h1, h2, h3, h4]
  norm_num
~~~
