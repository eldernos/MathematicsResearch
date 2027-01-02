module

public import NormalityChecker.Phase103FlagClosure

/-! Shifted hat support and the original strict count. -/
@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

variable {n l : ℕ}

/-- Arc membership at the original point is sandwiched by the labels of
every hat carrying positive mass at the shifted point. -/
theorem shifted_label {v θ z u : ℝ} {N : ℕ} (hθ : represents N v θ)
    (hl : l ≤ terminal N) (x : Grid l)
    (hu : |u| ≤ 1 / (N:ℝ)^12)
    (hh : gridHat l x (z + u - θ) ≠ 0) :
    (certain (cut v θ l) x → arcHit v z) ∧
    (arcHit v z → possible (cut v θ l) x) := by
  rw [gridHat_translate] at hh
  let k := round (z + u - gridCenter θ x)
  have hr : |z + u - gridCenter θ x - k| < radius l := by
    by_contra! h
    exact hh (lineHat_of_le (radius_pos l) h)
  obtain ⟨h₁,h₂⟩ := abs_lt.mp hr
  obtain ⟨h₃,h₄⟩ := abs_le.mp hu
  have hz : z - k ∈ gridSupport θ (1 / (N:ℝ)^12) x := by
    constructor <;> linarith
  have he : arcHit v (z-k) ↔ arcHit v z := by
    simp [arcHit, Int.fract_sub_intCast]
  obtain ⟨hp,hc,_⟩ := hθ.2.2.2 l hl x
  exact ⟨fun hc' => he.mp (hc.mp hc' _ hz), fun ha => hp.mpr ⟨_,hz,he.mpr ha⟩⟩

def countHits (v : ℝ) (z : Fin n → ℝ) : ℕ :=
  (univ.filter fun i => arcHit v (z i)).card

def agrees (m : ℕ) (x : Row n l) (v : ℝ) (z : Fin n → ℝ) : Prop :=
  ∀ i, (certain m (x i) → arcHit v (z i)) ∧ (arcHit v (z i) → possible m (x i))

theorem count_bounds {v : ℝ} {z : Fin n → ℝ} {m : ℕ} {x : Row n l}
    (ha : agrees m x v z) : sure m x ≤ countHits v z ∧ countHits v z ≤ hits m x := by
  constructor
  · apply card_le_card
    intro i hi
    exact mem_filter.mpr ⟨mem_univ _, (ha i).1 (mem_filter.mp hi).2⟩
  · apply card_le_card
    intro i hi
    exact mem_filter.mpr ⟨mem_univ _, (ha i).2 (mem_filter.mp hi).2⟩

end NormalityChecker.Phase104
end
