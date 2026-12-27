module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Rat
public import Mathlib.Data.Finset.Prod
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Finite part of the normal-output converse. Index the old output words by a
finset W, the possible suffixes by numbers, and the source descendants by
a range. A single missing pair suffices. The stream and category arguments
are in notes/phase92/Converse.
-/

namespace NormalityChecker.Phase92Converse

open Finset

public section

/-- If a suffix is missing, some descendant loses at least one whole word.
The exponent d is the increase in the announced overhead. -/
theorem select_descendant {α : Type*} [DecidableEq α] (W : Finset α) (b d : ℕ)
    (P : ℕ → Finset (α × ℕ)) (lost : Bool)
    (hdis : (↑(range (2 ^ b)) : Set ℕ).PairwiseDisjoint P)
    (hsub : (range (2 ^ b)).biUnion P ⊆ W ×ˢ range (2 ^ (b + d)))
    (hmiss : lost = true → ∃ x ∈ W ×ˢ range (2 ^ (b + d)),
      x ∉ (range (2 ^ b)).biUnion P) :
    ∃ i ∈ range (2 ^ b), (P i).card + lost.toNat ≤ W.card * 2 ^ d := by
  have cap : (W ×ˢ range (2 ^ (b + d))).card =
      ∑ _i ∈ range (2 ^ b), W.card * 2 ^ d := by
    rw [card_product, card_range, sum_const, card_range, nsmul_eq_mul, Nat.cast_id, pow_add]
    ring
  have weak := card_le_card hsub
  have strict (h : lost = true) :
      ((range (2 ^ b)).biUnion P).card < (W ×ˢ range (2 ^ (b + d))).card := by
    obtain ⟨x, hx, hn⟩ := hmiss h
    exact card_lt_card ⟨hsub, fun back => hn (back hx)⟩
  rw [card_biUnion hdis, cap] at weak strict
  by_contra! hall
  cases lost with
  | false =>
    apply (not_lt.mpr weak)
    exact sum_lt_sum_of_nonempty (nonempty_range_iff.mpr (by positivity))
      (fun i hi => by simpa using hall i hi)
  | true =>
    apply (not_le.mpr (strict rfl))
    exact sum_le_sum fun i hi => Nat.le_of_lt_succ (hall i hi)

/-- The unit loss is discounted at the destination, even for large jumps. -/
theorem normalized_step (k l a d c : ℕ) (h : l + c ≤ k * 2 ^ d) :
    (l : ℚ) / 2 ^ (a + d) + (c : ℚ) / 2 ^ (a + d) ≤ (k : ℚ) / 2 ^ a := by
  have hc : (l : ℚ) + c ≤ k * (2 : ℚ) ^ d := by exact_mod_cast h
  rw [← add_div, pow_add, div_le_div_iff₀ (by positivity) (by positivity)]
  calc
    _ ≤ (k * (2 : ℚ) ^ d) * 2 ^ a := mul_le_mul_of_nonneg_right hc (by positivity)
    _ = _ := by ring

/-- Finite budget starting at any reindexed initial level. Zero charges
are allowed. No hypothesis is required beyond the last step. -/
theorem finite_budget (k g c : ℕ → ℕ) (N : ℕ)
    (hg : ∀ i < N, g i ≤ g (i + 1))
    (h : ∀ i < N, k (i + 1) + c i ≤ k i * 2 ^ (g (i + 1) - g i)) :
    (k N : ℚ) / 2 ^ g N + ∑ i ∈ range N, (c i : ℚ) / 2 ^ g (i + 1) ≤
      (k 0 : ℚ) / 2 ^ g 0 := by
  induction N with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun i hi => hg i (by omega)) (fun i hi => h i (by omega))
    have step := normalized_step _ _ (g n) _ _ (h n (by omega))
    rw [Nat.add_sub_of_le (hg n (by omega))] at step
    rw [sum_range_succ]
    exact le_trans (by rw [← add_assoc, add_right_comm]
                       exact add_le_add_left step _) prev

end

end NormalityChecker.Phase92Converse
