module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic

@[expose] public section

open Finset

namespace NormalityChecker.CarryClosure

/-- Conservation of raw and carry overflow under separate caps. The right-hand side
is the slack of the capped transition. -/
theorem split_cap {b R cIn cOut d : ℕ} (MR Mc : ℕ)
    (h : R + cIn = d + b * cOut) :
    ((R - MR : ℕ) : ℤ) + ((cIn - Mc : ℕ) : ℤ) - (b : ℤ) * ((cOut - Mc : ℕ) : ℤ) =
      (d : ℤ) + b * min cOut Mc - min R MR - min cIn Mc := by
  have split (a M : ℕ) : ((a - M : ℕ) : ℤ) = (a : ℤ) - min a M := by
    rcases le_total a M with ha | ha
    · simp [Nat.sub_eq_zero_of_le ha, min_eq_left ha]
    · rw [Nat.cast_sub ha, min_eq_right ha]
  simp only [split]
  have h' : (R : ℤ) + cIn = d + b * cOut := by exact_mod_cast h
  linear_combination h'

/-- On S₁ only raw overflow contributes to the capped slack. -/
theorem split_cap_S1 {b R cIn cOut d MR Mc : ℕ}
    (h : R + cIn = d + b * cOut) (_hR : min R MR = MR)
    (hi : min cIn Mc < Mc) (ho : min cOut Mc < Mc) :
    ((R - MR : ℕ) : ℤ) = (d : ℤ) + b * min cOut Mc - min R MR - min cIn Mc := by
  simpa [Nat.sub_eq_zero_of_le (by omega : cIn ≤ Mc),
    Nat.sub_eq_zero_of_le (by omega : cOut ≤ Mc)] using split_cap MR Mc h

/-- On S₂ only incoming carry overflow contributes to the capped slack. -/
theorem split_cap_S2 {b R cIn cOut d MR Mc : ℕ}
    (h : R + cIn = d + b * cOut) (hR : min R MR < MR)
    (_hi : min cIn Mc = Mc) (ho : min cOut Mc < Mc) :
    ((cIn - Mc : ℕ) : ℤ) = (d : ℤ) + b * min cOut Mc - min R MR - min cIn Mc := by
  simpa [Nat.sub_eq_zero_of_le (by omega : R ≤ MR),
    Nat.sub_eq_zero_of_le (by omega : cOut ≤ Mc)] using split_cap MR Mc h

/-- The S₁ and S₂ overflow decompositions for a weighted finite window. -/
theorem split_cap_weighted {ι : Type*} [DecidableEq ι] (W : Finset ι)
    (b MR Mc : ℕ) (R cIn cOut d : ι → ℕ) (weight : ι → ℚ)
    (h : ∀ i ∈ W, R i + cIn i = d i + b * cOut i) :
    let S₁ := W.filter fun i => min (R i) MR = MR ∧ min (cIn i) Mc < Mc ∧ min (cOut i) Mc < Mc
    let S₂ := W.filter fun i => min (R i) MR < MR ∧ min (cIn i) Mc = Mc ∧ min (cOut i) Mc < Mc
    let e (i : ι) : ℚ := (d i : ℚ) + b * min (cOut i) Mc - min (R i) MR - min (cIn i) Mc
    (∑ i ∈ W, weight i * ((R i - MR : ℕ) : ℚ)) =
      (∑ i ∈ S₁, weight i * e i) + (∑ i ∈ W \ S₁, weight i * ((R i - MR : ℕ) : ℚ)) ∧
    (∑ i ∈ W, weight i * ((cIn i - Mc : ℕ) : ℚ)) =
      (∑ i ∈ S₂, weight i * e i) + (∑ i ∈ W \ S₂, weight i * ((cIn i - Mc : ℕ) : ℚ)) := by
  dsimp only
  have decompose {U : Finset ι} (hU : U ⊆ W) (a e : ι → ℚ)
      (he : ∀ i ∈ U, a i = e i) :
      (∑ i ∈ W, weight i * a i) =
        (∑ i ∈ U, weight i * e i) + ∑ i ∈ W \ U, weight i * a i := by
    calc
      _ = (∑ i ∈ W \ U, weight i * a i) + ∑ i ∈ U, weight i * a i := (sum_sdiff hU).symm
      _ = _ := by
        rw [add_comm]
        congr 1
        exact sum_congr rfl fun i hi => congrArg (weight i * ·) (he i hi)
  constructor
  · apply decompose (filter_subset _ _)
    intro i hi
    obtain ⟨hi, hR, hin, hout⟩ := mem_filter.mp hi
    exact_mod_cast split_cap_S1 (h i hi) hR hin hout
  · apply decompose (filter_subset _ _)
    intro i hi
    obtain ⟨hi, hR, hin, hout⟩ := mem_filter.mp hi
    exact_mod_cast split_cap_S2 (h i hi) hR hin hout

/-- An even cap splits the immediate binary carry into two integer quotients exactly. -/
theorem immediate_carry_even_cap (R m : ℕ) :
    R / 2 = min R (2 * m) / 2 + (R - 2 * m) / 2 := by
  omega

/-- The even-cap immediate carry bound with a linear rational overflow term. -/
theorem immediate_carry_even_cap_le (R m : ℕ) :
    ((R / 2 : ℕ) : ℚ) ≤ ((min R (2 * m) / 2 : ℕ) : ℚ) + ((R - 2 * m : ℕ) : ℚ) / 2 := by
  rw [immediate_carry_even_cap R m, Nat.cast_add, add_le_add_iff_left, le_div_iff₀ (by norm_num)]
  exact_mod_cast Nat.div_mul_le_self (R - 2 * m) 2

/-- Comparing capped inputs over a finite window preserves carry order from the right boundary. -/
theorem carry_window_mono {b : ℕ} {R R' c c' : ℕ → ℕ} {j w : ℕ}
    (hc : ∀ i, c i = (R (i + 1) + c (i + 1)) / b)
    (hc' : ∀ i, c' i = (R' (i + 1) + c' (i + 1)) / b)
    (hR : ∀ i < w, R (j + i + 1) ≤ R' (j + i + 1))
    (he : c (j + w) ≤ c' (j + w)) : c j ≤ c' j := by
  induction w generalizing j with
  | zero => simpa using he
  | succ w ih =>
    rw [hc j, hc' j]
    apply Nat.div_le_div_right
    have hstart : R (j + 1) ≤ R' (j + 1) := hR 0 (by omega)
    refine Nat.add_le_add hstart (ih (j := j + 1) ?_ ?_)
    · intro i hi
      simpa [Nat.add_assoc, Nat.add_left_comm] using hR (i + 1) (by omega)
    · rwa [show j + 1 + w = j + (w + 1) by omega]

/-- A finite geometric bound with the overflow at the right boundary retained. -/
theorem carry_window_overflow {b : ℕ} (hb : 2 ≤ b) {R c d : ℕ → ℕ}
    (h : ∀ i, R (i + 1) + c (i + 1) = d (i + 1) + b * c i)
    (M j w : ℕ) :
    ((c j - M : ℕ) : ℚ) ≤
      (∑ i ∈ range w, ((R (j + i + 1) - (b - 1) * M : ℕ) : ℚ) / (b : ℚ) ^ (i + 1)) +
        ((c (j + w) - M : ℕ) : ℚ) / (b : ℚ) ^ w := by
  have hbq : (0 : ℚ) < b := by exact_mod_cast (by omega : 0 < b)
  have step (i : ℕ) :
      ((c i - M : ℕ) : ℚ) ≤
        (((R (i + 1) - (b - 1) * M : ℕ) : ℚ) + ((c (i + 1) - M : ℕ) : ℚ)) / b := by
    rw [le_div_iff₀ hbq, mul_comm]
    have hcap : (b - 1) * M + M = b * M := by
      calc
        _ = (b - 1 + 1) * M := by rw [Nat.add_mul, one_mul]
        _ = _ := by rw [Nat.sub_add_cancel (by omega : 1 ≤ b)]
    have hbound : b * (c i - M) ≤ R (i + 1) - (b - 1) * M + (c (i + 1) - M) := by
      have hi := h i
      rw [Nat.mul_sub_left_distrib]
      omega
    exact_mod_cast hbound
  let e (i : ℕ) : ℚ := ((R i - (b - 1) * M : ℕ) : ℚ)
  let u (i : ℕ) : ℚ := ((c i - M : ℕ) : ℚ)
  let q : ℚ := b
  change u j ≤ (∑ i ∈ range w, e (j + i + 1) / q ^ (i + 1)) + u (j + w) / q ^ w
  induction w generalizing j with
  | zero => simp
  | succ w ih =>
    have hs : (∑ i ∈ range w, e (j + 1 + i + 1) / q ^ (i + 1)) / q =
        ∑ i ∈ range w, e (j + (i + 1) + 1) / q ^ (i + 1 + 1) := by
      rw [sum_div]
      apply sum_congr rfl
      intro i _
      rw [div_div, ← pow_succ, show j + 1 + i + 1 = j + (i + 1) + 1 by omega]
    calc
      _ ≤ (e (j + 1) + u (j + 1)) / q := step j
      _ ≤ (e (j + 1) + ((∑ i ∈ range w, e (j + 1 + i + 1) / q ^ (i + 1)) +
          u (j + 1 + w) / q ^ w)) / q :=
        div_le_div_of_nonneg_right (add_le_add_right (ih (j + 1)) _) hbq.le
      _ = _ := by
        rw [sum_range_succ', add_div, add_div, hs, div_div, ← pow_succ]
        rw [show j + 1 + w = j + (w + 1) by omega]
        simp only [Nat.zero_add, Nat.add_zero, pow_one]
        ring

end NormalityChecker.CarryClosure
